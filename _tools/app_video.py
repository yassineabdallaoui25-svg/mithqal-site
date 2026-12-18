"""Short app video (18/12/2026): adds the "watch the app" buttons to the hero of /{l}/salary/ and /{l}/budget/.
The video only loads when the visitor presses the button, so the page stays light and the voice is allowed to play.
A page gets its buttons only if assets/video/{app}-{l}.mp4 exists ({l}=ar is the darija voice).
Idempotent. Run after app_pages.py and grow.py, before asset_version.py:  python3 _tools/app_video.py
"""
import html
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), '..')
T = {'fr': ('Voir l’app en 20 secondes', 'avec le son', 'Fermer'), 'en': ('See the app in 20 seconds', 'sound on', 'Close'),
     'ar': ('شوف التطبيق ف 20 ثانية', 'بالصوت', 'سد')}
E = lambda s: html.escape(s, quote=True)
for app in ('salary', 'budget'):
    for l in T:
        p = os.path.join(ROOT, l, app, 'index.html')
        s = open(p, encoding='utf-8').read()
        s = re.sub(r'<button type="button" class="av-(?:chip|play)"[\s\S]*?</button>', '', s)
        s = re.sub(r'<script src="/assets/app-video\.js[^>]*></script>', '', s)
        if os.path.exists(os.path.join(ROOT, 'assets', 'video', f'{app}-{l}.mp4')):
            t, snd, close = T[l]
            d = f'data-video="/assets/video/{app}-{l}.mp4" data-app="{app}" data-close="{E(close)}"'
            tri = '<i aria-hidden="true"></i>'
            s, a = re.subn(r'(<p class="lede">[\s\S]*?</p>)', lambda m: m.group(1) + f'<button type="button" class="av-chip" {d} data-where="chip">{tri}<span>{E(t)} <small>· {E(snd)}</small></span></button>', s, count=1)
            s, b = re.subn(r'<div class="ap-phones">', lambda m: m.group(0) + f'<button type="button" class="av-play" {d} data-where="phone" aria-label="{E(t)}">{tri}</button>', s, count=1)
            s = s.replace('</main>', '<script src="/assets/app-video.js" defer></script></main>', 1)
            assert a == b == 1, p
        open(p, 'w', encoding='utf-8').write(s)
print('ok')
