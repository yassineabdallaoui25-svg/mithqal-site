# -*- coding: utf-8 -*-
"""Content lot 2 (08/12/2026): seniority bonus calculator, income tax scale 2026/2027, auto-entrepreneur 2026, in fr/en/ar.
Idempotent. Run after any rule change:

    node _tools/grow_numbers.js > /tmp/mq_numbers.json
    node _tools/lot2_numbers.js > /tmp/mq_lot2.json
    python3 _tools/lot2.py /tmp/mq_numbers.json /tmp/mq_lot2.json
    then og.py (share images) and build_search.py, in that order.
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
TODAY = '2026-12-08'
SEN, IRP, AE = '/seniority-bonus/', '/income-tax-scale/', '/auto-entrepreneur/'


def m(x, l):
    return money(x, l)


def n(x, l):
    """Number without currency; no decimals when whole."""
    return re.sub(r'[.,]00$', '', money(x, l, False))


def rp(r, l):
    return pct(r * 100, l)


def lst(items, tag='ul'):
    return f'<{tag}>' + ''.join(f'<li>{E(x)}</li>' for x in items) + f'</{tag}>'


def nb(s):
    """French typography: no line break before : ? ! % (narrow spacing kept as a no-break space)."""
    return re.sub(r' ([:?!%])', '\u00a0\\1', s)


def hero(h1, lede):
    h1, lede = nb(h1), nb(lede)
    return f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{E(h1)}</h1><p class="lede">{E(lede)}</p></div></section>\n'


def calc_box(id_, fields, fine, l, where):
    return (f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="calc" id="{id_}">'
            f'<form class="form card" onsubmit="return false">{fields}<p class="fine" style="margin:0">{E(fine)}</p></form>'
            f'<div class="res" id="result" aria-live="polite"></div></div>{G.share_box(l, where)}</div></section>\n')


def num_field(id_, label, value, step=100):
    return f'<label class="fld"><span>{E(label)}</span><input id="{id_}" type="number" inputmode="decimal" min="0" step="{step}" value="{value}"></label>'


def select(id_, label, opts):
    o = ''.join(f'<option value="{v}"{" selected" if i == 0 else ""}>{E(t)}</option>' for i, (v, t) in enumerate(opts))
    return f'<label class="fld"><span>{E(label)}</span><select id="{id_}">{o}</select></label>'


def article_ld(l, path, headline):
    return {'@context': 'https://schema.org', '@type': 'Article', 'headline': headline, 'inLanguage': l, 'dateModified': TODAY,
            'author': {'@type': 'Organization', 'name': 'MITHQAL'}, 'publisher': {'@type': 'Organization', 'name': 'MITHQAL'},
            'mainEntityOfPage': f'https://mithqal.ma/{l}{path}'}


def write(l, path, title, desc, main, ld, scripts, t):
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': t}
    G.wr(f'{l}{path}index.html', G.build(l, path, title, desc, main, ld, scripts, i18n))


SCRIPTS = G.ENGINE + ['lot2.js']

# ================================================================== 1. seniority bonus
SN = D['seniority']
S_T = {
    'fr': {
        'title': 'Prime d’ancienneté au Maroc 2027 : taux, calcul et net | MITHQAL',
        'desc': 'Calcule ta prime d’ancienneté (5 % à 25 % selon l’article 350 du Code du travail) et ce qu’elle te rapporte vraiment en net après CNSS, AMO et IR.',
        'h1': 'Prime d’ancienneté au Maroc : taux, calcul et ce qu’il reste en net',
        'lede': 'Après 2 ans dans la même entreprise, la loi t’accorde une prime de 5 % de ton salaire, qui monte jusqu’à 25 %. Calcule son montant et ce qu’elle ajoute vraiment à ton net.',
        'f': {'base': 'Salaire de base mensuel brut (DH)', 'years': 'Années de service dans l’entreprise', 'dep': 'Personnes à charge'},
        'fine': 'Base : ton salaire, ses accessoires et tes heures supplémentaires, sans allocations familiales, primes de fin d’année ni indemnités de frais. Calcul sur les règles 2027.',
        'res': {'k': 'Prime d’ancienneté brute', 'rate': 'Taux appliqué :', 'none': 'Pas encore de prime : elle commence après 2 ans de service.',
                'next': 'Prochain palier : {r} dans {y} an(s).', 'top': 'Tu as atteint le taux maximum de 25 %.',
                'gross': 'Brut avec la prime', 'net0': 'Net sans la prime', 'net1': 'Net avec la prime', 'gain': 'Ce que la prime ajoute en net'},
        'steps_h': 'Les taux de l’article 350 du Code du travail',
        'steps_head': ['Service accompli', 'Taux', 'Prime sur 8 000 DH', 'Net en plus (2027)'],
        'after': 'Après {y} ans',
        'steps_note': 'Le taux du palier atteint s’applique à toute la base : à 5 ans, tu passes de 5 % à 10 % sur la totalité du salaire. Les montants nets supposent un salarié sans personne à charge.',
        'grid_h': 'Montant de la prime selon ton salaire',
        'grid_head': ['Salaire de base', '2 ans (5 %)', '5 ans (10 %)', '12 ans (15 %)', '20 ans (20 %)', '25 ans (25 %)'],
        'grid_note': 'La première ligne correspond au SMIG 2026 (3 422,72 DH brut par mois).',
        'base_h': 'Sur quoi se calcule la prime',
        'base_in': 'Elle se calcule sur le salaire effectivement versé, ses accessoires et les majorations pour heures supplémentaires (article 353).',
        'base_out_h': 'Ne comptent pas dans la base :',
        'base_out': ['les allocations familiales ;', 'les gratifications de fin d’année ou liées aux bénéfices, et la participation aux bénéfices ;',
                     'les indemnités de frais, de responsabilité, de travaux pénibles ou dangereux ;', 'les indemnités de remplacement temporaire d’un poste supérieur ;',
                     'les pourboires, sauf si tu es payé uniquement au pourboire.'],
        'count_h': 'Comment se compte l’ancienneté',
        'count': ['Toutes tes périodes chez le même employeur s’additionnent, même si tu es parti puis revenu (article 351).',
                  'Les congés payés, la maladie constatée, la maternité, l’accident du travail et les fermetures pour force majeure comptent comme du service (article 352).',
                  'Si tu as été licencié puis réembauché, les années déjà payées dans ton indemnité de licenciement repartent de zéro.'],
        'tax_h': 'La prime est-elle imposable ?',
        'tax': 'Oui. C’est un élément du salaire : elle supporte la CNSS (dans la limite de 6 000 DH de brut par mois), l’AMO et l’IR. Exemple : avec 6 000 DH de base et 7 ans d’ancienneté, la prime de {p} ajoute {g} à ton net.',
        'faq': [('À partir de quand a-t-on droit à la prime d’ancienneté ?', 'Après 2 ans de service dans la même entreprise ou chez le même employeur. Elle est de 5 % du salaire, puis 10 % après 5 ans, 15 % après 12 ans, 20 % après 20 ans et 25 % après 25 ans.'),
                ('Mon employeur peut-il refuser de la payer ?', 'Non, sauf si ton contrat, le règlement intérieur ou une convention collective prévoit déjà un salaire qui tient compte de l’ancienneté. Dans ce cas, l’article 350 n’impose pas de prime en plus.'),
                ('Combien rapporte une prime d’ancienneté de 10 % sur 8 000 DH ?', 'La prime brute est de 800 DH. Après CNSS, AMO et IR, elle ajoute {g5} à ton net mensuel en 2027, sans personne à charge.'),
                ('La prime d’ancienneté compte-t-elle pour l’indemnité de licenciement ?', 'Oui. Elle fait partie du salaire moyen utilisé pour calculer l’indemnité de licenciement et le préavis.')],
        'src': ['Code du travail (loi n° 65-99), articles 350 à 353 : taux, périodes de service prises en compte et base de calcul. Vérifié le 8 décembre 2026.',
                'Montants nets calculés avec le moteur MITHQAL : CNSS 4,48 % plafonnée à 6 000 DH, AMO 2,26 %, barème de l’IR 2027 (loi de finances n° 60-26 pour 2027).'],
        'calc_l': 'Pour tout ton bulletin (primes, indemnités, personnes à charge) :', 'calc_a': 'calculateur de salaire net',
    },
    'en': {
        'title': 'Seniority bonus in Morocco 2027: rates, calculation and net | MITHQAL',
        'desc': 'Work out your seniority bonus (5% to 25% under Article 350 of the Labour Code) and what it really adds to your net pay after CNSS, AMO and income tax.',
        'h1': 'Seniority bonus in Morocco: rates, calculation and what you keep',
        'lede': 'After 2 years with the same employer, the law gives you a bonus of 5% of your salary, rising to 25%. Work out the amount and what it really adds to your net pay.',
        'f': {'base': 'Monthly gross base salary (MAD)', 'years': 'Years of service with the employer', 'dep': 'Dependants'},
        'fine': 'Base: your salary, its accessories and overtime, without family allowances, year-end bonuses or expense allowances. 2027 rules.',
        'res': {'k': 'Gross seniority bonus', 'rate': 'Rate applied:', 'none': 'No bonus yet: it starts after 2 years of service.',
                'next': 'Next step: {r} in {y} year(s).', 'top': 'You have reached the 25% maximum.',
                'gross': 'Gross with the bonus', 'net0': 'Net without the bonus', 'net1': 'Net with the bonus', 'gain': 'What the bonus adds to net pay'},
        'steps_h': 'The rates in Article 350 of the Labour Code',
        'steps_head': ['Service completed', 'Rate', 'Bonus on MAD 8,000', 'Extra net (2027)'],
        'after': 'After {y} years',
        'steps_note': 'The rate of the step reached applies to the whole base: at 5 years you move from 5% to 10% on your entire salary. Net amounts assume no dependants.',
        'grid_h': 'Bonus amount by salary',
        'grid_head': ['Base salary', '2 years (5%)', '5 years (10%)', '12 years (15%)', '20 years (20%)', '25 years (25%)'],
        'grid_note': 'The first row is the 2026 minimum wage (MAD 3,422.72 gross a month).',
        'base_h': 'What the bonus is calculated on',
        'base_in': 'It is calculated on the salary actually paid, its accessories and overtime premiums (Article 353).',
        'base_out_h': 'Not included in the base:',
        'base_out': ['family allowances;', 'year-end or profit-based gratuities, and profit sharing;', 'allowances for expenses, responsibility, or hard or dangerous work;',
                     'allowances for temporarily filling a higher post;', 'tips, unless you are paid only in tips.'],
        'count_h': 'How seniority is counted',
        'count': ['All your periods with the same employer add up, even if you left and came back (Article 351).',
                  'Paid leave, certified illness, maternity, work accidents and closures due to force majeure count as service (Article 352).',
                  'If you were dismissed and rehired, the years already paid in your severance start again from zero.'],
        'tax_h': 'Is the bonus taxable?',
        'tax': 'Yes. It is part of your salary: it bears CNSS (up to MAD 6,000 gross a month), AMO and income tax. Example: with a MAD 6,000 base and 7 years of service, the {p} bonus adds {g} to your net pay.',
        'faq': [('When do you become entitled to the seniority bonus?', 'After 2 years of service with the same company or employer. It is 5% of salary, then 10% after 5 years, 15% after 12, 20% after 20 and 25% after 25.'),
                ('Can my employer refuse to pay it?', 'No, unless your contract, the internal rules or a collective agreement already provide a salary that takes seniority into account. In that case Article 350 does not require an extra bonus.'),
                ('How much does a 10% seniority bonus on MAD 8,000 bring?', 'The gross bonus is MAD 800. After CNSS, AMO and income tax it adds {g5} to your monthly net pay in 2027, with no dependants.'),
                ('Does the seniority bonus count for severance pay?', 'Yes. It is part of the average salary used to compute severance pay and notice.')],
        'src': ['Labour Code (Law no. 65-99), Articles 350 to 353: rates, service periods counted and calculation base. Checked on 8 December 2026.',
                'Net amounts computed with the MITHQAL engine: CNSS 4.48% capped at MAD 6,000, AMO 2.26%, 2027 income tax scale (Finance Law no. 60-26 for 2027).'],
        'calc_l': 'For your whole payslip (bonuses, allowances, dependants):', 'calc_a': 'net salary calculator',
    },
    'ar': {
        'title': 'منحة الأقدمية في المغرب 2027: النسب والحساب والصافي | MITHQAL',
        'desc': 'احسب منحة الأقدمية (من 5٪ إلى 25٪ حسب المادة 350 من مدونة الشغل) وما تضيفه فعلًا إلى أجرك الصافي بعد الضمان الاجتماعي والتأمين عن المرض والضريبة.',
        'h1': 'منحة الأقدمية في المغرب: النسب، الحساب وما يبقى لك صافيًا',
        'lede': 'بعد سنتين في نفس المقاولة، يمنحك القانون منحة قدرها 5٪ من أجرك، ترتفع حتى 25٪. احسب مبلغها وما تضيفه فعلًا إلى أجرك الصافي.',
        'f': {'base': 'الأجر الأساسي الإجمالي الشهري (درهم)', 'years': 'سنوات الخدمة في المقاولة', 'dep': 'الأشخاص المتكفل بهم'},
        'fine': 'الأساس: أجرك وتوابعه والساعات الإضافية، دون التعويضات العائلية ولا منح نهاية السنة ولا تعويضات المصاريف. الحساب بقواعد 2027.',
        'res': {'k': 'منحة الأقدمية الإجمالية', 'rate': 'النسبة المطبقة:', 'none': 'لا منحة بعد: تبدأ بعد سنتين من الخدمة.',
                'next': 'الشريحة المقبلة: {r} بعد {y} سنة.', 'top': 'بلغت النسبة القصوى 25٪.',
                'gross': 'الإجمالي مع المنحة', 'net0': 'الصافي دون المنحة', 'net1': 'الصافي مع المنحة', 'gain': 'ما تضيفه المنحة إلى الصافي'},
        'steps_h': 'نسب المادة 350 من مدونة الشغل',
        'steps_head': ['مدة الخدمة', 'النسبة', 'المنحة على 8.000 درهم', 'الصافي الإضافي (2027)'],
        'after': 'بعد {y} سنة',
        'steps_note': 'نسبة الشريحة المبلوغة تطبق على الأساس كله: عند 5 سنوات تنتقل من 5٪ إلى 10٪ على أجرك كاملًا. المبالغ الصافية لأجير دون أشخاص متكفل بهم.',
        'grid_h': 'مبلغ المنحة حسب أجرك',
        'grid_head': ['الأجر الأساسي', 'سنتان (5٪)', '5 سنوات (10٪)', '12 سنة (15٪)', '20 سنة (20٪)', '25 سنة (25٪)'],
        'grid_note': 'السطر الأول يوافق الحد الأدنى للأجر 2026 (3.422,72 درهم إجمالي في الشهر).',
        'base_h': 'على أي أساس تُحسب المنحة',
        'base_in': 'تُحسب على الأجر المؤدى فعلًا وتوابعه والزيادات عن الساعات الإضافية (المادة 353).',
        'base_out_h': 'لا تدخل في الأساس:',
        'base_out': ['التعويضات العائلية؛', 'منح نهاية السنة أو المرتبطة بالأرباح، والمشاركة في الأرباح؛', 'تعويضات المصاريف والمسؤولية والأشغال الشاقة أو الخطرة؛',
                     'تعويضات النيابة المؤقتة في منصب أعلى؛', 'الحلوان، إلا إذا كنت تتقاضى أجرك منه فقط.'],
        'count_h': 'كيف تُحتسب الأقدمية',
        'count': ['كل فترات عملك لدى نفس المشغّل تُجمع، حتى لو غادرت ثم عدت (المادة 351).',
                  'العطلة المؤدى عنها، والمرض المثبت، والأمومة، وحادثة الشغل، والإغلاق بسبب قوة قاهرة تُحتسب كمدة خدمة (المادة 352).',
                  'إذا فُصلت ثم أعيد تشغيلك، فالسنوات التي سبق أداؤها في تعويض الفصل تبدأ من الصفر.'],
        'tax_h': 'هل تخضع المنحة للضريبة؟',
        'tax': 'نعم. هي جزء من الأجر: تخضع للضمان الاجتماعي (في حدود 6.000 درهم إجمالي في الشهر) وللتأمين عن المرض وللضريبة على الدخل. مثال: بأجر أساسي 6.000 درهم و7 سنوات أقدمية، تضيف منحة {p} مبلغ {g} إلى صافيك.',
        'faq': [('متى يصبح الأجير مستحقًا لمنحة الأقدمية؟', 'بعد سنتين من الخدمة في نفس المقاولة أو لدى نفس المشغّل. وهي 5٪ من الأجر، ثم 10٪ بعد 5 سنوات، و15٪ بعد 12 سنة، و20٪ بعد 20 سنة، و25٪ بعد 25 سنة.'),
                ('هل يمكن للمشغّل رفض أدائها؟', 'لا، إلا إذا كان عقدك أو النظام الداخلي أو اتفاقية جماعية ينص أصلًا على أجر يراعي الأقدمية. في هذه الحالة لا تفرض المادة 350 منحة إضافية.'),
                ('كم تضيف منحة أقدمية بنسبة 10٪ على 8.000 درهم؟', 'المنحة الإجمالية 800 درهم. بعد الضمان الاجتماعي والتأمين عن المرض والضريبة، تضيف {g5} إلى صافيك الشهري سنة 2027، دون أشخاص متكفل بهم.'),
                ('هل تدخل منحة الأقدمية في حساب تعويض الفصل؟', 'نعم. هي جزء من متوسط الأجر المعتمد لحساب تعويض الفصل والإخطار.')],
        'src': ['مدونة الشغل (القانون رقم 65-99)، المواد 350 إلى 353: النسب ومدد الخدمة المحتسبة وأساس الحساب. تم التحقق في 8 دجنبر 2026.',
                'المبالغ الصافية محسوبة بمحرك MITHQAL: الضمان الاجتماعي 4,48٪ بسقف 6.000 درهم، التأمين عن المرض 2,26٪، جدول الضريبة 2027 (قانون المالية رقم 60.26).'],
        'calc_l': 'لورقة أجرك كاملة (منح، تعويضات، أشخاص متكفل بهم):', 'calc_a': 'حاسبة الراتب الصافي',
    },
}


def page_seniority(l):
    t = S_T[l]
    ex, n5 = SN['example'], next(x for x in SN['net8000'] if x['years'] == 5)
    v = {'p': m(ex['prime'], l), 'g': m(ex['netGain'], l), 'g5': m(n5['netGain'], l)}
    faq = [(q, a.format(**v)) for q, a in t['faq']]
    fields = num_field('s-b', t['f']['base'], 8000) + num_field('s-y', t['f']['years'], 5, 1) + G.dep_select('s-d', t['f']['dep'])
    steps = [[E(t['after'].format(y=x['years'])), rp(x['rate'], l), money(x['prime'], l, False), money(x['netGain'], l, False)] for x in SN['net8000']]
    grid = [[money(g['base'], l, False)] + [money(p, l, False) for p in g['primes']] for g in SN['grid']]
    main = (hero(t['h1'], t['lede']) + calc_box('senior', fields, t['fine'], l, 'seniority') +
            f'<section class="sec paper"><div class="wrap prose">'
            f'<h2>{E(t["steps_h"])}</h2>{G.table([h + (f" ({CUR[l]})" if i > 1 else "") for i, h in enumerate(t["steps_head"])], steps)}<p class="fine">{E(t["steps_note"])}</p>'
            f'<h2>{E(t["grid_h"])}</h2>{G.table([h + f" ({CUR[l]})" if i == 0 else h for i, h in enumerate(t["grid_head"])], grid)}<p class="fine">{E(t["grid_note"])}</p>'
            f'<h2>{E(t["base_h"])}</h2><p>{E(t["base_in"])}</p><p>{E(t["base_out_h"])}</p>{lst(t["base_out"])}'
            f'<h2>{E(t["count_h"])}</h2>{lst(t["count"])}'
            f'<h2>{E(t["tax_h"])}</h2><p>{E(t["tax"].format(**v))}</p>'
            f'<p>{E(t["calc_l"])} <a href="/{l}/tools/salary-calculator/">{E(t["calc_a"])}</a>.</p>'
            f'<h2>FAQ</h2>{G.faq_html(faq)}<h2>{E(SRC_H[l])}</h2>{G.src_list(t["src"])}</div></section>\n' + G.related(l, 'seniority'))
    url = f'https://mithqal.ma/{l}{SEN}'
    write(l, SEN, t['title'], t['desc'], main, [G.app_ld(t['h1'], url, l), G.faq_ld(faq)], SCRIPTS, {'senior': t['res']})


SRC_H = {'fr': 'Sources', 'en': 'Sources', 'ar': 'المصادر'}

# ================================================================== 2. income tax scale
IR = D['ir']
I_T = {  # 01/01/2027: the 2027 scale (Finance Law 60-26) is the one in force, 2026 is kept for comparison
    'fr': {
        'title': 'Barème IR Maroc 2027 : tableau mensuel et annuel (et 2026) | MITHQAL',
        'desc': 'Le barème de l’impôt sur le revenu 2027 (0 % à 37 %), en vigueur depuis le 1er janvier 2027, en mensuel et en annuel, avec la somme à déduire, les frais professionnels, un exemple calculé et le barème 2026 pour comparer.',
        'h1': 'Barème de l’IR au Maroc en 2027',
        'lede': 'Les tranches de l’impôt sur le revenu des salariés, en mensuel et en annuel, avec la somme à déduire pour calculer ton IR en une ligne. Le barème 2027 est celui de la loi de finances 2027, appliqué aux salaires depuis le 1er janvier 2027. Le barème 2026 reste en bas de page pour comparer.',
        'f': {'rni': 'Revenu net imposable mensuel (DH)', 'dep': 'Personnes à charge'},
        'fine': 'Le revenu net imposable, c’est ton brut moins la CNSS, l’AMO et les frais professionnels. Si tu ne le connais pas, le calculateur de salaire le donne ligne par ligne.',
        'res': {'k': 'IR mensuel 2027', 'kOld': 'IR 2026, même revenu imposable', 'marg': 'Tranche marginale', 'avg': 'Taux moyen sur l’imposable', 'fam': 'Réduction pour charges de famille', 'note': 'En 2026, ton revenu imposable était aussi plus élevé, car les frais professionnels étaient de 35 % ou 25 %. Pour le vrai gain, pars de ton brut dans le calculateur de salaire.'},
        'm27_h': 'Barème mensuel 2027 (en vigueur)', 'a27_h': 'Barème annuel 2027',
        'm26_h': 'Barème mensuel 2026 (pour comparer)', 'a26_h': 'Barème annuel 2026',
        'head': ['Revenu net imposable', 'Taux', 'Somme à déduire'],
        'from': 'De {a} à {b}', 'over': 'Plus de {a}', 'upto': 'Jusqu’à {b}',
        'formula_h': 'La formule en une ligne',
        'formula': 'IR = revenu net imposable × taux de la tranche − somme à déduire − réduction pour charges de famille. Exemple 2027 : pour 6 588,53 DH imposables par mois, IR = 6 588,53 × 10 % − 500 = 158,85 DH, avant charges de famille.',
        'pro_h': 'Les frais professionnels',
        'pro27': 'Depuis 2027 : un taux unique de 45 %, plafonné à 35 000 DH par an. Le seuil de 6 500 DH a disparu.',
        'pro26': 'En 2026 : 35 % du brut imposable si le brut annuel ne dépassait pas 78 000 DH (6 500 DH par mois), plafonnés à 30 000 DH par an ; 25 % au-delà, plafonnés à 35 000 DH par an.',
        'fam_h': 'Les charges de famille',
        'fam': 'Chaque personne à charge (conjoint, enfants) réduit ton IR de {a27} DH par an en 2027 ({m27} DH par mois), dans la limite de 6 personnes. C’était {a26} DH par an en 2026 ({m26} DH par mois).',
        'work_h': 'Exemple complet : 10 000 DH brut, 2 personnes à charge (2027)',
        'work_rows': ['Brut annuel', 'CNSS (plafonnée)', 'AMO', 'Frais professionnels ({r}, plafonnés)', 'Revenu net imposable', 'IR avant charges de famille', 'Réduction (2 personnes)', 'IR annuel', 'IR mensuel'],
        'slices_h': 'Le même IR, tranche par tranche',
        'slice': '{a} à {b} DH taxés à {r} : {t}',
        'ex_h': 'Ce que paient différents salaires',
        'ex_head': ['Brut mensuel', 'IR 2027', 'IR 2026', 'Taux moyen 2027', 'Tranche marginale 2027'],
        'ex_note': 'Salarié du privé sans personne à charge. Le taux moyen rapporte l’IR au salaire brut.',
        'reform_h': 'Ce qui a changé en 2027',
        'reform': ['La tranche exonérée est passée de 40 000 à 60 000 DH par an (de 3 333 à 5 000 DH par mois).', 'La tranche à 30 % a disparu : les taux sont 0, 10, 20, 34 et 37 %.',
                   'Les frais professionnels sont de 45 % pour tous, toujours plafonnés à 35 000 DH par an.', 'La réduction pour charges de famille est passée de 600 à 700 DH par personne et par an.',
                   'C’est la première étape d’une réforme sur cinq ans : le barème visé pour 2031 a trois tranches imposables, avec un taux maximum de 30 %.'],
        'status': 'Statut : loi de finances n° 60-26 pour 2027, publiée au Bulletin officiel n° 7568 bis du 11 décembre 2026. Le barème 2027 s’applique aux salaires versés depuis le 1er janvier 2027.',
        'faq': [('Quel est le barème de l’IR au Maroc en 2027 ?', '0 % jusqu’à 60 000 DH de revenu net imposable par an, puis 10 %, 20 %, 34 % et 37 % au-delà de 180 000 DH. C’est le barème de la loi de finances 2027, appliqué aux salaires depuis le 1er janvier 2027.'),
                ('À partir de quel salaire paie-t-on l’IR en 2027 ?', 'Dès que ton revenu net imposable dépasse 5 000 DH par mois. Pour un salarié sans personne à charge, cela correspond à environ 8 380 DH brut par mois.'),
                ('Comment passer du brut au revenu net imposable ?', 'Retire du brut la CNSS (4,48 % plafonnée à 6 000 DH), l’AMO (2,26 %) et les frais professionnels (45 %, plafonnés à 35 000 DH par an). Exemple : 10 000 DH brut donnent 6 588,53 DH imposables.'),
                ('Quel était le barème 2026 ?', '0 % jusqu’à 40 000 DH par an, puis 10 %, 20 %, 30 %, 34 % et 37 %, avec des frais professionnels de 35 % ou 25 % et 600 DH par personne à charge. Il s’appliquait aux salaires versés jusqu’au 31 décembre 2026. Il est repris plus bas pour comparer.')],
        'src': ['Loi de finances n° 60-26 pour 2027, promulguée par le dahir n° 1-26-95 du 10 décembre 2026 (Bulletin officiel n° 7568 bis du 11 décembre 2026), applicable au 1er janvier 2027.',
                'Code général des impôts 2026, article 73-I (barème) et article 59 (frais professionnels) ; barème 2026 issu de la loi de finances n° 60-24 pour 2025.',
                'Loi de finances n° 50-25 pour 2026 et note circulaire DGI n° 737 : réduction de 600 DH par personne à charge en 2026, 6 personnes au plus.'],
        'calc_l': 'Pour partir de ton salaire brut :', 'calc_a': 'calculateur de salaire net', 'tbl_l': 'ou le', 'tbl_a': 'tableau brut-net de 4 000 à 30 000 DH',
    },
    'en': {
        'title': 'Morocco income tax scale 2027: monthly and annual (and 2026) | MITHQAL',
        'desc': 'The 2027 income tax scale (0% to 37%), in force since 1 January 2027, monthly and annual, with the amount to deduct, professional expenses, a worked example and the 2026 scale for comparison.',
        'h1': 'Morocco income tax scale in 2027',
        'lede': 'Employee income tax brackets, monthly and annual, with the amount to deduct so you can compute your tax in one line. The 2027 scale is the 2027 Finance Law’s, applied to salaries since 1 January 2027. The 2026 scale stays at the bottom of the page for comparison.',
        'f': {'rni': 'Monthly net taxable income (MAD)', 'dep': 'Dependants'},
        'fine': 'Net taxable income is your gross minus CNSS, AMO and professional expenses. If you don’t know it, the salary calculator shows it line by line.',
        'res': {'k': 'Monthly income tax 2027', 'kOld': 'Tax 2026, same taxable income', 'marg': 'Marginal bracket', 'avg': 'Average rate on taxable income', 'fam': 'Family reduction', 'note': 'In 2026 your taxable income was also higher, because professional expenses were 35% or 25%. For the real gain, start from your gross in the salary calculator.'},
        'm27_h': '2027 monthly scale (in force)', 'a27_h': '2027 annual scale',
        'm26_h': '2026 monthly scale (for comparison)', 'a26_h': '2026 annual scale',
        'head': ['Net taxable income', 'Rate', 'Amount to deduct'],
        'from': '{a} to {b}', 'over': 'Over {a}', 'upto': 'Up to {b}',
        'formula_h': 'The one-line formula',
        'formula': 'Tax = net taxable income × bracket rate − amount to deduct − family reduction. 2027 example: for MAD 6,588.53 taxable a month, tax = 6,588.53 × 10% − 500 = MAD 158.85, before family reduction.',
        'pro_h': 'Professional expenses',
        'pro27': 'Since 2027: a single 45% rate, capped at MAD 35,000 a year. The MAD 6,500 threshold is gone.',
        'pro26': 'In 2026: 35% of taxable gross if annual gross was at most MAD 78,000 (MAD 6,500 a month), capped at MAD 30,000 a year; 25% above, capped at MAD 35,000 a year.',
        'fam_h': 'Family reduction',
        'fam': 'Each dependant (spouse, children) cuts your tax by MAD {a27} a year in 2027 (MAD {m27} a month), up to 6 persons. It was MAD {a26} a year in 2026 (MAD {m26} a month).',
        'work_h': 'Full example: MAD 10,000 gross, 2 dependants (2027)',
        'work_rows': ['Annual gross', 'CNSS (capped)', 'AMO', 'Professional expenses ({r}, capped)', 'Net taxable income', 'Tax before family reduction', 'Reduction (2 persons)', 'Annual income tax', 'Monthly income tax'],
        'slices_h': 'The same tax, bracket by bracket',
        'slice': 'MAD {a} to {b} taxed at {r}: {t}',
        'ex_h': 'What different salaries pay',
        'ex_head': ['Monthly gross', 'Tax 2027', 'Tax 2026', 'Average rate 2027', 'Marginal bracket 2027'],
        'ex_note': 'Private-sector employee with no dependants. The average rate divides income tax by gross salary.',
        'reform_h': 'What changed in 2027',
        'reform': ['The tax-free band rose from MAD 40,000 to 60,000 a year (MAD 3,333 to 5,000 a month).', 'The 30% bracket is gone: rates are 0, 10, 20, 34 and 37%.',
                   'Professional expenses are 45% for everyone, still capped at MAD 35,000 a year.', 'The family reduction rose from MAD 600 to 700 per person a year.',
                   'It is the first step of a five-year reform: the 2031 target scale has three taxable brackets and a top rate of 30%.'],
        'status': 'Status: Finance Law no. 60-26 for 2027, published in Official Bulletin no. 7568 bis of 11 December 2026. The 2027 scale applies to salaries paid since 1 January 2027.',
        'faq': [('What is the income tax scale in Morocco in 2027?', '0% up to MAD 60,000 of net taxable income a year, then 10%, 20%, 34% and 37% above MAD 180,000. It is the 2027 Finance Law scale, applied to salaries since 1 January 2027.'),
                ('From what salary do you pay income tax in 2027?', 'As soon as your net taxable income exceeds MAD 5,000 a month. For an employee with no dependants, that is about MAD 8,380 gross a month.'),
                ('How do you go from gross to net taxable income?', 'Subtract CNSS (4.48% capped at MAD 6,000), AMO (2.26%) and professional expenses (45%, capped at MAD 35,000 a year). Example: MAD 10,000 gross gives MAD 6,588.53 taxable.'),
                ('What was the 2026 scale?', '0% up to MAD 40,000 a year, then 10%, 20%, 30%, 34% and 37%, with professional expenses of 35% or 25% and MAD 600 per dependant. It applied to salaries paid up to 31 December 2026. It is shown further down for comparison.')],
        'src': ['Finance Law no. 60-26 for 2027, enacted by dahir no. 1-26-95 of 10 December 2026 (Official Bulletin no. 7568 bis of 11 December 2026), in force from 1 January 2027.',
                '2026 General Tax Code, Article 73-I (scale) and Article 59 (professional expenses); 2026 scale from Finance Law no. 60-24 for 2025.',
                'Finance Law no. 50-25 for 2026 and DGI circular no. 737: MAD 600 reduction per dependant in 2026, up to 6 persons.'],
        'calc_l': 'To start from your gross salary:', 'calc_a': 'net salary calculator', 'tbl_l': 'or the', 'tbl_a': 'gross-to-net table from MAD 4,000 to 30,000',
    },
    'ar': {
        'title': 'جدول الضريبة على الدخل في المغرب 2027: شهري وسنوي (و2026) | MITHQAL',
        'desc': 'جدول الضريبة على الدخل 2027 (من 0٪ إلى 37٪)، الجاري به العمل منذ فاتح يناير 2027، شهريًا وسنويًا، مع المبلغ الواجب خصمه والمصاريف المهنية ومثال محسوب وجدول 2026 للمقارنة.',
        'h1': 'جدول الضريبة على الدخل في المغرب سنة 2027',
        'lede': 'أشطر الضريبة على الدخل للأجراء، شهريًا وسنويًا، مع المبلغ الواجب خصمه لتحسب ضريبتك في سطر واحد. جدول 2027 هو جدول قانون المالية 2027، ويطبق على الأجور منذ فاتح يناير 2027. ويبقى جدول 2026 في أسفل الصفحة للمقارنة.',
        'f': {'rni': 'الدخل الصافي الخاضع للضريبة شهريًا (درهم)', 'dep': 'الأشخاص المتكفل بهم'},
        'fine': 'الدخل الصافي الخاضع للضريبة هو أجرك الإجمالي ناقص الضمان الاجتماعي والتأمين عن المرض والمصاريف المهنية. إن لم تكن تعرفه، تعطيه حاسبة الراتب سطرًا بسطر.',
        'res': {'k': 'الضريبة الشهرية 2027', 'kOld': 'ضريبة 2026 بنفس الدخل الخاضع', 'marg': 'الشريحة الهامشية', 'avg': 'المعدل المتوسط على الدخل الخاضع', 'fam': 'الخصم عن الأعباء العائلية', 'note': 'في 2026 كان دخلك الخاضع للضريبة أعلى أيضًا، لأن المصاريف المهنية كانت 35٪ أو 25٪. لمعرفة الربح الحقيقي، انطلق من أجرك الإجمالي في حاسبة الراتب.'},
        'm27_h': 'الجدول الشهري 2027 (الجاري به العمل)', 'a27_h': 'الجدول السنوي 2027',
        'm26_h': 'الجدول الشهري 2026 (للمقارنة)', 'a26_h': 'الجدول السنوي 2026',
        'head': ['الدخل الصافي الخاضع للضريبة', 'السعر', 'المبلغ الواجب خصمه'],
        'from': 'من {a} إلى {b}', 'over': 'أكثر من {a}', 'upto': 'إلى غاية {b}',
        'formula_h': 'المعادلة في سطر واحد',
        'formula': 'الضريبة = الدخل الصافي الخاضع × سعر الشريحة − المبلغ الواجب خصمه − الخصم عن الأعباء العائلية. مثال 2027: لدخل خاضع قدره 6.588,53 درهم في الشهر، الضريبة = 6.588,53 × 10٪ − 500 = 158,85 درهم، قبل الأعباء العائلية.',
        'pro_h': 'المصاريف المهنية',
        'pro27': 'منذ 2027: سعر موحد 45٪، بسقف 35.000 درهم في السنة. واختفت عتبة 6.500 درهم.',
        'pro26': 'سنة 2026: ‏35٪ من الأجر الإجمالي الخاضع إذا لم يتجاوز الأجر السنوي 78.000 درهم (6.500 درهم في الشهر)، بسقف 30.000 درهم في السنة؛ و25٪ فوق ذلك، بسقف 35.000 درهم في السنة.',
        'fam_h': 'الأعباء العائلية',
        'fam': 'كل شخص متكفل به (الزوج، الأبناء) يخفض ضريبتك بـ{a27} درهم في السنة سنة 2027 ({m27} درهم في الشهر)، في حدود 6 أشخاص. وكان الخصم {a26} درهم في السنة سنة 2026 ({m26} درهم في الشهر).',
        'work_h': 'مثال كامل: 10.000 درهم إجمالي، شخصان متكفل بهما (2027)',
        'work_rows': ['الأجر الإجمالي السنوي', 'الضمان الاجتماعي (بسقف)', 'التأمين عن المرض', 'المصاريف المهنية ({r}، بسقف)', 'الدخل الصافي الخاضع للضريبة', 'الضريبة قبل الأعباء العائلية', 'الخصم (شخصان)', 'الضريبة السنوية', 'الضريبة الشهرية'],
        'slices_h': 'نفس الضريبة، شريحة بشريحة',
        'slice': 'من {a} إلى {b} درهم بسعر {r}: {t}',
        'ex_h': 'ما تؤديه أجور مختلفة',
        'ex_head': ['الإجمالي الشهري', 'الضريبة 2027', 'الضريبة 2026', 'المعدل المتوسط 2027', 'الشريحة الهامشية 2027'],
        'ex_note': 'أجير في القطاع الخاص دون أشخاص متكفل بهم. المعدل المتوسط هو الضريبة مقسومة على الأجر الإجمالي.',
        'reform_h': 'ما الذي تغيّر في 2027',
        'reform': ['ارتفعت الشريحة المعفاة من 40.000 إلى 60.000 درهم في السنة (من 3.333 إلى 5.000 درهم في الشهر).', 'اختفت شريحة 30٪: الأسعار هي 0 و10 و20 و34 و37٪.',
                   'المصاريف المهنية 45٪ للجميع، دائمًا بسقف 35.000 درهم في السنة.', 'ارتفع الخصم عن الأعباء العائلية من 600 إلى 700 درهم عن كل شخص في السنة.',
                   'هذه أول مرحلة من إصلاح على خمس سنوات: الجدول المستهدف لسنة 2031 فيه ثلاث شرائح خاضعة وسعر أقصى 30٪.'],
        'status': 'الوضع: قانون المالية رقم 60.26 للسنة المالية 2027، منشور في الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026. ويطبق جدول 2027 على الأجور المؤداة منذ فاتح يناير 2027.',
        'faq': [('ما هو جدول الضريبة على الدخل في المغرب سنة 2027؟', '0٪ إلى غاية 60.000 درهم من الدخل الصافي الخاضع في السنة، ثم 10٪ و20٪ و34٪، و37٪ فوق 180.000 درهم. وهو جدول قانون المالية 2027، المطبق على الأجور منذ فاتح يناير 2027.'),
                ('ابتداء من أي أجر تؤدى الضريبة على الدخل سنة 2027؟', 'بمجرد أن يتجاوز دخلك الصافي الخاضع 5.000 درهم في الشهر. لأجير دون أشخاص متكفل بهم، يوافق ذلك حوالي 8.380 درهم إجمالي في الشهر.'),
                ('كيف ننتقل من الأجر الإجمالي إلى الدخل الصافي الخاضع؟', 'اطرح من الإجمالي الضمان الاجتماعي (4,48٪ بسقف 6.000 درهم) والتأمين عن المرض (2,26٪) والمصاريف المهنية (45٪ بسقف 35.000 درهم في السنة). مثال: 10.000 درهم إجمالي تعطي 6.588,53 درهم خاضعة.'),
                ('ما كان جدول 2026؟', '0٪ إلى غاية 40.000 درهم في السنة، ثم 10٪ و20٪ و30٪ و34٪ و37٪، مع مصاريف مهنية بنسبة 35٪ أو 25٪ وخصم 600 درهم عن كل شخص متكفل به. وكان يطبق على الأجور المؤداة إلى غاية 31 دجنبر 2026. وهو معروض أسفله للمقارنة.')],
        'src': ['قانون المالية رقم 60.26 للسنة المالية 2027، الصادر بتنفيذه الظهير الشريف رقم 1.26.95 بتاريخ 10 دجنبر 2026 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026)، ويطبق ابتداء من فاتح يناير 2027.',
                'المدونة العامة للضرائب 2026، المادة 73-I (الجدول) والمادة 59 (المصاريف المهنية)؛ جدول 2026 من قانون المالية رقم 60-24 لسنة 2025.',
                'قانون المالية رقم 50-25 لسنة 2026 والمذكرة الدورية للمديرية العامة للضرائب رقم 737: خصم 600 درهم عن كل شخص متكفل به سنة 2026، 6 أشخاص على الأكثر.'],
        'calc_l': 'للانطلاق من أجرك الإجمالي:', 'calc_a': 'حاسبة الراتب الصافي', 'tbl_l': 'أو', 'tbl_a': 'جدول الإجمالي والصافي من 4.000 إلى 30.000 درهم',
    },
}


def scale_table(l, rows, monthly):
    t = I_T[l]
    out = []
    for i, r in enumerate(rows):
        a, b = (r['mFrom'], r['mTo']) if monthly else (r['from'], r['to'])
        if b is None:
            rng = t['over'].format(a=n(a, l))
        elif i == 0:
            rng = t['upto'].format(b=n(b, l))
        else:
            rng = t['from'].format(a=n(a + (0.01 if monthly else 1), l), b=n(b, l))
        out.append([E(rng), rp(r['rate'], l), n(r['mDed'] if monthly else r['ded'], l)])
    return G.table([f'{t["head"][0]} ({CUR[l]})', t['head'][1], f'{t["head"][2]} ({CUR[l]})'], out)


def page_ir(l):
    t = I_T[l]
    W = IR['worked']
    f26, f27 = IR['fam2026'], IR['fam2027']
    fam = t['fam'].format(a26=n(f26['perDependantAnnual'], l), m26=n(f26['perDependantAnnual'] / 12, l), a27=n(f27['perDependantAnnual'], l), m27=n(f27['perDependantAnnual'] / 12, l))
    R = t['work_rows']
    wrows = [(R[0], m(W['annualGross'], l), ''), (R[1], '− ' + m(W['cnss'], l), ''), (R[2], '− ' + m(W['amo'], l), ''),
             (R[3].format(r=rp(W['proRate'], l)), '− ' + m(W['pro'], l), ''), (R[4], m(W['rni'], l), 'tot'), (R[5], m(W['before'], l), ''),
             (R[6], '− ' + m(W['fam'], l), ''), (R[7], m(W['irA'], l), ''), (R[8], m(W['irM'], l), 'tot')]
    if l == 'ar':
        wrows = [(a, b.replace('− ', '‎− '), c) for a, b, c in wrows]
    work = '<table class="tbl"><tbody>' + ''.join(f'<tr{f" class=\"{c}\"" if c else ""}><td>{E(a)}</td><td class="r num">{E(b)}</td></tr>' for a, b, c in wrows) + '</tbody></table>'
    slices = lst([t['slice'].format(a=n(s['from'], l), b=n(s['from'] + s['amount'], l), r=rp(s['rate'], l), t=m(s['tax'], l)) for s in W['slices']])
    ex = [[money(e['gross'], l, False), money(e['ir27'], l, False), money(e['ir'], l, False), pct(e['eff27'], l), rp(e['marg27'], l)] for e in IR['examples']]
    fields = num_field('i-t', t['f']['rni'], 6588.53, 50) + G.dep_select('i-d', t['f']['dep'])
    main = (hero(t['h1'], t['lede']) + calc_box('irc', fields, t['fine'], l, 'irscale') +
            f'<section class="sec paper"><div class="wrap prose">'
            f'<h2>{E(t["m27_h"])}</h2>{scale_table(l, IR["scale2027"], True)}'
            f'<h2>{E(t["formula_h"])}</h2><p>{E(t["formula"])}</p>'
            f'<h2>{E(t["a27_h"])}</h2>{scale_table(l, IR["scale2027"], False)}'
            f'<h2>{E(t["pro_h"])}</h2><p>{E(t["pro27"])}</p><p>{E(t["pro26"])}</p>'
            f'<h2>{E(t["fam_h"])}</h2><p>{E(fam)}</p>'
            f'<h2>{E(t["work_h"])}</h2>{work}<h3>{E(t["slices_h"])}</h3>{slices}'
            f'<h2>{E(t["ex_h"])}</h2>{G.table([h + (f" ({CUR[l]})" if i < 3 else "") for i, h in enumerate(t["ex_head"])], ex)}<p class="fine">{E(t["ex_note"])}</p>'
            f'<h2>{E(t["reform_h"])}</h2>{lst(t["reform"])}<p class="fine">{E(t["status"])}</p>'
            f'<h2>{E(t["m26_h"])}</h2>{scale_table(l, IR["scale2026"], True)}'
            f'<h2>{E(t["a26_h"])}</h2>{scale_table(l, IR["scale2026"], False)}'
            f'<p>{E(t["calc_l"])} <a href="/{l}/tools/salary-calculator/">{E(t["calc_a"])}</a> {E(t["tbl_l"])} <a href="/{l}/net-salary/">{E(t["tbl_a"])}</a>.</p>'
            f'<h2>FAQ</h2>{G.faq_html(t["faq"])}<h2>{E(SRC_H[l])}</h2>{G.src_list(t["src"])}</div></section>\n' + G.related(l, 'irscale'))
    write(l, IRP, t['title'], t['desc'], main, [article_ld(l, IRP, t['h1']), G.faq_ld(t['faq'])], SCRIPTS, {'irc': t['res']})


# ================================================================== 3. auto-entrepreneur
A = D['ae']
A_T = {
    'fr': {
        'title': 'Auto-entrepreneur au Maroc 2027 : impôt, plafonds et règle des 100 000 DH | MITHQAL',
        'desc': 'Combien paie un auto-entrepreneur au Maroc : IR de 0,5 % ou 1 % du chiffre d’affaires, plafonds de 200 000 et 500 000 DH, retenue de 20 % au-delà de 100 000 DH par client depuis 2027 (30 % au-delà de 80 000 DH en 2026).',
        'h1': 'Auto-entrepreneur au Maroc : combien tu paies vraiment en 2027',
        'lede': 'Le statut d’auto-entrepreneur taxe ton chiffre d’affaires à 0,5 % ou 1 %. Mais si un seul client te paie plus de 100 000 DH dans l’année, la part au-dessus est taxée à 20 % (règle de la loi de finances 2027). Simule ton impôt.',
        'f': {'kind': 'Activité', 'trade': 'Commerce, industrie ou artisanat (0,5 %)', 'services': 'Prestations de services (1 %)',
              'ca': 'Chiffre d’affaires encaissé sur l’année (DH)', 'one': 'Dont ton plus gros client (DH)', 'year': 'Année',
              'y2026': '2026 (pour comparer)', 'y2027': '2027 (loi de finances 2027)'},
        'fine': 'Calcul de l’impôt seulement : sans la cotisation sociale (AMO) payée avec la déclaration, ni tes frais. La retenue par client ne concerne que les services.',
        'res': {'k': 'Impôt total sur l’année', 'eff': 'Soit, sur ton chiffre d’affaires :', 'ir': 'IR au taux du statut', 'ras': 'Retenue à la source par ton client',
                'keep': 'Il te reste avant cotisation et frais', 'cap': 'Attention : tu dépasses le plafond du statut ({c}). Si tu le dépasses deux années de suite, tu sors du régime.',
                'draft': 'Calcul 2027 selon la loi de finances 2027, applicable aux paiements à partir du 1er janvier 2027.', 'perq': 'À déclarer par trimestre : environ {q} d’IR'},
        'rates_h': 'Taux et plafonds en 2027 (inchangés depuis 2026)',
        'rates_head': ['Activité', 'Plafond annuel encaissé', 'Impôt sur le CA'],
        'rates': [('Commerce, industrie, artisanat', 'trade'), ('Prestations de services', 'services')],
        'rule_h': 'La règle des 100 000 DH par client',
        'rule': ['Elle vise les prestations de services : si un même client te verse plus de 100 000 DH dans l’année, la part qui dépasse est soumise à une retenue à la source de 20 %, prélevée par ce client (en 2026 : 30 % au-delà de 80 000 DH).',
                 'Cette retenue est libératoire : tu ne paies pas le 1 % en plus sur cette part.',
                 'Le but est d’empêcher le salariat déguisé, quand un employeur paie un salarié comme auto-entrepreneur.'],
        'one_h': 'Exemple : tout ton chiffre d’affaires vient d’un seul client',
        'one_head': ['CA annuel (un client)', 'Impôt 2027', 'Taux 2027', 'Impôt 2026', 'Taux 2026'],
        'one_note': 'Prestations de services. En 2027 : 1 % jusqu’à 100 000 DH, 20 % au-delà. En 2026 : 1 % jusqu’à 80 000 DH, 30 % au-delà.',
        'y27_h': 'Ce qu’a changé la loi de finances 2027',
        'y27': 'La loi de finances 2027 a relevé le seuil par client de 80 000 à 100 000 DH et ramené la retenue de 30 % à 20 %. La nouvelle règle s’applique aux paiements faits depuis le 1er janvier 2027 ; ceux de 2026 restent soumis à la règle de 2026.',
        'social_h': 'Couverture sociale',
        'social': 'L’auto-entrepreneur doit être affilié à la CNSS (loi 98-15) pour l’assurance maladie obligatoire. La cotisation est un montant forfaitaire payé en même temps que l’impôt, selon la tranche de ton impôt annuel ; elle s’affiche sur ta déclaration. Le simulateur ne l’inclut pas.',
        'decl_h': 'Déclarer et payer',
        'decl': ['Tu déclares ton chiffre d’affaires encaissé chaque mois ou chaque trimestre sur ae.gov.ma, même s’il est nul.',
                 'Trimestres : janvier-mars avant fin avril, avril-juin avant fin juillet, juillet-septembre avant fin octobre, octobre-décembre avant fin janvier.',
                 'Pas de TVA à facturer ni de comptabilité complète : un registre des recettes et des achats suffit.',
                 'Certaines professions sont exclues du statut par décret, notamment des professions libérales réglementées.'],
        'faq': [('Combien paie un auto-entrepreneur au Maroc ?', '0,5 % du chiffre d’affaires encaissé pour le commerce, l’industrie et l’artisanat, et 1 % pour les services. Avec 150 000 DH de services, l’impôt est de 1 500 DH par an, si aucun client ne dépasse 100 000 DH.'),
                ('Que se passe-t-il au-delà de 100 000 DH avec un même client ?', 'Depuis 2027, la part au-dessus de 100 000 DH est soumise à une retenue à la source de 20 % faite par le client. Avec 120 000 DH d’un seul client, l’impôt passe à 5 000 DH au lieu de 1 200 DH (il était de 12 800 DH en 2026, avec 30 % au-delà de 80 000 DH).'),
                ('Peut-on être salarié et auto-entrepreneur ?', 'Oui. Ton salaire reste imposé normalement par ton employeur, et ton activité d’auto-entrepreneur est imposée à part, au taux du statut.'),
                ('Quelle était la règle en 2026 ?', 'En 2026, le seuil était de 80 000 DH par client et la retenue de 30 %. La loi de finances 2027 a porté le seuil à 100 000 DH et la retenue à 20 %, pour les paiements faits depuis le 1er janvier 2027.')],
        'src': ['Code général des impôts 2026, articles 42 bis, 42 ter et 73-III : taux de 0,5 % et 1 % du chiffre d’affaires encaissé, plafonds de 500 000 et 200 000 DH.',
                'Loi de finances 2023, CGI article 73-II-G-8° : retenue à la source de 30 % sur la part du CA annuel avec un même client qui dépasse 80 000 DH.',
                'Loi de finances n° 60-26 pour 2027 (Bulletin officiel n° 7568 bis du 11 décembre 2026) : seuil par client porté à 100 000 DH, retenue de 20 %, pour les paiements à partir du 1er janvier 2027.',
                'Loi n° 98-15 : assurance maladie obligatoire des travailleurs non salariés, dont les auto-entrepreneurs.'],
    },
    'en': {
        'title': 'Auto-entrepreneur in Morocco 2027: tax, caps and the MAD 100,000 rule | MITHQAL',
        'desc': 'What an auto-entrepreneur pays in Morocco: 0.5% or 1% of turnover, MAD 200,000 and 500,000 caps, 20% withholding above MAD 100,000 per client since 2027 (30% above MAD 80,000 in 2026).',
        'h1': 'Auto-entrepreneur in Morocco: what you really pay in 2027',
        'lede': 'The auto-entrepreneur status taxes your turnover at 0.5% or 1%. But if a single client pays you more than MAD 100,000 in a year, the part above is taxed at 20% (2027 Finance Law rule). Simulate your tax.',
        'f': {'kind': 'Activity', 'trade': 'Trade, industry or crafts (0.5%)', 'services': 'Services (1%)',
              'ca': 'Turnover collected over the year (MAD)', 'one': 'Of which your biggest client (MAD)', 'year': 'Year',
              'y2026': '2026 (for comparison)', 'y2027': '2027 (2027 Finance Law)'},
        'fine': 'Tax only: without the social contribution (AMO) paid with the return, or your costs. The per-client withholding only applies to services.',
        'res': {'k': 'Total tax for the year', 'eff': 'That is, on your turnover:', 'ir': 'Tax at the status rate', 'ras': 'Withholding by your client',
                'keep': 'Left before contribution and costs', 'cap': 'Warning: you exceed the status cap ({c}). Exceeding it two years in a row takes you out of the regime.',
                'draft': '2027 figure under the 2027 Finance Law, for payments from 1 January 2027.', 'perq': 'To declare each quarter: about {q} of tax'},
        'rates_h': 'Rates and caps in 2027 (unchanged since 2026)',
        'rates_head': ['Activity', 'Annual cap collected', 'Tax on turnover'],
        'rates': [('Trade, industry, crafts', 'trade'), ('Services', 'services')],
        'rule_h': 'The MAD 100,000 per client rule',
        'rule': ['It targets services: if one client pays you more than MAD 100,000 in a year, the excess bears a 20% withholding tax deducted by that client (in 2026: 30% above MAD 80,000).',
                 'This withholding is final: you do not pay the 1% on top for that part.',
                 'The aim is to stop disguised employment, where an employer pays a worker as an auto-entrepreneur.'],
        'one_h': 'Example: all your turnover comes from one client',
        'one_head': ['Annual turnover (one client)', 'Tax 2027', 'Rate 2027', 'Tax 2026', 'Rate 2026'],
        'one_note': 'Services. In 2027: 1% up to MAD 100,000, 20% above. In 2026: 1% up to MAD 80,000, 30% above.',
        'y27_h': 'What the 2027 Finance Law changed',
        'y27': 'The 2027 Finance Law raised the per-client threshold from MAD 80,000 to 100,000 and cut the withholding from 30% to 20%. The new rule applies to payments made since 1 January 2027; 2026 payments keep the 2026 rule.',
        'social_h': 'Social cover',
        'social': 'Auto-entrepreneurs must be registered with CNSS (Law 98-15) for compulsory health insurance. The contribution is a flat amount paid together with the tax, by bracket of your annual tax; it is shown on your return. The simulator does not include it.',
        'decl_h': 'Filing and paying',
        'decl': ['You declare your collected turnover every month or every quarter on ae.gov.ma, even when it is zero.',
                 'Quarters: January-March by end of April, April-June by end of July, July-September by end of October, October-December by end of January.',
                 'No VAT to charge and no full bookkeeping: a register of receipts and purchases is enough.',
                 'Some occupations are excluded from the status by decree, including regulated liberal professions.'],
        'faq': [('How much does an auto-entrepreneur pay in Morocco?', '0.5% of turnover collected for trade, industry and crafts, and 1% for services. With MAD 150,000 of services, the tax is MAD 1,500 a year, as long as no client exceeds MAD 100,000.'),
                ('What happens above MAD 100,000 with one client?', 'Since 2027, the part above MAD 100,000 bears a 20% withholding tax deducted by the client. With MAD 120,000 from one client, tax rises to MAD 5,000 instead of MAD 1,200 (it was MAD 12,800 in 2026, with 30% above MAD 80,000).'),
                ('Can you be an employee and an auto-entrepreneur?', 'Yes. Your salary is still taxed normally by your employer, and your auto-entrepreneur activity is taxed separately at the status rate.'),
                ('What was the rule in 2026?', 'In 2026 the threshold was MAD 80,000 per client and the withholding 30%. The 2027 Finance Law set a MAD 100,000 threshold and a 20% withholding, for payments made since 1 January 2027.')],
        'src': ['2026 General Tax Code, Articles 42 bis, 42 ter and 73-III: 0.5% and 1% of turnover collected, caps of MAD 500,000 and 200,000.',
                '2023 Finance Law, General Tax Code Article 73-II-G-8°: 30% withholding on the part of annual turnover with one client above MAD 80,000.',
                'Finance Law no. 60-26 for 2027 (Official Bulletin no. 7568 bis of 11 December 2026): per-client threshold raised to MAD 100,000, 20% withholding, for payments from 1 January 2027.',
                'Law no. 98-15: compulsory health insurance for self-employed workers, including auto-entrepreneurs.'],
    },
    'ar': {
        'title': 'المقاول الذاتي في المغرب 2027: الضريبة والسقف وقاعدة 100.000 درهم | MITHQAL',
        'desc': 'كم يؤدي المقاول الذاتي في المغرب: 0,5٪ أو 1٪ من رقم المعاملات، سقف 200.000 و500.000 درهم، اقتطاع 20٪ فوق 100.000 درهم لكل زبون منذ 2027 (30٪ فوق 80.000 درهم في 2026).',
        'h1': 'المقاول الذاتي في المغرب: كم تؤدي فعلًا سنة 2027',
        'lede': 'نظام المقاول الذاتي يفرض على رقم معاملاتك 0,5٪ أو 1٪. لكن إذا أدى لك زبون واحد أكثر من 100.000 درهم في السنة، يخضع ما فوقها لـ20٪ (قاعدة قانون المالية 2027). احسب ضريبتك.',
        'f': {'kind': 'النشاط', 'trade': 'تجارة أو صناعة أو صناعة تقليدية (0,5٪)', 'services': 'تقديم الخدمات (1٪)',
              'ca': 'رقم المعاملات المحصل في السنة (درهم)', 'one': 'منه أكبر زبون لديك (درهم)', 'year': 'السنة',
              'y2026': '2026 (للمقارنة)', 'y2027': '2027 (قانون المالية 2027)'},
        'fine': 'حساب الضريبة فقط: دون الاشتراك الاجتماعي (التأمين عن المرض) المؤدى مع التصريح، ولا مصاريفك. الاقتطاع حسب الزبون يخص الخدمات فقط.',
        'res': {'k': 'مجموع الضريبة في السنة', 'eff': 'أي من رقم معاملاتك:', 'ir': 'الضريبة بسعر النظام', 'ras': 'الاقتطاع من المنبع من طرف زبونك',
                'keep': 'ما يبقى لك قبل الاشتراك والمصاريف', 'cap': 'انتبه: تتجاوز سقف النظام ({c}). إذا تجاوزته سنتين متتاليتين تخرج من النظام.',
                'draft': 'حساب 2027 حسب قانون المالية 2027، للأداءات ابتداء من فاتح يناير 2027.', 'perq': 'للتصريح كل ثلاثة أشهر: حوالي {q} من الضريبة'},
        'rates_h': 'الأسعار والسقف سنة 2027 (دون تغيير منذ 2026)',
        'rates_head': ['النشاط', 'السقف السنوي المحصل', 'الضريبة على رقم المعاملات'],
        'rates': [('التجارة والصناعة والصناعة التقليدية', 'trade'), ('تقديم الخدمات', 'services')],
        'rule_h': 'قاعدة 100.000 درهم لكل زبون',
        'rule': ['تخص تقديم الخدمات: إذا أدى لك نفس الزبون أكثر من 100.000 درهم في السنة، يخضع الجزء الزائد لاقتطاع من المنبع بنسبة 20٪ يقوم به هذا الزبون (في 2026: ‏30٪ فوق 80.000 درهم).',
                 'هذا الاقتطاع إبرائي: لا تؤدي 1٪ إضافية على هذا الجزء.',
                 'الهدف منع الأجرة المقنّعة، حين يؤدي مشغّل لأجير على أنه مقاول ذاتي.'],
        'one_h': 'مثال: كل رقم معاملاتك من زبون واحد',
        'one_head': ['رقم المعاملات السنوي (زبون واحد)', 'الضريبة 2027', 'المعدل 2027', 'الضريبة 2026', 'المعدل 2026'],
        'one_note': 'تقديم الخدمات. في 2027: ‏1٪ إلى غاية 100.000 درهم، و20٪ فوقها. سنة 2026: ‏1٪ إلى غاية 80.000 درهم، و30٪ فوقها.',
        'y27_h': 'ما غيّره قانون المالية 2027',
        'y27': 'رفع قانون المالية 2027 العتبة لكل زبون من 80.000 إلى 100.000 درهم وخفض الاقتطاع من 30٪ إلى 20٪. وتطبق القاعدة الجديدة على الأداءات منذ فاتح يناير 2027، أما أداءات 2026 فتبقى خاضعة لقاعدة 2026.',
        'social_h': 'التغطية الاجتماعية',
        'social': 'يجب على المقاول الذاتي الانخراط في الضمان الاجتماعي (القانون 98-15) من أجل التأمين الإجباري عن المرض. الاشتراك مبلغ جزافي يؤدى مع الضريبة، حسب شريحة ضريبتك السنوية، ويظهر في تصريحك. المحاكي لا يحتسبه.',
        'decl_h': 'التصريح والأداء',
        'decl': ['تصرح برقم معاملاتك المحصل كل شهر أو كل ثلاثة أشهر على ae.gov.ma، حتى لو كان صفرًا.',
                 'الفصول: يناير-مارس قبل نهاية أبريل، أبريل-يونيو قبل نهاية يوليوز، يوليوز-شتنبر قبل نهاية أكتوبر، أكتوبر-دجنبر قبل نهاية يناير.',
                 'لا ضريبة على القيمة المضافة ولا محاسبة كاملة: يكفي سجل للمداخيل والمشتريات.',
                 'بعض المهن مستثناة من النظام بمرسوم، منها مهن حرة منظمة.'],
        'faq': [('كم يؤدي المقاول الذاتي في المغرب؟', '0,5٪ من رقم المعاملات المحصل للتجارة والصناعة والصناعة التقليدية، و1٪ للخدمات. بـ150.000 درهم من الخدمات، تكون الضريبة 1.500 درهم في السنة، ما دام لم يتجاوز أي زبون 100.000 درهم.'),
                ('ماذا يحدث فوق 100.000 درهم مع نفس الزبون؟', 'منذ 2027، الجزء الذي يفوق 100.000 درهم يخضع لاقتطاع من المنبع بنسبة 20٪ يقوم به الزبون. بـ120.000 درهم من زبون واحد، ترتفع الضريبة إلى 5.000 درهم بدل 1.200 درهم (وكانت 12.800 درهم في 2026، بنسبة 30٪ فوق 80.000 درهم).'),
                ('هل يمكن أن أكون أجيرًا ومقاولًا ذاتيًا؟', 'نعم. يبقى أجرك خاضعًا للضريبة بشكل عادي عن طريق مشغّلك، ويُفرض على نشاطك كمقاول ذاتي بشكل منفصل بسعر النظام.'),
                ('ما كانت القاعدة في 2026؟', 'في 2026 كانت العتبة 80.000 درهم لكل زبون والاقتطاع 30٪. ورفع قانون المالية 2027 العتبة إلى 100.000 درهم وحدد الاقتطاع في 20٪، للأداءات منذ فاتح يناير 2027.')],
        'src': ['المدونة العامة للضرائب 2026، المواد 42 مكررة و42 مكررة مرتين و73-III: ‏0,5٪ و1٪ من رقم المعاملات المحصل، وسقف 500.000 و200.000 درهم.',
                'قانون المالية 2023، المادة 73-II-G-8° من المدونة العامة للضرائب: اقتطاع من المنبع بنسبة 30٪ على الجزء من رقم المعاملات السنوي مع نفس الزبون الذي يفوق 80.000 درهم.',
                'قانون المالية رقم 60.26 للسنة المالية 2027 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026): رفع العتبة لكل زبون إلى 100.000 درهم واقتطاع 20٪، للأداءات ابتداء من فاتح يناير 2027.',
                'القانون رقم 98-15: التأمين الإجباري عن المرض للعمال غير الأجراء، ومنهم المقاولون الذاتيون.'],
    },
}


def page_ae(l):
    t, f = A_T[l], A_T[l]['f']
    rules = A['rules']['2027']['activities']
    rates = [[E(name), n(rules[k]['cap'], l), rp(rules[k]['rate'], l)] for name, k in t['rates']]
    one = [[n(x['ca'], l), money(x['y27']['total'], l, False), pct(x['y27']['eff'], l), money(x['y26']['total'], l, False), pct(x['y26']['eff'], l)] for x in A['oneClient']]
    fields = (select('a-k', f['kind'], [('services', f['services']), ('trade', f['trade'])]) + num_field('a-ca', f['ca'], 120000, 1000) +
              num_field('a-c', f['one'], 120000, 1000) + select('a-y', f['year'], [('2027', f['y2027']), ('2026', f['y2026'])]))
    main = (hero(t['h1'], t['lede']) + calc_box('aec', fields, t['fine'], l, 'autoentrepreneur') +
            f'<section class="sec paper"><div class="wrap prose">'
            f'<h2>{E(t["rates_h"])}</h2>{G.table([t["rates_head"][0], t["rates_head"][1] + f" ({CUR[l]})", t["rates_head"][2]], rates)}'
            f'<h2>{E(t["rule_h"])}</h2>{lst(t["rule"])}'
            f'<h2>{E(t["one_h"])}</h2>{G.table([h + (f" ({CUR[l]})" if i in (0, 1, 3) else "") for i, h in enumerate(t["one_head"])], one)}<p class="fine">{E(t["one_note"])}</p>'
            f'<h2>{E(t["y27_h"])}</h2><p>{E(t["y27"])}</p>'
            f'<h2>{E(t["social_h"])}</h2><p>{E(t["social"])}</p>'
            f'<h2>{E(t["decl_h"])}</h2>{lst(t["decl"])}'
            f'<h2>FAQ</h2>{G.faq_html(t["faq"])}<h2>{E(SRC_H[l])}</h2>{G.src_list(t["src"])}</div></section>\n' + G.related(l, 'ae'))
    url = f'https://mithqal.ma/{l}{AE}'
    write(l, AE, t['title'], t['desc'], main, [G.app_ld(t['h1'], url, l), G.faq_ld(t['faq'])], SCRIPTS, {'ae': t['res']})


# ================================================================== integration
def patch_sitemap():
    s = G.rd('sitemap.xml')
    for p in (SEN, IRP, AE):
        for l in LANGS:
            u = f'https://mithqal.ma/{l}{p}'
            if f'<loc>{u}</loc>' not in s:
                s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>')
    G.wr('sitemap.xml', s)


if __name__ == '__main__':
    for l in LANGS:
        page_seniority(l)
        page_ir(l)
        page_ae(l)
    patch_sitemap()
    print('ok', len(LANGS) * 3, 'pages')
