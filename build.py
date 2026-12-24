"""Build index.html and patterns.html.  Run: python3 build.py"""
import html
import io
import json
import keyword
import tokenize
from pathlib import Path

ROOT = Path(__file__).parent

# Mini explanations shown above each data structure
EXPLAIN = {
    "ds-array": "A fixed block of slots in a row, read by index. Reading or writing by index is O(1). "
                "Searching, or inserting in the middle, is O(n). In Python you normally use a list.",
    "ds-hash-map": "Stores key → value pairs. A hash function turns the key into a bucket, so insert, "
                   "lookup and delete are O(1) on average. Use it to count things or remember what you "
                   "have seen. In Python: dict and set.",
    "ds-linked-list": "Nodes chained by a \"next\" pointer. Adding or removing at a spot you already "
                      "hold is O(1), but finding an item is O(n) because you walk from the head.",
    "ds-doubly-linked-list": "A linked list where each node also points back to the previous one. You "
                             "can walk both ways and remove a node you hold in O(1). Used in LRU caches.",
    "ds-binary-tree": "Each node has at most two children, left and right. Most tree problems are "
                      "solved by visiting every node with DFS or BFS, in O(n).",
    "ds-binary-search-tree": "A binary tree where smaller values go left and bigger ones go right. "
                             "Search and insert are O(log n) when balanced, O(n) when it turns into "
                             "a chain. Reading it in order gives sorted values.",
    "ds-graph": "Nodes (vertices) joined by edges, usually stored as an adjacency list: each node "
                "maps to its neighbors. Grids and task dependencies are graphs too. BFS and DFS "
                "take O(V + E).",
    "ds-union-find": "Tracks which items are in the same group. union() merges two groups and "
                     "connected() asks if two items share one. Good for connected components and "
                     "finding cycles. This basic version can get slow: O(n) per call.",
    "ds-union-find-optimized": "Union find with union by rank: the shorter tree hangs under the "
                               "taller one, so each call is O(log n). Adding path compression would "
                               "make it almost O(1).",
    "ds-trie": "A tree of characters where each path from the root spells a prefix. Insert and "
               "search take O(length of the word). Great for autocomplete and prefix questions.",
}


def highlight(code):
    """Escape the code and color comments, strings and keywords."""
    starts = [0]
    for line in code.splitlines(keepends=True):
        starts.append(starts[-1] + len(line))
    out, done = [], 0
    for tok in tokenize.generate_tokens(io.StringIO(code).readline):
        if tok.type == tokenize.COMMENT:
            css = "c"
        elif tok.type == tokenize.STRING:
            css = "s"
        elif tok.type == tokenize.NAME and keyword.iskeyword(tok.string):
            css = "k"
        else:
            continue
        start = starts[tok.start[0] - 1] + tok.start[1]
        end = starts[tok.end[0] - 1] + tok.end[1]
        out.append(html.escape(code[done:start]))
        out.append(f'<span class="{css}">{html.escape(code[start:end])}</span>')
        done = end
    out.append(html.escape(code[done:]))
    return "".join(out)


def slug(name):
    return "".join(c if c.isalnum() else "-" for c in name.lower())


def write_page(filename, title, intro, nav, main, footer):
    tabs = "".join(
        f'<a href="{page}"{" class=on" if page == filename else ""}>{label}</a>'
        for page, label in (("index.html", "Cheatsheet"), ("patterns.html", "Patterns"))
    )
    page = TEMPLATE
    for key, value in (("title", title), ("intro", intro), ("tabs", tabs), ("footer", footer),
                       ("nav", "\n".join(nav)), ("main", "\n".join(main))):
        page = page.replace("{{" + key + "}}", value)
    (ROOT / filename).write_text(page, encoding="utf-8")


def build_cheatsheet():
    sections = json.loads((ROOT / "topics.json").read_text(encoding="utf-8"))
    nav, main = [], []
    for section in sections:
        anchor = section["name"].lower().replace(" ", "-")
        nav.append(f'<a class="group" href="#{anchor}">{section["name"]}</a>')
        main.append(f'<h2 id="{anchor}">{section["name"]}</h2>')
        if not section["topics"]:  # Big O has a chart and tables instead of code
            main.append((ROOT / "bigo.html").read_text(encoding="utf-8"))
        for topic in section["topics"]:
            code = (ROOT / topic["file"]).read_text(encoding="utf-8")
            title = html.escape(topic["title"])
            nav.append(f'<a href="#{topic["id"]}">{title}</a>')
            main.append(f'<section id="{topic["id"]}"><h3>{title}</h3>')
            if topic["id"] in EXPLAIN:
                main.append(f"<p>{html.escape(EXPLAIN[topic['id']])}</p>")
            main.append(f'<div class="code"><button>copy</button><pre><code>{highlight(code)}</code></pre></div></section>')
    write_page("index.html", "LeetCode Cheatsheet", "Python templates, data structures and Big-O notes.",
               nav, main, CHEATSHEET_CREDIT)


PREMIUM = {252, 253, 286}  # these need LeetCode Premium


def problem_link(problem):
    """[number, title, url slug, optional label] -> a link to LeetCode."""
    num, title, path, *label = problem
    prefix = f"{label[0]}: " if label else ""
    premium = ", Premium" if num in PREMIUM else ""
    return (f'{prefix}<a href="https://leetcode.com/problems/{path}/description/">'
            f'{html.escape(title)}</a> (#{num}{premium})')


