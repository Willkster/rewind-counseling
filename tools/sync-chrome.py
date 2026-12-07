"""Rewrites the <header> and <footer> block in every page from chrome.py.
Run from the repo root: python3 tools/sync-chrome.py"""
import re, glob, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome

changed = 0
for f in sorted(glob.glob('*.html')):
    s = open(f).read()
    new = re.sub(r'<header class="site-header">.*?</header>', chrome.header(f), s, flags=re.S)
    new = re.sub(r'<footer class="site-footer">.*?</footer>', chrome.FOOTER, new, flags=re.S)
    if new != s:
        open(f, 'w').write(new)
        changed += 1
        print(f"  {f}")
print(f"  {changed} page(s) synced")
