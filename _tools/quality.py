# -*- coding: utf-8 -*-
"""AdSense "low-value content" fix (24/12/2026), in fr/en/ar. Idempotent. Run after every other generator (also after lot1.py,
which would otherwise rebuild the one-page-per-amount pages), then build_search.py and asset_version.py:

    python3 _tools/asset_version.py --strip
    python3 _tools/quality.py /tmp/mq_numbers.json /tmp/mq_lot1.json
    python3 _tools/build_search.py && python3 _tools/clean_url.py && python3 _tools/asset_version.py

1. /net-salary/ is ONE complete page. The old /net-salary/<amount>/ pages (same text, other numbers) only redirect to it.
   Do not create one page per amount/city/keyword again: Google counts them as thin or doorway pages.
2. The articles index is in the top menu and in the footer (it was linked from nowhere).
3. / has real content for visitors and robots that are not redirected to their language.
4. Real About page: method, sources, corrections, funding.
5. No AdSense code on pages without editorial content (contact, privacy, terms, beta, qnach).
6. A line under the title of each guide: who, when, and the link to the method.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
_argv = sys.argv
sys.argv = [_argv[0], _argv[1]]
import grow as G  # noqa: E402
sys.argv = _argv
from quality_text import NET, ABOUT, GUIDES_NAV, BYLINE, ROOT_TXT, MONTHS  # noqa: E402
import lot1 as L1  # noqa: E402
from blog_guides import GUIDES  # noqa: E402

E, money, pct, CUR = G.E, G.money, G.pct, G.CUR
A = L1.D['amounts']
LANGS = ('fr', 'en', 'ar')
DAY = '2026-12-24'
DAY1 = {'fr': '1er', 'ar': 'فاتح'}   # first day of the month
NO_ADS = ['contact', 'beta', 'privacy', 'terms', 'budget/privacy', 'qnach', 'qnach/privacy']
ADS_RE = re.compile(r'(?:<!--mq-q-->.*?<!--/mq-q-->)?<script async src="https://pagead2[^>]*></script>', re.S)


def net_page(l):
    t = NET[l]
    n = lambda x: money(x, l, False)
    g = lambda a: L1.gfmt(a['gross'], l)
    by = {a['gross']: a for a in A}
    trap = G.N['trap']
    b8 = by[8000]  # since 01/01/2027: the 2027 law is the main figure, 2026 the comparison
    v = {'n8': money(b8['net27'], l), 'n8o': money(b8['net'], l), 'n10': money(by[10000]['net'], l), 'n10b': money(by[10000]['net27'], l), 'c10': money(by[10000]['cost'], l),
         'e4': pct(by[4000]['effRate27'], l), 'e10': pct(by[10000]['effRate27'], l), 'e30': pct(by[30000]['effRate27'], l),
         't1': money(trap['at6500'], l), 't2': money(trap['at6510'], l), 'td': money(trap['at6500'] - trap['at6510'], l),
         'pro': n(b8['proMonthly27']), 'cnss': n(268.8), 'amo': n(180.8), 'tax': money(b8['taxable27'], l), 'taxy': money(b8['taxable27'] * 12, l),
         'ir': money(b8['ir27'], l), 'ir26': money(b8['ir'], l), 'cap': money(500, l)}
    assert b8['proCapped27'] and abs(8000 - b8['proMonthly27'] - 268.8 - 180.8 - b8['taxable27']) < .01 and b8['taxable27'] * 12 < 60000 and b8['ir27'] == 0
    f = lambda s: s.format(**v)
    cur = f' ({CUR[l]})'
    def tbl(head, rows, ids=False):
        h = G.table(head, rows)
        if ids:
            it = iter(A)
            h = re.sub(r'(<tbody>)(.*)(</tbody>)', lambda m: m.group(1) + re.sub('<tr>', lambda _: f'<tr id="s-{next(it)["gross"]}" style="scroll-margin-top:180px">', m.group(2)) + m.group(3), h, flags=re.S)
        return h
    t1 = tbl([t['h1c'][0] + cur, t['h1c'][1] + cur, t['h1c'][2] + cur, t['h1c'][3] + cur],
             [[f'<a href="/{l}/tools/salary-calculator/?b={a["gross"]}">{E(g(a))}</a>', n(a['net27']), n(a['net']), (L1.plus(a['gain27'], l).replace(' ' + CUR[l], '') if a['gain27'] > 0 else n(0))] for a in A], ids=True)
    t2 = tbl([t['h2c'][0]] + [h for h in t['h2c'][1:]], [[g(a), n(a['cnss']), n(a['amo']), n(a['ir27']), pct(a['effRate27'], l), n(a['cost'])] for a in A])
    t3 = tbl([t['h3c']] + ['0', '1', '2', '3'], [[g(a)] + [n(d['net27']) for d in a['deps']] for a in A])
    faq = [(f(q), f(x)) for q, x in t['faq']]
    ul = lambda k, tag='ul': f'<{tag}>' + ''.join(f'<li>{E(f(x))}</li>' for x in t[k]) + f'</{tag}>'
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{E(t["h1"])}</h1><p class="lede">{E(t["lede"])}</p></div></section>\n'
            f'<section class="sec paper"><div class="wrap prose">{t1}'
            f'<p>{E(L1.T[l]["hub_note"])} <a href="/{l}/tools/salary-calculator/">{E(L1.T[l]["calc_a"])}</a>.</p>'
            f'<h2>{E(t["read_h"])}</h2>{ul("read")}'
            f'<h2>{E(t["det_h"])}</h2><p>{E(t["det"])}</p>{t2}'
            f'<h2>{E(t["how_h"])}</h2>{ul("how", "ol")}'
            f'<h2>{E(t["dep_h"])}</h2><p>{E(t["dep"])}</p>{t3}'
            f'<h2>{E(t["lim_h"])}</h2><p>{E(t["lim"])}</p>'
            f'<h2>FAQ</h2>{G.faq_html(faq)}<h2>{E(L1.T[l]["src_h"])}</h2>{G.src_list(L1.SRC[l])}{G.share_box(l, "netsalary_hub")}</div></section>\n' + G.related(l, 'salary'))
    old = G.rd(f'{l}/net-salary/index.html')
    keep = re.search(r'<!--mq-lot1-->.*?<!--/mq-lot1-->\n?', old, re.S)   # guide cards made by reads.py
    if keep:
        assert '<!--mq-related-->' in main
        main = main.replace('<!--mq-related-->', keep.group(0) + '<!--mq-related-->', 1)
    i18n = {'numLocale': L1.LOCALE[l], 'currency': CUR[l], 't': {}}
    ld = L1.article_ld(l, '/net-salary/', t['h1']); ld['dateModified'] = DAY
    page = G.build(l, '/net-salary/', L1.T[l]['hub_title'], L1.T[l]['hub_desc'], main, [ld, G.faq_ld(faq)], G.ENGINE, i18n)
    G.wr(f'{l}/net-salary/index.html', carry(old, page))
    for a in A:
        u = f'/{l}/net-salary/#s-{a["gross"]}'
        G.wr(f'{l}/net-salary/{a["gross"]}/index.html',
             f'<!doctype html><html lang="{l}"><head><meta charset="utf-8"><title>{E(t["h1"])}</title><meta http-equiv="refresh" content="0; url={u}">'
             f'<link rel="canonical" href="https://mithqal.ma/{l}/net-salary/"></head><body><p><a href="{u}">{E(t["h1"])}</a></p></body></html>\n')


def carry(old, new):
    """build() copies the shell of the overtime page; keep the og:image of the page itself."""
    m = re.search(r'<meta property="og:image" content="([^"]*)">', old)
    return re.sub(r'<meta property="og:image" content="[^"]*">', m.group(0), new) if m else new


def about(l):
    t, p = ABOUT[l], f'{l}/about/index.html'
    s = G.rd(p)
    link = lambda x: re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2) if m.group(2).startswith("mailto") else "/" + l + m.group(2)}">{m.group(1)}</a>', E(x))
    out = ''
    for sec in t:
        out += f'<h2 id="{sec["id"]}">{E(sec["h"])}</h2>'
        for x in sec['b']:
            out += ('<ul>' + ''.join(f'<li>{link(y)}</li>' for y in x) + '</ul>') if isinstance(x, list) else f'<p>{link(x)}</p>'
    block = f'<!--mq-about--><section class="sec paper"><div class="wrap prose">{out}</div></section><!--/mq-about-->\n'
    s = re.sub(r'<!--mq-about-->.*?<!--/mq-about-->\n?', '', s, flags=re.S)
    G.wr(p, s.replace('</main>', block + '</main>', 1))


def nav(s, l, f):
    """Menu: « Guides » after « Free tools »; Contact moves to the footer only (the wide menu has room for 8 items)."""
    cur = " aria-current='page'" if f.startswith(f'{l}/blog/') else ''
    a = f"<a{cur} href='/{l}/blog/'>{E(GUIDES_NAV[l])}</a>"
    def one(m):
        x = re.sub(rf"<a[^>]* href='/{l}/(?:blog|contact)/'>[^<]*</a>", '', m.group(0))
        if cur:   # only one item is marked as the current page
            x = x.replace(" aria-current='page'", '')
        return re.sub(rf"(<a[^>]* href='/{l}/tools/'>[^<]*</a>)", lambda h: h.group(1) + a, x, count=1)
    s = re.sub(r'<nav class="m?nav"[^>]*>.*?</nav>', one, s, flags=re.S)
    ft = s.rfind('<footer')
    if ft > -1:
        foot = re.sub(rf"<li><a href='/{l}/blog/'>[^<]*</a></li>", '', s[ft:])
        foot = foot.replace(f"<li><a href='/{l}/about/'>", f"<li><a href='/{l}/blog/'>{E(GUIDES_NAV[l])}</a></li><li><a href='/{l}/about/'>", 1)
        s = s[:ft] + foot
    return s


def byline(s, l):
    s = re.sub(r'<!--mq-by-->.*?<!--/mq-by-->', '', s, flags=re.S)
    m = re.search(r'"dateModified": ?"(\d{4})-(\d\d)-(\d\d)"', s)
    b = BYLINE[l]
    d = (' · ' + b['upd'].format(d=f'{DAY1.get(l, 1) if int(m.group(3)) == 1 else int(m.group(3))} {MONTHS[l][int(m.group(2)) - 1]} {m.group(1)}')) if m else ''
    line = f'<!--mq-by--><p class="muted" style="font-size:.95rem;margin-top:12px">{E(b["who"] + d)} · <a href="/{l}/about/#method">{E(b["method"])}</a></p><!--/mq-by-->'
    return re.sub(r'(<h1[^>]*>.*?</h1>\s*<p class="lede">.*?</p>)', lambda k: k.group(1) + line, s, count=1, flags=re.S)


def root():
    s = G.rd('index.html')
    out = ''
    for l in LANGS:
        t = ROOT_TXT[l]
        li = ''.join(f'<li><a href="/{l}{u}">{E(a)}</a></li>' for u, a in t['links'])
        out += (f'<section class="sec{" paper" if l != "en" else ""}" lang="{l}" dir="{"rtl" if l == "ar" else "ltr"}"><div class="wrap prose"><h2>{E(t["h"])}</h2><p>{E(t["p"])}</p><ul>{li}</ul>'
                f'<p><a href="/{l}/about/">{E(t["about"])}</a> · <a href="/{l}/contact/">{E(t["contact"])}</a> · <a href="/{l}/privacy/">{E(t["privacy"])}</a></p></div></section>')
    block = f'<!--mq-root-->{out}<!--/mq-root-->'
    s = re.sub(r'<!--mq-root-->.*?<!--/mq-root-->', '', s, flags=re.S)
    s = s.replace('<main class="sec hero" style="min-height:100vh">', '<main><section class="sec hero">').replace("العربية</a></div></div></main>", "العربية</a></div></div></section></main>")
    G.wr('index.html', s.replace('</main>', block + '</main>', 1))


if __name__ == '__main__':
    for l in LANGS:
        net_page(l)
        about(l)
    root()
    for f in sorted(glob.glob('*/**/index.html', recursive=True)):
        l = f.split('/')[0]
        if f.startswith('salary/'):
            l = 'fr'
        if l not in LANGS or re.search(r'/net-salary/\d+/', f):
            continue
        s = o = G.rd(f)
        s = nav(s, l, f)
        sub = f[len(l) + 1:-len('/index.html')] if not f.startswith('salary/') else 'privacy'
        if sub in NO_ADS:
            s = ADS_RE.sub('', s)
        if sub in GUIDES or sub.startswith('blog/'):
            s = byline(s, l)
        if s != o:
            G.wr(f, s)
    sm = re.sub(r'\s*<url><loc>[^<]*/net-salary/\d+/</loc>.*?</url>', '', G.rd('sitemap.xml'), flags=re.S)
    for l in LANGS:
        for p in ('net-salary', 'about'):
            sm = re.sub(rf'(<loc>https://mithqal\.ma/{l}/{p}/</loc><lastmod>)[^<]*', rf'\g<1>{DAY}', sm)
        u = f'https://mithqal.ma/{l}/blog/'
        assert f'<loc>{u}</loc>' in sm, u
    G.wr('sitemap.xml', sm)
    print('ok')
