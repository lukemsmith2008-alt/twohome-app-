#!/usr/bin/env python3
"""Copy the built website (site/) into the hearth-site repo, served at hearthhomewatch.com.

Usage: python3 tools/build-site.py && python3 tools/publish-site.py ../hearth-site

The website and the client portal live here (hearthhomewatch.com and /portal).
The team app stays on its github.io address (moving it would wipe phones' saved
data). The portal's github.io copy redirects here.
"""
import os, shutil, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, 'site')
DOMAIN = 'hearthhomewatch.com'
PORTAL = '/portal'

dest = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, '..', 'hearth-site'))
if not os.path.isdir(os.path.join(dest, '.git')):
    sys.exit(f'{dest} is not a git checkout of hearth-site')

# Clear old files (keep .git), then copy fresh.
for name in os.listdir(dest):
    if name == '.git':
        continue
    p = os.path.join(dest, name)
    shutil.rmtree(p) if os.path.isdir(p) and not os.path.islink(p) else os.remove(p)

for root, dirs, files in os.walk(SRC):
    rel = os.path.relpath(root, SRC)
    os.makedirs(os.path.join(dest, rel), exist_ok=True)
    for f in files:
        s, d = os.path.join(root, f), os.path.join(dest, rel, f)
        if f.endswith('.html'):
            t = open(s, encoding='utf-8').read()
            t = t.replace('href="../portal.html"', f'href="{PORTAL}"')
            t = t.replace('src="../supabase.js"', 'src="supabase.js"')
            assert '../' not in t, f'unhandled ../ link in {f}'
            open(d, 'w', encoding='utf-8').write(t)
        else:
            shutil.copy2(s, d)

for f in ('supabase.js', 'report-pdf.js', 'jspdf.umd.min.js'):
    shutil.copy2(os.path.join(REPO, f), os.path.join(dest, f))
shutil.copytree(os.path.join(REPO, 'icons'), os.path.join(dest, 'icons'))

# Client portal: same file as the github.io copy, with paths for this site.
t = open(os.path.join(REPO, 'portal.html'), encoding='utf-8').read()
for a, b in (('url("site/fonts/', 'url("fonts/'),
             ("if('serviceWorker' in navigator && location.protocol==='https:') navigator.serviceWorker.register('./sw.js').catch(()=>{});", '')):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(os.path.join(dest, 'portal.html'), 'w', encoding='utf-8').write(t)
m = open(os.path.join(REPO, 'manifest-portal.webmanifest'), encoding='utf-8').read()
m = m.replace('"./portal.html"', '"./portal"').replace('"scope": "./"', '"scope": "./portal"')
open(os.path.join(dest, 'manifest-portal.webmanifest'), 'w', encoding='utf-8').write(m)
open(os.path.join(dest, 'CNAME'), 'w').write(DOMAIN)
open(os.path.join(dest, '.nojekyll'), 'w').close()
open(os.path.join(dest, 'README.md'), 'w').write(
    '# Hearth website\n\nServed at https://hearthhomewatch.com by GitHub Pages.\n\n'
    'Do not edit these files here. They are generated in the `twohome-app-` repo:\n'
    'edit `tools/build-site.py`, then run `python3 tools/build-site.py && python3 tools/publish-site.py`.\n')
print('published to', dest)
