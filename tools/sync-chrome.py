"""Rewrites the <header>, the <footer> and the structured data in every page
from chrome.py. Run from the repo root: python3 tools/sync-chrome.py"""
import re, glob, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome

changed = 0
for f in sorted(glob.glob('*.html')):
    s = open(f).read()
    new = re.sub(r'<header class="site-header">.*?</header>', chrome.header(f), s, flags=re.S)
    new = re.sub(r'<footer class="site-footer">.*?</footer>', chrome.FOOTER, new, flags=re.S)

    # structured data: strip whatever is there, then write the current blocks
    # back in just before </head>, so re-running this is always a no-op
    new = re.sub(r'\n?<script type="application/ld\+json">.*?</script>', '', new, flags=re.S)
    blocks = [chrome.BUSINESS_LD]
    if f == 'meet-the-team.html':
        blocks.append(chrome.TEAM_LD)
    new = new.replace('</head>', "\n".join(blocks) + '\n</head>', 1)

    # Google Ads tag, same strip-then-reinsert so re-running stays a no-op
    new = re.sub(r'\n?<!-- Google tag \(gtag\.js\) -->.*?<!-- end Google tag -->', '', new, flags=re.S)
    new = new.replace('</head>', chrome.GTAG + '\n</head>', 1)

    if new != s:
        open(f, 'w').write(new)
        changed += 1
        print(f"  {f}")
print(f"  {changed} page(s) synced")
