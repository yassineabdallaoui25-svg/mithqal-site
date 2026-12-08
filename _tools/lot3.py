# -*- coding: utf-8 -*-
"""Content lot 3 (08/12/2026): family allowances, paid leave, CNSS retirement, end of contract, direct social aid, in fr/en/ar.
Idempotent. Run after any rule change:

    node _tools/grow_numbers.js > /tmp/mq_numbers.json
    node _tools/lot3_numbers.js > /tmp/mq_lot3.json
    python3 _tools/lot3.py /tmp/mq_numbers.json /tmp/mq_lot3.json
    then reads.py, og.py and build_search.py, in that order.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
_argv = sys.argv
sys.argv = [_argv[0], _argv[1]]
import grow as G  # noqa: E402
sys.argv = _argv
from grow_text import LANGS  # noqa: E402

D = json.load(open(sys.argv[2]))
E, money, pct, CUR, LOCALE = G.E, G.money, G.pct, G.CUR, G.LOCALE
TODAY = '2026-12-08'
AF, LV, RT, EC, AS = '/family-allowances/', '/paid-leave/', '/cnss-retirement/', '/end-of-contract/', '/direct-social-aid/'
SRC_H = {'fr': 'Sources', 'en': 'Sources', 'ar': 'المصادر'}


def m(x, l):
    return money(x, l)


def n(x, l):
    return re.sub(r'[.,]00$', '', money(x, l, False))


def nb(s):
    return re.sub(r' ([:?!%])', ' \\1', s)


def lst(items, tag='ul'):
    return f'<{tag}>' + ''.join(f'<li>{E(x)}</li>' for x in items) + f'</{tag}>'


def hero(h1, lede):
    return f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{E(nb(h1))}</h1><p class="lede">{E(nb(lede))}</p></div></section>\n'


def calc_box(id_, fields, fine, l, where):
    return (f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="calc" id="{id_}">'
            f'<form class="form card" onsubmit="return false">{fields}<p class="fine" style="margin:0">{E(fine)}</p></form>'
            f'<div class="res" id="result" aria-live="polite"></div></div>{G.share_box(l, where)}</div></section>\n')


def num_field(id_, label, value, step=1, mx=None):
    return f'<label class="fld"><span>{E(label)}</span><input id="{id_}" type="number" inputmode="decimal" min="0"{f" max={mx}" if mx else ""} step="{step}" value="{value}"></label>'


def select(id_, label, opts):
    o = ''.join(f'<option value="{v}"{" selected" if i == 0 else ""}>{E(t)}</option>' for i, (v, t) in enumerate(opts))
    return f'<label class="fld"><span>{E(label)}</span><select id="{id_}">{o}</select></label>'


def article_ld(l, path, headline):
    return {'@context': 'https://schema.org', '@type': 'Article', 'headline': headline, 'inLanguage': l, 'dateModified': TODAY,
            'author': {'@type': 'Organization', 'name': 'MITHQAL'}, 'publisher': {'@type': 'Organization', 'name': 'MITHQAL'},
            'mainEntityOfPage': f'https://mithqal.ma/{l}{path}'}


def body(*parts):
    return '<section class="sec paper"><div class="wrap prose">' + ''.join(parts) + '</div></section>\n'


def h2(x):
    return f'<h2>{E(x)}</h2>'


def p(x):
    return f'<p>{E(x)}</p>'


def fine(x):
    return f'<p class="fine">{E(x)}</p>'


def tail(l, t, key):
    return h2('FAQ') + G.faq_html(t['faq']) + h2(SRC_H[l]) + G.src_list(t['src'])


def write(l, path, t, main, ld, scripts, i18n_t):
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': i18n_t}
    G.wr(f'{l}{path}index.html', G.build(l, path, t['title'], t['desc'], main, ld, scripts, i18n))


ENG = ['engine/rules.js', 'engine/payroll.js', 'grow.js']
SCRIPTS = ENG + ['lot3.js']
SCRIPTS_END = ['engine/rules.js', 'engine/payroll.js', 'engine/jobloss.js', 'engine/work.js', 'grow.js', 'lot3.js']

# ================================================================== 1. family allowances
A = D['af']
T_AF = {
    'fr': {
        'title': 'Allocations familiales CNSS 2026 : 300 DH et 100 DH par enfant | MITHQAL',
        'desc': 'Montant des allocations familiales CNSS en 2026 : 300 DH par mois pour les 3 premiers enfants, 100 DH du 4e au 6e. Conditions, âges, démarche et calculateur.',
        'h1': 'Allocations familiales CNSS 2026 : combien tu touches par enfant',
        'lede': 'La CNSS verse 300 DH par mois pour chacun de tes 3 premiers enfants et 100 DH pour les 4e, 5e et 6e. Beaucoup de sites parlent encore de 36 DH : ce montant a été relevé en 2025, avec effet rétroactif.',
        'f': {'kids': 'Nombre d’enfants à charge', 'gross': 'Ton salaire brut mensuel (DH)'},
        'fine': 'Tu dois avoir au moins 108 jours déclarés à la CNSS sur 6 mois, et un salaire d’au moins 60 % du SMIG. Enfants de moins de 12 ans, 18 ans s’ils sont apprentis, 21 ans s’ils étudient.',
        'res': {'k': 'Allocations par mois', 'y': 'Par an :', 'r13': 'Enfants 1 à 3 (300 DH chacun)', 'r46': 'Enfants 4 à 6 (100 DH chacun)', 'over': 'Au-delà du 6e enfant, aucune allocation n’est versée.',
                'low': 'Attention : avec moins de {s} de salaire (60 % du SMIG), tu n’as pas droit aux allocations.'},
        'tbl_h': 'Le barème 2026', 'tbl_head': ['Enfants à charge', 'Par mois', 'Par an'],
        'cond_h': 'Les conditions', 'cond': ['Être salarié du secteur privé, déclaré à la CNSS et résidant au Maroc.', 'Avoir 108 jours de cotisation sur les 6 derniers mois.',
                                             'Toucher au moins 60 % du SMIG, soit {s} par mois en 2026.', 'L’enfant doit avoir moins de 12 ans, ou moins de 18 ans s’il est apprenti, ou moins de 21 ans s’il poursuit ses études. Pas de limite d’âge pour un enfant handicapé dont le handicap est apparu avant 21 ans.'],
        'how_h': 'Comment faire la demande', 'how': ['Déclare d’abord chaque enfant à la CNSS.', 'Fais la demande en ligne sur Taawidaty (taawidaty.cnss.ma), depuis ton espace ma CNSS, ou en agence.',
                                                     'En cas de retard, la CNSS ne paie que les 6 derniers mois.'],
        'news_h': 'Ce qui a changé', 'news': 'Le décret n° 2.23.715, adopté le 23 octobre 2025, a porté l’allocation des 4e, 5e et 6e enfants de 36 à 100 DH par mois, avec effet au 1er janvier 2023. Les rappels ont été versés en une fois.',
        'asd_h': 'Et l’aide sociale directe ?', 'asd': 'Les deux ne se cumulent pas : l’aide sociale directe vise les familles qui ne touchent pas d’allocations familiales. Si tu es salarié déclaré, ce sont les allocations CNSS qui s’appliquent.', 'asd_a': 'Voir l’aide sociale directe',
        'faq': [('Combien la CNSS paie-t-elle par enfant en 2026 ?', '300 DH par mois pour chacun des 3 premiers enfants et 100 DH pour les 4e, 5e et 6e, soit 1 200 DH au maximum pour 6 enfants.'),
                ('L’allocation du 4e enfant est-elle de 36 DH ?', 'Non, plus depuis le décret n° 2.23.715 adopté le 23 octobre 2025 : elle est de 100 DH par mois, avec effet rétroactif au 1er janvier 2023.'),
                ('Jusqu’à quel âge touche-t-on les allocations ?', 'Jusqu’à 12 ans en règle générale, 18 ans si l’enfant est apprenti, 21 ans s’il poursuit ses études, et sans limite pour un enfant handicapé avant 21 ans.'),
                ('Les allocations familiales sont-elles imposables ?', 'Non. Elles sont versées par la CNSS et ne sont soumises ni à l’IR ni aux cotisations sociales.')],
        'src': ['Décret n° 2.08.358 du 9 juillet 2008 fixant le montant des allocations familiales CNSS, modifié ; décret n° 2.23.715 adopté en Conseil de gouvernement le 23 octobre 2025 (100 DH pour les 4e à 6e enfants, effet au 1er janvier 2023).',
                'CNSS : conditions d’ouverture du droit (108 jours sur 6 mois, salaire d’au moins 60 % du SMIG) et limites d’âge. Vérifié le 8 décembre 2026.'],
    },
    'en': {
        'title': 'CNSS family allowances 2026: MAD 300 and MAD 100 per child | MITHQAL',
        'desc': 'CNSS family allowance amounts in 2026: MAD 300 a month for each of the first 3 children, MAD 100 for the 4th to 6th. Conditions, ages, how to claim and a calculator.',
        'h1': 'CNSS family allowances 2026: how much you get per child',
        'lede': 'CNSS pays MAD 300 a month for each of your first 3 children and MAD 100 for the 4th, 5th and 6th. Many sites still quote MAD 36: that amount was raised in 2025, retroactively.',
        'f': {'kids': 'Number of dependent children', 'gross': 'Your monthly gross salary (MAD)'},
        'fine': 'You need at least 108 days declared to CNSS over 6 months and a salary of at least 60% of the minimum wage. Children under 12, 18 if apprentices, 21 if students.',
        'res': {'k': 'Allowances a month', 'y': 'A year:', 'r13': 'Children 1 to 3 (MAD 300 each)', 'r46': 'Children 4 to 6 (MAD 100 each)', 'over': 'Nothing is paid beyond the 6th child.',
                'low': 'Warning: with a salary below {s} (60% of the minimum wage), you are not entitled to the allowances.'},
        'tbl_h': 'The 2026 scale', 'tbl_head': ['Dependent children', 'A month', 'A year'],
        'cond_h': 'Conditions', 'cond': ['Be a private-sector employee, declared to CNSS and living in Morocco.', 'Have 108 days of contributions over the last 6 months.',
                                         'Earn at least 60% of the minimum wage, i.e. {s} a month in 2026.', 'The child must be under 12, or under 18 if an apprentice, or under 21 if still studying. No age limit for a child disabled before 21.'],
        'how_h': 'How to claim', 'how': ['First declare each child to CNSS.', 'Apply online on Taawidaty (taawidaty.cnss.ma) from your ma CNSS account, or at a branch.', 'If you apply late, CNSS only pays the last 6 months.'],
        'news_h': 'What changed', 'news': 'Decree no. 2.23.715, adopted on 23 October 2025, raised the allowance for the 4th, 5th and 6th children from MAD 36 to MAD 100 a month, effective 1 January 2023. Arrears were paid in one go.',
        'asd_h': 'What about direct social aid?', 'asd': 'You cannot get both: direct social aid is for families who do not receive family allowances. If you are a declared employee, the CNSS allowances apply.', 'asd_a': 'See direct social aid',
        'faq': [('How much does CNSS pay per child in 2026?', 'MAD 300 a month for each of the first 3 children and MAD 100 for the 4th, 5th and 6th, i.e. MAD 1,200 at most for 6 children.'),
                ('Is the 4th child’s allowance MAD 36?', 'No, not since decree no. 2.23.715 adopted on 23 October 2025: it is MAD 100 a month, retroactive to 1 January 2023.'),
                ('Up to what age are allowances paid?', 'Up to 12 as a rule, 18 if the child is an apprentice, 21 if still studying, and with no limit for a child disabled before 21.'),
                ('Are family allowances taxable?', 'No. They are paid by CNSS and bear neither income tax nor social contributions.')],
        'src': ['Decree no. 2.08.358 of 9 July 2008 setting CNSS family allowances, as amended; decree no. 2.23.715 adopted by the Government Council on 23 October 2025 (MAD 100 for the 4th to 6th children, effective 1 January 2023).',
                'CNSS: entitlement conditions (108 days over 6 months, salary of at least 60% of the minimum wage) and age limits. Checked on 8 December 2026.'],
    },
    'ar': {
        'title': 'التعويضات العائلية CNSS ‏2026: ‏300 و100 درهم عن كل طفل | MITHQAL',
        'desc': 'مبلغ التعويضات العائلية للضمان الاجتماعي سنة 2026: ‏300 درهم شهريًا عن كل واحد من الأطفال الثلاثة الأوائل، و100 درهم من الرابع إلى السادس. الشروط والسن والطلب وحاسبة.',
        'h1': 'التعويضات العائلية CNSS ‏2026: كم تتقاضى عن كل طفل',
        'lede': 'يصرف الضمان الاجتماعي 300 درهم شهريًا عن كل واحد من أطفالك الثلاثة الأوائل، و100 درهم عن الرابع والخامس والسادس. ما زالت مواقع كثيرة تذكر 36 درهمًا: هذا المبلغ رُفع سنة 2025 بأثر رجعي.',
        'f': {'kids': 'عدد الأطفال المتكفل بهم', 'gross': 'أجرك الإجمالي الشهري (درهم)'},
        'fine': 'يجب أن يكون لديك 108 أيام مصرح بها في الضمان الاجتماعي خلال 6 أشهر، وأجر لا يقل عن 60٪ من الحد الأدنى للأجر. أطفال دون 12 سنة، و18 سنة للمتدرب، و21 سنة للمتمدرس.',
        'res': {'k': 'التعويضات في الشهر', 'y': 'في السنة:', 'r13': 'الأطفال من 1 إلى 3 (300 درهم لكل واحد)', 'r46': 'الأطفال من 4 إلى 6 (100 درهم لكل واحد)', 'over': 'لا يُصرف أي تعويض بعد الطفل السادس.',
                'low': 'انتبه: بأجر يقل عن {s} (60٪ من الحد الأدنى للأجر)، لا تستحق التعويضات.'},
        'tbl_h': 'جدول 2026', 'tbl_head': ['الأطفال المتكفل بهم', 'في الشهر', 'في السنة'],
        'cond_h': 'الشروط', 'cond': ['أن تكون أجيرًا في القطاع الخاص، مصرحًا بك في الضمان الاجتماعي ومقيمًا بالمغرب.', 'أن يكون لديك 108 أيام اشتراك خلال الأشهر الستة الأخيرة.',
                                    'أن تتقاضى على الأقل 60٪ من الحد الأدنى للأجر، أي {s} في الشهر سنة 2026.', 'أن يكون الطفل دون 12 سنة، أو دون 18 سنة إذا كان متدربًا، أو دون 21 سنة إذا كان يتابع دراسته. ولا حد للسن بالنسبة لطفل في وضعية إعاقة قبل 21 سنة.'],
        'how_h': 'كيف تقدم الطلب', 'how': ['صرّح أولًا بكل طفل لدى الضمان الاجتماعي.', 'قدّم الطلب عبر الإنترنت على منصة تعويضاتي (taawidaty.cnss.ma) من حسابك ma CNSS، أو في الوكالة.', 'في حالة التأخر، لا يصرف الضمان الاجتماعي إلا الأشهر الستة الأخيرة.'],
        'news_h': 'ما الذي تغيّر', 'news': 'المرسوم رقم 2.23.715، الذي صادق عليه مجلس الحكومة في 23 أكتوبر 2025، رفع التعويض عن الطفل الرابع والخامس والسادس من 36 إلى 100 درهم في الشهر، ابتداء من فاتح يناير 2023. وصُرفت المستحقات دفعة واحدة.',
        'asd_h': 'وماذا عن الدعم الاجتماعي المباشر؟', 'asd': 'لا يمكن الجمع بينهما: الدعم الاجتماعي المباشر موجه للأسر التي لا تستفيد من التعويضات العائلية. إذا كنت أجيرًا مصرحًا به، فالتعويضات العائلية هي التي تطبق.', 'asd_a': 'الدعم الاجتماعي المباشر',
        'faq': [('كم يصرف الضمان الاجتماعي عن كل طفل سنة 2026؟', '300 درهم في الشهر عن كل واحد من الأطفال الثلاثة الأوائل و100 درهم عن الرابع والخامس والسادس، أي 1.200 درهم على الأكثر عن 6 أطفال.'),
                ('هل التعويض عن الطفل الرابع 36 درهمًا؟', 'لا، لم يعد كذلك منذ المرسوم رقم 2.23.715 الذي صودق عليه في 23 أكتوبر 2025: أصبح 100 درهم في الشهر بأثر رجعي من فاتح يناير 2023.'),
                ('إلى أي سن تُصرف التعويضات؟', 'إلى 12 سنة كقاعدة عامة، و18 سنة إذا كان الطفل متدربًا، و21 سنة إذا كان يتابع دراسته، ودون حد للطفل في وضعية إعاقة قبل 21 سنة.'),
                ('هل تخضع التعويضات العائلية للضريبة؟', 'لا. يصرفها الضمان الاجتماعي ولا تخضع للضريبة على الدخل ولا للاشتراكات الاجتماعية.')],
        'src': ['المرسوم رقم 2.08.358 بتاريخ 9 يوليوز 2008 بتحديد مبلغ التعويضات العائلية، كما تم تعديله؛ المرسوم رقم 2.23.715 الذي صادق عليه مجلس الحكومة في 23 أكتوبر 2025 (100 درهم للأطفال من الرابع إلى السادس، ابتداء من فاتح يناير 2023).',
                'الضمان الاجتماعي: شروط الاستحقاق (108 أيام خلال 6 أشهر، أجر لا يقل عن 60٪ من الحد الأدنى) وحدود السن. تم التحقق في 8 دجنبر 2026.'],
    },
}


def page_af(l):
    t = T_AF[l]
    s = m(A['minSalary'], l)
    rows = [[str(x['n']), money(x['monthly'], l, False), money(x['yearly'], l, False)] for x in A['byChildren']]
    fields = num_field('af-n', t['f']['kids'], 2, 1, 12) + num_field('af-g', t['f']['gross'], 6000, 100)
    res = dict(t['res']); res['low'] = res['low'].format(s=s)
    main = (hero(t['h1'], t['lede']) + calc_box('afc', fields, t['fine'], l, 'familyallowances') +
            body(h2(t['tbl_h']), G.table([t['tbl_head'][0], t['tbl_head'][1] + f' ({CUR[l]})', t['tbl_head'][2] + f' ({CUR[l]})'], rows),
                 h2(t['cond_h']), lst([x.format(s=s) for x in t['cond']]), h2(t['how_h']), lst(t['how'], 'ol'),
                 h2(t['news_h']), p(t['news']), h2(t['asd_h']), f'<p>{E(t["asd"])} <a href="/{l}{AS}">{E(t["asd_a"])}</a>.</p>', tail(l, t, 'af'))
            + G.related(l, 'af'))
    write(l, AF, t, main, [G.app_ld(t['h1'], f'https://mithqal.ma/{l}{AF}', l), G.faq_ld(t['faq'])], SCRIPTS, {'af': res})


# ================================================================== 2. paid leave
V = D['leave']
T_LV = {
    'fr': {
        'title': 'Congé payé au Maroc 2026 : nombre de jours et indemnité | MITHQAL',
        'desc': 'Combien de jours de congé payé au Maroc : 1,5 jour par mois (18 jours par an), plus 1,5 jour par tranche de 5 ans d’ancienneté. Calcule tes jours et ce que valent tes jours non pris.',
        'h1': 'Congé payé au Maroc : tes jours et ce qu’ils valent',
        'lede': 'Le Code du travail t’accorde 1,5 jour ouvrable de congé par mois de travail, soit 18 jours par an, et plus avec l’ancienneté. Les jours non pris à ton départ doivent t’être payés.',
        'f': {'gross': 'Salaire brut mensuel (DH)', 'years': 'Ancienneté dans l’entreprise (années)', 'months': 'Mois travaillés depuis ton dernier congé', 'taken': 'Jours déjà pris'},
        'fine': 'Règle générale du Code du travail (2 jours par mois avant 18 ans). Valeur d’un jour = salaire mensuel ÷ 26 jours ouvrables. Ta convention collective peut prévoir mieux.',
        'res': {'k': 'Jours de congé acquis', 'year': 'Droit annuel avec ton ancienneté :', 'left': 'Jours restants', 'day': 'Valeur d’un jour', 'value': 'Valeur des jours restants', 'days': 'jours'},
        'tbl_h': 'Ton droit annuel selon l’ancienneté', 'tbl_head': ['Ancienneté', 'Jours ouvrables par an'], 'yrs': '{y} ans', 'y0': 'Moins de 5 ans',
        'tbl_note': 'On ajoute 1,5 jour par tranche complète de 5 ans de service, sans dépasser 30 jours ouvrables par an.',
        'rules_h': 'Les règles à connaître', 'rules': ['Le droit s’ouvre après 6 mois de service continu dans l’entreprise.', 'Un mois de travail correspond à 26 jours ouvrables ; tout mois commencé compte.',
                                                       'Les jours fériés et les absences pour maladie ne réduisent pas ton congé.', 'L’employeur fixe les dates après consultation, mais il ne peut pas remplacer ton congé par de l’argent tant que tu restes dans l’entreprise.'],
        'val_h': 'Ce que valent tes jours non pris (salaire de 8 000 DH)', 'val_head': ['Jours non pris', 'Indemnité brute'],
        'val_note': 'Un jour vaut {d} brut (8 000 ÷ 26). L’indemnité compensatrice est due à la fin du contrat, quelle qu’en soit la raison, même en cas de faute grave.',
        'end_l': 'Pour tout ton solde de tout compte (préavis, indemnité de licenciement) :', 'end_a': 'calcul de fin de contrat',
        'faq': [('Combien de jours de congé payé au Maroc ?', '1,5 jour ouvrable par mois de service, soit 18 jours par an. Après 5 ans, on ajoute 1,5 jour par tranche de 5 ans, dans la limite de 30 jours.'),
                ('Comment calculer l’indemnité de congé payé ?', 'Divise ton salaire mensuel par 26 jours ouvrables et multiplie par le nombre de jours. Avec 8 000 DH, 10 jours non pris valent {v10} brut.'),
                ('Les jours non pris sont-ils payés en cas de démission ?', 'Oui. L’indemnité compensatrice de congé est due quelle que soit la cause de la rupture : démission, licenciement, faute grave ou fin de CDD.'),
                ('Un salarié de moins de 18 ans a-t-il plus de congé ?', 'Oui : 2 jours ouvrables par mois de service, au lieu de 1,5.')],
        'src': ['Code du travail (loi n° 65-99), articles 231 à 255 : durée du congé annuel payé, majoration pour ancienneté, mois de 26 jours (art. 238), indemnité compensatrice (art. 251 et 254). Vérifié le 8 décembre 2026.'],
    },
    'en': {
        'title': 'Paid leave in Morocco 2026: number of days and pay | MITHQAL',
        'desc': 'How many days of paid leave in Morocco: 1.5 days a month (18 a year), plus 1.5 days per 5 years of service. Work out your days and what your untaken days are worth.',
        'h1': 'Paid leave in Morocco: your days and what they are worth',
        'lede': 'The Labour Code gives you 1.5 working days of leave per month worked, i.e. 18 days a year, and more with seniority. Days not taken when you leave must be paid.',
        'f': {'gross': 'Monthly gross salary (MAD)', 'years': 'Years with the employer', 'months': 'Months worked since your last leave', 'taken': 'Days already taken'},
        'fine': 'General Labour Code rule (2 days a month under 18). Value of a day = monthly salary ÷ 26 working days. Your collective agreement may give more.',
        'res': {'k': 'Leave days earned', 'year': 'Yearly entitlement with your seniority:', 'left': 'Days left', 'day': 'Value of one day', 'value': 'Value of the days left', 'days': 'days'},
        'tbl_h': 'Your yearly entitlement by seniority', 'tbl_head': ['Seniority', 'Working days a year'], 'yrs': '{y} years', 'y0': 'Under 5 years',
        'tbl_note': 'Add 1.5 days per full 5 years of service, up to 30 working days a year.',
        'rules_h': 'Rules to know', 'rules': ['The right opens after 6 months of continuous service.', 'A month of work counts as 26 working days; any month started counts.',
                                              'Public holidays and sick leave do not reduce your leave.', 'The employer sets the dates after consultation, but cannot replace your leave with money while you stay.'],
        'val_h': 'What your untaken days are worth (MAD 8,000 salary)', 'val_head': ['Days not taken', 'Gross amount'],
        'val_note': 'One day is worth {d} gross (8,000 ÷ 26). Pay in lieu of leave is due at the end of the contract, whatever the reason, even for serious misconduct.',
        'end_l': 'For your whole final settlement (notice, severance):', 'end_a': 'end-of-contract calculator',
        'faq': [('How many days of paid leave in Morocco?', '1.5 working days per month of service, i.e. 18 days a year. After 5 years, add 1.5 days per 5 years, up to 30 days.'),
                ('How do you calculate leave pay?', 'Divide your monthly salary by 26 working days and multiply by the number of days. On MAD 8,000, 10 untaken days are worth {v10} gross.'),
                ('Are untaken days paid if you resign?', 'Yes. Pay in lieu of leave is due whatever the reason for leaving: resignation, dismissal, serious misconduct or end of a fixed-term contract.'),
                ('Do employees under 18 get more leave?', 'Yes: 2 working days per month of service instead of 1.5.')],
        'src': ['Labour Code (Law no. 65-99), Articles 231 to 255: length of paid annual leave, seniority increase, 26-day month (art. 238), pay in lieu (art. 251 and 254). Checked on 8 December 2026.'],
    },
    'ar': {
        'title': 'العطلة السنوية المؤدى عنها في المغرب 2026: عدد الأيام والتعويض | MITHQAL',
        'desc': 'كم يوم عطلة مؤدى عنها في المغرب: يوم ونصف في الشهر (18 يومًا في السنة)، ويوم ونصف إضافي عن كل 5 سنوات أقدمية. احسب أيامك وقيمة الأيام غير المستفاد منها.',
        'h1': 'العطلة السنوية المؤدى عنها في المغرب: أيامك وقيمتها',
        'lede': 'تمنحك مدونة الشغل يومًا ونصف يوم عمل من العطلة عن كل شهر عمل، أي 18 يومًا في السنة، وأكثر مع الأقدمية. والأيام التي لم تستفد منها عند مغادرتك يجب أن تُؤدى لك.',
        'f': {'gross': 'الأجر الإجمالي الشهري (درهم)', 'years': 'الأقدمية في المقاولة (سنوات)', 'months': 'الأشهر المشتغلة منذ آخر عطلة', 'taken': 'الأيام المستفاد منها'},
        'fine': 'القاعدة العامة لمدونة الشغل (يومان في الشهر لمن هو دون 18 سنة). قيمة اليوم = الأجر الشهري ÷ 26 يوم عمل. قد تمنحك الاتفاقية الجماعية أكثر.',
        'res': {'k': 'أيام العطلة المكتسبة', 'year': 'حقك السنوي مع أقدميتك:', 'left': 'الأيام المتبقية', 'day': 'قيمة اليوم', 'value': 'قيمة الأيام المتبقية', 'days': 'يوم'},
        'tbl_h': 'حقك السنوي حسب الأقدمية', 'tbl_head': ['الأقدمية', 'أيام العمل في السنة'], 'yrs': '{y} سنة', 'y0': 'أقل من 5 سنوات',
        'tbl_note': 'يضاف يوم ونصف عن كل 5 سنوات كاملة من الخدمة، دون تجاوز 30 يوم عمل في السنة.',
        'rules_h': 'قواعد يجب معرفتها', 'rules': ['ينشأ الحق بعد 6 أشهر من الخدمة المتصلة في المقاولة.', 'شهر العمل يعادل 26 يوم عمل؛ وكل شهر بدأ يُحتسب.',
                                                 'أيام العطل الرسمية والغياب بسبب المرض لا تنقص من عطلتك.', 'يحدد المشغّل التواريخ بعد الاستشارة، لكنه لا يمكنه تعويض عطلتك بالمال ما دمت في المقاولة.'],
        'val_h': 'قيمة أيامك غير المستفاد منها (أجر 8.000 درهم)', 'val_head': ['الأيام غير المستفاد منها', 'التعويض الإجمالي'],
        'val_note': 'قيمة اليوم {d} إجمالي (8.000 ÷ 26). التعويض عن العطلة مستحق عند نهاية العقد مهما كان السبب، حتى في حالة الخطأ الجسيم.',
        'end_l': 'لحساب كل مستحقاتك عند المغادرة (الإخطار، تعويض الفصل):', 'end_a': 'حساب نهاية العقد',
        'faq': [('كم عدد أيام العطلة المؤدى عنها في المغرب؟', 'يوم ونصف يوم عمل عن كل شهر خدمة، أي 18 يومًا في السنة. بعد 5 سنوات يضاف يوم ونصف عن كل 5 سنوات، في حدود 30 يومًا.'),
                ('كيف يُحسب التعويض عن العطلة؟', 'اقسم أجرك الشهري على 26 يوم عمل واضربه في عدد الأيام. بأجر 8.000 درهم، تساوي 10 أيام غير مستفاد منها {v10} إجمالي.'),
                ('هل تُؤدى الأيام غير المستفاد منها في حالة الاستقالة؟', 'نعم. التعويض عن العطلة مستحق مهما كان سبب انتهاء العقد: استقالة أو فصل أو خطأ جسيم أو نهاية عقد محدد المدة.'),
                ('هل للأجير دون 18 سنة عطلة أطول؟', 'نعم: يومان من أيام العمل عن كل شهر خدمة بدل يوم ونصف.')],
        'src': ['مدونة الشغل (القانون رقم 65-99)، المواد 231 إلى 255: مدة العطلة السنوية المؤدى عنها، الزيادة حسب الأقدمية، الشهر بـ26 يومًا (المادة 238)، التعويض عن العطلة (المادتان 251 و254). تم التحقق في 8 دجنبر 2026.'],
    },
}


def page_lv(l):
    t = T_LV[l]
    v10 = next(x for x in V['value8000'] if x['days'] == 10)
    faq = [(q, a.format(v10=m(v10['amount'], l))) for q, a in t['faq']]
    rows = [[E(t['y0'] if x['years'] == 0 else t['yrs'].format(y=x['years'])), n(x['days'], l)] for x in V['bySeniority']]
    vrows = [[str(x['days']), money(x['amount'], l, False)] for x in V['value8000']]
    fields = num_field('lv-g', t['f']['gross'], 8000, 100) + num_field('lv-y', t['f']['years'], 3) + num_field('lv-m', t['f']['months'], 12, 1, 12) + num_field('lv-t', t['f']['taken'], 0, 0.5)
    main = (hero(t['h1'], t['lede']) + calc_box('lvc', fields, t['fine'], l, 'paidleave') +
            body(h2(t['tbl_h']), G.table(t['tbl_head'], rows), fine(t['tbl_note']), h2(t['rules_h']), lst(t['rules']),
                 h2(t['val_h']), G.table([t['val_head'][0], t['val_head'][1] + f' ({CUR[l]})'], vrows), fine(t['val_note'].format(d=m(V['daily8000'], l))),
                 f'<p>{E(t["end_l"])} <a href="/{l}{EC}">{E(t["end_a"])}</a>.</p>', h2('FAQ'), G.faq_html(faq), h2(SRC_H[l]), G.src_list(t['src']))
            + G.related(l, 'leave'))
    t2 = dict(t); t2['faq'] = faq
    write(l, LV, t2, main, [G.app_ld(t['h1'], f'https://mithqal.ma/{l}{LV}', l), G.faq_ld(faq)], SCRIPTS, {'lv': t['res']})


# ================================================================== 3. CNSS retirement (guide, links to the existing simulator)
PN = D['pension']
T_RT = {
    'fr': {
        'title': 'Retraite CNSS 2026 : conditions, calcul de la pension et réforme | MITHQAL',
        'desc': 'Retraite CNSS : départ à 60 ans, pension dès 1 320 jours, 50 % du salaire de référence à 3 240 jours et jusqu’à 70 %, plafond de 6 000 DH. Exemples calculés et point sur la réforme.',
        'h1': 'Retraite CNSS : conditions, calcul et ce que dit la réforme',
        'lede': 'À 60 ans, la CNSS te verse une pension si tu as au moins 1 320 jours déclarés. Son montant dépend de tes jours cotisés et de ton salaire moyen, plafonné à 6 000 DH. Voici comment elle se calcule.',
        'cta': 'Estimer ma pension', 'cta_t': 'Le simulateur calcule ta pension à partir de ton salaire moyen et de tes jours déclarés.',
        'cond_h': 'Les conditions pour toucher une pension', 'cond': ['Avoir 60 ans (55 ans pour les mineurs de fond avec 5 ans de travail au fond).', 'Avoir au moins 1 320 jours de cotisation. En dessous, la CNSS te rembourse tes cotisations au lieu de verser une pension.',
                                                                    'Cesser ton activité salariée.'],
        'calc_h': 'Comment se calcule la pension', 'calc': ['Salaire de référence : la moyenne de tes salaires déclarés sur les 96 derniers mois, plafonnée à 6 000 DH par mois.',
                                                           'Taux : 50 % pour 3 240 jours, plus 1 point par tranche de 216 jours au-delà, jusqu’à 70 %.', 'Entre 1 320 et 3 240 jours : taux = 50 % × jours ÷ 3 240.',
                                                           'Pension = salaire de référence × taux. Le maximum est donc de {mx} par mois.'],
        'ex_h': 'Exemples', 'ex_head': ['Salaire moyen', 'Années cotisées', 'Taux', 'Pension mensuelle'],
        'ex_note': 'Années complètes de 312 jours déclarés (26 par mois). Au-dessus de 6 000 DH, le salaire n’augmente plus la pension.',
        'min_h': 'La pension minimum', 'min': 'Pour les petites carrières, la pension ne peut pas descendre sous un minimum qui va de 600 DH (à partir de 1 320 jours) à 1 000 DH (à partir de 2 857 jours).',
        'ref_h': 'Où en est la réforme ?', 'ref': ['L’âge légal reste 60 ans à la CNSS. Aucun texte relevant cet âge n’a été adopté au 8 décembre 2026.',
                                                   'Le 3 décembre 2026, le Conseil de gouvernement a adopté le projet de loi n° 069.26 sur le régime de sécurité sociale : les pensions de survivants passeraient à 100 % de la pension du défunt à partir du 1er janvier 2027. Le texte doit encore être voté par le Parlement.',
                                                   'Depuis 2025, la pension est ouverte dès 1 320 jours au lieu de 3 240 (décret n° 2.25.265).'],
        'faq': [('À quel âge part-on à la retraite à la CNSS ?', 'À 60 ans. La réforme évoquée dans la presse, avec un âge de 63 ans, n’a pas été adoptée pour la CNSS au 8 décembre 2026.'),
                ('Combien de jours faut-il pour une pension CNSS ?', 'Au moins 1 320 jours depuis le décret n° 2.25.265. Il faut 3 240 jours pour avoir le taux de 50 %, et 7 560 jours pour le taux maximum de 70 %.'),
                ('Quelle est la pension CNSS maximum ?', '{mx} par mois : 70 % du plafond de 6 000 DH. Un salaire plus élevé ne donne pas une pension plus élevée.'),
                ('Que se passe-t-il avec moins de 1 320 jours ?', 'Tu n’as pas de pension : la CNSS te rembourse tes cotisations salariales et la part patronale.')],
        'src': ['CNSS : pension de vieillesse du régime général (60 ans, salaire de référence des 96 derniers mois plafonné à 6 000 DH, 50 % à 3 240 jours, +1 point par 216 jours, 70 % au maximum).',
                'Décret n° 2.25.265 (loi n° 02.24) : pension dès 1 320 jours et minimums de 600 à 1 000 DH, en vigueur depuis le 1er mai 2025.',
                'Conseil de gouvernement du 3 décembre 2026 : projet de loi n° 069.26 modifiant le dahir n° 1.72.184 relatif au régime de sécurité sociale (pensions de survivants). Vérifié le 8 décembre 2026.'],
    },
    'en': {
        'title': 'CNSS retirement 2026: conditions, pension calculation and reform | MITHQAL',
        'desc': 'CNSS retirement: at 60, pension from 1,320 days, 50% of the reference salary at 3,240 days and up to 70%, MAD 6,000 cap. Worked examples and where the reform stands.',
        'h1': 'CNSS retirement: conditions, calculation and the reform',
        'lede': 'At 60, CNSS pays you a pension if you have at least 1,320 declared days. The amount depends on your days and your average salary, capped at MAD 6,000. Here is how it is computed.',
        'cta': 'Estimate my pension', 'cta_t': 'The simulator computes your pension from your average salary and declared days.',
        'cond_h': 'Conditions for a pension', 'cond': ['Be 60 (55 for underground miners with 5 years underground).', 'Have at least 1,320 days of contributions. Below that, CNSS refunds your contributions instead of paying a pension.', 'Stop working as an employee.'],
        'calc_h': 'How the pension is calculated', 'calc': ['Reference salary: the average of your declared salaries over the last 96 months, capped at MAD 6,000 a month.',
                                                         'Rate: 50% for 3,240 days, plus 1 point per 216 days beyond, up to 70%.', 'Between 1,320 and 3,240 days: rate = 50% × days ÷ 3,240.',
                                                         'Pension = reference salary × rate. The maximum is therefore {mx} a month.'],
        'ex_h': 'Examples', 'ex_head': ['Average salary', 'Years contributed', 'Rate', 'Monthly pension'],
        'ex_note': 'Full years of 312 declared days (26 a month). Above MAD 6,000, a higher salary does not raise the pension.',
        'min_h': 'The minimum pension', 'min': 'For short careers, the pension cannot fall below a minimum ranging from MAD 600 (from 1,320 days) to MAD 1,000 (from 2,857 days).',
        'ref_h': 'Where the reform stands', 'ref': ['The CNSS legal age is still 60. No text raising it had been adopted as of 8 December 2026.',
                                                     'On 3 December 2026 the Government Council adopted bill no. 069.26 on the social security regime: survivors’ pensions would rise to 100% of the deceased’s pension from 1 January 2027. Parliament still has to pass it.',
                                                     'Since 2025, a pension is paid from 1,320 days instead of 3,240 (decree no. 2.25.265).'],
        'faq': [('At what age do you retire with CNSS?', 'At 60. The reform mentioned in the press, with an age of 63, had not been adopted for CNSS as of 8 December 2026.'),
                ('How many days do you need for a CNSS pension?', 'At least 1,320 days since decree no. 2.25.265. You need 3,240 days for the 50% rate and 7,560 days for the 70% maximum.'),
                ('What is the maximum CNSS pension?', '{mx} a month: 70% of the MAD 6,000 cap. A higher salary does not give a higher pension.'),
                ('What if you have fewer than 1,320 days?', 'You get no pension: CNSS refunds your employee contributions and the employer share.')],
        'src': ['CNSS: general-scheme old-age pension (age 60, reference salary of the last 96 months capped at MAD 6,000, 50% at 3,240 days, +1 point per 216 days, 70% maximum).',
                'Decree no. 2.25.265 (Law no. 02.24): pension from 1,320 days and minimums of MAD 600 to 1,000, in force since 1 May 2025.',
                'Government Council of 3 December 2026: bill no. 069.26 amending dahir no. 1.72.184 on the social security regime (survivors’ pensions). Checked on 8 December 2026.'],
    },
    'ar': {
        'title': 'التقاعد في الضمان الاجتماعي 2026: الشروط وحساب المعاش والإصلاح | MITHQAL',
        'desc': 'التقاعد في الضمان الاجتماعي: في سن 60، معاش ابتداء من 1.320 يومًا، و50٪ من الأجر المرجعي عند 3.240 يومًا حتى 70٪، بسقف 6.000 درهم. أمثلة محسوبة ووضعية الإصلاح.',
        'h1': 'التقاعد في الضمان الاجتماعي: الشروط والحساب وما يقوله الإصلاح',
        'lede': 'في سن 60، يصرف لك الضمان الاجتماعي معاشًا إذا كان لديك 1.320 يومًا مصرحًا بها على الأقل. ويرتبط مبلغه بأيامك وبمتوسط أجرك، في حدود سقف 6.000 درهم. إليك طريقة الحساب.',
        'cta': 'احسب معاشي', 'cta_t': 'يحسب المحاكي معاشك انطلاقًا من متوسط أجرك وأيامك المصرح بها.',
        'cond_h': 'شروط الاستفادة من المعاش', 'cond': ['بلوغ 60 سنة (55 سنة لعمال المناجم الباطنية مع 5 سنوات عمل في الباطن).', 'التوفر على 1.320 يوم اشتراك على الأقل. وتحت ذلك يُرجع لك الضمان الاجتماعي اشتراكاتك بدل صرف معاش.', 'التوقف عن النشاط الأجري.'],
        'calc_h': 'كيف يُحسب المعاش', 'calc': ['الأجر المرجعي: متوسط أجورك المصرح بها خلال 96 شهرًا الأخيرة، في حدود 6.000 درهم في الشهر.',
                                              'النسبة: 50٪ عند 3.240 يومًا، ونقطة إضافية عن كل 216 يومًا بعدها، حتى 70٪.', 'بين 1.320 و3.240 يومًا: النسبة = 50٪ × الأيام ÷ 3.240.',
                                              'المعاش = الأجر المرجعي × النسبة. والحد الأقصى إذن {mx} في الشهر.'],
        'ex_h': 'أمثلة', 'ex_head': ['متوسط الأجر', 'سنوات الاشتراك', 'النسبة', 'المعاش الشهري'],
        'ex_note': 'سنوات كاملة من 312 يومًا مصرحًا بها (26 في الشهر). فوق 6.000 درهم، لا يرفع الأجر الأعلى المعاش.',
        'min_h': 'الحد الأدنى للمعاش', 'min': 'بالنسبة للمسارات القصيرة، لا يمكن أن يقل المعاش عن حد أدنى يتراوح بين 600 درهم (ابتداء من 1.320 يومًا) و1.000 درهم (ابتداء من 2.857 يومًا).',
        'ref_h': 'أين وصل الإصلاح؟', 'ref': ['ما زالت السن القانونية 60 سنة في الضمان الاجتماعي. ولم يُعتمد أي نص يرفعها إلى غاية 8 دجنبر 2026.',
                                           'في 3 دجنبر 2026 صادق مجلس الحكومة على مشروع القانون رقم 069.26 المتعلق بنظام الضمان الاجتماعي: سترتفع معاشات المتوفى عنهم إلى 100٪ من معاش المتوفى ابتداء من فاتح يناير 2027. وما زال على البرلمان التصويت عليه.',
                                           'منذ 2025، يُصرف المعاش ابتداء من 1.320 يومًا بدل 3.240 (المرسوم رقم 2.25.265).'],
        'faq': [('في أي سن يتقاعد المنخرط في الضمان الاجتماعي؟', 'في سن 60. الإصلاح المتداول في الصحافة بسن 63 لم يُعتمد بالنسبة للضمان الاجتماعي إلى غاية 8 دجنبر 2026.'),
                ('كم يومًا يلزم للحصول على معاش الضمان الاجتماعي؟', '1.320 يومًا على الأقل منذ المرسوم رقم 2.25.265. ويلزم 3.240 يومًا لنسبة 50٪، و7.560 يومًا للنسبة القصوى 70٪.'),
                ('ما هو الحد الأقصى لمعاش الضمان الاجتماعي؟', '{mx} في الشهر: 70٪ من سقف 6.000 درهم. والأجر الأعلى لا يعطي معاشًا أعلى.'),
                ('ماذا يحدث بأقل من 1.320 يومًا؟', 'لا يُصرف معاش: يُرجع لك الضمان الاجتماعي اشتراكاتك وحصة المشغّل.')],
        'src': ['الضمان الاجتماعي: معاش الشيخوخة في النظام العام (60 سنة، أجر مرجعي لآخر 96 شهرًا بسقف 6.000 درهم، 50٪ عند 3.240 يومًا، +نقطة عن كل 216 يومًا، 70٪ كحد أقصى).',
                'المرسوم رقم 2.25.265 (القانون رقم 02.24): معاش ابتداء من 1.320 يومًا وحد أدنى من 600 إلى 1.000 درهم، ساري منذ فاتح ماي 2025.',
                'مجلس الحكومة بتاريخ 3 دجنبر 2026: مشروع القانون رقم 069.26 بتغيير الظهير رقم 1.72.184 المتعلق بنظام الضمان الاجتماعي (معاشات المتوفى عنهم). تم التحقق في 8 دجنبر 2026.'],
    },
}


def page_rt(l):
    t = T_RT[l]
    mx = m(PN['maxPension'], l)
    faq = [(q, a.format(mx=mx)) for q, a in t['faq']]
    rows = [[money(x['gross'], l, False), str(x['years']), pct(x['rate'] * 100, l), money(x['pension'], l, False)] for x in PN['examples']]
    cta = (f'<section class="sec tight" style="padding-top:0"><div class="wrap"><a class="check" href="/{l}/tools/cnss-pension/" data-track="cta" data-where="retirement">'
           f'<b class="ck-t">{E(t["cta"])}</b><span class="ck-p">{E(t["cta_t"])}</span><span class="btn">{E(t["cta"])}</span></a></div></section>\n')
    main = (hero(t['h1'], t['lede']) + cta +
            body(h2(t['cond_h']), lst(t['cond']), h2(t['calc_h']), lst([x.format(mx=mx) for x in t['calc']], 'ol'),
                 h2(t['ex_h']), G.table([t['ex_head'][0] + f' ({CUR[l]})', t['ex_head'][1], t['ex_head'][2], t['ex_head'][3] + f' ({CUR[l]})'], rows), fine(t['ex_note']),
                 h2(t['min_h']), p(t['min']), h2(t['ref_h']), lst(t['ref']), h2('FAQ'), G.faq_html(faq), h2(SRC_H[l]), G.src_list(t['src']))
            + G.related(l, 'pension'))
    t2 = dict(t); t2['faq'] = faq
    write(l, RT, t2, main, [article_ld(l, RT, t['h1']), G.faq_ld(faq)], ENG, {})


# ================================================================== 4. end of contract
EN = D['end']
T_EC = {
    'fr': {
        'title': 'Démission, licenciement, fin de CDD au Maroc : ce que tu touches | MITHQAL',
        'desc': 'Ce que tu touches en quittant ton emploi au Maroc : solde de tout compte, congés non pris, préavis, indemnité de licenciement et IPE de la CNSS, selon que tu démissionnes, es licencié ou finis un CDD.',
        'h1': 'Démission, licenciement ou fin de CDD : ce que tu touches vraiment',
        'lede': 'Selon la façon dont ton contrat se termine, tu peux partir avec un mois de salaire ou avec plusieurs. Choisis ta situation pour voir ton solde de tout compte, ligne par ligne.',
        'f': {'reason': 'Comment se termine ton contrat ?', 'dismissal': 'Licenciement (dont économique)', 'resignation': 'Démission', 'misconduct': 'Licenciement pour faute grave', 'cddEnd': 'Fin de CDD à son terme',
              'cat': 'Catégorie', 'employee': 'Employé ou ouvrier', 'cadre': 'Cadre', 'gross': 'Salaire brut mensuel (DH)', 'years': 'Ancienneté (années)', 'dw': 'Jours travaillés le dernier mois (sur 26)', 'lv': 'Jours de congé non pris'},
        'fine': 'Licenciement : on suppose que le préavis n’est pas travaillé, donc payé. Les dommages-intérêts pour licenciement abusif ne sont pas comptés : ils dépendent du tribunal.',
        'res': {'k': 'Ton solde de tout compte (brut)', 'salary': 'Salaire des jours travaillés', 'leave': 'Indemnité de congés non pris', 'notice': 'Indemnité de préavis ({d} jours)',
                'severance': 'Indemnité légale de licenciement', 'ipe': 'IPE possible de la CNSS : {m} par mois pendant 6 mois, si tu as 780 jours déclarés sur 3 ans dont 260 sur la dernière année.',
                'noipe': 'Pas d’IPE : elle est réservée à la perte involontaire d’emploi.', 'owed': 'Si tu ne fais pas ton préavis de {d} jours, c’est toi qui dois l’indemnité à l’employeur.',
                'cdd': 'Pas d’indemnité de fin de CDD au Maroc. Si l’employeur rompt le CDD avant son terme sans faute grave, il te doit les salaires jusqu’au terme.'},
        'cmp_h': 'Ce que chaque situation te donne', 'cmp_head': ['', 'Licenciement', 'Démission', 'Faute grave', 'Fin de CDD'],
        'cmp_rows': [('Salaire et congés non pris', ['Oui', 'Oui', 'Oui', 'Oui']), ('Préavis', ['Payé par l’employeur s’il n’est pas travaillé', 'Tu dois le faire', 'Non', 'Non']),
                     ('Indemnité de licenciement', ['Oui, après 6 mois', 'Non', 'Non', 'Non']), ('IPE de la CNSS', ['Oui, sous conditions', 'Non', 'Non', 'Oui, sous conditions'])],
        'ex_h': 'Exemple : 8 000 DH brut, 6 ans d’ancienneté, employé', 'ex_head': ['Situation', 'Solde de tout compte', 'IPE sur 6 mois (si droits)'],
        'ex_note': '12 jours travaillés le dernier mois et 10 jours de congé non pris. Licenciement avec préavis non travaillé (2 mois). IPE plafonnée au SMIG : {smig} par mois.',
        'notice_h': 'Durée du préavis (CDI)', 'notice_head': ['Ancienneté', 'Employé, ouvrier', 'Cadre'], 'n_rows': ['Moins d’un an', 'De 1 à 5 ans', 'Plus de 5 ans'],
        'notice_val': ['8 jours', '1 mois', '2 mois', '1 mois', '2 mois', '3 mois'],
        'sev_h': 'Le calcul de l’indemnité de licenciement', 'sev': ['Elle est due après 6 mois d’ancienneté, sauf faute grave.', 'Par année d’ancienneté : 96 heures de salaire pour les 5 premières années, 144 heures de la 6e à la 10e, 192 heures de la 11e à la 15e, 240 heures au-delà.',
                                                                    'Heure de salaire = salaire mensuel moyen ÷ 191.', 'Exemple : 6 ans à 8 000 DH donnent 624 heures, soit {sev}.'],
        'tools_l': 'Pour l’IPE et l’indemnité détaillées :', 'tools_a': 'calculateur indemnité de licenciement et IPE',
        'faq': [('Touche-t-on une indemnité en cas de démission au Maroc ?', 'Non. Tu touches seulement ton salaire jusqu’au départ et tes congés non pris. Tu n’as droit ni à l’indemnité de licenciement ni à l’IPE.'),
                ('Combien touche-t-on pour un licenciement après 6 ans ?', 'Avec 8 000 DH brut : {sev} d’indemnité légale, plus {notice} de préavis s’il n’est pas travaillé, plus les congés non pris, et l’IPE si tu remplis les conditions.'),
                ('Y a-t-il une indemnité de fin de CDD au Maroc ?', 'Non. À son terme, le CDD prend fin sans indemnité ; seuls le salaire et les congés non pris sont dus. Tu peux demander l’IPE si tu as assez de jours déclarés.'),
                ('Le licencié pour faute grave touche-t-il ses congés ?', 'Oui. L’indemnité de congés non pris est due quelle que soit la cause de la rupture. Le préavis et l’indemnité de licenciement ne le sont pas.')],
        'src': ['Code du travail (loi n° 65-99) : préavis (art. 43 à 51), indemnité de licenciement (art. 52 à 55), CDD (art. 16 et 33), congé payé (art. 251 et 254).',
                'Décret n° 2-04-469 du 29 décembre 2004 : durée du préavis.', 'Loi n° 03-14 : indemnité pour perte d’emploi (70 % du salaire moyen des 36 derniers mois, plafonnée au SMIG, 6 mois). Vérifié le 8 décembre 2026.'],
    },
    'en': {
        'title': 'Resignation, dismissal, end of a fixed-term contract in Morocco: what you get | MITHQAL',
        'desc': 'What you get when you leave a job in Morocco: final pay, untaken leave, notice, severance and the CNSS job-loss allowance, depending on whether you resign, are dismissed or reach the end of a fixed-term contract.',
        'h1': 'Resignation, dismissal or end of contract: what you really get',
        'lede': 'Depending on how your contract ends, you leave with one month’s pay or with several. Pick your situation to see your final settlement, line by line.',
        'f': {'reason': 'How does your contract end?', 'dismissal': 'Dismissal (incl. economic)', 'resignation': 'Resignation', 'misconduct': 'Dismissal for serious misconduct', 'cddEnd': 'Fixed-term contract reaching its end',
              'cat': 'Category', 'employee': 'Employee or worker', 'cadre': 'Manager (cadre)', 'gross': 'Monthly gross salary (MAD)', 'years': 'Seniority (years)', 'dw': 'Days worked in the last month (out of 26)', 'lv': 'Untaken leave days'},
        'fine': 'Dismissal: notice is assumed not worked, so paid. Damages for unfair dismissal are not included: they depend on the court.',
        'res': {'k': 'Your final settlement (gross)', 'salary': 'Pay for the days worked', 'leave': 'Pay in lieu of untaken leave', 'notice': 'Pay in lieu of notice ({d} days)',
                'severance': 'Legal severance pay', 'ipe': 'Possible CNSS job-loss allowance: {m} a month for 6 months, if you have 780 days declared over 3 years including 260 in the last year.',
                'noipe': 'No job-loss allowance: it is only for involuntary job loss.', 'owed': 'If you do not work your {d}-day notice, you owe the employer the notice pay.',
                'cdd': 'There is no end-of-contract bonus in Morocco. If the employer ends a fixed-term contract early without serious misconduct, it owes you the salary up to the end date.'},
        'cmp_h': 'What each situation gives you', 'cmp_head': ['', 'Dismissal', 'Resignation', 'Serious misconduct', 'End of fixed term'],
        'cmp_rows': [('Salary and untaken leave', ['Yes', 'Yes', 'Yes', 'Yes']), ('Notice', ['Paid by the employer if not worked', 'You must work it', 'No', 'No']),
                     ('Severance pay', ['Yes, after 6 months', 'No', 'No', 'No']), ('CNSS job-loss allowance', ['Yes, under conditions', 'No', 'No', 'Yes, under conditions'])],
        'ex_h': 'Example: MAD 8,000 gross, 6 years, employee', 'ex_head': ['Situation', 'Final settlement', 'Job-loss allowance over 6 months (if eligible)'],
        'ex_note': '12 days worked in the last month and 10 untaken leave days. Dismissal with notice not worked (2 months). Allowance capped at the minimum wage: {smig} a month.',
        'notice_h': 'Notice period (open-ended contract)', 'notice_head': ['Seniority', 'Employee, worker', 'Manager'], 'n_rows': ['Under 1 year', '1 to 5 years', 'Over 5 years'],
        'notice_val': ['8 days', '1 month', '2 months', '1 month', '2 months', '3 months'],
        'sev_h': 'How severance pay is calculated', 'sev': ['It is due after 6 months of service, except for serious misconduct.', 'Per year of service: 96 hours of pay for the first 5 years, 144 hours for years 6 to 10, 192 hours for years 11 to 15, 240 hours beyond.',
                                                           'Hourly pay = average monthly salary ÷ 191.', 'Example: 6 years at MAD 8,000 give 624 hours, i.e. {sev}.'],
        'tools_l': 'For a detailed job-loss allowance and severance:', 'tools_a': 'severance and job-loss allowance calculator',
        'faq': [('Do you get any compensation when you resign in Morocco?', 'No. You only get your salary up to your departure and your untaken leave. You are entitled to neither severance pay nor the job-loss allowance.'),
                ('How much do you get for a dismissal after 6 years?', 'On MAD 8,000 gross: {sev} of legal severance, plus {notice} of notice pay if it is not worked, plus untaken leave, and the job-loss allowance if you qualify.'),
                ('Is there an end-of-contract bonus for fixed-term contracts in Morocco?', 'No. At its end date the contract ends with no bonus; only salary and untaken leave are due. You can claim the job-loss allowance if you have enough declared days.'),
                ('Does someone dismissed for serious misconduct get their leave pay?', 'Yes. Pay in lieu of untaken leave is due whatever the reason. Notice and severance pay are not.')],
        'src': ['Labour Code (Law no. 65-99): notice (art. 43 to 51), severance (art. 52 to 55), fixed-term contracts (art. 16 and 33), paid leave (art. 251 and 254).',
                'Decree no. 2-04-469 of 29 December 2004: notice periods.', 'Law no. 03-14: job-loss allowance (70% of the average salary of the last 36 months, capped at the minimum wage, 6 months). Checked on 8 December 2026.'],
    },
    'ar': {
        'title': 'الاستقالة والفصل ونهاية العقد محدد المدة في المغرب: ماذا تتقاضى | MITHQAL',
        'desc': 'ما تتقاضاه عند مغادرة عملك في المغرب: المستحقات النهائية، العطلة غير المستفاد منها، الإخطار، تعويض الفصل والتعويض عن فقدان الشغل، حسب الاستقالة أو الفصل أو نهاية العقد محدد المدة.',
        'h1': 'الاستقالة أو الفصل أو نهاية العقد: ماذا تتقاضى فعلًا',
        'lede': 'حسب طريقة انتهاء عقدك، قد تغادر بأجر شهر واحد أو بعدة أشهر. اختر وضعيتك لترى مستحقاتك النهائية سطرًا بسطر.',
        'f': {'reason': 'كيف ينتهي عقدك؟', 'dismissal': 'فصل (بما فيه الاقتصادي)', 'resignation': 'استقالة', 'misconduct': 'فصل بسبب خطأ جسيم', 'cddEnd': 'نهاية عقد محدد المدة في أجله',
              'cat': 'الفئة', 'employee': 'مستخدم أو عامل', 'cadre': 'إطار', 'gross': 'الأجر الإجمالي الشهري (درهم)', 'years': 'الأقدمية (سنوات)', 'dw': 'أيام العمل في الشهر الأخير (من 26)', 'lv': 'أيام العطلة غير المستفاد منها'},
        'fine': 'الفصل: نفترض أن مدة الإخطار لم تُشتغل، فهي مؤداة. التعويض عن الفصل التعسفي غير محتسب: يحدده القضاء.',
        'res': {'k': 'مستحقاتك النهائية (إجمالي)', 'salary': 'أجر أيام العمل', 'leave': 'التعويض عن العطلة غير المستفاد منها', 'notice': 'التعويض عن الإخطار ({d} يومًا)',
                'severance': 'التعويض القانوني عن الفصل', 'ipe': 'تعويض محتمل عن فقدان الشغل: {m} في الشهر لمدة 6 أشهر، إذا كان لديك 780 يومًا مصرحًا بها خلال 3 سنوات منها 260 في السنة الأخيرة.',
                'noipe': 'لا تعويض عن فقدان الشغل: هو مخصص لفقدان الشغل بشكل لا إرادي.', 'owed': 'إذا لم تحترم مدة الإخطار ({d} يومًا)، فأنت من يؤدي التعويض للمشغّل.',
                'cdd': 'لا يوجد تعويض عن نهاية العقد محدد المدة في المغرب. إذا أنهى المشغّل العقد قبل أجله دون خطأ جسيم، فعليه أداء الأجور إلى غاية الأجل.'},
        'cmp_h': 'ما تمنحه كل وضعية', 'cmp_head': ['', 'الفصل', 'الاستقالة', 'الخطأ الجسيم', 'نهاية العقد محدد المدة'],
        'cmp_rows': [('الأجر والعطلة غير المستفاد منها', ['نعم', 'نعم', 'نعم', 'نعم']), ('الإخطار', ['يؤديه المشغّل إن لم يُشتغل', 'يجب أن تحترمه', 'لا', 'لا']),
                     ('تعويض الفصل', ['نعم، بعد 6 أشهر', 'لا', 'لا', 'لا']), ('التعويض عن فقدان الشغل', ['نعم، بشروط', 'لا', 'لا', 'نعم، بشروط'])],
        'ex_h': 'مثال: 8.000 درهم إجمالي، 6 سنوات أقدمية، مستخدم', 'ex_head': ['الوضعية', 'المستحقات النهائية', 'التعويض عن فقدان الشغل لـ6 أشهر (إن توفرت الشروط)'],
        'ex_note': '12 يوم عمل في الشهر الأخير و10 أيام عطلة غير مستفاد منها. فصل دون اشتغال مدة الإخطار (شهران). التعويض عن فقدان الشغل محدد في الحد الأدنى للأجر: {smig} في الشهر.',
        'notice_h': 'مدة الإخطار (عقد غير محدد المدة)', 'notice_head': ['الأقدمية', 'مستخدم، عامل', 'إطار'], 'n_rows': ['أقل من سنة', 'من سنة إلى 5 سنوات', 'أكثر من 5 سنوات'],
        'notice_val': ['8 أيام', 'شهر', 'شهران', 'شهر', 'شهران', '3 أشهر'],
        'sev_h': 'كيف يُحسب تعويض الفصل', 'sev': ['يستحق بعد 6 أشهر من الأقدمية، إلا في حالة الخطأ الجسيم.', 'عن كل سنة أقدمية: 96 ساعة أجر عن السنوات الخمس الأولى، و144 ساعة من السادسة إلى العاشرة، و192 ساعة من الحادية عشرة إلى الخامسة عشرة، و240 ساعة بعد ذلك.',
                                                 'أجر الساعة = متوسط الأجر الشهري ÷ 191.', 'مثال: 6 سنوات بأجر 8.000 درهم تعطي 624 ساعة، أي {sev}.'],
        'tools_l': 'لحساب مفصل للتعويض عن فقدان الشغل وتعويض الفصل:', 'tools_a': 'حاسبة تعويض الفصل وفقدان الشغل',
        'faq': [('هل يُصرف تعويض في حالة الاستقالة في المغرب؟', 'لا. تتقاضى فقط أجرك إلى غاية المغادرة وعطلتك غير المستفاد منها. ولا تستحق تعويض الفصل ولا التعويض عن فقدان الشغل.'),
                ('كم يتقاضى الأجير عند فصله بعد 6 سنوات؟', 'بأجر 8.000 درهم إجمالي: {sev} تعويضًا قانونيًا، و{notice} عن الإخطار إن لم يُشتغل، إضافة إلى العطلة غير المستفاد منها، والتعويض عن فقدان الشغل إن توفرت الشروط.'),
                ('هل يوجد تعويض عن نهاية العقد محدد المدة في المغرب؟', 'لا. ينتهي العقد في أجله دون تعويض؛ ولا يستحق إلا الأجر والعطلة غير المستفاد منها. ويمكنك طلب التعويض عن فقدان الشغل إن كانت أيامك المصرح بها كافية.'),
                ('هل يتقاضى المفصول بسبب خطأ جسيم عطلته؟', 'نعم. التعويض عن العطلة غير المستفاد منها مستحق مهما كان السبب. أما الإخطار وتعويض الفصل فلا.')],
        'src': ['مدونة الشغل (القانون رقم 65-99): الإخطار (المواد 43 إلى 51)، تعويض الفصل (المواد 52 إلى 55)، العقد محدد المدة (المادتان 16 و33)، العطلة (المادتان 251 و254).',
                'المرسوم رقم 2-04-469 بتاريخ 29 دجنبر 2004: مدة الإخطار.', 'القانون رقم 03-14: التعويض عن فقدان الشغل (70٪ من متوسط أجر 36 شهرًا الأخيرة، في حدود الحد الأدنى للأجر، 6 أشهر). تم التحقق في 8 دجنبر 2026.'],
    },
}


def page_ec(l):
    t, f = T_EC[l], T_EC[l]['f']
    cs = {c['reason']: c for c in EN['cases']}
    sev, notice = m(cs['dismissal']['severance'], l), m(cs['dismissal']['notice'], l)
    faq = [(q, a.format(sev=sev, notice=notice)) for q, a in t['faq']]
    cmp_rows = [[f'<b>{E(a)}</b>'] + [E(x) for x in v] for a, v in t['cmp_rows']]
    ex = [[E(f[k]), money(cs[k]['total'], l, False), money(cs[k]['ipeTotal'], l, False) if cs[k]['ipeTotal'] else '—'] for k in ('dismissal', 'resignation', 'misconduct', 'cddEnd')]
    nv = t['notice_val']
    nrows = [[E(t['n_rows'][i]), E(nv[i]), E(nv[3 + i])] for i in range(3)]
    fields = (select('ec-r', f['reason'], [(k, f[k]) for k in ('dismissal', 'resignation', 'misconduct', 'cddEnd')]) + select('ec-c', f['cat'], [('employee', f['employee']), ('cadre', f['cadre'])]) +
              num_field('ec-g', f['gross'], 8000, 100) + num_field('ec-y', f['years'], 6, 0.5) + num_field('ec-d', f['dw'], 12, 1, 26) + num_field('ec-l', f['lv'], 10, 0.5))
    smig = m(cs['dismissal']['ipeMonthly'], l)
    main = (hero(t['h1'], t['lede']) + calc_box('ecc', fields, t['fine'], l, 'endofcontract') +
            body(h2(t['cmp_h']), G.table(t['cmp_head'], cmp_rows, num_from=9), h2(t['ex_h']),
                 G.table([t['ex_head'][0], t['ex_head'][1] + f' ({CUR[l]})', t['ex_head'][2] + f' ({CUR[l]})'], ex), fine(t['ex_note'].format(smig=smig)),
                 h2(t['notice_h']), G.table(t['notice_head'], nrows, num_from=9), h2(t['sev_h']), lst([x.format(sev=sev) for x in t['sev']]),
                 f'<p>{E(t["tools_l"])} <a href="/{l}/tools/severance-job-loss/">{E(t["tools_a"])}</a>.</p>', h2('FAQ'), G.faq_html(faq), h2(SRC_H[l]), G.src_list(t['src']))
            + G.related(l, 'severance'))
    t2 = dict(t); t2['faq'] = faq
    write(l, EC, t2, main, [G.app_ld(t['h1'], f'https://mithqal.ma/{l}{EC}', l), G.faq_ld(faq)], SCRIPTS_END, {'ec': t['res']})


# ================================================================== 5. direct social aid
S = D['asd']
T_AS = {
    'fr': {
        'title': 'Aide sociale directe 2026 et 2027 : montants par enfant et minimum de 600 DH | MITHQAL',
        'desc': 'Aide sociale directe au Maroc : 300 DH par enfant de moins de 6 ans ou scolarisé, 200 DH non scolarisé, minimum de 500 DH par ménage, porté à 600 DH en janvier 2027. Simulateur et conditions.',
        'h1': 'Aide sociale directe : combien touche ta famille en 2026 et en 2027',
        'lede': 'L’aide sociale directe verse au moins 500 DH par mois aux familles éligibles, et plus selon les enfants. Le gouvernement a approuvé un minimum de 600 DH à partir de janvier 2027. Simule le montant de ta famille.',
        'f': {'young': 'Enfants de moins de 6 ans', 'schooled': 'Enfants de 6 à 20 ans scolarisés', 'not': 'Enfants de 6 à 20 ans non scolarisés', 'orphan': 'Dont orphelins de père', 'year': 'Année',
              'y2026': '2026', 'y2027': '2027 (minimum de 600 DH, décret pas encore publié)'},
        'fine': 'Estimation hors prime de naissance, aide à la rentrée et complément handicap. Les 3 premiers enfants comptent au taux plein, jusqu’à 6 enfants. Seule l’ANSS fixe le montant réel.',
        'res': {'k': 'Aide estimée par mois', 'kids': 'Montant des enfants', 'orph': 'Complément orphelins', 'min': 'Minimum garanti par ménage', 'applied': 'Le minimum s’applique : ta famille touche {m}.',
                'year': 'Par an :', 'draft': 'Montant 2027 selon le projet de décret n° 2.26.838, approuvé le 12 novembre 2026 mais pas encore publié.'},
        'tbl_h': 'Les montants 2026 par enfant', 'tbl_head': ['Enfant', 'Rangs 1 à 3', 'Rangs 4 à 6'],
        'tbl_rows': ['Moins de 6 ans', 'De 6 à 20 ans, scolarisé', 'De 6 à 20 ans, non scolarisé'],
        'tbl_note': 'Compléments : 100 DH par orphelin de père (3 au plus) et 100 DH par enfant handicapé. Prime de naissance : 2 000 DH pour le 1er enfant, 1 000 DH pour le 2e. Aide à la rentrée chaque septembre : 200 DH (primaire, collège) ou 300 DH (lycée) par enfant.',
        'fam_h': 'Exemples de familles', 'fam_head': ['Famille', '2026', '2027 (projet)'],
        'fam_lbl': {'none': 'Sans enfant (ou enfants de plus de 21 ans)', 'one': '1 enfant scolarisé', 'two': '2 enfants (dont 1 de moins de 6 ans)', 'three': '3 enfants scolarisés ou petits',
                    'threeMixed': '3 enfants dont 1 non scolarisé', 'four': '4 enfants scolarisés ou petits'},
        'fam_note': 'La hausse du minimum à 600 DH profite surtout aux familles sans enfant ou avec un seul enfant.',
        'cond_h': 'Qui peut en bénéficier', 'cond': ['Être inscrit au Registre national de la population (RNP) et au Registre social unifié (RSU), avec un indice socio-économique sous le seuil fixé (9,743001).',
                                                     'Être Marocain et résider au Maroc.', 'Ne pas toucher d’allocations familiales d’un régime de sécurité sociale (CNSS, fonction publique).',
                                                     'La demande se fait sur asd.ma, ou dans une agence de l’ANSS.'],
        'y27_h': 'Ce qui change en 2027', 'y27': 'Le Conseil de gouvernement a approuvé le 12 novembre 2026 le projet de décret n° 2.26.838 : le minimum par ménage passe de 500 à 600 DH au 1er janvier 2027, avec d’autres hausses prévues pour atteindre 1 000 DH en 2031. Le décret n’est pas encore publié au Bulletin officiel.',
        'af_l': 'Salarié déclaré à la CNSS ?', 'af_a': 'Voir les allocations familiales CNSS',
        'faq': [('Combien rapporte l’aide sociale directe par enfant en 2026 ?', '300 DH par mois pour chacun des 3 premiers enfants de moins de 6 ans ou scolarisés, 200 DH s’ils ne sont pas scolarisés, puis 36 ou 24 DH pour les 4e à 6e enfants.'),
                ('Quel est le minimum de l’aide sociale directe ?', '500 DH par mois et par ménage en 2026. Le projet de décret n° 2.26.838 le porte à 600 DH à partir du 1er janvier 2027.'),
                ('Une famille de 2 enfants touche-t-elle plus en 2027 ?', 'Avec 2 enfants de moins de 6 ans ou scolarisés, la famille touche déjà 600 DH en 2026 : le nouveau minimum ne change rien pour elle.'),
                ('Peut-on cumuler l’aide sociale directe et les allocations familiales ?', 'Non. L’aide sociale directe est réservée aux familles qui ne touchent pas d’allocations familiales d’un régime de sécurité sociale.')],
        'src': ['Loi n° 58.23 relative au régime de l’aide sociale directe et décret n° 2.23.1067 du 1er décembre 2023, modifié (version consolidée du 30 juillet 2026) : montants par enfant, compléments, minimum de 500 DH.',
                'Conseil de gouvernement du 12 novembre 2026 : projet de décret n° 2.26.838 (minimum de 600 DH au 1er janvier 2027, objectif de 1 000 DH en 2031). Vérifié le 8 décembre 2026.'],
    },
    'en': {
        'title': 'Direct social aid 2026 and 2027: amounts per child and the MAD 600 minimum | MITHQAL',
        'desc': 'Direct social aid in Morocco: MAD 300 per child under 6 or in school, MAD 200 not in school, MAD 500 minimum per household, rising to MAD 600 in January 2027. Simulator and conditions.',
        'h1': 'Direct social aid: how much your family gets in 2026 and 2027',
        'lede': 'Direct social aid pays eligible families at least MAD 500 a month, and more depending on children. The government approved a MAD 600 minimum from January 2027. Simulate your family’s amount.',
        'f': {'young': 'Children under 6', 'schooled': 'Children 6 to 20 in school', 'not': 'Children 6 to 20 not in school', 'orphan': 'Of whom paternal orphans', 'year': 'Year',
              'y2026': '2026', 'y2027': '2027 (MAD 600 minimum, decree not yet published)'},
        'fine': 'Estimate without the birth grant, school-start grant and disability supplement. The first 3 children count at the full rate, up to 6 children. Only ANSS sets the real amount.',
        'res': {'k': 'Estimated aid a month', 'kids': 'Children amount', 'orph': 'Orphan supplement', 'min': 'Guaranteed household minimum', 'applied': 'The minimum applies: your family gets {m}.',
                'year': 'A year:', 'draft': '2027 amount under draft decree no. 2.26.838, approved on 12 November 2026 but not yet published.'},
        'tbl_h': '2026 amounts per child', 'tbl_head': ['Child', 'Ranks 1 to 3', 'Ranks 4 to 6'],
        'tbl_rows': ['Under 6', '6 to 20, in school', '6 to 20, not in school'],
        'tbl_note': 'Supplements: MAD 100 per paternal orphan (3 at most) and MAD 100 per disabled child. Birth grant: MAD 2,000 for the 1st child, MAD 1,000 for the 2nd. School-start grant each September: MAD 200 (primary, middle school) or MAD 300 (high school) per child.',
        'fam_h': 'Family examples', 'fam_head': ['Family', '2026', '2027 (draft)'],
        'fam_lbl': {'none': 'No children (or children over 21)', 'one': '1 child in school', 'two': '2 children (incl. 1 under 6)', 'three': '3 children in school or young',
                    'threeMixed': '3 children incl. 1 not in school', 'four': '4 children in school or young'},
        'fam_note': 'The higher MAD 600 minimum mostly benefits families with no child or one child.',
        'cond_h': 'Who can benefit', 'cond': ['Be registered in the National Population Register (RNP) and the Unified Social Register (RSU), with a socio-economic index below the threshold (9.743001).',
                                              'Be Moroccan and live in Morocco.', 'Not receive family allowances from a social security scheme (CNSS, civil service).', 'Apply on asd.ma or at an ANSS office.'],
        'y27_h': 'What changes in 2027', 'y27': 'On 12 November 2026 the Government Council approved draft decree no. 2.26.838: the household minimum rises from MAD 500 to 600 on 1 January 2027, with further rises planned to reach MAD 1,000 in 2031. The decree is not yet published in the Official Bulletin.',
        'af_l': 'Declared to CNSS as an employee?', 'af_a': 'See CNSS family allowances',
        'faq': [('How much does direct social aid pay per child in 2026?', 'MAD 300 a month for each of the first 3 children under 6 or in school, MAD 200 if not in school, then MAD 36 or 24 for the 4th to 6th children.'),
                ('What is the direct social aid minimum?', 'MAD 500 a month per household in 2026. Draft decree no. 2.26.838 raises it to MAD 600 from 1 January 2027.'),
                ('Does a family with 2 children get more in 2027?', 'With 2 children under 6 or in school, the family already gets MAD 600 in 2026: the new minimum changes nothing for it.'),
                ('Can you combine direct social aid and family allowances?', 'No. Direct social aid is for families who do not receive family allowances from a social security scheme.')],
        'src': ['Law no. 58.23 on direct social aid and decree no. 2.23.1067 of 1 December 2023, as amended (consolidated version of 30 July 2026): amounts per child, supplements, MAD 500 minimum.',
                'Government Council of 12 November 2026: draft decree no. 2.26.838 (MAD 600 minimum from 1 January 2027, MAD 1,000 target in 2031). Checked on 8 December 2026.'],
    },
    'ar': {
        'title': 'الدعم الاجتماعي المباشر 2026 و2027: المبالغ عن كل طفل والحد الأدنى 600 درهم | MITHQAL',
        'desc': 'الدعم الاجتماعي المباشر في المغرب: 300 درهم عن كل طفل دون 6 سنوات أو متمدرس، 200 درهم لغير المتمدرس، حد أدنى 500 درهم للأسرة يرتفع إلى 600 درهم في يناير 2027. محاكي وشروط.',
        'h1': 'الدعم الاجتماعي المباشر: كم تتقاضى أسرتك في 2026 و2027',
        'lede': 'يصرف الدعم الاجتماعي المباشر 500 درهم على الأقل في الشهر للأسر المستحقة، وأكثر حسب الأطفال. وصادقت الحكومة على حد أدنى قدره 600 درهم ابتداء من يناير 2027. احسب مبلغ أسرتك.',
        'f': {'young': 'أطفال دون 6 سنوات', 'schooled': 'أطفال من 6 إلى 20 سنة متمدرسون', 'not': 'أطفال من 6 إلى 20 سنة غير متمدرسين', 'orphan': 'منهم يتامى من جهة الأب', 'year': 'السنة',
              'y2026': '2026', 'y2027': '2027 (حد أدنى 600 درهم، المرسوم لم يُنشر بعد)'},
        'fine': 'تقدير دون منحة الولادة ومنحة الدخول المدرسي والدعم التكميلي للإعاقة. الأطفال الثلاثة الأوائل يُحتسبون بالمبلغ الكامل، في حدود 6 أطفال. الوكالة الوطنية للدعم الاجتماعي وحدها تحدد المبلغ الحقيقي.',
        'res': {'k': 'الدعم التقديري في الشهر', 'kids': 'مبلغ الأطفال', 'orph': 'الدعم التكميلي لليتامى', 'min': 'الحد الأدنى المضمون للأسرة', 'applied': 'يُطبق الحد الأدنى: تتقاضى أسرتك {m}.',
                'year': 'في السنة:', 'draft': 'مبلغ 2027 حسب مشروع المرسوم رقم 2.26.838، المصادق عليه في 12 نونبر 2026 ولم يُنشر بعد.'},
        'tbl_h': 'مبالغ 2026 عن كل طفل', 'tbl_head': ['الطفل', 'الرتبة 1 إلى 3', 'الرتبة 4 إلى 6'],
        'tbl_rows': ['دون 6 سنوات', 'من 6 إلى 20 سنة، متمدرس', 'من 6 إلى 20 سنة، غير متمدرس'],
        'tbl_note': 'الدعم التكميلي: 100 درهم عن كل يتيم من جهة الأب (3 على الأكثر) و100 درهم عن كل طفل في وضعية إعاقة. منحة الولادة: 2.000 درهم للطفل الأول و1.000 درهم للثاني. منحة الدخول المدرسي كل شتنبر: 200 درهم (الابتدائي والإعدادي) أو 300 درهم (التأهيلي) عن كل طفل.',
        'fam_h': 'أمثلة لأسر', 'fam_head': ['الأسرة', '2026', '2027 (مشروع)'],
        'fam_lbl': {'none': 'دون أطفال (أو أطفال فوق 21 سنة)', 'one': 'طفل واحد متمدرس', 'two': 'طفلان (منهما واحد دون 6 سنوات)', 'three': '3 أطفال متمدرسون أو صغار',
                    'threeMixed': '3 أطفال منهم واحد غير متمدرس', 'four': '4 أطفال متمدرسون أو صغار'},
        'fam_note': 'رفع الحد الأدنى إلى 600 درهم يفيد أساسًا الأسر دون أطفال أو بطفل واحد.',
        'cond_h': 'من يمكنه الاستفادة', 'cond': ['التسجيل في السجل الوطني للسكان والسجل الاجتماعي الموحد، بمؤشر سوسيو-اقتصادي تحت العتبة المحددة (9,743001).',
                                               'أن تكون مغربيًا ومقيمًا بالمغرب.', 'ألا تستفيد من التعويضات العائلية في إطار نظام للضمان الاجتماعي (الضمان الاجتماعي، الوظيفة العمومية).', 'يقدم الطلب على asd.ma أو في وكالة تابعة للوكالة الوطنية للدعم الاجتماعي.'],
        'y27_h': 'ما الذي يتغير في 2027', 'y27': 'صادق مجلس الحكومة في 12 نونبر 2026 على مشروع المرسوم رقم 2.26.838: يرتفع الحد الأدنى للأسرة من 500 إلى 600 درهم في فاتح يناير 2027، مع زيادات أخرى مبرمجة لبلوغ 1.000 درهم سنة 2031. ولم يُنشر المرسوم بعد في الجريدة الرسمية.',
        'af_l': 'أجير مصرح به في الضمان الاجتماعي؟', 'af_a': 'التعويضات العائلية CNSS',
        'faq': [('كم يمنح الدعم الاجتماعي المباشر عن كل طفل سنة 2026؟', '300 درهم في الشهر عن كل واحد من الأطفال الثلاثة الأوائل دون 6 سنوات أو المتمدرسين، و200 درهم لغير المتمدرسين، ثم 36 أو 24 درهمًا للأطفال من الرابع إلى السادس.'),
                ('ما هو الحد الأدنى للدعم الاجتماعي المباشر؟', '500 درهم في الشهر لكل أسرة سنة 2026. ومشروع المرسوم رقم 2.26.838 يرفعه إلى 600 درهم ابتداء من فاتح يناير 2027.'),
                ('هل تتقاضى أسرة بطفلين أكثر في 2027؟', 'بطفلين دون 6 سنوات أو متمدرسين، تتقاضى الأسرة أصلًا 600 درهم سنة 2026: الحد الأدنى الجديد لا يغير شيئًا بالنسبة لها.'),
                ('هل يمكن الجمع بين الدعم الاجتماعي المباشر والتعويضات العائلية؟', 'لا. الدعم الاجتماعي المباشر مخصص للأسر التي لا تستفيد من التعويضات العائلية في إطار نظام للضمان الاجتماعي.')],
        'src': ['القانون رقم 58.23 المتعلق بنظام الدعم الاجتماعي المباشر والمرسوم رقم 2.23.1067 بتاريخ فاتح دجنبر 2023، كما تم تعديله (صيغة محينة بتاريخ 30 يوليوز 2026): المبالغ عن كل طفل، الدعم التكميلي، الحد الأدنى 500 درهم.',
                'مجلس الحكومة بتاريخ 12 نونبر 2026: مشروع المرسوم رقم 2.26.838 (حد أدنى 600 درهم في فاتح يناير 2027، وهدف 1.000 درهم سنة 2031). تم التحقق في 8 دجنبر 2026.'],
    },
}


def page_as(l):
    t, f = T_AS[l], T_AS[l]['f']
    c = S['rules']['2026']['child']
    trows = [[E(t['tbl_rows'][i]), n(c[k][0], l), n(c[k][1], l)] for i, k in enumerate(('young', 'schooled', 'notSchooled'))]
    frows = [[E(t['fam_lbl'][x['key']]), money(x['y26'], l, False), money(x['y27'], l, False)] for x in S['families']]
    fields = (num_field('as-a', f['young'], 1, 1, 10) + num_field('as-s', f['schooled'], 1, 1, 10) + num_field('as-n', f['not'], 0, 1, 10) + num_field('as-o', f['orphan'], 0, 1, 10) +
              select('as-y', f['year'], [('2026', f['y2026']), ('2027', f['y2027'])]))
    main = (hero(t['h1'], t['lede']) + calc_box('asc', fields, t['fine'], l, 'directaid') +
            body(h2(t['tbl_h']), G.table([t['tbl_head'][0], t['tbl_head'][1] + f' ({CUR[l]})', t['tbl_head'][2] + f' ({CUR[l]})'], trows), fine(t['tbl_note']),
                 h2(t['fam_h']), G.table([t['fam_head'][0], t['fam_head'][1] + f' ({CUR[l]})', t['fam_head'][2] + f' ({CUR[l]})'], frows), fine(t['fam_note']),
                 h2(t['cond_h']), lst(t['cond']), h2(t['y27_h']), p(t['y27']), f'<p>{E(t["af_l"])} <a href="/{l}{AF}">{E(t["af_a"])}</a>.</p>',
                 h2('FAQ'), G.faq_html(t['faq']), h2(SRC_H[l]), G.src_list(t['src']))
            + G.related(l, 'asd'))
    write(l, AS, t, main, [G.app_ld(t['h1'], f'https://mithqal.ma/{l}{AS}', l), G.faq_ld(t['faq'])], SCRIPTS, {'as': t['res']})


def patch_sitemap():
    s = G.rd('sitemap.xml')
    for pth in (AF, LV, RT, EC, AS):
        for l in LANGS:
            u = f'https://mithqal.ma/{l}{pth}'
            if f'<loc>{u}</loc>' not in s:
                s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>')
    G.wr('sitemap.xml', s)


if __name__ == '__main__':
    for l in LANGS:
        page_af(l)
        page_lv(l)
        page_rt(l)
        page_ec(l)
        page_as(l)
    patch_sitemap()
    print('ok', len(LANGS) * 5, 'pages')
