# -*- coding: utf-8 -*-
"""Two original articles for January 2027, in French and Arabic only (the EN button opens the closest English page):
  /blog/smig-2027-hausse/             is the minimum wage going up in 2027?
  /blog/fiche-de-paie-janvier-2027/   the January 2027 payslip, line by line
Idempotent. Run after grow.py / reads.py and before quality.py:

    node _tools/articles_jan27_numbers.js > /tmp/mq_jan27.json
    python3 _tools/articles_jan27.py /tmp/mq_numbers.json /tmp/mq_jan27.json
    then og.py --missing, quality.py, build_search.py, clean_url.py, asset_version.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
_argv = sys.argv
sys.argv = [_argv[0], _argv[1]]
import grow as G  # noqa: E402
sys.argv = _argv
from articles_jan27_text import ART, KICK, DATE, SRC_H, LINKS  # noqa: E402

D = json.load(open(sys.argv[2]))
E, CUR = G.E, G.CUR
DAY = '2027-01-01'      # publication date: set it to the real day when the articles go live
LANGS = ('fr', 'ar')
EN_ALT = {'smig': '/en/smig-2026/', 'paie': '/en/tools/payslip-check/'}
m = lambda x, l, c=True: G.money(x, l, c)  # noqa: E731


def sg(x, l, c=False):
    return f'<span dir="ltr">{"+" if x > 0 else "−" if x < 0 else ""}{m(abs(x), l, c)}</span>'


def nb(s, l):
    return re.sub(r' ([:?!%;])', '\u00a0\\1', s) if l == 'fr' else s


def values(l):
    s, r5, e6, e7 = D['smig'], D['rises'][1], D['ex']['2026'], D['ex']['2027']
    ir = {x['g']: x for x in D['ir']}
    day = {x['g']: x['d'] for x in D['day']}
    assert s['net'] == s['net26'] and s['ir27'] == 0 and ir[8000]['b0'] == 0 and ir[9000]['b0'] > 0
    assert round(e7['net'] - e6['net'], 2) == round(e6['ir'] - e7['ir'], 2)
    return {'h': m(D['hourly'], l), 'g': m(s['gross'], l), 'n': m(s['net'], l), 'h5': m(r5['h'], l), 'n5': m(r5['net'], l), 'gain5': m(r5['gain'], l),
            'pct': G.pct(D['history']['pct'], l), 'sgross': m(D['senior']['gross'], l), 'snet': m(D['senior']['net'], l),
            'exn6': m(e6['net'], l), 'exn7': m(e7['net'], l), 'exd': m(e7['net'] - e6['net'], l), 'exir6': m(e6['ir'], l), 'exir7': m(e7['ir'], l),
            'ir8': m(ir[8000]['a0'], l), 'd10': m(day[10000], l), 'pd': m(D['panier']['day'], l), 'pm': m(D['panier']['month'], l), 'z': m(8374.78, l), 'fam': m(700 / 12, l)}


def tables(l):
    cur = f' ({CUR[l]})'
    T = ART['_t'][l]
    rises = G.table([T['rise'][0], T['rise'][1] + cur, T['rise'][2] + cur, T['rise'][3] + cur, T['rise'][4] + cur],
                    [[f'<span dir="ltr">+{G.pct(x["p"], l)}</span>', m(x['h'], l, False), m(x['gross'], l, False), m(x['net'], l, False), sg(x['gain'], l)] for x in D['rises']])
    hours = G.table([T['hours'][0], T['hours'][1], T['hours'][2] + cur, T['hours'][3] + cur],
                    [[E(T['hw'].format(w=x['w'])), m(x['m'], l, False), m(x['gross'], l, False), m(x['net'], l, False)] for x in D['hours']])
    a, b = D['ex']['2026'], D['ex']['2027']
    keys = ['gross', 'cnss', 'amo', 'pro', 'base', 'before', 'fam', 'ir', 'net']
    slip = G.table([T['slip'][0], T['slip'][1] + cur, T['slip'][2] + cur, T['slip'][3] + cur],
                   [[E(n), m(a[k], l, False), m(b[k], l, False), sg(round(b[k] - a[k], 2), l) if round(b[k] - a[k], 2) else '0'] for n, k in zip(T['rows'], keys)])
    slip = slip.replace('<td class="num">', '<td class="num" style="white-space:normal;min-width:7.5em">')   # long labels wrap on phones
    z = lambda x: m(x, l, False) if x else '0'  # noqa: E731
    ir = G.table([T['ir'][0] + cur] + T['ir'][1:], [[re.sub(r'[.,]00$', '', m(x['g'], l, False)), z(x['a0']), z(x['b0']), z(x['a2']), z(x['b2'])] for x in D['ir']])
    return {'rises': rises, 'hours': hours, 'slip': slip, 'ir': ir}


def article(key, l):
    A, t = ART[key], ART[key][l]
    v, tb = values(l), tables(l)
    f = lambda s: nb(s.format(**v), l)  # noqa: E731
    def rich(s):
        return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda k: f'<a href="/{l}{k.group(2)}">{k.group(1)}</a>', re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', E(f(s))))
    body = ''
    for b in t['body']:
        k, x = b[0], b[1]
        if k == 'h':
            body += f'<h2>{E(f(x))}</h2>'
        elif k == 'p':
            body += f'<p>{rich(x)}</p>'
        elif k == 'fine':
            body += f'<p class="fine">{rich(x)}</p>'
        elif k in ('ul', 'ol'):
            body += f'<{k}>' + ''.join(f'<li>{rich(y)}</li>' for y in x) + f'</{k}>'
        elif k == 't':
            body += tb[x]
        elif k == 'cta':
            body += (f'<div class="callout y-cta"><h3>{E(f(x[0]))}</h3><p>{E(f(x[1]))}</p>'
                     f'<a class="btn" data-track="cta_{key}" data-where="article" href="/{l}{x[3]}">{E(f(x[2]))}</a></div>')
    facts = ''.join(f'<div class="y-fact"><b class="num" dir="ltr">{E(a.format(**v).replace(' ' + CUR[l], ''))}</b><p>{E(f(p))}</p></div>' for a, p in t['facts'])
    faq = [(f(q), f(a)) for q, a in t['faq']]
    main = (f'<article>\n<section class="sec y-hero art-hero"><div class="wrap prose-w"><span class="y-kicker">{E(KICK[l])} · {E(DATE[l])}</span>'
            f'<h1>{E(f(t["h1"]))}</h1><p class="lede">{E(f(t["lede"]))}</p><div class="y-facts dark">{facts}</div></div></section>\n'
            f'<section class="sec paper"><div class="wrap prose-w">{body}<h2>FAQ</h2>{G.faq_html(faq)}'
            f'<h2>{E(SRC_H[l])}</h2>{G.src_list([f(x) for x in t["src"]])}{G.share_box(l, "blog_" + key)}</div></section>\n</article>\n' + G.related(l, 'smig' if key == 'smig' else 'payslip'))
    url = f'https://mithqal.ma/{l}{A["path"]}'
    ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': f(t['h1']), 'description': f(t['desc']), 'inLanguage': l, 'datePublished': DAY, 'dateModified': DAY,
           'author': {'@type': 'Organization', 'name': 'MITHQAL'}, 'publisher': {'@type': 'Organization', 'name': 'MITHQAL'}, 'mainEntityOfPage': url}, G.faq_ld(faq)]
    h = G.build(l, A['path'], f(t['title']), f(t['desc']), main, ld, G.ENGINE, {'numLocale': G.LOCALE[l], 'currency': CUR[l], 't': {}})
    h = h.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    h = h.replace(f'<link rel="alternate" hreflang="en" href="https://mithqal.ma/en{A["path"]}">', '')
    h = h.replace(f"/en{A['path']}", EN_ALT[key])
    assert f'/en{A["path"]}' not in h and '{' not in re.sub(r'<(script|style).*?</\1>', '', main, flags=re.S)
    p = f'{l}{A["path"]}index.html'
    if os.path.exists(os.path.join(G.ROOT, p)):
        old = re.search(r'<meta property="og:image" content="[^"]*">', G.rd(p))
        h = re.sub(r'<meta property="og:image" content="[^"]*">', lambda _: old.group(0), h, count=1)
    G.wr(p, h)


def mark(p, name, block, before):
    s = re.sub(rf'<!--mq-{name}-->.*?<!--/mq-{name}-->', '', G.rd(p), flags=re.S)
    assert before in s, (p, before)
    G.wr(p, s.replace(before, f'<!--mq-{name}-->{block}<!--/mq-{name}-->' + before, 1))


def links(l):
    """Cards on the articles index, and one link from the finance-law article and from the payslip checker."""
    cards = ''
    for key in ('paie', 'smig'):
        t, v = ART[key][l], values(l)
        cards += (f"<a class='card y-post' style='margin-bottom:16px' href='/{l}{ART[key]['path']}'><span class=\"y-kicker\">{E(KICK[l])} · {E(DATE[l])}</span>"
                  f"<h2>{E(nb(t['h1'].format(**v), l))}</h2><p>{E(nb(t['card'].format(**v), l))}</p></a>")
    p = f'{l}/blog/index.html'
    s = re.sub(r'<!--mq-j27-->.*?<!--/mq-j27-->', '', G.rd(p), flags=re.S)
    top = '<section class="sec paper"><div class="wrap">'
    assert top in s
    G.wr(p, s.replace(top, top + f'<!--mq-j27-->{cards}<!--/mq-j27-->', 1))
    for page, key, before in LINKS[l]:
        mark(f'{l}{page}index.html', 'j27', f'<p><a href="/{l}{ART[key]["path"]}">{E(nb(ART[key][l]["h1"], l))}</a></p>', before)


def patch_sitemap():
    s = G.rd('sitemap.xml')
    for key in ('smig', 'paie'):
        for l in LANGS:
            u = f'https://mithqal.ma/{l}{ART[key]["path"]}'
            s = re.sub(rf'<url><loc>{re.escape(u)}</loc>.*?</url>\n?', '', s, flags=re.S)
            s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{DAY}</lastmod></url>\n</urlset>')
    s = re.sub(r'(<loc>https://mithqal.ma/(?:(?:fr|ar)/blog|(?:fr|en|ar)/smig-2026)/</loc>(?:<xhtml[^>]*>)*<lastmod>)[^<]*', r'\g<1>' + DAY, s)
    G.wr('sitemap.xml', s)


if __name__ == '__main__':
    for l in LANGS:
        for key in ('smig', 'paie'):
            article(key, l)
        links(l)
    patch_sitemap()
    print('ok')
