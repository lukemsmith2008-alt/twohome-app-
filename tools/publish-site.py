#!/usr/bin/env python3
"""Copy the built website (site/) into the hearth-site repo, served at hearthhomewatch.com.

Usage: python3 tools/build-site.py && python3 tools/publish-site.py ../hearth-site

The website gets its own repo so the team app and client portal keep their
github.io address (changing it would wipe phones' saved data and break installs).
Links to the portal become absolute, and supabase.js is copied alongside.
"""
import os, shutil, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, 'site')
DOMAIN = 'hearthhomewatch.com'
PORTAL = 'https://lukemsmith2008-alt.github.io/twohome-app-/portal.html'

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

shutil.copy2(os.path.join(REPO, 'supabase.js'), os.path.join(dest, 'supabase.js'))
open(os.path.join(dest, 'CNAME'), 'w').write(DOMAIN + '\n')
open(os.path.join(dest, '.nojekyll'), 'w').close()
open(os.path.join(dest, 'README.md'), 'w').write(
    '# Hearth website\n\nServed at https://hearthhomewatch.com by GitHub Pages.\n\n'
    'Do not edit these files here. They are generated in the `twohome-app-` repo:\n'
    'edit `tools/build-site.py`, then run `python3 tools/build-site.py && python3 tools/publish-site.py`.\n')
print('published to', dest)
