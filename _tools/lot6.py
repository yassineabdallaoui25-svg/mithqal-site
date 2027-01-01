# -*- coding: utf-8 -*-
"""Content lot 6 (15/12/2026): vehicle tax « vignette » 2027 calculator and tax on rental income calculator, in fr/en/ar.
Idempotent. Run after any change to assets/engine/vehicle.js, assets/engine/rent.js or to the texts below:

    node _tools/grow_numbers.js > /tmp/mq_numbers.json
    node _tools/lot6_numbers.js > /tmp/mq_lot6.json
    python3 _tools/lot6.py /tmp/mq_numbers.json /tmp/mq_lot6.json
    then og.py --missing (share images) and build_search.py, in that order.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
_argv = sys.argv
sys.argv = [_argv[0], _argv[1]]
import grow as G  # noqa: E402  (grow reads its numbers from argv[1])
sys.argv = _argv
from grow_text import LANGS, TOOL_TXT  # noqa: E402

D = json.load(open(sys.argv[2]))
E, money, pct, CUR, LOCALE = G.E, G.money, G.pct, G.CUR, G.LOCALE
TODAY = '2026-12-15'
VPATH, RPATH = '/vehicle-tax/', '/rental-income-tax/'


def n0(x, l):
    return re.sub(r'[.,]00$', '', money(round(x), l, False))


def m0(x, l):
    return n0(x, l) + ' ' + CUR[l] if l != 'en' else 'MAD ' + n0(x, l)


def m2(x, l):
    return money(x, l)


def nb(s):
    return re.sub(r' ([:?!%;])', ' \\1', s)


def lst(items):
    return '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'


def num_field(id_, label, value, step=1):
    return f'<label class="fld"><span>{E(label)}</span><input id="{id_}" type="number" inputmode="decimal" min="0" step="{step}" value="{value}"></label>'


def select(id_, label, opts, sel):
    o = ''.join(f'<option value="{v}"{" selected" if v == sel else ""}>{E(t)}</option>' for v, t in opts)
    return f'<label class="fld"><span>{E(label)}</span><select id="{id_}">{o}</select></label>'


# ======================================================================== vehicle tax
V = {
    'fr': {
        'title': 'Vignette 2027 au Maroc : tarifs, calcul et pénalités de retard (TSAV) | MITHQAL',
        'desc': 'Combien coûte ta vignette 2027 ? Tarif selon les chevaux fiscaux et le carburant (350 à 20 000 DH), à payer avant le 31 janvier 2027, et pénalités si tu paies en retard.',
        'h1': 'Vignette 2027 au Maroc : combien tu paies et jusqu’à quand',
        'lede': 'Entre la puissance fiscale de ta voiture (sur la carte grise) et son carburant : tu vois le montant de ta vignette 2027 et, si tu paies en retard, ce que coûtent les pénalités.',
        'f': {'cv': 'Puissance fiscale (CV, sur la carte grise)', 'fuel': 'Carburant', 'days': 'Jours de retard après le 31 janvier (0 si tu paies à temps)'},
        'fuels': [('petrol', 'Essence'), ('diesel', 'Diesel'), ('hybrid', 'Hybride'), ('electric', 'Électrique')],
        'fine': 'Voiture particulière de 3 000 kg ou moins. Tarif de l’article 262 du Code général des impôts, inchangé en 2027.',
        'res': {'k': 'Ta vignette 2027', 'none': 'Entre la puissance fiscale de ta voiture.', 'exempt': 'Les voitures hybrides et électriques ne paient pas de vignette. Tu peux demander une attestation d’exonération à la DGI.',
                'bands': {'lt8': 'Moins de 8 CV', '8to10': 'De 8 à 10 CV', '11to14': 'De 11 à 14 CV', 'ge15': '15 CV et plus'},
                'tax': 'Vignette', 'penalty': 'Pénalité (5 % jusqu’à 30 jours, 10 % au-delà)', 'surcharge': 'Majoration (5 % puis 0,5 % par mois)', 'min': 'Total minimum des pénalités', 'total': 'Total à payer',
                'lateNote': 'Estimation : chaque mois commencé compte comme un mois entier. Un retard constaté lors d’un contrôle peut coûter beaucoup plus (pénalité de 100 %).',
                'onTime': 'À payer du 1er au 31 janvier 2027, en ligne, au guichet automatique ou chez un agent de paiement. Aucune vignette papier : la quittance fait foi.'},
        'grid_h': 'Tarifs de la vignette 2027', 'grid_head': ['Puissance fiscale', 'Essence', 'Diesel'],
        'grid_p': 'Le montant dépend seulement de la puissance fiscale et du carburant inscrits sur la carte grise. Les tarifs n’ont pas changé depuis 2018 : la loi de finances 2027 ne modifie pas la vignette.',
        'bands': ['Moins de 8 CV', 'De 8 à 10 CV', 'De 11 à 14 CV', '15 CV et plus'],
        'when_h': 'Quand et comment payer', 'when': ['Du 1er au 31 janvier 2027 pour une voiture déjà en circulation. Le 31 janvier 2027 est un dimanche : paie en ligne si tu t’y prends au dernier moment.',
                                                 'En ligne sur vignette.ma ou mavignette.ma, sur le site ou l’application de ta banque, au guichet automatique, ou en espèces chez un agent de paiement (Cash Plus, Wafacash, Barid Cash…).',
                                                 'Garde la quittance : il n’y a plus de vignette à coller sur le pare-brise.'],
        'new_h': 'Voiture achetée en cours d’année', 'new_p': 'Pour une voiture neuve, la vignette est due dans les 60 jours qui suivent le dépôt du dossier de carte grise, au prorata des mois restants (un mois commencé compte en entier). Exemple : un diesel de 6 CV mis en circulation en juillet paie {a} pour l’année.',
        'late_h': 'Pénalités si tu paies en retard', 'late_p': 'Après le 31 janvier, tu paies une pénalité de 5 % (si le retard ne dépasse pas 30 jours) ou de 10 %, plus une majoration de 5 % le premier mois et de 0,5 % par mois suivant, avec un minimum de 100 DH.',
        'late_head': ['Vignette', 'Retard', 'Pénalités', 'Total'], 'days': '{d} jours',
        'old_h': 'Voiture de plus de 10 ans : vignettes impayées effacées en 2027', 'old_p': 'La loi de finances 2027 prévoit une mesure pour les voitures de plus de 10 ans : si tu paies entre le 1er janvier et le 31 décembre 2027 la vignette de la dernière année due, les vignettes des années antérieures et leurs pénalités sont annulées. Renseigne-toi auprès de la DGI avant de payer.',
        'ex_h': 'Qui ne paie pas la vignette ?', 'ex': ['les voitures électriques et hybrides ;', 'les taxis et les véhicules de transport en commun autorisés ;', 'les véhicules de collection ;', 'les personnes en situation de handicap, sur attestation de la DGI.'],
        'faq': [('Quel est le prix de la vignette 2027 pour une voiture diesel de moins de 8 CV ?', '700 DH. Pour une voiture essence de moins de 8 CV, c’est 350 DH.'),
                ('Quelle est la date limite pour payer la vignette 2027 ?', 'Le 31 janvier 2027. Au-delà, des pénalités s’ajoutent (5 % ou 10 %, plus 5 % le premier mois et 0,5 % par mois suivant, minimum 100 DH).'),
                ('Les voitures hybrides paient-elles la vignette ?', 'Non. Les voitures hybrides, rechargeables ou non, et les voitures électriques sont exonérées.'),
                ('La vignette augmente-t-elle en 2027 ?', 'Non. La loi de finances 2027 ne change pas les tarifs. Elle augmente en revanche la taxe payée à la première immatriculation des voitures neuves de plus de 600 000 DH.')],
        'src': ['Code général des impôts, articles 260 à 262 (taxe spéciale annuelle sur les véhicules) et 208 (pénalités).',
                'Loi de finances n° 60-26 pour 2027 (Bulletin officiel n° 7568 bis du 11 décembre 2026) : aucun changement du tarif ; article 247-XXXIX pour les véhicules de plus de 10 ans.',
                'Direction générale des impôts, communiqué sur la période de paiement (janvier 2026).', 'Calculs faits avec le moteur MITHQAL, vérifiés le 15 décembre 2026.'],
    },
    'en': {
        'title': 'Morocco vehicle tax (vignette) 2027: rates, calculator and late penalties | MITHQAL',
        'desc': 'How much is your 2027 vignette? Rate by fiscal horsepower and fuel (MAD 350 to 20,000), due by 31 January 2027, and the penalties if you pay late.',
        'h1': 'Morocco vehicle tax (vignette) 2027: how much and by when',
        'lede': 'Enter your car’s fiscal horsepower (on the registration card) and its fuel: you see your 2027 vignette and, if you pay late, what the penalties cost.',
        'f': {'cv': 'Fiscal horsepower (CV, on the registration card)', 'fuel': 'Fuel', 'days': 'Days late after 31 January (0 if you pay on time)'},
        'fuels': [('petrol', 'Petrol'), ('diesel', 'Diesel'), ('hybrid', 'Hybrid'), ('electric', 'Electric')],
        'fine': 'Private car of 3,000 kg or less. Rate from article 262 of the tax code (CGI), unchanged in 2027.',
        'res': {'k': 'Your 2027 vignette', 'none': 'Enter your car’s fiscal horsepower.', 'exempt': 'Hybrid and electric cars pay no vignette. You can ask the tax office (DGI) for an exemption certificate.',
                'bands': {'lt8': 'Under 8 CV', '8to10': '8 to 10 CV', '11to14': '11 to 14 CV', 'ge15': '15 CV and over'},
                'tax': 'Vignette', 'penalty': 'Penalty (5% up to 30 days, 10% beyond)', 'surcharge': 'Surcharge (5% then 0.5% a month)', 'min': 'Minimum total of penalties', 'total': 'Total to pay',
                'lateNote': 'Estimate: any month started counts as a full month. Late payment found at a road check can cost much more (100% penalty).',
                'onTime': 'Pay from 1 to 31 January 2027, online, at a cash machine or at a payment agent. There is no paper sticker: the receipt is your proof.'},
        'grid_h': '2027 vignette rates', 'grid_head': ['Fiscal horsepower', 'Petrol', 'Diesel'],
        'grid_p': 'The amount depends only on the fiscal horsepower and the fuel on the registration card. Rates have not changed since 2018: the 2027 Finance Law does not touch the vignette.',
        'bands': ['Under 8 CV', '8 to 10 CV', '11 to 14 CV', '15 CV and over'],
        'when_h': 'When and how to pay', 'when': ['From 1 to 31 January 2027 for a car already on the road. 31 January 2027 is a Sunday: pay online if you leave it to the last minute.',
                                               'Online on vignette.ma or mavignette.ma, on your bank’s website or app, at a cash machine, or in cash at a payment agent (Cash Plus, Wafacash, Barid Cash…).',
                                               'Keep the receipt: there is no sticker for the windscreen any more.'],
        'new_h': 'Car bought during the year', 'new_p': 'For a new car, the vignette is due within 60 days of filing the registration file, pro rata of the months left (a month started counts in full). Example: a 6 CV diesel put on the road in July pays {a} for the year.',
        'late_h': 'Penalties if you pay late', 'late_p': 'After 31 January you pay a 5% penalty (if no more than 30 days late) or 10%, plus a 5% surcharge for the first month and 0.5% for each further month, with a MAD 100 minimum.',
        'late_head': ['Vignette', 'Late by', 'Penalties', 'Total'], 'days': '{d} days',
        'old_h': 'Car over 10 years old: unpaid vignettes wiped in 2027', 'old_p': 'The 2027 Finance Law has a measure for cars over 10 years old: if you pay, between 1 January and 31 December 2027, the vignette of the last year due, the vignettes of earlier years and their penalties are cancelled. Check with the tax office (DGI) before paying.',
        'ex_h': 'Who does not pay the vignette?', 'ex': ['electric and hybrid cars;', 'licensed taxis and public transport vehicles;', 'collection vehicles;', 'people with disabilities, on a DGI certificate.'],
        'faq': [('How much is the 2027 vignette for a diesel car under 8 CV?', 'MAD 700. For a petrol car under 8 CV, it is MAD 350.'),
                ('What is the deadline to pay the 2027 vignette?', '31 January 2027. After that, penalties are added (5% or 10%, plus 5% for the first month and 0.5% a month after, MAD 100 minimum).'),
                ('Do hybrid cars pay the vignette?', 'No. Hybrid cars, plug-in or not, and electric cars are exempt.'),
                ('Does the vignette go up in 2027?', 'No. The 2027 Finance Law does not change the rates. It does raise the duty paid at first registration of new cars worth more than MAD 600,000.')],
        'src': ['Tax code (CGI), articles 260 to 262 (special annual vehicle tax) and 208 (penalties).',
                'Finance Law no. 60-26 for 2027 (Official Bulletin no. 7568 bis of 11 December 2026): no change to the rates; article 247-XXXIX for vehicles over 10 years old.',
                'Tax office (DGI), notice on the payment period (January 2026).', 'Computed with the MITHQAL engine, checked on 15 December 2026.'],
    },
    'ar': {
        'title': 'الضريبة على السيارات (لافينييت) 2027 بالمغرب: التعريفة والحساب وغرامات التأخير | MITHQAL',
        'desc': 'كم تؤدي عن لافينييت 2027؟ التعريفة حسب القوة الجبائية ونوع الوقود (من 350 إلى 20.000 درهم)، تؤدى قبل 31 يناير 2027، والغرامات إذا تأخرت.',
        'h1': 'الضريبة على السيارات (لافينييت) 2027: كم تؤدي وإلى متى',
        'lede': 'أدخل القوة الجبائية لسيارتك (في البطاقة الرمادية) ونوع الوقود: ترى مبلغ لافينييت 2027، وإذا تأخرت في الأداء، كلفة الغرامات.',
        'f': {'cv': 'القوة الجبائية (حصان، في البطاقة الرمادية)', 'fuel': 'نوع الوقود', 'days': 'أيام التأخير بعد 31 يناير (0 إذا أديت في الأجل)'},
        'fuels': [('petrol', 'بنزين'), ('diesel', 'ديزل'), ('hybrid', 'هجينة'), ('electric', 'كهربائية')],
        'fine': 'سيارة خاصة وزنها 3.000 كلغ أو أقل. التعريفة حسب المادة 262 من المدونة العامة للضرائب، دون تغيير في 2027.',
        'res': {'k': 'لافينييت 2027', 'none': 'أدخل القوة الجبائية لسيارتك.', 'exempt': 'السيارات الهجينة والكهربائية معفاة من لافينييت. يمكنك طلب شهادة الإعفاء من المديرية العامة للضرائب.',
                'bands': {'lt8': 'أقل من 8 أحصنة', '8to10': 'من 8 إلى 10 أحصنة', '11to14': 'من 11 إلى 14 حصانًا', 'ge15': '15 حصانًا فما فوق'},
                'tax': 'لافينييت', 'penalty': 'الغرامة (5٪ حتى 30 يومًا، 10٪ بعدها)', 'surcharge': 'الزيادة (5٪ ثم 0,5٪ عن كل شهر)', 'min': 'الحد الأدنى لمجموع الغرامات', 'total': 'المجموع المستحق',
                'lateNote': 'تقدير: كل شهر بدأ يحسب شهرًا كاملًا. التأخير المضبوط أثناء المراقبة قد يكلف أكثر بكثير (غرامة 100٪).',
                'onTime': 'تؤدى من فاتح إلى 31 يناير 2027، عبر الإنترنت أو الشباك الآلي أو لدى وكيل أداء. لا توجد ملصقة ورقية: الوصل هو الحجة.'},
        'grid_h': 'تعريفة لافينييت 2027', 'grid_head': ['القوة الجبائية', 'بنزين', 'ديزل'],
        'grid_p': 'يتوقف المبلغ فقط على القوة الجبائية ونوع الوقود المسجلين في البطاقة الرمادية. لم تتغير التعريفة منذ 2018: قانون المالية 2027 لا يغيّر لافينييت.',
        'bands': ['أقل من 8 أحصنة', 'من 8 إلى 10 أحصنة', 'من 11 إلى 14 حصانًا', '15 حصانًا فما فوق'],
        'when_h': 'متى وكيف تؤدي', 'when': ['من فاتح إلى 31 يناير 2027 بالنسبة للسيارة المتداولة. يصادف 31 يناير 2027 يوم أحد: أدِّ عبر الإنترنت إذا انتظرت آخر لحظة.',
                                       'عبر الإنترنت في vignette.ma أو mavignette.ma، أو موقع بنكك أو تطبيقه، أو الشباك الآلي، أو نقدًا لدى وكيل أداء (كاش بلوس، وفاكاش، بريد كاش…).',
                                       'احتفظ بالوصل: لم تعد هناك ملصقة على الزجاج.'],
        'new_h': 'سيارة مشتراة خلال السنة', 'new_p': 'بالنسبة لسيارة جديدة، تستحق لافينييت داخل 60 يومًا من إيداع ملف البطاقة الرمادية، بحسب الأشهر المتبقية (كل شهر بدأ يحسب كاملًا). مثال: سيارة ديزل بقوة 6 أحصنة تسير منذ يوليوز تؤدي {a} عن السنة.',
        'late_h': 'الغرامات عند التأخير', 'late_p': 'بعد 31 يناير تؤدي غرامة 5٪ (إذا لم يتجاوز التأخير 30 يومًا) أو 10٪، زائد 5٪ عن الشهر الأول و0,5٪ عن كل شهر بعده، بحد أدنى 100 درهم.',
        'late_head': ['لافينييت', 'التأخير', 'الغرامات', 'المجموع'], 'days': '{d} يومًا',
        'old_h': 'سيارة عمرها أكثر من 10 سنوات: محو الضرائب غير المؤداة في 2027', 'old_p': 'ينص قانون المالية 2027 على إجراء للسيارات التي يفوق عمرها 10 سنوات: إذا أديت بين فاتح يناير و31 دجنبر 2027 ضريبة آخر سنة مستحقة، تُلغى ضرائب السنوات السابقة وغراماتها. استفسر لدى المديرية العامة للضرائب قبل الأداء.',
        'ex_h': 'من لا يؤدي لافينييت؟', 'ex': ['السيارات الكهربائية والهجينة؛', 'سيارات الأجرة ومركبات النقل العمومي المرخصة؛', 'مركبات المجموعات (السيارات القديمة المصنفة)؛', 'الأشخاص في وضعية إعاقة، بشهادة من المديرية العامة للضرائب.'],
        'faq': [('كم ثمن لافينييت 2027 لسيارة ديزل أقل من 8 أحصنة؟', '700 درهم. وبالنسبة لسيارة بنزين أقل من 8 أحصنة: 350 درهمًا.'),
                ('ما هو آخر أجل لأداء لافينييت 2027؟', '31 يناير 2027. بعده تضاف الغرامات (5٪ أو 10٪، زائد 5٪ عن الشهر الأول و0,5٪ عن كل شهر بعده، بحد أدنى 100 درهم).'),
                ('هل تؤدي السيارات الهجينة لافينييت؟', 'لا. السيارات الهجينة، القابلة للشحن أو لا، والسيارات الكهربائية معفاة.'),
                ('هل ترتفع لافينييت في 2027؟', 'لا. قانون المالية 2027 لا يغيّر التعريفة. لكنه يرفع الرسم المؤدى عند أول تسجيل للسيارات الجديدة التي تفوق قيمتها 600.000 درهم.')],
        'src': ['المدونة العامة للضرائب، المواد من 260 إلى 262 (الضريبة الخصوصية السنوية على المركبات) والمادة 208 (الغرامات).',
                'قانون المالية رقم 60.26 للسنة المالية 2027 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026): دون تغيير في التعريفة؛ المادة 247-XXXIX للمركبات التي يفوق عمرها 10 سنوات.',
                'المديرية العامة للضرائب، بلاغ حول فترة الأداء (يناير 2026).', 'حسابات بمحرك MITHQAL، تم التحقق منها في 15 دجنبر 2026.'],
    },
}

# ======================================================================== rental income
RN = {
    'fr': {
        'title': 'Impôt sur les loyers au Maroc 2027 : calcul de l’IR sur revenus fonciers | MITHQAL',
        'desc': 'Combien d’impôt sur tes loyers ? Abattement de 40 %, barème de l’IR 2027 avec ton salaire (et 2026 pour comparer), option à 20 %, retenue à la source de 10 % ou 15 % et seuil de 60 000 DH depuis 2027.',
        'h1': 'Impôt sur les loyers au Maroc : combien tu paies sur tes revenus fonciers',
        'lede': 'Entre le loyer mensuel que tu touches et, si tu es salarié, ton salaire brut : tu vois l’impôt dû sur tes loyers, au barème ou avec l’option à 20 %.',
        'f': {'year': 'Année', 'rent': 'Loyer brut mensuel encaissé (DH)', 'gross': 'Ton salaire brut mensuel (DH, 0 si aucun)', 'dep': 'Personnes à charge'},
        'fine': 'Location d’un logement ou d’un local, propriétaire personne physique. L’impôt sur les loyers s’ajoute à celui de ton salaire, car les deux revenus sont imposés ensemble.',
        'res': {'k': 'Impôt dû sur tes loyers, par an', 'none': 'Entre le loyer mensuel que tu encaisses.', 'sub': 'soit {m} par mois, {p} de tes loyers',
                'gross': 'Loyers bruts de l’année', 'allow': 'Abattement forfaitaire de 40 %', 'net': 'Revenu foncier imposable', 'marginal': 'Ton taux marginal avec les loyers', 'flat': 'Avec l’option à 20 % (si ton locataire est une entreprise)',
                'bestFlat': 'Ici, l’option à 20 % coûte moins cher. Elle n’est possible que pour les loyers soumis à la retenue à la source (locataire entreprise ou professionnel).',
                'bestScale': 'Ici, le barème avec l’abattement de 40 % coûte moins cher que l’option à 20 %.',
                'wh': 'Si ton locataire est une entreprise, il retient {p} de chaque loyer (soit {a} sur l’année) et le verse aux impôts. Cette retenue se déduit de l’impôt calculé ci-dessus.',
                'noWh': 'Pas de retenue à la source : tes loyers ne dépassent pas {s} par an. Tu déclares quand même tes loyers chaque année.'},
        'how_h': 'Comment sont imposés tes loyers', 'how': ['On part du loyer brut encaissé dans l’année (charges locatives payées par le locataire non comprises).',
                                                         'On retire un abattement forfaitaire de 40 % : il reste 60 % du loyer, le revenu foncier imposable.',
                                                         'Ce revenu s’ajoute à tes autres revenus (salaire, par exemple) et l’ensemble est imposé au barème de l’IR de l’année.',
                                                         'L’impôt dû sur les loyers est la différence entre l’impôt avec et sans les loyers. Si tu es salarié, tes loyers sont donc imposés à ton taux marginal.'],
        'alone_h': 'Impôt sur les loyers sans autre revenu', 'alone_head': ['Loyer mensuel', 'Impôt 2027 / an', 'Impôt 2026 / an', 'Option 20 % / an'],
        'alone_p': 'Sans autre revenu, tes loyers ne paient rien tant que 60 % du loyer annuel reste sous la tranche exonérée : 60 000 DH en 2027 (40 000 DH en 2026). Depuis 2027, un loyer de 8 333 DH par mois reste donc sans impôt.',
        'sal_h': 'Impôt sur les loyers pour un salarié à 10 000 DH brut', 'sal_head': ['Loyer mensuel', 'Impôt 2027 / an', 'Impôt 2026 / an', 'Option 20 % / an'],
        'sal_p': 'Avec un salaire de 10 000 DH brut par mois, tes loyers s’ajoutent à un revenu déjà imposé : chaque dirham de loyer imposable est taxé au taux de ta tranche. Exemple en 2027 : 4 000 DH de loyer par mois coûtent {t} d’impôt par an, contre {f} avec l’option à 20 %.',
        'opt_h': 'L’option à 20 % : quand la choisir', 'opt_p': 'Si ton locataire est une entreprise ou un professionnel qui retient l’impôt à la source, tu peux opter pour une imposition définitive à 20 % du loyer brut. Tu n’as alors plus de déclaration annuelle à faire pour ces loyers. L’option est intéressante quand ton taux marginal est élevé (34 % ou 37 %), car 20 % du brut équivaut à environ 33 % du revenu après abattement.',
        'wh_h': 'Retenue à la source : ce qui a changé en 2027', 'wh_p': 'Une entreprise ou un professionnel qui te loue un bien retient 10 % du loyer (15 % si les loyers atteignent 120 000 DH par an) et le verse aux impôts. Cette retenue n’est pas définitive : elle se déduit de l’impôt de ta déclaration. La loi de finances 2027 a relevé le seuil sous lequel il n’y a pas de retenue : 60 000 DH de loyers par an au lieu de 40 000 DH, pour les loyers versés depuis le 1er janvier 2027.',
        'decl_h': 'Déclarer tes loyers', 'decl_p': 'Tu déclares tes revenus fonciers de l’année avant le 1er mars de l’année suivante, en ligne sur le portail de la DGI (SIMPL-IR), même si tes loyers sont faibles ou ont subi une retenue. Seuls les loyers soumis à l’option à 20 % en sont dispensés.',
        'faq': [('Quel est l’abattement sur les revenus fonciers au Maroc ?', 'Un abattement forfaitaire de 40 % sur le loyer brut. Seuls 60 % de tes loyers sont imposés au barème de l’IR.'),
                ('Je suis salarié et je loue un appartement : combien d’impôt sur le loyer ?', 'Tes loyers après abattement s’ajoutent à ton salaire : ils sont imposés à ton taux marginal. Le calculateur ci-dessus fait le calcul exact avec ton salaire.'),
                ('Faut-il déclarer des loyers de moins de 60 000 DH par an ?', 'Oui. Tu déclares tes loyers chaque année avant le 1er mars, même faibles. Le seuil de 60 000 DH (40 000 DH en 2026) concerne seulement la retenue à la source par un locataire entreprise.'),
                ('Qu’est-ce qui a changé pour les loyers en 2027 ?', 'Le barème de l’IR 2027 exonère les 60 000 premiers dirhams de revenu imposable, et la retenue à la source ne s’applique plus aux loyers de 60 000 DH ou moins par an.')],
        'src': ['Code général des impôts, articles 61 à 64 (revenus fonciers, abattement de 40 %), 73 (barème et taux de 10 %, 15 % et 20 %), 160 bis (retenue à la source) et 82 (déclaration).',
                'Loi de finances n° 60-26 pour 2027 (Bulletin officiel n° 7568 bis du 11 décembre 2026) : barème 2027 et seuil de retenue porté à 60 000 DH.',
                'Calculs faits avec le moteur MITHQAL, vérifiés le 15 décembre 2026. Estimation pour une personne physique ; frais réels non déductibles.'],
    },
    'en': {
        'title': 'Tax on rental income in Morocco 2027: income tax calculator | MITHQAL',
        'desc': 'How much tax on your rent? 40% allowance, 2027 income tax scale with your salary (and 2026 for comparison), 20% flat option, 10% or 15% withholding and the MAD 60,000 threshold since 2027.',
        'h1': 'Tax on rental income in Morocco: how much you pay on your rent',
        'lede': 'Enter the monthly rent you receive and, if you are an employee, your gross salary: you see the tax due on your rent, with the scale or the 20% flat option.',
        'f': {'year': 'Year', 'rent': 'Gross monthly rent received (MAD)', 'gross': 'Your monthly gross salary (MAD, 0 if none)', 'dep': 'Dependants'},
        'fine': 'Renting out a home or premises, individual owner. Tax on your rent comes on top of the tax on your salary, as both incomes are taxed together.',
        'res': {'k': 'Tax due on your rent, per year', 'none': 'Enter the monthly rent you receive.', 'sub': 'i.e. {m} a month, {p} of your rent',
                'gross': 'Gross rent for the year', 'allow': '40% flat allowance', 'net': 'Taxable rental income', 'marginal': 'Your marginal rate with the rent', 'flat': 'With the 20% option (if your tenant is a company)',
                'bestFlat': 'Here, the 20% option costs less. It is only available for rent subject to withholding (company or business tenant).',
                'bestScale': 'Here, the scale with the 40% allowance costs less than the 20% option.',
                'wh': 'If your tenant is a company, it withholds {p} of each payment ({a} over the year) and pays it to the tax office. This is deducted from the tax above.',
                'noWh': 'No withholding: your rent does not exceed {s} a year. You still declare your rent every year.'},
        'how_h': 'How your rent is taxed', 'how': ['Start from the gross rent received in the year (service charges paid by the tenant excluded).',
                                                'Remove a 40% flat allowance: 60% of the rent is left, your taxable rental income.',
                                                'This income is added to your other income (salary, for instance) and the total is taxed with the income tax scale of the year.',
                                                'The tax due on the rent is the difference between the tax with and without the rent. If you are an employee, your rent is therefore taxed at your marginal rate.'],
        'alone_h': 'Tax on rent with no other income', 'alone_head': ['Monthly rent', 'Tax 2027 / year', 'Tax 2026 / year', '20% option / year'],
        'alone_p': 'With no other income, your rent pays nothing as long as 60% of the annual rent stays within the tax-free band: MAD 60,000 in 2027 (MAD 40,000 in 2026). Since 2027, a rent of MAD 8,333 a month stays tax-free.',
        'sal_h': 'Tax on rent for an employee earning MAD 10,000 gross', 'sal_head': ['Monthly rent', 'Tax 2027 / year', 'Tax 2026 / year', '20% option / year'],
        'sal_p': 'With a gross salary of MAD 10,000 a month, your rent comes on top of income already taxed: each dirham of taxable rent is taxed at your bracket’s rate. Example in 2027: MAD 4,000 of rent a month costs {t} of tax a year, against {f} with the 20% option.',
        'opt_h': 'The 20% option: when to choose it', 'opt_p': 'If your tenant is a company or a business that withholds tax, you can opt for a final 20% tax on the gross rent. You then have no annual return to file for that rent. The option pays off when your marginal rate is high (34% or 37%), as 20% of the gross is about 33% of the income after the allowance.',
        'wh_h': 'Withholding: what changed in 2027', 'wh_p': 'A company or business renting from you withholds 10% of the rent (15% if rent reaches MAD 120,000 a year) and pays it to the tax office. It is not final: it is deducted from the tax in your return. The 2027 Finance Law raised the threshold below which there is no withholding: MAD 60,000 of rent a year instead of MAD 40,000, for rent paid since 1 January 2027.',
        'decl_h': 'Declaring your rent', 'decl_p': 'You declare the rental income of the year before 1 March of the following year, online on the DGI portal (SIMPL-IR), even if the rent is small or was withheld. Only rent under the 20% option is exempt from filing.',
        'faq': [('What is the allowance on rental income in Morocco?', 'A 40% flat allowance on the gross rent. Only 60% of your rent is taxed with the income tax scale.'),
                ('I am an employee and rent out a flat: how much tax on the rent?', 'Your rent after the allowance is added to your salary: it is taxed at your marginal rate. The calculator above does the exact sum with your salary.'),
                ('Do I declare rent below MAD 40,000 a year?', 'Yes. You declare your rent every year before 1 March, even if small. The MAD 40,000 threshold (MAD 60,000 from 2027) only concerns withholding by a company tenant.'),
                ('What changed for rent in 2027?', 'The 2027 income tax scale exempts the first MAD 60,000 of taxable income, and withholding no longer applies to rent of MAD 60,000 or less a year.')],
        'src': ['Tax code (CGI), articles 61 to 64 (rental income, 40% allowance), 73 (scale and 10%, 15% and 20% rates), 160 bis (withholding) and 82 (return).',
                'Finance Law no. 60-26 for 2027 (Official Bulletin no. 7568 bis of 11 December 2026): 2027 scale and withholding threshold raised to MAD 60,000.',
                'Computed with the MITHQAL engine, checked on 15 December 2026. Estimate for an individual; actual costs are not deductible.'],
    },
    'ar': {
        'title': 'الضريبة على الكراء في المغرب 2027: حساب الضريبة على الدخول العقارية | MITHQAL',
        'desc': 'كم تؤدي من ضريبة على مداخيل الكراء؟ خصم 40٪، جدول الضريبة على الدخل 2027 مع راتبك (و2026 للمقارنة)، خيار 20٪، الاقتطاع من المنبع 10٪ أو 15٪ وعتبة 60.000 درهم منذ 2027.',
        'h1': 'الضريبة على الكراء في المغرب: كم تؤدي على دخولك العقارية',
        'lede': 'أدخل مبلغ الكراء الشهري الذي تقبضه، وإذا كنت أجيرًا راتبك الإجمالي: ترى الضريبة المستحقة على الكراء، بالجدول أو بخيار 20٪.',
        'f': {'year': 'السنة', 'rent': 'الكراء الإجمالي الشهري المقبوض (درهم)', 'gross': 'راتبك الإجمالي الشهري (درهم، 0 إذا لم يكن)', 'dep': 'الأشخاص المتكفل بهم'},
        'fine': 'كراء مسكن أو محل، المالك شخص ذاتي. تضاف الضريبة على الكراء إلى ضريبة راتبك، لأن الدخلين يخضعان للضريبة معًا.',
        'res': {'k': 'الضريبة المستحقة على الكراء في السنة', 'none': 'أدخل مبلغ الكراء الشهري الذي تقبضه.', 'sub': 'أي {m} في الشهر، {p} من مداخيل الكراء',
                'gross': 'الكراء الإجمالي للسنة', 'allow': 'الخصم الجزافي 40٪', 'net': 'الدخل العقاري الخاضع للضريبة', 'marginal': 'سعرك الهامشي مع الكراء', 'flat': 'مع خيار 20٪ (إذا كان المكتري شركة)',
                'bestFlat': 'هنا، خيار 20٪ أقل كلفة. ولا يمكن اختياره إلا للكراء الخاضع للاقتطاع من المنبع (مكترٍ شركة أو مهني).',
                'bestScale': 'هنا، الجدول مع خصم 40٪ أقل كلفة من خيار 20٪.',
                'wh': 'إذا كان المكتري شركة، فإنه يقتطع {p} من كل كراء (أي {a} في السنة) ويدفعه لإدارة الضرائب. ويُخصم هذا الاقتطاع من الضريبة المحسوبة أعلاه.',
                'noWh': 'لا اقتطاع من المنبع: لا يتجاوز كراؤك {s} في السنة. ومع ذلك تصرح بكرائك كل سنة.'},
        'how_h': 'كيف يخضع الكراء للضريبة', 'how': ['ننطلق من الكراء الإجمالي المقبوض خلال السنة (دون التكاليف التي يؤديها المكتري).',
                                                 'نخصم خصمًا جزافيًا بنسبة 40٪: يبقى 60٪ من الكراء، وهو الدخل العقاري الخاضع للضريبة.',
                                                 'يضاف هذا الدخل إلى دخولك الأخرى (الراتب مثلًا) ويخضع المجموع لجدول الضريبة على الدخل للسنة.',
                                                 'الضريبة المستحقة على الكراء هي الفرق بين الضريبة مع الكراء وبدونه. إذا كنت أجيرًا، يخضع كراؤك إذن لسعرك الهامشي.'],
        'alone_h': 'الضريبة على الكراء دون دخل آخر', 'alone_head': ['الكراء الشهري', 'ضريبة 2027 / سنة', 'ضريبة 2026 / سنة', 'خيار 20٪ / سنة'],
        'alone_p': 'دون دخل آخر، لا يؤدي كراؤك شيئًا ما دام 60٪ من الكراء السنوي داخل الشريحة المعفاة: 60.000 درهم في 2027 (40.000 درهم في 2026). ومنذ 2027، يبقى كراء 8.333 درهمًا في الشهر دون ضريبة.',
        'sal_h': 'الضريبة على الكراء لأجير براتب 10.000 درهم إجمالي', 'sal_head': ['الكراء الشهري', 'ضريبة 2027 / سنة', 'ضريبة 2026 / سنة', 'خيار 20٪ / سنة'],
        'sal_p': 'مع راتب إجمالي قدره 10.000 درهم في الشهر، يضاف كراؤك إلى دخل خاضع أصلًا للضريبة: كل درهم من الكراء الخاضع يخضع لسعر شريحتك. مثال في 2027: كراء 4.000 درهم في الشهر يكلف {t} من الضريبة في السنة، مقابل {f} مع خيار 20٪.',
        'opt_h': 'خيار 20٪: متى تختاره', 'opt_p': 'إذا كان المكتري شركة أو مهنيًا يقتطع الضريبة من المنبع، يمكنك اختيار ضريبة نهائية بنسبة 20٪ من الكراء الإجمالي. وفي هذه الحالة لا تصرح بهذا الكراء سنويًا. ويكون الخيار مفيدًا عندما يكون سعرك الهامشي مرتفعًا (34٪ أو 37٪)، لأن 20٪ من الإجمالي تعادل حوالي 33٪ من الدخل بعد الخصم.',
        'wh_h': 'الاقتطاع من المنبع: ما الذي تغيّر في 2027', 'wh_p': 'الشركة أو المهني الذي يكتري منك عقارًا يقتطع 10٪ من الكراء (15٪ إذا بلغ الكراء 120.000 درهم في السنة) ويدفعها لإدارة الضرائب. وهذا الاقتطاع ليس نهائيًا: يُخصم من الضريبة في تصريحك. ورفع قانون المالية 2027 العتبة التي لا يطبق تحتها الاقتطاع: 60.000 درهم من الكراء في السنة بدل 40.000 درهم، للكراء المؤدى منذ فاتح يناير 2027.',
        'decl_h': 'التصريح بالكراء', 'decl_p': 'تصرح بدخولك العقارية للسنة قبل فاتح مارس من السنة الموالية، عبر بوابة المديرية العامة للضرائب (SIMPL-IR)، حتى لو كان الكراء ضعيفًا أو خضع للاقتطاع. وحده الكراء الخاضع لخيار 20٪ معفى من التصريح.',
        'faq': [('ما هو الخصم على الدخول العقارية في المغرب؟', 'خصم جزافي بنسبة 40٪ من الكراء الإجمالي. لا يخضع للضريبة إلا 60٪ من كرائك حسب جدول الضريبة على الدخل.'),
                ('أنا أجير وأكري شقة: كم أؤدي من ضريبة على الكراء؟', 'يضاف كراؤك بعد الخصم إلى راتبك: يخضع لسعرك الهامشي. الحاسبة أعلاه تحسب المبلغ الدقيق مع راتبك.'),
                ('هل أصرح بكراء أقل من 40.000 درهم في السنة؟', 'نعم. تصرح بكرائك كل سنة قبل فاتح مارس، حتى لو كان ضعيفًا. عتبة 40.000 درهم (60.000 درهم ابتداء من 2027) تهم فقط الاقتطاع من المنبع من طرف مكترٍ شركة.'),
                ('ما الذي تغيّر بالنسبة للكراء في 2027؟', 'يعفي جدول الضريبة على الدخل 2027 أول 60.000 درهم من الدخل الخاضع، ولم يعد الاقتطاع من المنبع يطبق على الكراء الذي لا يتجاوز 60.000 درهم في السنة.')],
        'src': ['المدونة العامة للضرائب، المواد 61 إلى 64 (الدخول العقارية، خصم 40٪)، و73 (الجدول وأسعار 10٪ و15٪ و20٪)، و160 مكرر (الاقتطاع من المنبع)، و82 (التصريح).',
                'قانون المالية رقم 60.26 للسنة المالية 2027 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026): جدول 2027 ورفع عتبة الاقتطاع إلى 60.000 درهم.',
                'حسابات بمحرك MITHQAL، تم التحقق منها في 15 دجنبر 2026. تقدير لشخص ذاتي؛ التكاليف الفعلية غير قابلة للخصم.'],
    },
}
SRC_H = {'fr': 'Sources', 'en': 'Sources', 'ar': 'المصادر'}
YEAR_TXT = {'fr': ('2026 (pour comparer)', '2027 (en vigueur)'), 'en': ('2026 (for comparison)', '2027 (in force)'), 'ar': ('2026 (للمقارنة)', '2027 (الجاري به العمل)')}


def fix(s, l):
    return E(nb(s)) if l == 'fr' else E(s)


def page_vehicle(l):
    t = V[l]
    VD = D['vehicle']
    fields = (num_field('v-cv', t['f']['cv'], 6, 1) + select('v-f', t['f']['fuel'], t['fuels'], 'diesel') + num_field('v-d', t['f']['days'], 0, 1))
    calc = (f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="calc" id="vtax">'
            f'<form class="form card" onsubmit="return false">{fields}<p class="fine" style="margin:0">{E(t["fine"])}</p></form>'
            f'<div class="res" id="result" aria-live="polite"></div></div>{G.share_box(l, "vehicle_tax")}</div></section>\n')
    grid = [[E(t['bands'][i]), m0(b['petrol'], l), m0(b['diesel'], l)] for i, b in enumerate(VD['bands'])]
    late = [[m0(x['tax'], l), E(t['days'].format(d=x['days'])), m2(x['extra'], l), m2(x['total'], l)] for x in VD['late']]
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{fix(t["h1"], l)}</h1>'
            f'<p class="lede">{fix(t["lede"], l)}</p></div></section>\n' + calc +
            f'<section class="sec paper"><div class="wrap prose">'
            f'<h2>{E(t["grid_h"])}</h2><p>{fix(t["grid_p"], l)}</p>{G.table(t["grid_head"], grid)}'
            f'<h2>{E(t["when_h"])}</h2>{lst(t["when"])}'
            f'<h2>{E(t["late_h"])}</h2><p>{fix(t["late_p"], l)}</p>{G.table(t["late_head"], late)}'
            f'<h2>{E(t["old_h"])}</h2><p>{fix(t["old_p"], l)}</p>'
            f'<h2>{E(t["new_h"])}</h2><p>{fix(t["new_p"].format(a=m0(VD["prorata"]["amount"], l)), l)}</p>'
            f'<h2>{E(t["ex_h"])}</h2>{lst(t["ex"])}'
            f'<h2>FAQ</h2>{G.faq_html(t["faq"])}<h2>{E(SRC_H[l])}</h2>{G.src_list(t["src"])}</div></section>\n' + G.related(l, 'vtax'))
    url = f'https://mithqal.ma/{l}{VPATH}'
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {'vtax': t['res']}}
    G.wr(f'{l}{VPATH}index.html', G.build(l, VPATH, t['title'], t['desc'], main, [G.app_ld(t['h1'], url, l), G.faq_ld(t['faq'])],
                                          ['engine/rules.js', 'engine/payroll.js', 'grow.js', 'engine/vehicle.js', 'vignette.js'], i18n))


def page_rent(l):
    t = RN[l]
    RD = D['rent']
    y26, y27 = YEAR_TXT[l]
    fields = (select('r-y', t['f']['year'], [('2027', y27), ('2026', y26)], '2027') + num_field('r-r', t['f']['rent'], 4000, 100) +
              num_field('r-b', t['f']['gross'], 10000, 500) + select('r-d', t['f']['dep'], [(str(i), str(i)) for i in range(7)], '0'))
    calc = (f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="calc" id="rtax">'
            f'<form class="form card" onsubmit="return false">{fields}<p class="fine" style="margin:0">{E(t["fine"])}</p></form>'
            f'<div class="res" id="result" aria-live="polite"></div></div>{G.share_box(l, "rental_income_tax")}</div></section>\n')
    cur = f' ({CUR[l]})'
    alone = [[n0(x['m'], l), n0(x['y27']['scale'], l), n0(x['y26']['scale'], l), n0(x['y27']['flat'], l)] for x in RD['alone']]
    sal = [[n0(x['m'], l), n0(x['y27']['scale'], l), n0(x['y26']['scale'], l), n0(x['y27']['flat'], l)] for x in RD['salary']]
    ex = RD['example']
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{fix(t["h1"], l)}</h1>'
            f'<p class="lede">{fix(t["lede"], l)}</p></div></section>\n' + calc +
            f'<section class="sec paper"><div class="wrap prose">'
            f'<h2>{E(t["how_h"])}</h2><ol class="steps">{"".join(f"<li><p>{fix(x, l)}</p></li>" for x in t["how"])}</ol>'
            f'<h2>{E(t["alone_h"])}</h2><p>{fix(t["alone_p"], l)}</p>{G.table([h + cur for h in t["alone_head"]], alone)}'
            f'<h2>{E(t["sal_h"])}</h2><p>{fix(t["sal_p"].format(t=m0(ex["scaleTax"], l), f=m0(ex["flatTax"], l)), l)}</p>{G.table([h + cur for h in t["sal_head"]], sal)}'
            f'<h2>{E(t["opt_h"])}</h2><p>{fix(t["opt_p"], l)}</p>'
            f'<h2>{E(t["wh_h"])}</h2><p>{fix(t["wh_p"], l)}</p>'
            f'<h2>{E(t["decl_h"])}</h2><p>{fix(t["decl_p"], l)}</p>'
            f'<p><a href="/{l}/income-tax-scale/">{E(TOOL_TXT[l].get("taxscale", ("",))[0] or {"fr": "Barème de l’IR 2027 (et 2026)", "en": "Income tax scale 2027 (and 2026)", "ar": "جدول الضريبة على الدخل 2027 (و2026)"}[l])}</a></p>'
            f'<h2>FAQ</h2>{G.faq_html(t["faq"])}<h2>{E(SRC_H[l])}</h2>{G.src_list(t["src"])}</div></section>\n' + G.related(l, 'rtax'))
    url = f'https://mithqal.ma/{l}{RPATH}'
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {'rtax': t['res']}}
    G.wr(f'{l}{RPATH}index.html', G.build(l, RPATH, t['title'], t['desc'], main, [G.app_ld(t['h1'], url, l), G.faq_ld(t['faq'])],
                                          ['engine/rules.js', 'engine/payroll.js', 'grow.js', 'engine/rent.js', 'rent.js'], i18n))


def patch_sitemap():
    s = G.rd('sitemap.xml')
    for path in (VPATH, RPATH):
        for l in LANGS:
            u = f'https://mithqal.ma/{l}{path}'
            if f'<loc>{u}</loc>' not in s:
                s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>')
    G.wr('sitemap.xml', s)


def patch_footer():
    import glob
    n = 0
    for f in glob.glob(os.path.join(G.ROOT, '*', '**', 'index.html'), recursive=True) + [os.path.join(G.ROOT, 'salary', 'privacy', 'index.html')]:
        rel = os.path.relpath(f, G.ROOT)
        l = rel.split('/')[0] if rel.split('/')[0] in LANGS else None
        if not l:
            continue
        s = o = open(f, encoding='utf-8').read()
        for key, path in (('vtax', VPATH), ('rtax', RPATH)):
            link = f"<li><a href='/{l}{path}'>{E(TOOL_TXT[l][key][0])}</a></li>"
            if '<!--/mq-ftools-->' in s and link not in s:
                s = s.replace('</ul></div><!--/mq-ftools-->', link + '</ul></div><!--/mq-ftools-->', 1)
        if s != o:
            open(f, 'w', encoding='utf-8').write(s)
            n += 1
    return n


if __name__ == '__main__':
    for l in LANGS:
        page_vehicle(l)
        page_rent(l)
    patch_sitemap()
    print('ok', 2 * len(LANGS), 'pages, footer patched on', patch_footer(), 'pages')
