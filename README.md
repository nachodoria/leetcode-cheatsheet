# LeetCode Cheatsheet

Python templates, data structures and Big-O notes, plus a Patterns tab. Two simple pages.

**Live:** https://nachodoria.github.io/leetcode-cheatsheet/

## Edit

Snippets are in `code/` and patterns in `patterns.json`. After a change, rebuild (Python 3.12+):

```bash
python3 build.py
```

Commit, then push. GitHub Pages serves the `gh-pages` branch, so push to both:

```bash
git push origin main main:gh-pages
```

## Credit

Content from [jwl-7/leetcode-cheatsheet](https://github.com/jwl-7/leetcode-cheatsheet),
MIT License, © 2026 Jonathan Lusk. This version keeps only the Python code and adds
comments and short data structure explanations.

The Patterns tab is a short summary, in other words, of
[LeetCode was HARD until I Learned these 15 Patterns](https://blog.algomaster.io/p/15-leetcode-patterns)
by Ashish Pratap Singh. Its exercises are picked from the
[NeetCode 150](https://neetcode.io/practice/practice/neetcode150).

## Fixes to the original code

Marked `FIXED` in the files:

- `quick_sort`: lost duplicate values
- `tim_sort`: wrong results for 64 or more items
- `bucket_sort`: crashed when all values were equal
- `is_power_of_two`: returned True for 0
- dynamic programming top-down: missing `cache` import

Not fixed, only flagged: `cube_sort` does not sort correctly, and the "Prim"
snippet is really Kruskal's method with a heap.