def build_patterns():
    patterns = json.loads((ROOT / "patterns.json").read_text(encoding="utf-8"))
    topics = json.loads((ROOT / "topics.json").read_text(encoding="utf-8"))
    titles = {t["id"]: t["title"] for s in topics for t in s["topics"]}
    nav, main = [], []
    for number, pattern in enumerate(patterns, 1):
        anchor, name = slug(pattern["name"]), html.escape(pattern["name"])
        nav.append(f'<a href="#{anchor}">{number}. {name}</a>')
        main.append(f'<section id="{anchor}"><h2>{number}. {name}</h2>')
        main.append(f'<p>{html.escape(pattern["use"])}</p>')
        if "kinds" in pattern:
            main.append(f'<p><b>Common kinds:</b> {html.escape(", ".join(pattern["kinds"]))}.</p>')
        if "more" in pattern:
            label, url = pattern["more"]
            main.append(f'<p>More: <a href="{url}">{html.escape(label)}</a></p>')
        main.append("<ol>" + "".join(f"<li>{html.escape(step)}</li>" for step in pattern["how"]) + "</ol>")
        main.append("<p><b>NeetCode 150:</b></p><ul>")
        main.extend(f"<li>{problem_link(p)}</li>" for p in pattern["neetcode"])
        main.append("</ul>")
        if "also" in pattern:
            main.append(f'<p><b>Also practice:</b> {", ".join(problem_link(p) for p in pattern["also"])}</p>')
        if pattern["templates"]:
            links = ", ".join(f'<a href="index.html#{i}">{html.escape(titles[i])}</a>' for i in pattern["templates"])
            main.append(f"<p><b>Template:</b> {links}</p>")
        main.append("</section>")
    write_page("patterns.html", "15 LeetCode Patterns", "Learn the pattern, then practice it with NeetCode 150 problems.",
               nav, main, PATTERNS_CREDIT)


CHEATSHEET_CREDIT = (
    'Content from <a href="https://github.com/jwl-7/leetcode-cheatsheet">jwl-7/leetcode-cheatsheet</a> '
    "(MIT License, © 2026 Jonathan Lusk), with extra comments and a few fixes."
)
PATTERNS_CREDIT = (
    'Short summary, in other words, of <a href="https://blog.algomaster.io/p/15-leetcode-patterns">'
    "LeetCode was HARD until I Learned these 15 Patterns</a> by Ashish Pratap Singh. "
    "Read the original for the full explanations. Exercises picked from the "
    '<a href="https://neetcode.io/practice/practice/neetcode150">NeetCode 150</a>.'
)


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}}</title>
<style>
:root { color-scheme: light dark; --bg: #fff; --text: #1f2328; --box: #f6f8fa; --line: #d8dee4;
        --comment: #6a737d; --key: #cf222e; --string: #0a3069; --link: #0969da; }
@media (prefers-color-scheme: dark) {
  :root { --bg: #0d1117; --text: #e6edf3; --box: #161b22; --line: #30363d;
          --comment: #8b949e; --key: #ff7b72; --string: #a5d6ff; --link: #58a6ff; }
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--text); font: 16px/1.5 system-ui, sans-serif; }
nav { position: fixed; top: 0; bottom: 0; width: 270px; overflow-y: auto; padding: 16px;
      border-right: 1px solid var(--line); font-size: 14px; }
nav a { display: block; color: var(--text); text-decoration: none; padding: 1px 0 1px 10px; }
nav a.group { font-weight: 700; padding: 10px 0 2px; }
nav a:hover { color: var(--link); }
.tabs { display: flex; gap: 6px; position: sticky; top: -16px; background: var(--bg); margin-top: -16px;
        padding: 16px 0 8px; }
nav .tabs a { flex: 1; text-align: center; padding: 4px; border: 1px solid var(--line); border-radius: 6px; }
nav .tabs a.on { border-color: var(--link); color: var(--link); font-weight: 700; }
main { margin-left: 270px; padding: 16px 32px; max-width: 1100px; }
a { color: var(--link); }
h2 { border-bottom: 1px solid var(--line); margin-top: 40px; }
h3 { margin-bottom: 8px; font-size: 17px; }
.code { position: relative; }
pre { background: var(--box); border: 1px solid var(--line); border-radius: 6px; padding: 12px;
      overflow-x: auto; font: 13px/1.5 ui-monospace, Menlo, Consolas, monospace; }
button { position: absolute; top: 6px; right: 6px; font-size: 12px; cursor: pointer; }
.c { color: var(--comment); font-style: italic; }
.k { color: var(--key); }
.s { color: var(--string); }
.table { overflow-x: auto; }
table { border-collapse: collapse; font-size: 14px; white-space: nowrap; }
th, td { border: 1px solid var(--line); padding: 4px 8px; text-align: center; }
.green { background: #3fc86f55; } .oliveGreen { background: #a9dc7655; } .yellow { background: #ffd86655; }
.orange { background: #ffa11655; } .red { background: #ff4d4d55; } .gray { background: var(--box); }
svg { max-width: 640px; width: 100%; background: #fff; border-radius: 6px; }
footer { margin-top: 48px; color: var(--comment); font-size: 14px; }
@media (max-width: 760px) {
  nav { position: static; width: auto; max-height: 40vh; border-right: 0; border-bottom: 1px solid var(--line); }
  main { margin-left: 0; padding: 12px; }
}
</style>
</head>
<body>
<nav>
<div class="tabs">{{tabs}}</div>
{{nav}}
</nav>
<main>
<h1>{{title}}</h1>
<p>{{intro}}</p>
{{main}}
<footer>{{footer}}</footer>
</main>
<script>
document.addEventListener('click', event => {
  if (event.target.tagName !== 'BUTTON') return;
  const button = event.target;
  navigator.clipboard.writeText(button.nextElementSibling.textContent).then(() => {
    button.textContent = 'copied';
    setTimeout(() => button.textContent = 'copy', 1000);
  });
});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build_cheatsheet()
    build_patterns()
