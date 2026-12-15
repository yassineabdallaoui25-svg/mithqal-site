"""Blog index (fr/en/ar): adds a « Guides pratiques » list under the analyses, built from each guide page's own H1 and meta description.
Idempotent (between <!--mq-guides--> markers). Run after any guide page changes:
    python3 _tools/blog_guides.py
"""
import html
import re

GUIDES = ['vehicle-tax', 'rental-income-tax', 'property-sale-tax', 'vat-calculator', 'net-salary', 'income-tax-scale', 'year-end-bonus', 'smig-2026', 'seniority-bonus', 'paid-leave',
          'end-of-contract', 'family-allowances', 'cnss-retirement', 'direct-social-aid', 'auto-entrepreneur', 'home-loan']
TXT = {
    'fr': ('Guides pratiques', 'Les règles qui font ta fiche de paie et tes droits, avec un calculateur sur chaque page.', 'Guide'),
    'en': ('Practical guides', 'The rules behind your payslip and your rights, with a calculator on every page.', 'Guide'),
    'ar': ('أدلة عملية', 'القواعد التي تحدد ورقة أجرك وحقوقك، مع حاسبة في كل صفحة.', 'دليل'),
}


def strip(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def short(desc, n=170):
    if len(desc) <= n:
        return desc
    cut = desc[:n].rsplit(' ', 1)[0].rstrip(' ,;:')
    return cut + '…'


for l, (h, lede, kick) in TXT.items():
    cards = []
    for g in GUIDES:
        s = open(f'{l}/{g}/index.html', encoding='utf-8').read()
        t = strip(re.search(r'<h1[^>]*>([\s\S]*?)</h1>', s).group(1))
        d = strip(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
        cards.append(f'<a class=\'card y-post\' style=\'margin-bottom:16px\' href=\'/{l}/{g}/\'>'
                     f'<span class="y-kicker">{kick}</span><h2>{html.escape(t, quote=False)}</h2>'
                     f'<p>{html.escape(short(d), quote=False)}</p></a>')
    block = (f'<!--mq-guides--><section class="sec"><div class="wrap"><h2 style="margin-bottom:8px">{h}</h2>'
             f'<p class="lede" style="margin-bottom:20px">{lede}</p>{"".join(cards)}</div></section><!--/mq-guides-->')
    p = f'{l}/blog/index.html'
    s = open(p, encoding='utf-8').read()
    if '<!--mq-guides-->' in s:
        s = re.sub(r'<!--mq-guides-->[\s\S]*?<!--/mq-guides-->', lambda m: block, s)
    else:
        s = s.replace('</main>', block + '\n</main>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print(l, len(cards), 'guides')
