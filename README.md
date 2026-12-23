# LeetCode Cheatsheet

Python templates, data structures and Big-O notes on one simple page.

**Live:** https://nachodoria.github.io/leetcode-cheatsheet/

## Edit

Snippets are in `code/`. After changing one, rebuild the page (Python 3.12+):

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

## Fixes to the original code

Marked `FIXED` in the files:

- `quick_sort`: lost duplicate values
- `tim_sort`: wrong results for 64 or more items
- `bucket_sort`: crashed when all values were equal
- `is_power_of_two`: returned True for 0
- dynamic programming top-down: missing `cache` import

Not fixed, only flagged: `cube_sort` does not sort correctly, and the "Prim"
snippet is really Kruskal's method with a heap.
