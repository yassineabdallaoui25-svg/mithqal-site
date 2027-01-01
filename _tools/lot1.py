# -*- coding: utf-8 -*-
"""Content lot 1 (05/12/2026): "net salary by amount" pages + hub, and the year-end bonus page, in fr/en/ar.
Idempotent. Run after any rule change:

    node _tools/grow_numbers.js > /tmp/mq_numbers.json
    node _tools/lot1_numbers.js > /tmp/mq_lot1.json
    python3 _tools/lot1.py /tmp/mq_numbers.json /tmp/mq_lot1.json
    python3 _tools/build_search.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
_argv = sys.argv
sys.argv = [_argv[0], _argv[1]]
import grow as G  # noqa: E402  (grow reads its numbers from argv[1])
sys.argv = _argv
from grow_text import LANGS  # noqa: E402

D = json.load(open(sys.argv[2]))
E, money, pct, CUR, LOCALE = G.E, G.money, G.pct, G.CUR, G.LOCALE
TODAY = '2026-12-05'
HUB, BONUS = '/net-salary/', '/year-end-bonus/'


def m(x, l):
    return money(x, l)


def neg(x, l):
    return ('‎−' if l == 'ar' else '−') + ' ' + money(x, l)


def plus(x, l):
    return ('‎+' if l == 'ar' else '+') + money(x, l)


def article_ld(l, path, headline):
    return {'@context': 'https://schema.org', '@type': 'Article', 'headline': headline, 'inLanguage': l, 'dateModified': TODAY,
            'author': {'@type': 'Organization', 'name': 'MITHQAL'}, 'publisher': {'@type': 'Organization', 'name': 'MITHQAL'},
            'mainEntityOfPage': f'https://mithqal.ma/{l}{path}'}


SRC = {
    'fr': ['Loi de finances n° 60-24 pour 2025 (BO n° 7362) et Code général des impôts 2026, art. 59 (frais professionnels) et 73 (barème de l’IR).',
           'Loi de finances n° 50-25 pour 2026 : réduction de 600 DH par personne à charge (6 personnes au plus).',
           'CNSS : cotisation salariale 4,48 % plafonnée à 6 000 DH par mois ; AMO 2,26 % sans plafond. Vérifié le 5 décembre 2026.',
           'Loi de finances n° 60-26 pour 2027, promulguée par le dahir n° 1-26-95 du 10 décembre 2026 (Bulletin officiel n° 7568 bis du 11 décembre 2026), applicable au 1er janvier 2027.'],
    'en': ['Finance Law no. 60-24 for 2025 (BO no. 7362) and the 2026 General Tax Code, art. 59 (professional expenses) and 73 (income tax scale).',
           'Finance Law no. 50-25 for 2026: MAD 600 reduction per dependant (up to 6 persons).',
           'CNSS: employee contribution 4.48% capped at MAD 6,000 a month; AMO 2.26% with no cap. Checked on 5 December 2026.',
           'Finance Law no. 60-26 for 2027, enacted by dahir no. 1-26-95 of 10 December 2026 (Official Bulletin no. 7568 bis of 11 December 2026), in force from 1 January 2027.'],
    'ar': ['قانون المالية رقم 60-24 لسنة 2025 (الجريدة الرسمية عدد 7362) والمدونة العامة للضرائب 2026، المادة 59 (المصاريف المهنية) والمادة 73 (جدول الضريبة على الدخل).',
           'قانون المالية رقم 50-25 لسنة 2026: خصم 600 درهم عن كل شخص متكفل به (6 أشخاص على الأكثر).',
           'الضمان الاجتماعي: اشتراك الأجير 4,48٪ بسقف 6.000 درهم في الشهر؛ التأمين الإجباري عن المرض 2,26٪ دون سقف. تم التحقق في 5 دجنبر 2026.',
           'قانون المالية رقم 60.26 للسنة المالية 2027، الصادر بتنفيذه الظهير الشريف رقم 1.26.95 بتاريخ 10 دجنبر 2026 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026)، ويطبق ابتداء من فاتح يناير 2027.'],
}

# ------------------------------------------------------------------ texts: net salary by amount
T = {
    'fr': {
        'title': '{g} DH brut en net au Maroc : salaire 2026 et 2027 | MITHQAL',
        'desc': '{g} DH brut = {net} net par mois en 2026, sans personne à charge. CNSS, AMO et IR ligne par ligne, avec personnes à charge et la loi de finances 2027.',
        'h1': '{g} DH brut en net : ce que tu touches au Maroc',
        'lede': 'Avec un salaire de {g} DH brut par mois, tu touches {net} net en 2026, sans personne à charge. Dès janvier 2027, avec la loi de finances 2027, ce sera {net27}.',
        'cards': ['Net par mois en 2026', 'Net dès janvier 2027', 'Coût pour l’employeur', 'Retenues sur le brut'],
        'det_h': 'Le détail ligne par ligne (2026)',
        'rows': ['Salaire brut', 'CNSS (4,48 %, plafond 6 000 DH)', 'AMO (2,26 %)', 'Frais professionnels ({rate}), non retenus', 'Revenu net imposable', 'Impôt sur le revenu (IR)', 'Net à payer'],
        'pro_note': 'Les frais professionnels ne sont pas retenus sur ta paie : ils réduisent seulement la base de calcul de l’IR.',
        'dep_h': 'Avec des personnes à charge',
        'dep_head': ['Personnes à charge', 'Net 2026', 'Net 2027'],
        'know_h': 'Ce qu’il faut savoir à {g} DH',
        'cap': 'Au-dessus de 6 000 DH, la CNSS est plafonnée : tu paies 268,80 DH par mois, quel que soit ton salaire. L’AMO (2,26 %) n’a pas de plafond.',
        'noir': 'À ce niveau, tu ne paies pas d’IR : ton revenu net imposable reste sous la tranche exonérée de 40 000 DH par an.',
        'trap': 'Attention au seuil de 6 500 DH brut : au-dessus, les frais professionnels passent de 35 % à 25 %. Une augmentation qui fait franchir ce seuil rapporte très peu.',
        'capped': 'Tes frais professionnels atteignent le plafond de 35 000 DH par an : au-delà, chaque dirham brut est imposé en entier.',
        'marg': 'Ta tranche marginale d’IR est de {mr} : sur 100 DH bruts de plus, il te reste {keep} net.',
        'gain': 'Dès janvier 2027, ton net passe à {net27}, soit {gain} de plus par mois (sans personne à charge).',
        'nogain': 'La loi de finances 2027 ne change rien à ce niveau : tu ne paies déjà pas d’IR.',
        'calc': 'Pour un autre montant, des primes ou des indemnités, utilise le',
        'calc_a': 'calculateur de salaire net',
        'near_h': 'Autres salaires',
        'faq': [('Combien fait {g} DH brut en net au Maroc ?', '{net} par mois en 2026 pour un salarié du privé sans personne à charge, après CNSS ({cnss}), AMO ({amo}) et IR ({ir}).'),
                ('Et en 2027 ?', '{net27} par mois à partir de janvier 2027, avec la loi de finances 2027 publiée au Bulletin officiel le 11 décembre 2026.'),
                ('Combien coûte un salarié à {g} DH brut pour l’employeur ?', '{cost} par mois : {g} DH de brut plus {emp} de charges patronales (CNSS, allocations familiales, AMO et taxe de formation professionnelle).')],
        'src_h': 'Sources',
        'hub_title': 'Tableau salaire brut net Maroc 2027 (comparé à 2026) | MITHQAL',
        'hub_desc': 'Salaire brut en net au Maroc en 2027, de 4 000 à 30 000 DH : net 2027, net 2026 et gain, montant par montant. CNSS, AMO et IR inclus.',
        'hub_h1': 'Salaire brut en net au Maroc : le tableau 2027, comparé à 2026',
        'hub_lede': 'Le net mensuel d’un salarié du privé sans personne à charge, calculé avec la loi de finances 2027 et comparé aux règles 2026. Clique sur un montant pour le détail ligne par ligne.',
        'hub_head': ['Brut mensuel', 'Net 2027', 'Net 2026', 'Gain / mois'],
        'hub_note': 'Pour un autre montant, des personnes à charge ou des primes :',
        'see': 'Voir le détail',
    },
    'en': {
        'title': 'MAD {g} gross to net in Morocco: 2026 and 2027 salary | MITHQAL',
        'desc': 'MAD {g} gross = {net} net a month in 2026, no dependants. CNSS, AMO and income tax line by line, with dependants and the 2027 Finance Law.',
        'h1': 'MAD {g} gross to net: what you take home in Morocco',
        'lede': 'On a gross salary of MAD {g} a month, you take home {net} in 2026 with no dependants. From January 2027, under the 2027 Finance Law, it will be {net27}.',
        'cards': ['Net a month in 2026', 'Net from January 2027', 'Cost to the employer', 'Deductions from gross'],
        'det_h': 'Line by line (2026)',
        'rows': ['Gross salary', 'CNSS (4.48%, capped at MAD 6,000)', 'AMO (2.26%)', 'Professional expenses ({rate}), not withheld', 'Net taxable income', 'Income tax (IR)', 'Net pay'],
        'pro_note': 'Professional expenses are not taken from your pay: they only lower the base on which income tax is computed.',
        'dep_h': 'With dependants',
        'dep_head': ['Dependants', 'Net 2026', 'Net 2027'],
        'know_h': 'What to know at MAD {g}',
        'cap': 'Above MAD 6,000, CNSS is capped: you pay MAD 268.80 a month whatever your salary. AMO (2.26%) has no cap.',
        'noir': 'At this level you pay no income tax: your net taxable income stays below the MAD 40,000 tax-free band.',
        'trap': 'Watch the MAD 6,500 gross threshold: above it, professional expenses drop from 35% to 25%. A raise that crosses it brings very little.',
        'capped': 'Your professional expenses reach the MAD 35,000 annual cap: beyond it, every extra dirham is fully taxed.',
        'marg': 'Your marginal income tax rate is {mr}: out of MAD 100 more gross, you keep {keep} net.',
        'gain': 'From January 2027, your net rises to {net27}, i.e. {gain} more a month (no dependants).',
        'nogain': 'The 2027 Finance Law changes nothing at this level: you already pay no income tax.',
        'calc': 'For another amount, bonuses or allowances, use the',
        'calc_a': 'net salary calculator',
        'near_h': 'Other salaries',
        'faq': [('How much is MAD {g} gross in net pay in Morocco?', '{net} a month in 2026 for a private-sector employee with no dependants, after CNSS ({cnss}), AMO ({amo}) and income tax ({ir}).'),
                ('And in 2027?', '{net27} a month from January 2027, under the 2027 Finance Law published in the Official Bulletin on 11 December 2026.'),
                ('What does an employee on MAD {g} gross cost the employer?', '{cost} a month: MAD {g} gross plus {emp} of employer contributions (CNSS, family allowances, AMO and vocational training tax).')],
        'src_h': 'Sources',
        'hub_title': 'Morocco gross to net salary table 2027 (compared with 2026) | MITHQAL',
        'hub_desc': 'Gross to net salary in Morocco in 2027, from MAD 4,000 to 30,000: net 2027, net 2026 and gain, amount by amount. CNSS, AMO and income tax included.',
        'hub_h1': 'Gross to net salary in Morocco: the 2027 table, compared with 2026',
        'hub_lede': 'Monthly net pay of a private-sector employee with no dependants, computed with the 2027 Finance Law and compared with the 2026 rules. Click an amount for the line-by-line detail.',
        'hub_head': ['Monthly gross', 'Net 2027', 'Net 2026', 'Gain / month'],
        'hub_note': 'For another amount, dependants or bonuses:',
        'see': 'See the detail',
    },
    'ar': {
        'title': 'راتب {g} درهم إجمالي كم يصبح صافيًا في المغرب 2026 و2027 | MITHQAL',
        'desc': '{g} درهم إجمالي = {net} صافية في الشهر سنة 2026، دون أشخاص متكفل بهم. الضمان الاجتماعي والتأمين عن المرض والضريبة سطرًا بسطر، مع الأشخاص المتكفل بهم وقانون المالية 2027.',
        'h1': 'راتب {g} درهم إجمالي: كم تتقاضى صافيًا في المغرب',
        'lede': 'براتب إجمالي قدره {g} درهم في الشهر، تتقاضى {net} صافية سنة 2026، دون أشخاص متكفل بهم. وابتداء من يناير 2027، مع قانون المالية 2027، سيصبح {net27}.',
        'cards': ['الصافي الشهري في 2026', 'الصافي ابتداء من يناير 2027', 'التكلفة على المشغّل', 'الاقتطاعات من الإجمالي'],
        'det_h': 'التفاصيل سطرًا بسطر (2026)',
        'rows': ['الراتب الإجمالي', 'الضمان الاجتماعي (4,48٪، سقف 6.000 درهم)', 'التأمين الإجباري عن المرض (2,26٪)', 'المصاريف المهنية ({rate})، لا تُقتطع', 'الدخل الصافي الخاضع للضريبة', 'الضريبة على الدخل', 'الصافي المؤدى'],
        'pro_note': 'المصاريف المهنية لا تُقتطع من أجرك: هي فقط تخفض الأساس الذي تُحسب عليه الضريبة على الدخل.',
        'dep_h': 'مع الأشخاص المتكفل بهم',
        'dep_head': ['الأشخاص المتكفل بهم', 'الصافي 2026', 'الصافي 2027'],
        'know_h': 'ما يجب معرفته عند {g} درهم',
        'cap': 'فوق 6.000 درهم، اشتراك الضمان الاجتماعي محدد في سقف: تؤدي 268,80 درهم في الشهر مهما كان راتبك. أما التأمين عن المرض (2,26٪) فلا سقف له.',
        'noir': 'في هذا المستوى لا تؤدي الضريبة على الدخل: دخلك الصافي الخاضع للضريبة يبقى تحت الشريحة المعفاة (40.000 درهم في السنة).',
        'trap': 'انتبه لعتبة 6.500 درهم إجمالي: فوقها ينخفض خصم المصاريف المهنية من 35٪ إلى 25٪. زيادة تتجاوز هذه العتبة لا تضيف إلا القليل.',
        'capped': 'مصاريفك المهنية بلغت السقف السنوي (35.000 درهم): بعده يخضع كل درهم إجمالي إضافي للضريبة بالكامل.',
        'marg': 'شريحتك الهامشية في الضريبة على الدخل هي {mr}: من كل 100 درهم إجمالي إضافية، يبقى لك {keep} صافية.',
        'gain': 'ابتداء من يناير 2027، يصبح صافيك {net27}، أي {gain} إضافية في الشهر (دون أشخاص متكفل بهم).',
        'nogain': 'قانون المالية 2027 لا يغيّر شيئًا في هذا المستوى: أنت لا تؤدي الضريبة على الدخل أصلًا.',
        'calc': 'لمبلغ آخر، أو منح أو تعويضات، استعمل',
        'calc_a': 'حاسبة الراتب الصافي',
        'near_h': 'رواتب أخرى',
        'faq': [('كم يصبح راتب {g} درهم إجمالي صافيًا في المغرب؟', '{net} في الشهر سنة 2026 لأجير في القطاع الخاص دون أشخاص متكفل بهم، بعد الضمان الاجتماعي ({cnss}) والتأمين عن المرض ({amo}) والضريبة على الدخل ({ir}).'),
                ('وفي 2027؟', '{net27} في الشهر ابتداء من يناير 2027، حسب قانون المالية 2027 المنشور في الجريدة الرسمية بتاريخ 11 دجنبر 2026.'),
                ('كم يكلف أجير براتب {g} درهم إجمالي المشغّل؟', '{cost} في الشهر: {g} درهم إجمالي و{emp} تحملات المشغّل (الضمان الاجتماعي، التعويضات العائلية، التأمين عن المرض وضريبة التكوين المهني).')],
        'src_h': 'المصادر',
        'hub_title': 'جدول الراتب الإجمالي والصافي في المغرب 2027 (مقارنة بسنة 2026) | MITHQAL',
        'hub_desc': 'الراتب الإجمالي والصافي في المغرب سنة 2027، من 4.000 إلى 30.000 درهم: الصافي 2027 والصافي 2026 والربح، مبلغًا بمبلغ. مع الضمان الاجتماعي والتأمين عن المرض والضريبة.',
        'hub_h1': 'الراتب الإجمالي والصافي في المغرب: جدول 2027 مقارنة بسنة 2026',
        'hub_lede': 'الصافي الشهري لأجير في القطاع الخاص دون أشخاص متكفل بهم، محسوب بقانون المالية 2027 ومقارن بقواعد 2026. اضغط على مبلغ لرؤية التفاصيل سطرًا بسطر.',
        'hub_head': ['الإجمالي الشهري', 'الصافي 2027', 'الصافي 2026', 'الربح / الشهر'],
        'hub_note': 'لمبلغ آخر، أو مع أشخاص متكفل بهم أو منح:',
        'see': 'التفاصيل',
    },
}


def gfmt(g, l):
    return re.sub(r'[.,]00$', '', money(g, l, False))


def page_amount(l, a, all_amounts):
    t, g = T[l], a['gross']
    path = f'{HUB}{g}/'
    gs = gfmt(g, l)
    v = {'g': gs, 'net': m(a['net'], l), 'net27': m(a['net27'], l), 'cnss': m(a['cnss'], l), 'amo': m(a['amo'], l), 'ir': m(a['ir'], l),
         'cost': m(a['cost'], l), 'emp': m(a['employer'], l), 'gain': m(a['gain27'], l), 'keep': m(a['keepPer100'], l),
         'mr': pct(a['marginal'] * 100, l), 'rate': pct(a['proRate'] * 100, l)}
    f = lambda s: s.format(**v)
    cards = [(m(a['net'], l), t['cards'][0]), (m(a['net27'], l), t['cards'][1]), (m(a['cost'], l), t['cards'][2]), (pct(a['effRate'], l), t['cards'][3])]
    cards_html = ''.join(f'<div class="stat"><b class="num">{E(x)}</b><span>{E(y)}</span></div>' for x, y in cards)
    R = t['rows']
    det = [(R[0], m(g, l), ''), (R[1], neg(a['cnss'], l), ''), (R[2], neg(a['amo'], l), ''), (f(R[3]), '(' + m(a['proMonthly'], l) + ')', ''),
           (R[4], m(a['taxable'], l), ''), (R[5], neg(a['ir'], l), ''), (R[6], m(a['net'], l), 'tot')]
    det_html = '<table class="tbl"><tbody>' + ''.join(f'<tr{f" class=\"{c}\"" if c else ""}><td>{E(x)}</td><td class="r num">{E(y)}</td></tr>' for x, y, c in det) + '</tbody></table>'
    dep_rows = [[str(x['d']), money(x['net'], l, False), money(x['net27'], l, False)] for x in a['deps']]
    dep_html = G.table([h + (f' ({CUR[l]})' if i else '') for i, h in enumerate(t['dep_head'])], dep_rows)
    know = []
    if g > 6000:
        know.append(t['cap'])
    if a['ir'] == 0:
        know.append(t['noir'])
    if 6000 <= g <= 7000:
        know.append(t['trap'])
    if a['proCapped']:
        know.append(t['capped'])
    if a['ir'] > 0:
        know.append(f(t['marg']))
    know.append(f(t['gain']) if a['gain27'] > 0 else t['nogain'])
    know_html = '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in know) + '</ul>'
    near = ''.join(f'<li><a href="/{l}{HUB}{x}/">{E(gfmt(x, l))} {E(CUR[l])}</a></li>' for x in all_amounts if x != g)
    faq = [(f(q), f(ans)) for q, ans in t['faq']]
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{E(f(t["h1"]))}</h1><p class="lede">{E(f(t["lede"]))}</p><div class="stats">{cards_html}</div></div></section>\n'
            f'<section class="sec paper"><div class="wrap prose"><h2>{E(t["det_h"])}</h2>{det_html}<p class="fine">{E(t["pro_note"])}</p>'
            f'<h2>{E(t["dep_h"])}</h2>{dep_html}'
            f'<h2>{E(f(t["know_h"]))}</h2>{know_html}'
            f'<p>{E(t["calc"])} <a href="/{l}/tools/salary-calculator/?b={g}">{E(t["calc_a"])}</a>.</p>'
            f'<h2>{E(t["near_h"])}</h2><ul style="columns:3 9em">{near}</ul>'
            f'<h2>FAQ</h2>{G.faq_html(faq)}<h2>{E(t["src_h"])}</h2>{G.src_list(SRC[l])}'
            f'{G.share_box(l, "netsalary")}</div></section>\n' + G.related(l, 'salary'))
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {}}
    head = f(t['h1'])
    G.wr(f'{l}{path}index.html', G.build(l, path, f(t['title']), f(t['desc']), main,
                                        [article_ld(l, path, head), G.faq_ld(faq)], G.ENGINE, i18n))


def page_hub(l):
    t = T[l]
    rows = [[f'<a href="/{l}{HUB}{a["gross"]}/">{E(gfmt(a["gross"], l))}</a>', money(a['net'], l, False), money(a['net27'], l, False),
             (plus(a['gain27'], l) if a['gain27'] > 0 else money(0, l))] for a in D['amounts']]
    th = ''.join(f'<th{" style=\"text-align:end\"" if i else ""}>{E(h + (f" ({CUR[l]})" if i else ""))}</th>' for i, h in enumerate(t['hub_head']))
    tr = ''.join('<tr>' + ''.join(f'<td class="{"r num" if i else "num"}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    tbl = f'<div class="scroll-x"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{E(t["hub_h1"])}</h1><p class="lede">{E(t["hub_lede"])}</p></div></section>\n'
            f'<section class="sec paper"><div class="wrap prose">{tbl}'
            f'<p>{E(t["hub_note"])} <a href="/{l}/tools/salary-calculator/">{E(t["calc_a"])}</a>.</p>'
            f'<h2>{E(t["src_h"])}</h2>{G.src_list(SRC[l])}{G.share_box(l, "netsalary_hub")}</div></section>\n' + G.related(l, 'salary'))
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {}}
    G.wr(f'{l}{HUB}index.html', G.build(l, HUB, t['hub_title'], t['hub_desc'], main,
                                       [article_ld(l, HUB, t['hub_h1'])], G.ENGINE, i18n))


# ------------------------------------------------------------------ year-end bonus
B = {
    'fr': {
        'title': 'Prime de fin d’année et 13e mois au Maroc : combien reste en net ?',
        'desc': 'Calcule le net de ta prime de fin d’année ou de ton 13e mois au Maroc : CNSS, AMO et IR du mois de versement. Exemples 2027 et 2026, gratuit.',
        'h1': 'Prime de fin d’année et 13e mois : combien il te reste en net',
        'lede': 'Une prime d’un mois de salaire ne se retrouve jamais en entier sur ton compte. Elle s’ajoute à ta paie du mois, et l’IR de ce mois-là grimpe. Calcule ce qu’il te restera vraiment.',
        'form': {'gross': 'Salaire brut mensuel (DH)', 'bonus': 'Montant brut de la prime (DH)', 'dep': 'Personnes à charge', 'year': 'Prime versée en',
                 'y2026': '2026 (jusqu’à décembre 2026)', 'y2027': '2027 (depuis janvier 2027)'},
        'fine': 'Méthode : la prime s’ajoute au salaire du mois et l’IR suit le barème mensuel. Si ton employeur régularise l’IR sur l’année, le montant final peut être un peu différent.',
        'res': {'k': 'Prime nette', 'kept': 'Part de la prime que tu gardes :', 'bonus': 'Prime brute', 'cnss': 'CNSS en plus', 'amo': 'AMO en plus', 'ir': 'IR en plus',
                'net': 'Prime nette', 'month': 'Net du mois avec la prime', 'usual': 'Net d’un mois habituel',
                'draft': 'Calcul 2027 selon la loi de finances 2027, publiée au Bulletin officiel le 11 décembre 2026.'},
        'what_h': 'La prime de fin d’année est-elle obligatoire ?',
        'what': 'Non. Le Code du travail marocain n’impose ni prime de fin d’année ni 13e mois. Elle est due si ton contrat, une convention collective ou un usage constant de l’entreprise la prévoit. Sinon, c’est une décision de l’employeur.',
        'how_h': 'Pourquoi tu gardes moins que d’habitude',
        'how': ['La prime est un salaire : elle s’ajoute au brut du mois où elle est versée.',
                'CNSS (4,48 %) : seulement jusqu’à 6 000 DH de brut par mois. Si ton salaire dépasse déjà 6 000 DH, la prime ne paie pas de CNSS.',
                'AMO (2,26 %) : sur toute la prime, sans plafond.',
                'IR : le mois de la prime, ton brut double. L’IR est calculé sur ce mois comme si tu gagnais autant toute l’année, donc la prime tombe dans des tranches plus hautes que ton salaire habituel.'],
        'ex_h': 'Exemples : une prime d’un mois de salaire',
        'ex_head': ['Salaire brut', 'Prime nette (2027)', 'Part gardée', 'Prime nette (déc. 2026)'],
        'ex_note': 'Salarié du privé sans personne à charge, prime égale à un mois de salaire brut, payée avec la paie du mois.',
        'faq': [('La prime de fin d’année est-elle imposable au Maroc ?', 'Oui. C’est un revenu salarial : elle supporte l’AMO, la CNSS dans la limite du plafond de 6 000 DH par mois, et l’IR du mois où elle est versée.'),
                ('Pourquoi ma prime nette est-elle si basse ?', 'Parce que l’IR du mois est calculé sur un brut doublé. Par exemple, avec 8 000 DH de salaire, une prime de 8 000 DH ne laisse que {n8} net, soit {k8} de la prime.'),
                ('Ma prime est-elle moins imposée en 2027 qu’en 2026 ?', 'Oui pour les salaires moyens : avec la loi de finances 2027, à 8 000 DH, la même prime laisse {n8} en 2027, contre {n8b} en décembre 2026. Au-delà d’environ 12 000 DH, la différence disparaît.')],
        'src': ['Code général des impôts 2026, art. 56 (revenus salariaux, primes comprises), art. 59 et 73 (frais professionnels et barème).',
                'CNSS : cotisation salariale 4,48 % plafonnée à 6 000 DH par mois ; AMO 2,26 % sans plafond. Vérifié le 5 décembre 2026.',
                'Loi de finances n° 60-26 pour 2027, promulguée par le dahir n° 1-26-95 du 10 décembre 2026 (Bulletin officiel n° 7568 bis du 11 décembre 2026), applicable au 1er janvier 2027.'],
        'src_h': 'Sources',
    },
    'en': {
        'title': 'Year-end bonus and 13th month in Morocco: how much is left net?',
        'desc': 'Work out the net amount of your year-end bonus or 13th-month pay in Morocco: CNSS, AMO and income tax for the month it is paid. 2027 and 2026 examples, free.',
        'h1': 'Year-end bonus and 13th month: how much you keep',
        'lede': 'A bonus of one month’s salary never reaches your account in full. It is added to that month’s pay, and the month’s income tax jumps. See what you will really keep.',
        'form': {'gross': 'Monthly gross salary (MAD)', 'bonus': 'Gross bonus (MAD)', 'dep': 'Dependants', 'year': 'Bonus paid in',
                 'y2026': '2026 (up to December 2026)', 'y2027': '2027 (since January 2027)'},
        'fine': 'Method: the bonus is added to the month’s salary and income tax follows the monthly scale. If your employer regularises income tax over the year, the final amount can differ slightly.',
        'res': {'k': 'Net bonus', 'kept': 'Share of the bonus you keep:', 'bonus': 'Gross bonus', 'cnss': 'Extra CNSS', 'amo': 'Extra AMO', 'ir': 'Extra income tax',
                'net': 'Net bonus', 'month': 'Net pay for the bonus month', 'usual': 'Net pay in a normal month',
                'draft': '2027 figure based on the 2027 Finance Law, published in the Official Bulletin on 11 December 2026.'},
        'what_h': 'Is the year-end bonus compulsory?',
        'what': 'No. Morocco’s Labour Code requires neither a year-end bonus nor a 13th month. It is owed if your contract, a collective agreement or a steady company practice provides for it. Otherwise it is the employer’s decision.',
        'how_h': 'Why you keep less than usual',
        'how': ['A bonus is salary: it is added to the gross pay of the month it is paid.',
                'CNSS (4.48%): only up to MAD 6,000 gross a month. If your salary is already above MAD 6,000, the bonus pays no CNSS.',
                'AMO (2.26%): on the whole bonus, with no cap.',
                'Income tax: in the bonus month your gross doubles. Tax for that month is computed as if you earned that much all year, so the bonus falls into higher brackets than your usual salary.'],
        'ex_h': 'Examples: a bonus of one month’s salary',
        'ex_head': ['Gross salary', 'Net bonus (2027)', 'Share kept', 'Net bonus (Dec 2026)'],
        'ex_note': 'Private-sector employee with no dependants, bonus equal to one month’s gross salary, paid with that month’s payslip.',
        'faq': [('Is the year-end bonus taxable in Morocco?', 'Yes. It is employment income: it bears AMO, CNSS up to the MAD 6,000 monthly cap, and income tax for the month it is paid.'),
                ('Why is my net bonus so low?', 'Because the month’s income tax is computed on a doubled gross. With a MAD 8,000 salary, for example, a MAD 8,000 bonus leaves only {n8} net, i.e. {k8} of the bonus.'),
                ('Is my bonus taxed less in 2027 than in 2026?', 'Yes for middle salaries: under the 2027 Finance Law, at MAD 8,000 the same bonus leaves {n8} in 2027, against {n8b} in December 2026. Above about MAD 12,000 the difference disappears.')],
        'src': ['2026 General Tax Code, art. 56 (employment income, bonuses included), art. 59 and 73 (professional expenses and scale).',
                'CNSS: employee contribution 4.48% capped at MAD 6,000 a month; AMO 2.26% with no cap. Checked on 5 December 2026.',
                'Finance Law no. 60-26 for 2027, enacted by dahir no. 1-26-95 of 10 December 2026 (Official Bulletin no. 7568 bis of 11 December 2026), in force from 1 January 2027.'],
        'src_h': 'Sources',
    },
    'ar': {
        'title': 'منحة نهاية السنة والشهر الثالث عشر في المغرب: كم يبقى صافيًا؟',
        'desc': 'احسب صافي منحة نهاية السنة أو الشهر الثالث عشر في المغرب: الضمان الاجتماعي والتأمين عن المرض والضريبة في شهر الأداء. أمثلة 2027 و2026، مجانًا.',
        'h1': 'منحة نهاية السنة والشهر الثالث عشر: كم يبقى لك صافيًا',
        'lede': 'منحة تعادل شهرًا من الأجر لا تصل أبدًا كاملة إلى حسابك. تُضاف إلى أجر الشهر، فترتفع ضريبة ذلك الشهر. احسب ما سيبقى لك فعلًا.',
        'form': {'gross': 'الأجر الإجمالي الشهري (درهم)', 'bonus': 'المبلغ الإجمالي للمنحة (درهم)', 'dep': 'الأشخاص المتكفل بهم', 'year': 'تُصرف المنحة في',
                 'y2026': '2026 (إلى غاية دجنبر 2026)', 'y2027': '2027 (منذ يناير 2027)'},
        'fine': 'الطريقة: تُضاف المنحة إلى أجر الشهر وتُحسب الضريبة حسب الجدول الشهري. إذا قام مشغّلك بتسوية الضريبة على السنة، قد يختلف المبلغ النهائي قليلًا.',
        'res': {'k': 'المنحة الصافية', 'kept': 'الحصة التي تبقى لك من المنحة:', 'bonus': 'المنحة الإجمالية', 'cnss': 'ضمان اجتماعي إضافي', 'amo': 'تأمين عن المرض إضافي', 'ir': 'ضريبة إضافية',
                'net': 'المنحة الصافية', 'month': 'صافي شهر المنحة', 'usual': 'صافي شهر عادي',
                'draft': 'حساب 2027 حسب قانون المالية 2027، المنشور في الجريدة الرسمية بتاريخ 11 دجنبر 2026.'},
        'what_h': 'هل منحة نهاية السنة إجبارية؟',
        'what': 'لا. مدونة الشغل المغربية لا تفرض منحة نهاية السنة ولا الشهر الثالث عشر. تكون مستحقة إذا نص عليها عقدك أو اتفاقية جماعية أو عرف ثابت في المقاولة. وإلا فهي قرار يعود للمشغّل.',
        'how_h': 'لماذا يبقى لك أقل من المعتاد',
        'how': ['المنحة أجر: تُضاف إلى الأجر الإجمالي للشهر الذي تُصرف فيه.',
                'الضمان الاجتماعي (4,48٪): فقط في حدود 6.000 درهم إجمالي في الشهر. إذا كان أجرك يفوق 6.000 درهم أصلًا، لا تؤدي المنحة أي اشتراك.',
                'التأمين عن المرض (2,26٪): على المنحة كلها، دون سقف.',
                'الضريبة على الدخل: في شهر المنحة يتضاعف أجرك الإجمالي. تُحسب ضريبة ذلك الشهر وكأنك تربح هذا المبلغ طوال السنة، فتقع المنحة في شرائح أعلى من أجرك المعتاد.'],
        'ex_h': 'أمثلة: منحة تعادل شهرًا من الأجر',
        'ex_head': ['الأجر الإجمالي', 'المنحة الصافية (2027)', 'الحصة المتبقية', 'المنحة الصافية (دجنبر 2026)'],
        'ex_note': 'أجير في القطاع الخاص دون أشخاص متكفل بهم، منحة تعادل شهرًا من الأجر الإجمالي، تُصرف مع أجر الشهر.',
        'faq': [('هل تخضع منحة نهاية السنة للضريبة في المغرب؟', 'نعم. هي دخل أجري: تخضع للتأمين عن المرض، وللضمان الاجتماعي في حدود سقف 6.000 درهم في الشهر، وللضريبة على الدخل في شهر صرفها.'),
                ('لماذا منحتي الصافية منخفضة إلى هذا الحد؟', 'لأن ضريبة الشهر تُحسب على أجر إجمالي مضاعف. مثلًا، براتب 8.000 درهم، منحة 8.000 درهم لا يبقى منها إلا {n8} صافية، أي {k8} من المنحة.'),
                ('هل تخضع منحتي لضريبة أقل في 2027 مقارنة بسنة 2026؟', 'نعم بالنسبة للأجور المتوسطة: مع قانون المالية 2027، وعند 8.000 درهم، تترك المنحة نفسها {n8} في 2027، مقابل {n8b} في دجنبر 2026. وفوق حوالي 12.000 درهم يختفي الفرق.')],
        'src': ['المدونة العامة للضرائب 2026، المادة 56 (الدخول الأجرية بما فيها المنح)، والمادتان 59 و73 (المصاريف المهنية والجدول).',
                'الضمان الاجتماعي: اشتراك الأجير 4,48٪ بسقف 6.000 درهم في الشهر؛ التأمين عن المرض 2,26٪ دون سقف. تم التحقق في 5 دجنبر 2026.',
                'قانون المالية رقم 60.26 للسنة المالية 2027، الصادر بتنفيذه الظهير الشريف رقم 1.26.95 بتاريخ 10 دجنبر 2026 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026)، ويطبق ابتداء من فاتح يناير 2027.'],
        'src_h': 'المصادر',
    },
}


def page_bonus(l):
    t, fm = B[l], B[l]['form']
    b8 = next(x for x in D['bonus'] if x['gross'] == 8000)
    v = {'n8': m(b8['netBonus27'], l), 'n8b': m(b8['netBonus'], l), 'k8': pct(round(b8['kept27']), l)}  # 2027 first since 01/01/2027
    faq = [(q.format(**v), a.format(**v)) for q, a in t['faq']]
    opts = f'<option value="2027" selected>{E(fm["y2027"])}</option><option value="2026">{E(fm["y2026"])}</option>'
    ex = [[money(x['gross'], l, False), money(x['netBonus27'], l, False), pct(round(x['kept27']), l), money(x['netBonus'], l, False)] for x in D['bonus']]
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{E(t["h1"])}</h1><p class="lede">{E(t["lede"])}</p></div></section>\n'
            f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="calc" id="bonus">'
            f'<form class="form card" onsubmit="return false">'
            f'<label class="fld"><span>{E(fm["gross"])}</span><input id="b-g" type="number" inputmode="decimal" min="0" step="100" value="8000"></label>'
            f'<label class="fld"><span>{E(fm["bonus"])}</span><input id="b-b" type="number" inputmode="decimal" min="0" step="100" value="8000"></label>'
            f'{G.dep_select("b-d", fm["dep"])}'
            f'<label class="fld"><span>{E(fm["year"])}</span><select id="b-y">{opts}</select></label>'
            f'<p class="fine" style="margin:0">{E(t["fine"])}</p></form>'
            f'<div class="res" id="result" aria-live="polite"></div></div>{G.share_box(l, "bonus")}</div></section>\n'
            f'<section class="sec paper"><div class="wrap prose"><h2>{E(t["what_h"])}</h2><p>{E(t["what"])}</p>'
            f'<h2>{E(t["how_h"])}</h2><ol>' + ''.join(f'<li>{E(x)}</li>' for x in t['how']) + '</ol>'
            f'<h2>{E(t["ex_h"])}</h2>{G.table([h + (f" ({CUR[l]})" if i in (0, 1, 3) else "") for i, h in enumerate(t["ex_head"])], ex)}<p class="fine">{E(t["ex_note"])}</p>'
            f'<h2>FAQ</h2>{G.faq_html(faq)}<h2>{E(t["src_h"])}</h2>{G.src_list(t["src"])}</div></section>\n' + G.related(l, 'salary'))
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {'bonus': t['res']}}
    url = f'https://mithqal.ma/{l}{BONUS}'
    G.wr(f'{l}{BONUS}index.html', G.build(l, BONUS, t['title'] + ' | MITHQAL', t['desc'], main, [G.app_ld(t['h1'], url, l), G.faq_ld(faq)],
                                         G.ENGINE + ['bonus.js'], i18n))


# ------------------------------------------------------------------ integration
def patch_sitemap():
    s = G.rd('sitemap.xml')
    paths = [HUB, BONUS]
    for p in paths:
        for l in LANGS:
            u = f'https://mithqal.ma/{l}{p}'
            if f'<loc>{u}</loc>' not in s:
                s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>')
    G.wr('sitemap.xml', s)


LINKS = {  # (path, label, tracking id); the "read also" block lists lots 1 and 2
    'fr': ([(HUB, 'Salaire brut en net : le tableau de 4 000 à 30 000 DH', 'netsalary'), (BONUS, 'Prime de fin d’année : combien reste en net', 'bonus'),
            ('/income-tax-scale/', 'Barème de l’IR 2026 et 2027, mensuel et annuel', 'irscale'), ('/seniority-bonus/', 'Prime d’ancienneté : taux et calcul en net', 'seniority'),
            ('/auto-entrepreneur/', 'Auto-entrepreneur : impôt et règle des 80 000 DH', 'autoentrepreneur')], 'À lire aussi'),
    'en': ([(HUB, 'Gross to net salary: the table from MAD 4,000 to 30,000', 'netsalary'), (BONUS, 'Year-end bonus: how much is left net', 'bonus'),
            ('/income-tax-scale/', 'Income tax scale 2026 and 2027, monthly and annual', 'irscale'), ('/seniority-bonus/', 'Seniority bonus: rates and net amount', 'seniority'),
            ('/auto-entrepreneur/', 'Auto-entrepreneur: tax and the MAD 80,000 rule', 'autoentrepreneur')], 'Read also'),
    'ar': ([(HUB, 'الراتب الإجمالي والصافي: الجدول من 4.000 إلى 30.000 درهم', 'netsalary'), (BONUS, 'منحة نهاية السنة: كم يبقى صافيًا', 'bonus'),
            ('/income-tax-scale/', 'جدول الضريبة على الدخل 2026 و2027، شهري وسنوي', 'irscale'), ('/seniority-bonus/', 'منحة الأقدمية: النسب والحساب الصافي', 'seniority'),
            ('/auto-entrepreneur/', 'المقاول الذاتي: الضريبة وقاعدة 80.000 درهم', 'autoentrepreneur')], 'اقرأ أيضًا'),
}
LINK_PAGES = ['/tools/salary-calculator/', '/tools/index', '/blog/loi-de-finances-2027-salaire-net/', HUB, BONUS,
              '/income-tax-scale/', '/seniority-bonus/', '/auto-entrepreneur/']


def patch_links():
    """A small 'read also' block (idempotent) on the main salary pages and on every lot 1/2 guide, without a link to the page itself."""
    for l in LANGS:
        items, h = LINKS[l]
        for page in LINK_PAGES:
            p = f'{l}/tools/index.html' if page == '/tools/index' else f'{l}{page}index.html'
            if not os.path.exists(os.path.join(G.ROOT, p)):
                continue
            lis = ''.join(f'<li><a href="/{l}{u}" data-track="related" data-where="{w}">{E(a)}</a></li>' for u, a, w in items if u != page)
            block = f'<!--mq-lot1--><section class="sec tight"><div class="wrap prose"><h2>{E(h)}</h2><ul>{lis}</ul></div></section><!--/mq-lot1-->'
            s = G.rd(p)
            s = re.sub(r'<!--mq-lot1-->.*?<!--/mq-lot1-->\n?', '', s, flags=re.S)
            i = s.find('<!--mq-related-->')
            s = (s[:i] + block + '\n' + s[i:]) if i > -1 else s.replace('</main>', block + '\n</main>', 1)
            G.wr(p, s)


if __name__ == '__main__':
    amounts = [a['gross'] for a in D['amounts']]
    for l in LANGS:
        # 24/12/2026: no more one page per amount (thin content for Google). /net-salary/ and the redirects are made by quality.py
        page_bonus(l)
    patch_sitemap()  # the 'read also' cards are added by _tools/reads.py
    print('ok, now run quality.py')
