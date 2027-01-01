# -*- coding: utf-8 -*-
"""'Read also' guide cards (08/12/2026): a visual block of guides, each with an icon, a key figure and a title,
placed above the related-tools section of the main salary pages and of every guide (never linking a page to itself).
Idempotent. Run after the page generators (lot1.py, lot2.py, lot3.py), then og.py and build_search.py:

    python3 _tools/reads.py /tmp/mq_lot1.json /tmp/mq_lot2.json /tmp/mq_lot3.json
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
LANGS = ('fr', 'en', 'ar')
L1 = json.load(open(sys.argv[1]))
L2 = json.load(open(sys.argv[2]))
L3 = json.load(open(sys.argv[3])) if len(sys.argv) > 3 and os.path.exists(sys.argv[3]) else None


def num(x, l, dec=0):
    s = f'{x:,.{dec}f}'
    return s if l == 'en' else s.replace(',', ' ').replace('.', ',').replace(' ', '.')


def cur(l):
    return {'fr': 'DH', 'en': 'MAD', 'ar': 'درهم'}[l]


def pc(x, l):
    s = num(x, l)
    return f'{s}%' if l == 'en' else (f'{s} %' if l == 'fr' else f'{s}٪')


def money(x, l):
    return f'MAD {num(x, l)}' if l == 'en' else f'{num(x, l)} {cur(l)}'


# 24x24 stroke icons
ICON = {
    'table': '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M3 10h18M9 10v10M15 10v10"/>',
    'gift': '<rect x="3" y="9" width="18" height="12" rx="2"/><path d="M12 9v12M3 13h18M12 9c-2-4-6-4-6-1.5S9 9 12 9zm0 0c2-4 6-4 6-1.5S15 9 12 9z"/>',
    'scale': '<path d="M5 19 19 5"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.5 2"/><path d="M19 3v4h-4" opacity=".6"/>',
    'case': '<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7M3 12.5h18"/>',
    'family': '<circle cx="8" cy="7" r="2.5"/><circle cx="16.5" cy="8.5" r="2"/><path d="M3.5 19c0-3 2-5 4.5-5s4.5 2 4.5 5M13 19c0-2.4 1.6-4 3.5-4s3.5 1.6 3.5 4"/>',
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/>',
    'pension': '<path d="M4 20h16M6 20V11M10 20V11M14 20V11M18 20V11M3 11h18L12 4z"/>',
    'door': '<path d="M5 21V4.5A1.5 1.5 0 0 1 6.5 3H14v18M14 7h3.5A1.5 1.5 0 0 1 19 8.5V21M3 21h18"/><circle cx="11" cy="12" r=".8" fill="currentColor"/>',
    'hand': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
}

HEAD = {'fr': ('Guides MITHQAL', 'Continue ta lecture', 'Lire le guide'),
        'en': ('MITHQAL guides', 'Keep reading', 'Read the guide'),
        'ar': ('أدلة MITHQAL', 'تابع القراءة', 'اقرأ الدليل')}


def cards():
    a8 = next(x for x in L1['amounts'] if x['gross'] == 8000)
    b8 = next(x for x in L1['bonus'] if x['gross'] == 8000)
    s5 = next(x for x in L2['seniority']['net8000'] if x['years'] == 5)
    C = [  # path, icon, {lang: (figure, figure label, title)}
        ('/net-salary/', 'table', {
            'fr': (money(a8['net27'], 'fr'), 'net pour 8 000 DH brut en 2027', 'Salaire brut en net : le tableau de 4 000 à 30 000 DH'),
            'en': (money(a8['net27'], 'en'), 'net on MAD 8,000 gross in 2027', 'Gross to net: the table from MAD 4,000 to 30,000'),
            'ar': (money(a8['net27'], 'ar'), 'صافية لـ8.000 درهم إجمالي في 2027', 'الراتب الإجمالي والصافي: الجدول من 4.000 إلى 30.000 درهم')}),
        ('/year-end-bonus/', 'gift', {
            'fr': (pc(b8['kept27'], 'fr'), 'd’une prime d’un mois reste en net', 'Prime de fin d’année et 13e mois : le calcul du net'),
            'en': (pc(b8['kept27'], 'en'), 'of a one-month bonus is kept net', 'Year-end bonus and 13th month: the net amount'),
            'ar': (pc(b8['kept27'], 'ar'), 'من منحة شهر تبقى صافية', 'منحة نهاية السنة والشهر 13: حساب الصافي')}),
        ('/income-tax-scale/', 'scale', {
            'fr': ('0 → 37 %', 'les tranches de l’IR 2027', 'Barème de l’IR 2027 (et 2026), mois par mois'),
            'en': ('0 → 37%', 'the 2027 income tax brackets', 'Income tax scale 2027 (and 2026), monthly'),
            'ar': ('0 ← 37٪', 'أشطر الضريبة على الدخل 2027', 'جدول الضريبة على الدخل 2027 (و2026) شهريًا')}),
        ('/seniority-bonus/', 'clock', {
            'fr': ('+' + money(s5['netGain'], 'fr'), 'net en plus après 5 ans (8 000 DH)', 'Prime d’ancienneté : de 5 % à 25 %, calculée en net'),
            'en': ('+' + money(s5['netGain'], 'en'), 'extra net after 5 years (MAD 8,000)', 'Seniority bonus: 5% to 25%, worked out net'),
            'ar': ('‎+' + money(s5['netGain'], 'ar'), 'صافية إضافية بعد 5 سنوات (8.000 درهم)', 'منحة الأقدمية: من 5٪ إلى 25٪ محسوبة صافية')}),
        ('/auto-entrepreneur/', 'case', {
            'fr': ('20 %', 'au-delà de 100 000 DH par client', 'Auto-entrepreneur : l’impôt réel et la règle des 100 000 DH'),
            'en': ('20%', 'above MAD 100,000 from one client', 'Auto-entrepreneur: the real tax and the MAD 100,000 rule'),
            'ar': ('20٪', 'فوق 100.000 درهم من زبون واحد', 'المقاول الذاتي: الضريبة الحقيقية وقاعدة 100.000 درهم')}),
    ]
    if L3:
        k = L3['cards']
        C += [
            ('/family-allowances/', 'family', {
                'fr': (money(k['af3'], 'fr'), 'par mois pour 3 enfants', 'Allocations familiales CNSS : 300 DH et 100 DH par enfant'),
                'en': (money(k['af3'], 'en'), 'a month for 3 children', 'CNSS family allowances: MAD 300 and MAD 100 per child'),
                'ar': (money(k['af3'], 'ar'), 'في الشهر عن 3 أطفال', 'التعويضات العائلية: 300 و100 درهم عن كل طفل')}),
            ('/paid-leave/', 'sun', {
                'fr': (f"{k['leaveBase']:g} jours", 'de congé payé par an, au minimum', 'Congé payé : tes jours et ce que valent les jours non pris'),
                'en': (f"{k['leaveBase']:g} days", 'of paid leave a year, at least', 'Paid leave: your days and what untaken days are worth'),
                'ar': (f"{k['leaveBase']:g} يومًا", 'عطلة مؤدى عنها في السنة على الأقل', 'العطلة السنوية: أيامك وقيمة الأيام غير المستفاد منها')}),
            ('/cnss-retirement/', 'pension', {
                'fr': (money(k['pensionMax'], 'fr'), 'pension CNSS maximum par mois', 'Retraite CNSS : conditions, calcul et réforme'),
                'en': (money(k['pensionMax'], 'en'), 'maximum CNSS pension a month', 'CNSS retirement: conditions, calculation and reform'),
                'ar': (money(k['pensionMax'], 'ar'), 'أقصى معاش في الضمان الاجتماعي شهريًا', 'التقاعد في الضمان الاجتماعي: الشروط والحساب والإصلاح')}),
            ('/end-of-contract/', 'door', {
                'fr': (money(k['sev6'], 'fr'), 'd’indemnité après 6 ans (8 000 DH)', 'Démission, licenciement, fin de CDD : ce que tu touches'),
                'en': (money(k['sev6'], 'en'), 'severance after 6 years (MAD 8,000)', 'Resignation, dismissal, end of contract: what you get'),
                'ar': (money(k['sev6'], 'ar'), 'تعويض بعد 6 سنوات (8.000 درهم)', 'الاستقالة والفصل ونهاية العقد: ماذا تتقاضى')}),
            ('/direct-social-aid/', 'hand', {
                'fr': (money(k['asdMin27'], 'fr'), 'minimum par ménage en 2027', 'Aide sociale directe : montants 2027 et 2026'),
                'en': (money(k['asdMin27'], 'en'), 'household minimum in 2027', 'Direct social aid: 2027 and 2026 amounts'),
                'ar': (money(k['asdMin27'], 'ar'), 'الحد الأدنى للأسرة في 2027', 'الدعم الاجتماعي المباشر: مبالغ 2027 و2026')}),
        ]
    return C


MAX = 6


def pick(page, C):
    """At most MAX guides, never the page itself; on a guide, start with the guides listed after it so every guide gets links."""
    paths = [c[0] for c in C]
    k = paths.index(page) + 1 if page in paths else 0
    return [c for c in C[k:] + C[:k] if c[0] != page][:MAX]


def nb(s):
    s = re.sub(r'(\d) (\d)', '\\1\u00a0\\2', s)
    return re.sub(r' ([:?!%])', '\u00a0\\1', s)


def block(l, page, C):
    eb, h, go = HEAD[l]
    items = ''
    for path, ic, tx in pick(page, C):
        fig, fl, title = tx[l]
        title, fl = nb(title), nb(fl)
        items += (f'<li><a class="read" href="/{l}{path}" data-track="related" data-where="read{path.strip("/").replace("-", "")}">'
                  f'<span class="read-top"><span class="read-ico" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON[ic]}</svg></span>'
                  f'<span class="read-fig num">{E(fig)}</span></span><span class="read-fl">{E(fl)}</span>'
                  f'<b>{E(title)}</b><span class="read-go">{E(go)}<i aria-hidden="true">{"←" if l == "ar" else "→"}</i></span></a></li>')
    return (f'<!--mq-lot1--><section class="sec reads" aria-labelledby="reads-h"><div class="wrap">'
            f'<div class="reads-head"><span class="eyebrow">{E(eb)}</span><h2 id="reads-h">{E(h)}</h2></div>'
            f'<ul class="reads-grid">{items}</ul></div></section><!--/mq-lot1-->')


PAGES = ['/tools/salary-calculator/', '/tools/', '/blog/loi-de-finances-2027-salaire-net/', '/net-salary/', '/year-end-bonus/',
         '/income-tax-scale/', '/seniority-bonus/', '/auto-entrepreneur/']

CSS = '''/*mq-reads*/
.sec.reads{background:radial-gradient(90% 120% at 85% 0%,#0F3B3F 0%,#072427 55%,#04191B 100%);color:var(--ink);padding:56px 0}
.reads-head{display:grid;gap:6px;margin-bottom:22px}.reads-head h2{margin:0;font-size:clamp(1.5rem,3vw,2rem)}
.reads .eyebrow{color:var(--gold);font-size:.8rem;font-weight:600;letter-spacing:.12em;text-transform:uppercase}
.reads-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}
.read{position:relative;height:100%;display:flex;flex-direction:column;gap:6px;padding:20px;border-radius:var(--r-lg);text-decoration:none;color:var(--ink);
 background:linear-gradient(160deg,rgba(79,192,180,.12),rgba(15,59,63,.55) 45%,rgba(4,25,27,.6));border:1px solid var(--line);
 transition:transform .18s ease,border-color .18s ease,box-shadow .18s ease}
.read:hover,.read:focus-visible{transform:translateY(-4px);border-color:rgba(212,170,85,.6);box-shadow:0 18px 40px -18px rgba(0,0,0,.7)}
.read-top{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:6px}
.read-ico{width:44px;height:44px;flex:none;border-radius:14px;display:grid;place-items:center;background:rgba(212,170,85,.14);color:var(--gold)}
.read-ico svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.read-fig{font-size:1.45rem;font-weight:650;color:var(--gold-soft);white-space:nowrap;letter-spacing:-.01em}
.read-fl{font-size:.82rem;color:var(--ink-muted);text-align:end;margin-top:-6px}
.read b{font-size:1.02rem;line-height:1.35;font-weight:600;margin-top:6px}
.read-go{margin-top:auto;padding-top:12px;font-size:.88rem;font-weight:600;color:var(--teal);display:flex;align-items:center;gap:6px}
.read-go i{font-style:normal;transition:transform .18s ease}.read:hover .read-go i{transform:translateX(4px)}[dir=rtl] .read:hover .read-go i{transform:translateX(-4px)}
@media (max-width:640px){.reads-grid{grid-auto-flow:column;grid-template-columns:none;grid-auto-columns:78%;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px;margin-inline:-20px;padding-inline:20px}
 .reads-grid li{scroll-snap-align:start}}
@media (prefers-reduced-motion:reduce){.read,.read-go i{transition:none}.read:hover{transform:none}}
/* tables written straight into a text block scroll instead of widening the page on phones */
.prose>table.tbl{display:block;overflow-x:auto;max-width:100%}
/*/mq-reads*/'''


def main():
    C = cards()
    for l in LANGS:
        for page in PAGES + [c[0] for c in C]:
            p = os.path.join(ROOT, l, page.strip('/'), 'index.html')
            if not os.path.exists(p):
                continue
            s = open(p, encoding='utf-8').read()
            s = re.sub(r'<!--mq-lot1-->.*?<!--/mq-lot1-->\n?', '', s, flags=re.S)
            b = block(l, page, C)
            i = s.find('<!--mq-related-->')
            s = (s[:i] + b + '\n' + s[i:]) if i > -1 else s.replace('</main>', b + '\n</main>', 1)
            open(p, 'w', encoding='utf-8').write(s)
    css = open(os.path.join(ROOT, 'assets/site.css'), encoding='utf-8').read()
    css = re.sub(r'/\*mq-reads\*/.*?/\*/mq-reads\*/\n?', '', css, flags=re.S).rstrip('\n') + '\n' + CSS + '\n'
    open(os.path.join(ROOT, 'assets/site.css'), 'w', encoding='utf-8').write(css)
    print('ok', len(C), 'cards')


if __name__ == '__main__':
    main()
