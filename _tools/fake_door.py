"""Demand test (16/12/2026): a « Download as PDF — coming soon » button on the salary calculator and the home loan
simulator (fr/en/ar). A click shows that the feature is not available yet and sends 'premium_interest' (track.js).
Idempotent (between <!--mq-pdf--> markers). Run after grow.py and lot4.py, which rebuild these pages:
    python3 _tools/fake_door.py
Remove: delete this script's block from the pages (or run with --remove)."""
import re
import sys

PAGES = {'tools/salary-calculator': 'salary', 'home-loan': 'home_loan'}
TXT = {
    'fr': ('Télécharger le détail en PDF', 'Bientôt disponible. L’export PDF n’existe pas encore : ton clic nous aide à décider de le créer. Merci !'),
    'en': ('Download the breakdown as PDF', 'Coming soon. PDF export does not exist yet: your click helps us decide whether to build it. Thank you!'),
    'ar': ('تحميل التفاصيل بصيغة PDF', 'قريبًا. التحميل بصيغة PDF غير متوفر بعد: نقرتك تساعدنا على اتخاذ قرار إنشائه. شكرًا!'),
}
remove = '--remove' in sys.argv
for l, (btn, msg) in TXT.items():
    for path, tool in PAGES.items():
        p = f'{l}/{path}/index.html'
        s = open(p, encoding='utf-8').read()
        s = re.sub(r'<!--mq-pdf-->[\s\S]*?<!--/mq-pdf-->', '', s)
        s = s.replace('<script src="/assets/pdf-interest.js" defer></script>\n', '')
        if not remove:
            block = (f'<!--mq-pdf--><div class="pdf-int" data-pdf-interest="{tool}" style="margin:16px 0 0">'
                     f'<button type="button" class="btn ghost">&#128196; {btn}</button>'
                     f'<p class="fine" data-msg hidden style="margin:8px 0 0">{msg}</p></div><!--/mq-pdf-->')
            i = s.find('<div class="share" data-share')
            assert i > 0, p
            s = s[:i] + block + s[i:]
            s = s.replace('<script src="/assets/search.js" defer></script>', '<script src="/assets/pdf-interest.js" defer></script>\n<script src="/assets/search.js" defer></script>', 1)
        open(p, 'w', encoding='utf-8').write(s)
print('removed' if remove else 'ok', len(TXT) * len(PAGES), 'pages')
