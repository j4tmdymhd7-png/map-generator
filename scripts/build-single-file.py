"""
Build the single-file tester HTML for the Dungeon Map Generator.

Run from the repo root after:  rm -rf dist && npx vite build --base ./
(or use: npm run build:tester, which does both)
Usage:  python3 scripts/build-single-file.py            -> Dungeon-Map-Generator-v<version>.html
        python3 scripts/build-single-file.py out.html   -> custom output path

Inlines the built JS, CSS and favicon into dist/index.html so the result opens
from disk (file://) with no server. IndexedDB saves, BroadcastChannel (player
screen) and pop-ups all work from file:// in Chrome.
"""
import base64
import glob
import json
import re
import sys

d = 'dist/'
version = json.load(open('package.json'))['version']
out = sys.argv[1] if len(sys.argv) > 1 else f'Dungeon-Map-Generator-v{version}.html'

html = open(d + 'index.html').read()
js = open(glob.glob(d + 'assets/*.js')[0]).read().replace('</script', '<\\/script')
css = open(glob.glob(d + 'assets/*.css')[0]).read()
fav = base64.b64encode(open(d + 'favicon.svg', 'rb').read()).decode()

html = re.sub(r'<script type="module" crossorigin src="[^"]+"></script>', '', html)
html = re.sub(r'<link rel="stylesheet" crossorigin href="[^"]+">', lambda m: '<style>' + css + '</style>', html)
html = re.sub(r'href="[^"]*favicon\.svg"', 'href="data:image/svg+xml;base64,' + fav + '"', html)
html = html.replace('</body>', '<script type="module">' + js + '</script>\n</body>')

open(out, 'w').write(html)
print(f'{out}: {len(html) // 1024} KB')
