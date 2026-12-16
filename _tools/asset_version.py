"""Cache busting (16/12/2026): add ?v=<content hash> to every local .js and .css reference in every page, so that a
visitor's browser (and the service worker, which serves static files cache-first) loads the new file as soon as it
changes, instead of an old copy that ignores new form fields.
Idempotent. The other generator scripts look for the plain tags (<script src="/assets/search.js" defer>), so:
    python3 _tools/asset_version.py --strip    # FIRST, before any other script
    ...all the other scripts...
    python3 _tools/asset_version.py            # LAST
"""
import sys
import glob
import hashlib
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), '..')
REF = re.compile(r'((?:src|href)=")([^"]*?assets/([^"?]+\.(?:js|css)))(?:\?v=[0-9a-f]+)?(")')
_h = {}
STRIP = '--strip' in sys.argv


def ver(rel):
    if rel not in _h:
        p = os.path.join(ROOT, 'assets', rel)
        _h[rel] = hashlib.sha1(open(p, 'rb').read()).hexdigest()[:10] if os.path.exists(p) else None
    return _h[rel]


n = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/social/' in f or '/node_modules/' in f:
        continue
    s = open(f, encoding='utf-8').read()

    def sub(m):
        v = None if STRIP else ver(m.group(3))
        return m.group(1) + m.group(2) + (f'?v={v}' if v else '') + m.group(4)
    s2 = REF.sub(sub, s)
    if s2 != s:
        open(f, 'w', encoding='utf-8').write(s2)
        n += 1
print('stripped' if STRIP else 'ok', n, 'pages updated')
