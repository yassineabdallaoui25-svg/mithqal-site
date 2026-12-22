# -*- coding: utf-8 -*-
"""Content lot 8 (21/12/2026): « Espace cabinet comptable », 4 tools for accounting firms + a hub, in fr/en/ar.
Idempotent. Texts: firm_text.py. Rules: assets/engine/firm.js. Run after any change to them:

    node _tools/grow_numbers.js > /tmp/mq_numbers.json && node _tools/lot7_numbers.js > /tmp/mq_lot7.json && node _tools/lot8_numbers.js > /tmp/mq_lot8.json
    python3 _tools/lot8.py /tmp/mq_numbers.json /tmp/mq_lot7.json /tmp/mq_lot8.json
    then og.py --missing, clean_url.py, build_search.py and asset_version.py, in that order.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
D = json.load(open(sys.argv[3]))
import lot7 as B  # noqa: E402  (page helpers)
import grow as G  # noqa: E402
import firm_text as X  # noqa: E402
from grow_text import LANGS, TOOL_TXT  # noqa: E402

E, CUR, LOCALE = G.E, G.CUR, G.LOCALE
DAY, YEAR = '2026-12-21', 2027
TOOLS = {'fcal': X.CAL, 'fpen': X.PEN, 'fwht': X.WHT, 'fcit': X.CIT}
MONTHS = {'fr': 'Janvier Février Mars Avril Mai Juin Juillet Août Septembre Octobre Novembre Décembre'.split(),
          'en': 'January February March April May June July August September October November December'.split(),
          'ar': 'يناير فبراير مارس أبريل ماي يونيو يوليوز غشت شتنبر أكتوبر نونبر دجنبر'.split()}
ALSO = [('vatc', '/vat-calculator/'), ('salary', '/tools/salary-calculator/'), ('employer', '/tools/employer-cost/'), ('payslip', '/tools/payslip-check/'), ('rtax', '/rental-income-tax/'), ('vtax', '/vehicle-tax/'), ('ptax', '/property-sale-tax/')]
CSS = ('<style>.calc .fld[hidden],.firm-list[hidden]{display:none!important}.firm-list{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}'
       '.firm-list li{display:inline-flex;align-items:center;gap:4px;padding-inline-start:14px;border-radius:999px;background:var(--deep);border:1px solid var(--line);max-width:100%}.firm-list bdi{overflow-wrap:anywhere}'
       '.firm-list button{min-width:44px;min-height:44px;border:0;background:none;color:inherit;font:600 1.3rem var(--f);cursor:pointer}'
       '.firm-acts{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 16px;align-items:end}.firm-acts label{display:grid;gap:4px;font-size:.9rem}.firm-acts select{min-height:48px;padding:0 12px;border-radius:12px;border:1.5px solid var(--text-dark-muted);background:#fff;color:var(--text-dark);font:500 1rem var(--f)}'
       '.paper .firm-acts .btn.ghost,.paper .firm-acts .btn.ghost:hover{color:var(--text-dark);border-color:var(--text-dark-muted);background:transparent}.paper .firm-acts .btn.ghost:hover{border-color:var(--text-dark);text-decoration:underline}'
       '.firm-cal th[colspan]{padding-top:22px;font-size:1rem;font-weight:700;color:var(--petrol)}.firm-cal td:first-child{white-space:nowrap;font-weight:600}.firm-cal .past{opacity:.55}.firm-cal .we{display:block;font-weight:500;color:var(--text-dark-muted)}'
       '.firm-cal td:nth-child(3){overflow-wrap:anywhere}.firm-cal.solo th:nth-child(3),.firm-cal.solo td:nth-child(3){display:none}.firm-cal.solo th[colspan]{display:table-cell}.firm-back{display:inline-block;margin:0 0 10px;color:var(--gold-soft)}'
       '@media (max-width:560px){.firm-cal th,.firm-cal td{padding:10px 6px}}'
       '@media print{header,footer,.sec:not(.firm-print),.firm-acts,.firm-noprint{display:none!important}.firm-print{padding:0!important;background:#fff!important}}</style>')

GRID = ('<style>.firm-grid .read-fl{text-align:start}@media (max-width:640px){.reads .reads-grid.firm-grid{grid-auto-flow:row;grid-template-columns:1fr;grid-auto-columns:auto;overflow:visible;margin-inline:0;padding-inline:0}}</style>')


def fix(s, l):
    return E(re.sub(r' ([:?!%;»])', '\u00a0\\1', s).replace('« ', '«\u00a0')) if l == 'fr' else E(s)


def money(x, l):
    return ('−' if x < 0 else '') + B.n0(abs(x), l)


def ul(items, l):
    return '<ul>' + ''.join(f'<li>{fix(x, l)}</li>' for x in items) + '</ul>'


def tbl(head, rows, l, num=False):
    th = ''.join(f'<th{" style=\"text-align:end\"" if num and i else ""}>{fix(h, l)}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td{" class=\"r num\"" if num and i else ""}>{fix(str(c), l)}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="scroll-x"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def date_field(id_, label, val=''):
    return f'<label class="fld"><span>{E(label)}</span><input id="{id_}" type="date" min="2020-01-01" max="2035-12-31"{f" value={chr(34)}{val}{chr(34)}" if val else ""} style="font:600 1.1rem var(--f);min-height:56px;padding:0 16px;border-radius:14px;border:1.5px solid var(--line);background:var(--deep);color:var(--ink);width:100%;color-scheme:dark"></label>'


def text_field(id_, label, ph):
    return f'<label class="fld"><span>{E(label)}</span><input id="{id_}" type="text" maxlength="80" autocomplete="off" placeholder="{E(ph)}"></label>'


def checked(html):
    return html.replace('type="checkbox"', 'type="checkbox" checked')


def month_select(id_, label, l):
    return B.select(id_, label, [(str(i + 1), m) for i, m in enumerate(MONTHS[l])], '12')


def cards(l, skip=None, only=None):
    out = ''
    for k in TOOLS:
        if k == skip or only and k not in only:
            continue
        fig, cap, title = X.CARD[l][k]
        out += (f'<li><a class="read" href="/{l}{X.PATHS[k]}" data-track="related" data-where="{k}"><span class="read-top"><span class="read-fig num">{E(fig)}</span></span>'
                f'<span class="read-fl">{fix(cap, l)}</span><b>{E(title)}</b><span class="read-go">{fix(X.HUB[l]["go"], l)}<i aria-hidden="true">→</i></span></a></li>')
    return f'{GRID}<ul class="reads-grid firm-grid">{out}</ul>'


def also(l):
    li = ''.join(f'<li><a href="/{l}{p}" data-track="related" data-where="{k}"><b>{E(TOOL_TXT[l][k][0])}</b><span>{E(TOOL_TXT[l][k][1])}</span></a></li>' for k, p in ALSO)
    return f'<div class="others"><ul>{li}</ul></div>'


def form(key, l):
    t = TOOLS[key][l]; f = t['f']
    N, S, C = B.num_field, B.select, B.check
    if key == 'fcal':
        return (text_field('k-n', f['n'], t['ph']) + month_select('k-c', f['c'], l) + S('k-v', f['v'], t['vat'], 'm') + checked(C('k-s', f['s'])) + C('k-w', f['w']) + C('k-d', f['d']) + C('k-p', f['p']) + C('k-a', f['a']) +
                f'<button type="button" class="btn" id="k-add">{E(f["add"])}</button><p class="fine" id="k-msg" role="alert" style="margin:0" hidden></p><ul class="firm-list" id="k-list" hidden></ul>')
    if key == 'fpen':
        return S('l-t', f['t'], t['types'], 'vat') + N('l-a', f['a'], 20000, 1) + N('l-m', f['m'], 0, 1) + date_field('l-d', f['d'], '2026-10-31') + date_field('l-p', f['p']) + date_field('l-f', f['f'])
    if key == 'fwht':
        return (S('w-y', f['y'], t['years'], '2027') + S('w-k', f['k'], t['kinds'], 'service') + S('w-w', f['w'], [(k, t['js']['who'][k]) for k in ('company', 'pro', 'occasional', 'ae', 'foreign')], 'pro') + S('w-p', f['p'], t['payers'], 'other') +
                N('w-a', f['a'], 10000, 1) + S('w-v', f['v'], t['vats'], '20') + checked(C('w-c', f['c'])) + N('w-u', f['u'], 0, 1) + N('w-n', f['n'], 60000, 1) + C('w-o', f['o']))
    r = N('i-r', f['r'], 400000, 1).replace(' min="0"', '')  # a loss is allowed
    return (N('i-b', f['b'], 5000000, 1) + r + N('i-p', f['p'], 50000, 1) + month_select('i-m', f['m'], l) + S('i-y', f['y'], [('2026', '2026'), ('2027', '2027')], '2026') + S('i-s', f['s'], t['sectors'], 'g') + C('i-l', f['l']) + C('i-x', f['x']))


def body(key, l):
    t = TOOLS[key][l]
    cur = f' ({CUR[l]})'
    h = f'<h2>{fix(t["rules_h"], l)}</h2>{tbl(t["rules_head"], t["rules"], l)}'
    if key == 'fpen':
        ex = [[d, money(x['vat'], l), money(x['is'], l)] for d, x in zip(t['ex_d'], D['pen'])]
        h += (f'<h2>{fix(t["note_h"], l)}</h2><p>{fix(t["note"], l)}</p><h2>{E(t["cnss_h"])}</h2><p>{fix(t["cnss"], l)}</p>'
              f'<h2>{fix(t["ex_h"], l)}</h2>{tbl([t["ex_head"][0]] + [x + cur for x in t["ex_head"][1:]], ex, l, True)}<p class="fine">{fix(t["ex_note"], l)}</p>')
    if key == 'fwht':
        ex = [[c, money(x['tax'], l), money(x['vat'], l), money(x['net'], l)] for c, x in zip(t['ex'], D['wht'])]
        h += (f'<p class="fine">{fix(t["star"], l)}</p><h2>{fix(t["ch_h"], l)}</h2>{ul(t["ch"], l)}'
              f'<h2>{fix(t["ex_h"], l)}</h2>{tbl([t["ex_head"][0]] + [x + cur for x in t["ex_head"][1:]], ex, l, True)}')
    if key == 'fcit':
        ex = [[money(x[k], l) for k in ('b', 'r', 'tax', 'cm', 'due', 'css')] + [money(x['inst'][0]['gross'], l)] for x in D['cit']]
        h += f'<h2>{fix(t["ex_h"], l)}</h2>{tbl([x + cur for x in t["ex_head"]], ex, l, True)}<h2>{fix(t["lim_h"], l)}</h2>{ul(t["lim"], l)}'
    src = [X.CGI[l] + (' : ' if l == 'fr' else ': ') + t['src'][0]] + ([X.LF[l] + '.'] if key != 'fpen' else []) + t['src'][1:] + [X.CHECKED[l]]
    faq = ''.join(f'<details><summary>{fix(q, l)}</summary><p>{fix(a, l)}</p></details>' for q, a in t['faq'])
    return h + f'<h2>FAQ</h2>{faq}<h2>{E(B.SRC_H[l])}</h2><ul class="src">{"".join("<li>" + fix(x, l) + "</li>" for x in src)}</ul>'


def page_tool(key, l):
    t, path, hub = TOOLS[key][l], X.PATHS[key], X.HUB[l]
    cal = ''
    if key == 'fcal':
        cal = (f'<section class="sec paper firm-print"><div class="wrap"><h2>{E(t["list_h"])}</h2><div class="firm-acts"><button type="button" class="btn" id="k-ics">{E(t["ics"])}</button>'
               f'<label><span>{E(t["f"]["r"])}</span><select id="k-r">{"".join(f"<option value={chr(34)}{v}{chr(34)}{" selected" if v == "5" else ""}>{E(x)}</option>" for v, x in t["rem"])}</select></label>'
               f'<button type="button" class="btn ghost" id="k-csv">{E(t["csv"])}</button><button type="button" class="btn ghost" id="k-print">{E(t["print"])}</button></div>'
               f'<div class="scroll-x"><table class="tbl firm-cal" id="k-table"></table></div><p class="fine">{fix(t["note"], l)}</p></div></section>\n')
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><a class="firm-back" href="/{l}{X.BASE}">{"→" if l == "ar" else "←"} {E(hub["back"])}</a><h1>{fix(t["h1"], l)}</h1><p class="lede">{fix(t["lede"], l)}</p></div></section>\n{CSS}'
            f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="calc" id="{key}" data-year="{YEAR}"><form class="form card" onsubmit="return false">{form(key, l)}<p class="fine" style="margin:0">{fix(t["fine"], l)}</p></form>'
            f'<div class="res" id="result" aria-live="polite"></div></div>{G.share_box(l, "firm_" + key)}</div></section>\n{cal}'
            f'<section class="sec{"" if cal else " paper"}"><div class="wrap prose">{body(key, l)}</div></section>\n'
            f'<section class="sec reads"><div class="wrap"><div class="reads-head"><h2>{E(hub["others"])}</h2></div>{cards(l, key)}</div></section>\n')
    if cal:  # keep the dark-on-light text styles for the reference section
        main = main.replace('<section class="sec"><div class="wrap prose">', '<section class="sec paper" style="padding-top:0"><div class="wrap prose">')
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {key: t['js']}}
    write(l, path, t['title'], t['desc'], main, [G.app_ld(t['h1'], f'https://mithqal.ma/{l}{path}', l), G.faq_ld(t['faq'])], ['grow.js', 'engine/firm.js', 'firm.js'], i18n)


def page_hub(l):
    t = X.HUB[l]
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{E(t["h1"])}</h1><p class="lede">{fix(t["lede"], l)}</p></div></section>\n'
            f'<section class="sec reads" style="padding-top:0"><div class="wrap"><div class="reads-head"><h2>{E(t["tools_h"])}</h2></div>{cards(l)}</div></section>\n'
            f'<section class="sec"><div class="wrap"><h2>{E(t["also_h"])}</h2>{also(l)}</div></section>\n'
            f'<section class="sec paper"><div class="wrap prose"><h2>{E(t["priv_h"])}</h2><p>{fix(t["priv"], l)}</p><h2>{fix(t["ask_h"], l)}</h2><p>{fix(t["ask"], l)}</p>'
            f'<p><a class="btn" href="/{l}/contact/" data-track="firm_suggest" data-where="hub">{E(t["askBtn"])}</a></p></div></section>\n')
    write(l, X.BASE, t['title'], t['desc'], main, [], ['grow.js'], {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {}})


def write(l, path, title, desc, main, ld, scripts, i18n):
    html = nav_link(G.build(l, path, title, desc, main, ld, scripts, i18n), l, f'{l}{path}')
    if '/assets/pwa.js' not in html:
        html = html.replace('</body>', '<script src="/assets/pwa.js" defer></script>\n</body>', 1)
    os.makedirs(f'{l}{path}', exist_ok=True)
    G.wr(f'{l}{path}index.html', html)


HOME_TOOLS = ('fcal', 'fpen', 'fwht', 'fcit')


def nav_link(s, l, f):
    """« Espace cabinet » is the second item of the top menu (wide menu and phone menu) on every page."""
    cur = " aria-current='page'" if f.startswith(f'{l}{X.BASE}') else ''
    a = f"<a{cur} href='/{l}{X.BASE}'>{E(X.HUB[l]['nav'])}</a>"
    def one(m):
        nav = re.sub(rf"<a[^>]* href='/{l}{X.BASE}'>[^<]*</a>", '', m.group(0))
        return re.sub(rf"(<a[^>]* href='/{l}/'>[^<]*</a>)", lambda h: h.group(1) + a, nav, count=1)
    return re.sub(r'<nav class="m?nav"[^>]*>.*?</nav>', one, s, flags=re.S)


def home_block(l):
    t = X.HUB[l]
    return (f'<!--mq-firm--><section class="sec reads" id="cabinet" aria-labelledby="firm-h"><div class="wrap"><div class="reads-head"><span class="eyebrow">{E(t["eyebrow"])}</span><h2 id="firm-h">{E(t["h1"])}</h2></div>'
            f'<p class="lede" style="margin:0 0 20px">{fix(t["lede"], l)}</p>{cards(l, only=HOME_TOOLS)}'
            f'<p style="margin:20px 0 0"><a class="btn" href="/{l}{X.BASE}" data-track="related" data-where="home_firm">{E(t["all"])}</a></p></div></section><!--/mq-firm-->\n')


def home_strip(l):
    t = X.HUB[l]
    return (f'<!--mq-firmbar--><a class="firmbar" href="/{l}{X.BASE}" data-track="related" data-where="home_bar"><b>{fix(t["bar"][0], l)}</b> <span>{fix(t["bar"][1], l)}</span><i aria-hidden="true">{"←" if l == "ar" else "→"}</i></a>'
            '<style>.firmbar{display:flex;flex-wrap:wrap;gap:2px 8px;align-items:center;justify-content:center;min-height:48px;padding:10px 20px;background:var(--gold);color:#04181B;text-decoration:none;font-size:.95rem;line-height:1.35;text-align:center}'
            '.firmbar i{font-style:normal}.firmbar:hover span{text-decoration:underline;text-underline-offset:3px}</style><!--/mq-firmbar-->\n')


def patch_site():
    """Top menu and footer link on every page, blocks on the home and tools pages, sitemap."""
    for f in glob.glob('*/**/index.html', recursive=True):
        l = f.split('/')[0]
        s = open(f, encoding='utf-8').read(); o = s
        if f.startswith('salary/'):
            l = 'fr'
        if l not in LANGS:
            continue
        s = re.sub(r'<!--mq-ftools-->.*?<!--/mq-ftools-->', lambda m: G.footer_col(l), s, flags=re.S)
        s = nav_link(s, l, f)
        if f == f'{l}/index.html':   # home: right after the first screen
            s = re.sub(r'<!--mq-firm-->.*?<!--/mq-firm-->\n?', '', s, flags=re.S)
            s = re.sub(r'<!--mq-firmbar-->.*?<!--/mq-firmbar-->\n?', '', s, flags=re.S)
            s = re.sub(r'(<main[^>]*>\n?)', lambda m: m.group(1) + home_strip(l), s, count=1)
            assert s.count('<section class="sec paper" id="apps">') == 1
            s = s.replace('<section class="sec paper" id="apps">', home_block(l) + '<section class="sec paper" id="apps">', 1)
        if f == f'{l}/tools/index.html':
            t = X.HUB[l]
            s = re.sub(r'<!--mq-firm-->.*?<!--/mq-firm-->\n?', '', s, flags=re.S)
            block = (f'<!--mq-firm--><section class="sec reads" aria-labelledby="firm-h"><div class="wrap"><div class="reads-head"><h2 id="firm-h"><a href="/{l}{X.BASE}" style="color:inherit">{E(t["h1"])}</a></h2></div>{cards(l)}</div></section><!--/mq-firm-->\n')
            assert s.count('<!--mq-tools-->') == 1   # first block of the page, above the payslip
            s = s.replace('<!--mq-tools-->', block + '<!--mq-tools-->', 1)
        if s != o:
            open(f, 'w', encoding='utf-8').write(s)
    s = G.rd('sitemap.xml')
    for p in X.PATHS.values():
        for l in LANGS:
            u = f'https://mithqal.ma/{l}{p}'
            if f'<loc>{u}</loc>' not in s:
                s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{DAY}</lastmod></url>\n</urlset>')
    G.wr('sitemap.xml', s)


if __name__ == '__main__':
    patch_site()   # first: new pages copy the footer of an existing one
    for l in LANGS:
        page_hub(l)
        for k in TOOLS:
            page_tool(k, l)
    print('ok', len(LANGS) * (1 + len(TOOLS)), 'pages')
