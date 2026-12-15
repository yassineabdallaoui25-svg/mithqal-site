# -*- coding: utf-8 -*-
"""Blog article (15/12/2026): how much you can borrow on your salary in 2027, salary by salary, in fr/en/ar.
Numbers come from the site's payroll and loan engines. Idempotent:

    node _tools/grow_numbers.js > /tmp/mq_numbers.json
    node _tools/lot5_numbers.js > /tmp/mq_lot5.json
    python3 _tools/lot5.py /tmp/mq_numbers.json /tmp/mq_lot5.json
    then og.py --missing and build_search.py.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
_argv = sys.argv
sys.argv = [_argv[0], _argv[1]]
import grow as G  # noqa: E402
sys.argv = _argv
from grow_text import LANGS  # noqa: E402

D = json.load(open(sys.argv[2]))
E, money, pct, CUR = G.E, G.money, G.pct, G.CUR
TODAY = '2026-12-15'
PATH = '/blog/combien-emprunter-salaire-2027/'
ROW = {x['gross']: x for x in D['rows']}


def n0(x, l):
    return re.sub(r'[.,]00$', '', money(round(x), l, False))


def m0(x, l):
    return 'MAD ' + n0(x, l) if l == 'en' else n0(x, l) + ' ' + CUR[l]


def nb(s, l):
    return re.sub(r' ([:?!%;])', ' \\1', s) if l == 'fr' else s


r10, r12 = ROW[10000], ROW[12000]
rate5, rate6 = next(x for x in D['rates'] if x['rate'] == 5), next(x for x in D['rates'] if x['rate'] == 6)
V = {'m10': r10['m25'], 'n10': r10['net27'], 'b10': r10['budget'], 'x': D['maxExtra'], 'smig': D['smig']['m25'], 'sg': D['smigGross'],
     'd6': rate5['m25'] - rate6['m25'], 'c': D['couple']['both'], 'c1': D['couple']['m25']}

T = {
    'fr': {
        'date': '15 décembre 2026', 'kicker': 'Analyse',
        'title': 'Combien emprunter avec ton salaire en 2027 ? Le tableau de 4.000 à 30.000 DH | MITHQAL',
        'desc': 'Crédit immobilier 2027 : avec 10.000 DH brut, tu peux emprunter environ {m10} sur 25 ans. Le montant maximum pour chaque salaire, l’effet de la loi de finances 2027, du taux et de la durée.',
        'h1': 'Combien peux-tu emprunter avec ton salaire en 2027 ?',
        'lede': 'Les banques limitent tes mensualités à 40 % de ton salaire net. Nous avons fait tourner les moteurs de calcul de MITHQAL sur les salaires de 4.000 à 30.000 DH brut, avec le net 2027 de la loi de finances. Voilà ce que tu peux emprunter.',
        'facts': [('{m10}', 'Avec 10.000 DH brut par mois, tu peux emprunter environ {m10} sur 25 ans, à 5 % hors TVA, sans autre crédit.'),
                  ('+{x}', 'La loi de finances 2027 augmente ton net, donc ta capacité d’emprunt : jusqu’à {x} de plus sur 25 ans, dès 12.000 DH brut.'),
                  ('{smig}', 'Au SMIG ({sg} brut), la capacité d’emprunt est d’environ {smig} sur 25 ans.'),
                  ('−{d6}', 'Un point de taux en plus (6 % au lieu de 5 %) réduit de {d6} ce que peut emprunter un salarié à 10.000 DH brut.')],
        'tbl_h': 'Ce que tu peux emprunter, salaire par salaire',
        'tbl_head': ['Brut mensuel', 'Net 2027', 'Mensualité max (40 %)', 'Sur 20 ans', 'Sur 25 ans', 'En plus grâce à 2027'],
        'tbl_note': 'Salarié du privé, sans personne à charge ni autre crédit. Taux de 5 % hors TVA (5,5 % avec la TVA sur les intérêts), assurance non comprise, montants arrondis au millier inférieur. Net 2027 selon la loi de finances 2027, applicable dès janvier.',
        'lf_h': 'Ce que la loi de finances 2027 change pour ton crédit',
        'lf_p': ['La loi de finances 2027 relève la tranche exonérée d’IR et les frais professionnels : ton net augmente, donc ta mensualité maximale aussi. Sous environ 6.000 DH brut, rien ne change, car ces salaires ne paient déjà presque pas d’IR.',
                 'Le gain grimpe ensuite avec le salaire, puis plafonne : à partir de 12.000 DH brut, le net augmente de 500 DH par mois, soit 200 DH de mensualité en plus et environ {x} d’emprunt en plus sur 25 ans.'],
        'dur_h': 'Emprunter sur 25 ou 30 ans : plus de capital, mais beaucoup plus d’intérêts',
        'dur_p': 'Pour un salarié à 10.000 DH brut, avec la même mensualité de {b10} :',
        'dur_head': ['Durée', 'Montant empruntable', 'Coût total des intérêts'],
        'dur_y': '{y} ans',
        'dur_note': 'Passer de 25 à 30 ans permet d’emprunter un peu plus, mais coûte beaucoup plus d’intérêts. Beaucoup de banques demandent aussi que le crédit se termine avant 70 ans environ.',
        'rate_h': 'Le taux compte autant que le salaire',
        'rate_p': 'Même salaire (10.000 DH brut), même mensualité, même durée de 25 ans : seul le taux change.',
        'rate_head': ['Taux hors TVA', 'Montant empruntable'],
        'rate_note': 'Le taux moyen des crédits immobiliers était de 4,99 % hors TVA au 3e trimestre 2026, selon Bank Al-Maghrib. Négocier quelques dixièmes de point vaut parfois plus qu’une augmentation.',
        'cpl_h': 'À deux, la capacité double',
        'cpl_p': 'Un couple où chacun gagne 8.000 DH brut peut emprunter environ {c} sur 25 ans, contre {c1} pour une seule personne. La banque additionne les revenus nets et applique les mêmes 40 %.',
        'aid_h': 'Et l’aide au logement ?',
        'aid_p': 'Pour un logement neuf de 300.000 à 700.000 DH, l’aide directe de l’État est de 70.000 DH (100.000 DH sous 300.000 DH). Un salarié à 10.000 DH brut qui emprunte {m10} peut ainsi viser un logement autour de 700.000 DH, à condition d’avoir aussi de quoi payer les frais d’achat (7 à 8 % du prix).',
        'cta_h': 'Et pour toi ?', 'cta_p': 'Entre ton salaire net, le prix visé et ton apport : mensualité, frais et aide au logement en un instant.', 'cta_a': 'Simuler mon crédit',
        'how_h': 'Comment nous avons calculé',
        'how': 'Net 2027 calculé par le moteur MITHQAL Salary (CNSS, AMO, IR) avec le barème de la loi de finances 2027. Mensualité maximale = 40 % du net. Montant empruntable calculé par le moteur de crédit MITHQAL avec une TVA de 10 % sur les intérêts.',
        'src': ['Loi de finances n° 60-26 pour 2027 (Bulletin officiel n° 7568 bis du 11 décembre 2026) : barème de l’IR et frais professionnels, applicables au 1er janvier 2027.',
                'Bank Al-Maghrib, enquête sur les taux débiteurs, 3e trimestre 2026 : crédits immobiliers à 4,99 % en moyenne.',
                'Code général des impôts : TVA de 10 % sur les opérations de banque et de crédit.',
                'Programme d’aide directe au logement 2024-2028 (daamsakane.ma).'],
        'card': 'Avec 10.000 DH brut, environ {m10} sur 25 ans. Le montant maximum pour chaque salaire de 4.000 à 30.000 DH, avec la loi de finances 2027.',
    },
    'en': {
        'date': '15 December 2026', 'kicker': 'Analysis',
        'title': 'How much can you borrow on your salary in 2027? Morocco, MAD 4,000 to 30,000 | MITHQAL',
        'desc': 'Morocco home loans in 2027: on MAD 10,000 gross you can borrow about {m10} over 25 years. The maximum for every salary, and the effect of the 2027 Finance Law, the rate and the term.',
        'h1': 'How much can you borrow on your salary in 2027?',
        'lede': 'Banks cap your loan payments at 40% of your net salary. We ran MITHQAL’s engines on gross salaries from MAD 4,000 to 30,000, using 2027 net pay under the 2027 Finance Law. Here is what you can borrow.',
        'facts': [('{m10}', 'On MAD 10,000 gross a month you can borrow about {m10} over 25 years, at 5% before VAT, with no other loan.'),
                  ('+{x}', 'The 2027 Finance Law raises your net pay, so your borrowing capacity: up to {x} more over 25 years, from MAD 12,000 gross.'),
                  ('{smig}', 'On the minimum wage ({sg} gross), borrowing capacity is about {smig} over 25 years.'),
                  ('−{d6}', 'One more point of interest (6% instead of 5%) cuts what an employee on MAD 10,000 gross can borrow by {d6}.')],
        'tbl_h': 'What you can borrow, salary by salary',
        'tbl_head': ['Monthly gross', 'Net 2027', 'Max payment (40%)', 'Over 20 years', 'Over 25 years', 'Extra thanks to 2027'],
        'tbl_note': 'Private-sector employee, no dependants, no other loan. Rate of 5% before VAT (5.5% with VAT on interest), insurance not included, amounts rounded down to the thousand. 2027 net under the 2027 Finance Law, in force from January.',
        'lf_h': 'What the 2027 Finance Law changes for your loan',
        'lf_p': ['The 2027 Finance Law raises the tax-free band and professional expenses: your net pay rises, and so does your maximum payment. Below about MAD 6,000 gross nothing changes, as those salaries already pay almost no income tax.',
                 'The gain then grows with the salary and caps out: from MAD 12,000 gross, net pay rises by MAD 500 a month, i.e. MAD 200 more of payment and about {x} more of loan over 25 years.'],
        'dur_h': 'Borrowing over 25 or 30 years: more capital, much more interest',
        'dur_p': 'For an employee on MAD 10,000 gross, with the same payment of {b10}:',
        'dur_head': ['Term', 'Amount you can borrow', 'Total interest cost'],
        'dur_y': '{y} years',
        'dur_note': 'Going from 25 to 30 years lets you borrow a little more but costs far more interest. Many banks also want the loan to end before you turn about 70.',
        'rate_h': 'The rate matters as much as the salary',
        'rate_p': 'Same salary (MAD 10,000 gross), same payment, same 25-year term: only the rate changes.',
        'rate_head': ['Rate before VAT', 'Amount you can borrow'],
        'rate_note': 'The average housing-loan rate was 4.99% before VAT in Q3 2026, according to Bank Al-Maghrib. Negotiating a few tenths of a point can be worth more than a pay rise.',
        'cpl_h': 'As a couple, capacity doubles',
        'cpl_p': 'A couple each earning MAD 8,000 gross can borrow about {c} over 25 years, against {c1} for one person. The bank adds up net incomes and applies the same 40%.',
        'aid_h': 'What about the housing aid?',
        'aid_p': 'For a new home priced MAD 300,000 to 700,000, the State’s direct aid is MAD 70,000 (MAD 100,000 below 300,000). An employee on MAD 10,000 gross borrowing {m10} can therefore aim at a home around MAD 700,000, provided they can also pay the buying costs (7 to 8% of the price).',
        'cta_h': 'What about you?', 'cta_p': 'Enter your net salary, the target price and your down payment: payment, costs and housing aid in an instant.', 'cta_a': 'Simulate my loan',
        'how_h': 'How we calculated',
        'how': '2027 net pay computed by the MITHQAL Salary engine (CNSS, AMO, income tax) with the 2027 Finance Law scale. Maximum payment = 40% of net pay. Amount you can borrow computed by the MITHQAL loan engine with 10% VAT on interest.',
        'src': ['Finance Law no. 60-26 for 2027 (Official Bulletin no. 7568 bis of 11 December 2026): income tax scale and professional expenses, in force from 1 January 2027.',
                'Bank Al-Maghrib lending-rate survey, Q3 2026: housing loans at 4.99% on average.',
                'Tax code: 10% VAT on banking and credit operations.',
                'Direct housing aid programme 2024-2028 (daamsakane.ma).'],
        'card': 'On MAD 10,000 gross, about {m10} over 25 years. The maximum for every salary from MAD 4,000 to 30,000, with the 2027 Finance Law.',
    },
    'ar': {
        'date': '15 دجنبر 2026', 'kicker': 'تحليل',
        'title': 'كم يمكنك أن تقترض حسب راتبك في 2027؟ الجدول من 4.000 إلى 30.000 درهم | MITHQAL',
        'desc': 'القرض العقاري في 2027: براتب إجمالي قدره 10.000 درهم يمكنك اقتراض حوالي {m10} على 25 سنة. أقصى مبلغ لكل راتب، وأثر قانون المالية 2027 والنسبة والمدة.',
        'h1': 'كم يمكنك أن تقترض حسب راتبك في 2027؟',
        'lede': 'تحدد البنوك أقساطك في 40٪ من راتبك الصافي. شغلنا محركات MITHQAL على الرواتب الإجمالية من 4.000 إلى 30.000 درهم، بالراتب الصافي لسنة 2027 حسب قانون المالية. هذا ما يمكنك اقتراضه.',
        'facts': [('{m10}', 'براتب إجمالي قدره 10.000 درهم شهريًا، يمكنك اقتراض حوالي {m10} على 25 سنة، بنسبة 5٪ دون الضريبة ودون قروض أخرى.'),
                  ('+{x}', 'يرفع قانون المالية 2027 راتبك الصافي، وبالتالي قدرتك على الاقتراض: حتى {x} إضافية على 25 سنة، ابتداءً من 12.000 درهم إجمالي.'),
                  ('{smig}', 'بالحد الأدنى للأجور ({sg} إجمالي)، تبلغ قدرة الاقتراض حوالي {smig} على 25 سنة.'),
                  ('−{d6}', 'نقطة إضافية في النسبة (6٪ بدل 5٪) تخفض بـ{d6} ما يمكن أن يقترضه أجير براتب إجمالي قدره 10.000 درهم.')],
        'tbl_h': 'ما يمكنك اقتراضه، راتبًا براتب',
        'tbl_head': ['الإجمالي الشهري', 'الصافي 2027', 'أقصى قسط (40٪)', 'على 20 سنة', 'على 25 سنة', 'الزيادة بفضل 2027'],
        'tbl_note': 'أجير في القطاع الخاص، دون أشخاص في الكفالة ودون قروض أخرى. نسبة 5٪ دون الضريبة (5,5٪ مع الضريبة على الفوائد)، دون التأمين، مبالغ مقربة إلى الألف الأدنى. الصافي 2027 حسب قانون المالية 2027، الذي يطبق ابتداء من يناير.',
        'lf_h': 'ما الذي يغيره قانون المالية 2027 في قرضك',
        'lf_p': ['يرفع قانون المالية 2027 الشطر المعفى من الضريبة على الدخل والمصاريف المهنية: يرتفع راتبك الصافي، وبالتالي أقصى قسط. تحت حوالي 6.000 درهم إجمالي لا شيء يتغير، لأن هذه الرواتب لا تؤدي تقريبًا أي ضريبة.',
                 'ثم يرتفع الربح مع الراتب إلى أن يبلغ سقفه: ابتداءً من 12.000 درهم إجمالي، يرتفع الصافي بـ500 درهم شهريًا، أي 200 درهم إضافية في القسط وحوالي {x} إضافية في القرض على 25 سنة.'],
        'dur_h': 'الاقتراض على 25 أو 30 سنة: رأسمال أكبر لكن فوائد أكثر بكثير',
        'dur_p': 'لأجير براتب إجمالي قدره 10.000 درهم، بنفس القسط {b10}:',
        'dur_head': ['المدة', 'المبلغ الممكن اقتراضه', 'الكلفة الإجمالية للفوائد'],
        'dur_y': '{y} سنة',
        'dur_note': 'الانتقال من 25 إلى 30 سنة يسمح باقتراض أكثر بقليل لكنه يكلف فوائد أكثر بكثير. تطلب بنوك كثيرة أيضًا أن ينتهي القرض قبل سن السبعين تقريبًا.',
        'rate_h': 'النسبة مهمة بقدر الراتب',
        'rate_p': 'نفس الراتب (10.000 درهم إجمالي)، نفس القسط، نفس المدة 25 سنة: وحدها النسبة تتغير.',
        'rate_head': ['النسبة دون الضريبة', 'المبلغ الممكن اقتراضه'],
        'rate_note': 'بلغ متوسط نسبة القروض العقارية 4,99٪ دون الضريبة في الفصل الثالث من 2026 حسب بنك المغرب. التفاوض على أعشار نقطة قد يساوي أكثر من زيادة في الأجر.',
        'cpl_h': 'بشخصين، تتضاعف القدرة',
        'cpl_p': 'زوجان يربح كل منهما 8.000 درهم إجمالي يمكنهما اقتراض حوالي {c} على 25 سنة، مقابل {c1} لشخص واحد. يجمع البنك الدخلين الصافيين ويطبق نفس نسبة 40٪.',
        'aid_h': 'وماذا عن دعم السكن؟',
        'aid_p': 'لسكن جديد ثمنه بين 300.000 و700.000 درهم، يبلغ الدعم المباشر من الدولة 70.000 درهم (100.000 درهم تحت 300.000 درهم). أجير براتب إجمالي قدره 10.000 درهم يقترض {m10} يمكنه إذن أن يستهدف سكنًا في حدود 700.000 درهم، شرط أن يتوفر أيضًا على مصاريف الشراء (7 إلى 8٪ من الثمن).',
        'cta_h': 'وماذا عنك؟', 'cta_p': 'أدخل راتبك الصافي والثمن المستهدف ومساهمتك: القسط والمصاريف ودعم السكن في لحظة.', 'cta_a': 'احسب قرضي',
        'how_h': 'كيف حسبنا',
        'how': 'الصافي 2027 محسوب بمحرك MITHQAL Salary (الضمان الاجتماعي، التأمين عن المرض، الضريبة على الدخل) بجدول قانون المالية 2027. أقصى قسط = 40٪ من الصافي. المبلغ الممكن اقتراضه محسوب بمحرك القروض MITHQAL مع ضريبة 10٪ على الفوائد.',
        'src': ['قانون المالية رقم 60.26 للسنة المالية 2027 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026): جدول الضريبة على الدخل والمصاريف المهنية، يطبقان ابتداء من فاتح يناير 2027.',
                'بنك المغرب، البحث حول أسعار الفائدة المدينة، الفصل الثالث من 2026: القروض العقارية بمتوسط 4,99٪.',
                'المدونة العامة للضرائب: ضريبة على القيمة المضافة بنسبة 10٪ على العمليات البنكية والقروض.',
                'برنامج الدعم المباشر للسكن 2024-2028 (daamsakane.ma).'],
        'card': 'براتب إجمالي قدره 10.000 درهم، حوالي {m10} على 25 سنة. أقصى مبلغ لكل راتب من 4.000 إلى 30.000 درهم، مع قانون المالية 2027.',
    },
}
SRC_H = {'fr': 'Sources', 'en': 'Sources', 'ar': 'المصادر'}


def fv(s, l):
    v = {k: (m0(x, l) if k not in ('sg',) else money(x, l)) for k, x in V.items()}
    return s.format(**v)


def article(l):
    t = T[l]
    cur = f' ({CUR[l]})'
    fig = lambda f: f.format(**{k: n0(x, l) for k, x in V.items()})  # noqa: E731  (big figures: no currency, it is in the text)
    facts = ''.join(f'<div class="y-fact"><b class="num" dir="ltr">{E(fig(f))}</b><p>{E(nb(fv(p, l), l))}</p></div>' for f, p in t['facts'])
    rows = [[n0(x['gross'], l), money(x['net27'], l, False), money(x['budget'], l, False), n0(x['m20'], l), n0(x['m25'], l),
             ('+' + n0(x['extra25'], l)) if x['extra25'] else '0'] for x in D['rows']]
    dur = [[E(t['dur_y'].format(y=x['y'])), m0(x['m'], l), m0(x['cost'], l)] for x in D['terms']]
    rts = [[pct(x['rate'], l), m0(x['m25'], l)] for x in D['rates']]
    cta = (f'<div class="callout y-cta"><h3>{E(t["cta_h"])}</h3><p>{E(nb(t["cta_p"], l))}</p>'
           f'<a class="btn" data-track="cta_loan" data-where="article" href="/{l}/home-loan/?n={round(r10["net27"])}">{E(t["cta_a"])}</a></div>')
    P = lambda s: f'<p>{E(nb(fv(s, l), l))}</p>'  # noqa: E731
    main = (f'<article>\n<section class="sec y-hero art-hero"><div class="wrap prose-w">'
            f'<span class="y-kicker">{E(t["kicker"])} · {E(t["date"])}</span><h1>{E(nb(t["h1"], l))}</h1><p class="lede">{E(nb(t["lede"], l))}</p>'
            f'<div class="y-facts dark">{facts}</div></div></section>\n'
            f'<section class="sec paper"><div class="wrap prose-w">'
            f'<h2>{E(t["tbl_h"])}</h2>{G.table([h + (cur if i < 5 else "") for i, h in enumerate(t["tbl_head"])], rows)}<p class="fine">{E(nb(t["tbl_note"], l))}</p>'
            f'<h2>{E(t["lf_h"])}</h2>' + ''.join(P(x) for x in t['lf_p']) + cta +
            f'<h2>{E(t["dur_h"])}</h2>{P(t["dur_p"])}{G.table(t["dur_head"], dur)}<p class="fine">{E(nb(t["dur_note"], l))}</p>'
            f'<h2>{E(t["rate_h"])}</h2>{P(t["rate_p"])}{G.table(t["rate_head"], rts)}<p class="fine">{E(nb(t["rate_note"], l))}</p>'
            f'<h2>{E(t["cpl_h"])}</h2>{P(t["cpl_p"])}'
            f'<h2>{E(t["aid_h"])}</h2>{P(t["aid_p"])}' + cta +
            f'<h2>{E(t["how_h"])}</h2><p class="fine">{E(nb(t["how"], l))}</p>'
            f'<h2>{E(SRC_H[l])}</h2>{G.src_list(t["src"])}</div></section>\n</article>\n' + G.related(l, 'blog2'))
    url = f'https://mithqal.ma/{l}{PATH}'
    ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': t['h1'], 'description': fv(t['desc'], l), 'inLanguage': l,
           'datePublished': TODAY, 'dateModified': TODAY, 'author': {'@type': 'Organization', 'name': 'MITHQAL'},
           'publisher': {'@type': 'Organization', 'name': 'MITHQAL'}, 'mainEntityOfPage': url}]
    html = G.build(l, PATH, t['title'], fv(t['desc'], l), main, ld, [], {'numLocale': G.LOCALE[l], 'currency': CUR[l], 't': {}})
    html = html.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    G.wr(f'{l}{PATH}index.html', html)


def blog_index(l):
    p = f'{l}/blog/index.html'
    s = G.rd(p)
    t = T[l]
    card = (f"<!--mq-b2--><a class='card y-post' style='margin-bottom:16px' href='/{l}{PATH}'><span class=\"y-kicker\">{E(t['kicker'])} · {E(t['date'])}</span>"
            f"<h2>{E(nb(t['h1'], l))}</h2><p>{E(nb(fv(t['card'], l), l))}</p></a><!--/mq-b2-->")
    s = re.sub(r'<!--mq-b2-->.*?<!--/mq-b2-->', '', s, flags=re.S)
    s = s.replace('<section class="sec paper"><div class="wrap">', '<section class="sec paper"><div class="wrap">' + card, 1)
    G.wr(p, s)


def patch_sitemap():
    s = G.rd('sitemap.xml')
    for l in LANGS:
        u = f'https://mithqal.ma/{l}{PATH}'
        if f'<loc>{u}</loc>' not in s:
            s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>')
    s = re.sub(r'(<loc>https://mithqal.ma/(?:fr|en|ar)/blog/</loc><lastmod>)[^<]*', r'\g<1>' + TODAY, s)
    G.wr('sitemap.xml', s)


if __name__ == '__main__':
    for l in LANGS:
        article(l)
        blog_index(l)
    patch_sitemap()
    print('ok', len(LANGS), 'articles')
