# -*- coding: utf-8 -*-
"""Content lot 4 (15/12/2026): home loan simulator (monthly payment, borrowing capacity, buying costs, direct housing aid), in fr/en/ar.
Idempotent. Run after any change to assets/engine/loan.js or to the texts below:

    node _tools/grow_numbers.js > /tmp/mq_numbers.json
    node _tools/lot4_numbers.js > /tmp/mq_lot4.json
    python3 _tools/lot4.py /tmp/mq_numbers.json /tmp/mq_lot4.json
    then og.py --missing (share image) and build_search.py, in that order.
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
PATH = '/home-loan/'
EX = D['example']


def m(x, l):
    return money(x, l)


def n0(x, l):
    """Whole number, no currency."""
    return re.sub(r'[.,]00$', '', money(round(x), l, False))


def m0(x, l):
    return n0(x, l) + ' ' + CUR[l] if l != 'en' else 'MAD ' + n0(x, l)


def nb(s):
    return re.sub(r' ([:?!%;])', ' \\1', s)


def lst(items):
    return '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'


def num_field(id_, label, value, step=100):
    return f'<label class="fld"><span>{E(label)}</span><input id="{id_}" type="number" inputmode="decimal" min="0" step="{step}" value="{value}"></label>'


def year_select(id_, label, years, sel):
    o = ''.join(f'<option value="{y}"{" selected" if y == sel else ""}>{y}</option>' for y in years)
    return f'<label class="fld"><span>{E(label)}</span><select id="{id_}">{o}</select></label>'


T = {
    'fr': {
        'title': 'Simulateur crédit immobilier Maroc 2026 : mensualité, capacité d’emprunt et frais | MITHQAL',
        'desc': 'Calcule ta mensualité (TVA sur les intérêts comprise), ce que tu peux emprunter avec ton salaire, les frais d’achat (4 % + conservation foncière + notaire) et l’aide directe au logement.',
        'h1': 'Simulateur de crédit immobilier au Maroc : mensualité, capacité d’emprunt et frais',
        'lede': 'Entre le prix du logement, ton apport et la durée : tu vois ta mensualité avec la TVA sur les intérêts, le coût total du crédit, les frais d’achat et, si tu donnes ton salaire net, ce que la banque peut te prêter.',
        'f': {'price': 'Prix du logement (DH)', 'down': 'Apport personnel (DH)', 'years': 'Durée (années)', 'rate': 'Taux annuel hors TVA (%)',
              'ins': 'Assurance décès-invalidité (% par an)', 'income': 'Ton salaire net mensuel (DH, facultatif)', 'other': 'Autres crédits en cours (DH par mois)'},
        'fine': 'Taux par défaut : 5 % hors TVA, proche de la moyenne des crédits immobiliers relevée par Bank Al-Maghrib (4,99 % au 3e trimestre 2026). Ta banque te donnera ton taux réel. Les frais de notaire sont une estimation.',
        'res': {'k': 'Mensualité totale', 'sub': 'Crédit {p} + assurance {i}', 'loan': 'Montant emprunté', 'pay': 'Mensualité du crédit (TVA comprise)', 'ins': 'Assurance par mois',
                'cost': 'Coût total du crédit (intérêts + TVA + assurance)', 'vat': 'dont TVA sur les intérêts', 'fy': 'Intérêts payés la 1re année',
                'debt_h': 'Avec ton salaire', 'ratio': 'Taux d’endettement', 'ok': 'Sous le plafond de 40 % appliqué par les banques.', 'over': 'Au-dessus de 40 % : la banque risque de refuser. Augmente l’apport ou la durée.',
                'budget': 'Mensualité maximale (40 %)', 'max': 'Montant maximum empruntable (même taux et durée)',
                'fees_h': 'Frais d’achat estimés', 'registration': 'Droits d’enregistrement (4 %)', 'landRegistry': 'Conservation foncière (1,5 %)', 'notary': 'Notaire (≈ 1 % + TVA)',
                'mortgage': 'Inscription de l’hypothèque', 'bankFile': 'Frais de dossier bancaire', 'feesTotal': 'Total des frais', 'cash': 'Apport total à prévoir (apport + frais)',
                'aid': 'Aide directe au logement possible : {a}, si tu remplis les conditions (premier logement neuf, résidence principale).', 'noaid': 'Pas d’aide directe au-delà de 700.000 DH.',
                'none': 'Entre un prix supérieur à ton apport pour voir ta mensualité.'},
        'pay_h': 'Mensualités selon le montant et la durée',
        'pay_head': ['Montant emprunté', '15 ans', '20 ans', '25 ans'],
        'pay_note': 'Taux de {r} hors TVA, soit {t} avec la TVA de 10 % sur les intérêts. Assurance non comprise.',
        'cap_h': 'Combien peux-tu emprunter avec ton salaire ?',
        'cap_p': 'Les banques marocaines limitent l’ensemble de tes mensualités de crédit à 40 % de ton revenu net. Ce tableau donne le montant maximum, sans autre crédit en cours et hors assurance.',
        'cap_head': ['Salaire net mensuel', 'Mensualité max (40 %)', 'Sur 20 ans', 'Sur 25 ans'],
        'cap_link': 'Tu ne connais que ton brut ?', 'cap_a': 'Calcule ton salaire net',
        'vat_h': 'Pourquoi ta mensualité contient de la TVA',
        'vat_p': 'Au Maroc, les intérêts bancaires supportent une TVA de 10 %. Un taux affiché à {r} hors taxes te coûte donc {t} en réalité. Sur notre exemple, la TVA représente {v} sur toute la durée du prêt.',
        'rate_h': 'Ce que change un point de taux',
        'rate_head': ['Taux hors TVA', 'Mensualité (500.000 DH sur 25 ans)', 'Coût total des intérêts'],
        'fees_h': 'Les frais d’achat : compte 7 à 8 % du prix',
        'fees_p': 'En plus du prix, tu paies des droits et des frais, en général avec ton apport, car la banque finance rarement ces montants. Exemple pour un logement de {p} financé par un prêt de {l} :',
        'fees_head': ['Poste', 'Montant'],
        'fees_total': 'Total, soit {s} du prix',
        'fees_note': 'Conservation foncière : 1,5 % du prix + 100 DH (minimum 500 DH), plus 100 DH de certificat. Hypothèque : 0,5 % jusqu’à 250.000 DH empruntés, 1,5 % de 250.001 à 5.000.000 DH, plus 100 DH. Frais de dossier : 0,1 % du prêt au maximum, plus TVA. Les honoraires du notaire varient : demande un devis.',
        'aid_h': 'L’aide directe au logement (Daam Sakane)',
        'aid_p': 'L’État verse une aide unique à l’achat d’un logement neuf destiné à ta résidence principale, sans condition de revenu : 100.000 DH si le prix ne dépasse pas 300.000 DH, 70.000 DH s’il est compris entre 300.000 et 700.000 DH. Le programme court de 2024 à 2028.',
        'aid_c': ['être de nationalité marocaine, au Maroc ou à l’étranger ;', 'ne pas déjà posséder de logement au Maroc et n’avoir jamais reçu d’aide de l’État pour se loger ;',
                  'acheter un logement neuf, en première vente ;', 'l’habiter comme résidence principale pendant 5 ans, avec une hypothèque au profit de l’État ; sinon l’aide est à rembourser.'],
        'aid_how': 'La demande se fait sur le site officiel daamsakane.ma, avant la signature chez le notaire.',
        'ir_h': 'Tes intérêts réduisent ton impôt',
        'ir_p': 'Pour ta résidence principale, les intérêts du prêt (TVA comprise) se déduisent de ton revenu global imposable, dans la limite de 10 % de ce revenu (article 28-II du CGI). Dans notre exemple, tu paies {fy} d’intérêts la première année : selon ton salaire, une partie de ton IR peut t’être restituée.',
        'ex_h': 'Exemple complet',
        'ex_p': 'Logement à {p}, apport de {d}, prêt de {l} sur 25 ans à {r} hors TVA, assurance à {i} par an : la mensualité totale est de {mt} ({mp} de crédit et {mi} d’assurance). Le crédit coûte {c} au total. Avec un salaire net de 12.000 DH, le taux d’endettement est de {dr} : la banque pourrait prêter jusqu’à {mx}.',
        'faq': [('Combien emprunter avec 10.000 DH de salaire net ?', 'Avec la règle des 40 %, ta mensualité peut aller jusqu’à 4.000 DH. À 5 % hors TVA, cela permet d’emprunter environ {c10} sur 25 ans, sans autre crédit en cours et hors assurance.'),
                ('Le taux annoncé par la banque comprend-il la TVA ?', 'En général non : les banques affichent un taux hors taxes. Ajoute 10 % de TVA sur les intérêts : 5 % hors TVA deviennent 5,5 % en réalité.'),
                ('Quel apport faut-il pour un crédit immobilier ?', 'Il faut au minimum de quoi payer les frais d’achat (7 à 8 % du prix). Beaucoup de banques demandent en plus une partie du prix, souvent 10 à 20 %. Un apport plus élevé réduit la mensualité et le coût du crédit.'),
                ('Peut-on cumuler l’aide directe au logement et un crédit ?', 'Oui. L’aide réduit ce que tu dois payer ou emprunter. Elle est versée pour un logement neuf, à usage de résidence principale pendant 5 ans.')],
        'src': ['Bank Al-Maghrib, enquête trimestrielle sur les taux débiteurs, 3e trimestre 2026 : crédits immobiliers à 4,99 % en moyenne.',
                'Code général des impôts : TVA de 10 % sur les opérations de banque et de crédit ; droits d’enregistrement de 4 % sur les logements ; déduction des intérêts du prêt pour l’habitation principale (article 28-II).',
                'Tarif des droits de conservation foncière, décret n° 2-16-375 du 18 juillet 2016 tel que modifié (ANCFCC).',
                'Programme d’aide directe au logement 2024-2028 : plateforme officielle daamsakane.ma ; règles modifiées par la loi de finances 2026.',
                'Calculs faits avec le moteur MITHQAL, vérifiés le 15 décembre 2026. Simulation indicative : seule l’offre de ta banque engage.'],
        'calc_l': 'Pour connaître ton salaire net à partir du brut :', 'calc_a': 'calculateur de salaire net',
        'tool': ('Simulateur de crédit immobilier', 'Mensualité, capacité d’emprunt, frais d’achat et aide au logement.'),
    },
    'en': {
        'title': 'Morocco mortgage calculator 2026: monthly payment, borrowing capacity and costs | MITHQAL',
        'desc': 'Work out your monthly payment (VAT on interest included), how much you can borrow on your salary, buying costs (4% + land registry + notary) and the direct housing aid.',
        'h1': 'Morocco home loan calculator: monthly payment, borrowing capacity and costs',
        'lede': 'Enter the home price, your down payment and the term: you get the monthly payment with VAT on interest, the total cost of the loan, the buying costs and, if you add your net salary, how much a bank can lend you.',
        'f': {'price': 'Home price (MAD)', 'down': 'Down payment (MAD)', 'years': 'Term (years)', 'rate': 'Annual rate before VAT (%)',
              'ins': 'Life and disability insurance (% a year)', 'income': 'Your monthly net salary (MAD, optional)', 'other': 'Other loan payments (MAD a month)'},
        'fine': 'Default rate: 5% before VAT, close to the average housing-loan rate reported by Bank Al-Maghrib (4.99% in Q3 2026). Your bank will give you your actual rate. Notary fees are an estimate.',
        'res': {'k': 'Total monthly payment', 'sub': 'Loan {p} + insurance {i}', 'loan': 'Amount borrowed', 'pay': 'Loan payment (VAT included)', 'ins': 'Insurance a month',
                'cost': 'Total cost of the loan (interest + VAT + insurance)', 'vat': 'of which VAT on interest', 'fy': 'Interest paid in year 1',
                'debt_h': 'With your salary', 'ratio': 'Debt ratio', 'ok': 'Below the 40% cap banks apply.', 'over': 'Above 40%: the bank may refuse. Raise the down payment or the term.',
                'budget': 'Maximum payment (40%)', 'max': 'Maximum you can borrow (same rate and term)',
                'fees_h': 'Estimated buying costs', 'registration': 'Registration duty (4%)', 'landRegistry': 'Land registry (1.5%)', 'notary': 'Notary (≈ 1% + VAT)',
                'mortgage': 'Mortgage registration', 'bankFile': 'Bank file fee', 'feesTotal': 'Total costs', 'cash': 'Total cash needed (down payment + costs)',
                'aid': 'Direct housing aid possible: {a}, if you meet the conditions (first new home, main residence).', 'noaid': 'No direct aid above MAD 700,000.',
                'none': 'Enter a price above your down payment to see your monthly payment.'},
        'pay_h': 'Monthly payments by amount and term',
        'pay_head': ['Amount borrowed', '15 years', '20 years', '25 years'],
        'pay_note': 'Rate of {r} before VAT, i.e. {t} with the 10% VAT on interest. Insurance not included.',
        'cap_h': 'How much can you borrow on your salary?',
        'cap_p': 'Moroccan banks cap all your loan payments at 40% of your net income. This table gives the maximum amount, with no other loan and before insurance.',
        'cap_head': ['Monthly net salary', 'Max payment (40%)', 'Over 20 years', 'Over 25 years'],
        'cap_link': 'Only know your gross pay?', 'cap_a': 'Work out your net salary',
        'vat_h': 'Why your payment includes VAT',
        'vat_p': 'In Morocco, bank interest carries 10% VAT. A rate shown as {r} before tax really costs you {t}. In our example, VAT adds up to {v} over the life of the loan.',
        'rate_h': 'What one point of interest changes',
        'rate_head': ['Rate before VAT', 'Payment (MAD 500,000 over 25 years)', 'Total interest cost'],
        'fees_h': 'Buying costs: allow 7 to 8% of the price',
        'fees_p': 'On top of the price you pay duties and fees, usually from your own money, since banks rarely finance them. Example for a home at {p} with a loan of {l}:',
        'fees_head': ['Item', 'Amount'],
        'fees_total': 'Total, i.e. {s} of the price',
        'fees_note': 'Land registry: 1.5% of the price + MAD 100 (minimum MAD 500), plus a MAD 100 certificate. Mortgage: 0.5% up to MAD 250,000 borrowed, 1.5% from 250,001 to 5,000,000, plus MAD 100. File fee: at most 0.1% of the loan, plus VAT. Notary fees vary: ask for a quote.',
        'aid_h': 'Direct housing aid (Daam Sakane)',
        'aid_p': 'The State pays a one-off grant towards a new home that will be your main residence, with no income test: MAD 100,000 if the price is MAD 300,000 or less, MAD 70,000 if it is between 300,000 and 700,000. The programme runs from 2024 to 2028.',
        'aid_c': ['be a Moroccan national, living in Morocco or abroad;', 'not already own a home in Morocco and never have received State housing support;',
                  'buy a new home, on its first sale;', 'live in it as your main residence for 5 years, with a mortgage in favour of the State; otherwise the aid must be repaid.'],
        'aid_how': 'Apply on the official site daamsakane.ma, before signing at the notary.',
        'ir_h': 'Your interest lowers your income tax',
        'ir_p': 'For your main residence, loan interest (VAT included) is deductible from your total taxable income, up to 10% of that income (article 28-II of the tax code). In our example you pay {fy} of interest in year 1: depending on your salary, part of your income tax can be refunded.',
        'ex_h': 'Full example',
        'ex_p': 'Home at {p}, down payment of {d}, loan of {l} over 25 years at {r} before VAT, insurance at {i} a year: the total monthly payment is {mt} ({mp} for the loan and {mi} for insurance). The loan costs {c} in total. On a net salary of MAD 12,000 the debt ratio is {dr}: the bank could lend up to {mx}.',
        'faq': [('How much can I borrow on a MAD 10,000 net salary?', 'Under the 40% rule your payment can reach MAD 4,000. At 5% before VAT, that lets you borrow about {c10} over 25 years, with no other loan and before insurance.'),
                ('Does the rate quoted by the bank include VAT?', 'Usually not: banks show a rate before tax. Add 10% VAT on interest: 5% before VAT really becomes 5.5%.'),
                ('How much down payment do I need?', 'At least enough to pay the buying costs (7 to 8% of the price). Many banks also ask for part of the price, often 10 to 20%. A larger down payment lowers the payment and the cost of the loan.'),
                ('Can I combine the direct housing aid with a loan?', 'Yes. The aid reduces what you pay or borrow. It is paid for a new home used as your main residence for 5 years.')],
        'src': ['Bank Al-Maghrib, quarterly lending-rate survey, Q3 2026: housing loans at 4.99% on average.',
                'Tax code (CGI): 10% VAT on banking and credit operations; 4% registration duty on homes; deduction of main-residence loan interest (article 28-II).',
                'Land registry duties, decree no. 2-16-375 of 18 July 2016 as amended (ANCFCC).',
                'Direct housing aid programme 2024-2028: official platform daamsakane.ma; rules amended by the 2026 Finance Law.',
                'Computed with the MITHQAL engine, checked on 15 December 2026. Indicative simulation: only your bank’s offer is binding.'],
        'calc_l': 'To get your net salary from your gross:', 'calc_a': 'net salary calculator',
        'tool': ('Home loan calculator', 'Monthly payment, borrowing capacity, buying costs and housing aid.'),
    },
    'ar': {
        'title': 'محاكي القرض العقاري في المغرب 2026: القسط الشهري وقدرة الاقتراض والمصاريف | MITHQAL',
        'desc': 'احسب قسطك الشهري (مع الضريبة على القيمة المضافة على الفوائد)، والمبلغ الذي يمكنك اقتراضه حسب راتبك، ومصاريف الشراء (4٪ والمحافظة العقارية والموثق) والدعم المباشر للسكن.',
        'h1': 'محاكي القرض العقاري في المغرب: القسط الشهري وقدرة الاقتراض والمصاريف',
        'lede': 'أدخل ثمن السكن والمساهمة الشخصية والمدة: ترى قسطك الشهري مع الضريبة على الفوائد، والكلفة الإجمالية للقرض، ومصاريف الشراء، وإذا أدخلت راتبك الصافي، المبلغ الذي يمكن للبنك أن يقرضك إياه.',
        'f': {'price': 'ثمن السكن (درهم)', 'down': 'المساهمة الشخصية (درهم)', 'years': 'المدة (سنوات)', 'rate': 'النسبة السنوية دون الضريبة (٪)',
              'ins': 'تأمين الوفاة والعجز (٪ في السنة)', 'income': 'راتبك الصافي الشهري (درهم، اختياري)', 'other': 'أقساط قروض أخرى (درهم في الشهر)'},
        'fine': 'النسبة الافتراضية: 5٪ دون الضريبة، قريبة من متوسط نسب القروض العقارية حسب بنك المغرب (4,99٪ في الفصل الثالث من 2026). يحدد بنكك نسبتك الفعلية. أتعاب الموثق تقديرية.',
        'res': {'k': 'القسط الشهري الإجمالي', 'sub': 'القرض {p} + التأمين {i}', 'loan': 'المبلغ المقترض', 'pay': 'قسط القرض (مع الضريبة)', 'ins': 'التأمين شهريًا',
                'cost': 'الكلفة الإجمالية للقرض (الفوائد + الضريبة + التأمين)', 'vat': 'منها الضريبة على الفوائد', 'fy': 'الفوائد المؤداة في السنة الأولى',
                'debt_h': 'حسب راتبك', 'ratio': 'نسبة المديونية', 'ok': 'أقل من سقف 40٪ الذي تطبقه البنوك.', 'over': 'أكثر من 40٪: قد يرفض البنك. ارفع المساهمة أو المدة.',
                'budget': 'أقصى قسط (40٪)', 'max': 'أقصى مبلغ يمكن اقتراضه (بنفس النسبة والمدة)',
                'fees_h': 'مصاريف الشراء التقديرية', 'registration': 'رسوم التسجيل (4٪)', 'landRegistry': 'المحافظة العقارية (1,5٪)', 'notary': 'الموثق (≈ 1٪ + الضريبة)',
                'mortgage': 'تقييد الرهن', 'bankFile': 'مصاريف ملف البنك', 'feesTotal': 'مجموع المصاريف', 'cash': 'المبلغ الذي يجب توفيره (المساهمة + المصاريف)',
                'aid': 'دعم مباشر للسكن ممكن: {a}، إذا توفرت فيك الشروط (أول سكن جديد، سكن رئيسي).', 'noaid': 'لا دعم مباشر فوق 700.000 درهم.',
                'none': 'أدخل ثمنًا أكبر من مساهمتك لترى القسط الشهري.'},
        'pay_h': 'الأقساط الشهرية حسب المبلغ والمدة',
        'pay_head': ['المبلغ المقترض', '15 سنة', '20 سنة', '25 سنة'],
        'pay_note': 'نسبة {r} دون الضريبة، أي {t} مع الضريبة على القيمة المضافة بنسبة 10٪ على الفوائد. دون احتساب التأمين.',
        'cap_h': 'كم يمكنك أن تقترض حسب راتبك؟',
        'cap_p': 'تحدد البنوك المغربية مجموع أقساط قروضك في 40٪ من دخلك الصافي. يعطي هذا الجدول أقصى مبلغ، دون قروض أخرى ودون التأمين.',
        'cap_head': ['الراتب الصافي الشهري', 'أقصى قسط (40٪)', 'على 20 سنة', 'على 25 سنة'],
        'cap_link': 'لا تعرف إلا راتبك الإجمالي؟', 'cap_a': 'احسب راتبك الصافي',
        'vat_h': 'لماذا يتضمن قسطك الضريبة على القيمة المضافة',
        'vat_p': 'في المغرب، تخضع الفوائد البنكية لضريبة على القيمة المضافة بنسبة 10٪. فنسبة معلنة بـ{r} دون الضريبة تكلفك في الواقع {t}. في مثالنا، تبلغ هذه الضريبة {v} طوال مدة القرض.',
        'rate_h': 'ما الذي تغيره نقطة واحدة في النسبة',
        'rate_head': ['النسبة دون الضريبة', 'القسط (500.000 درهم على 25 سنة)', 'الكلفة الإجمالية للفوائد'],
        'fees_h': 'مصاريف الشراء: احسب 7 إلى 8٪ من الثمن',
        'fees_p': 'إضافة إلى الثمن، تؤدي رسومًا ومصاريف، غالبًا من مساهمتك لأن البنك نادرًا ما يمولها. مثال لسكن بثمن {p} بقرض قدره {l}:',
        'fees_head': ['البند', 'المبلغ'],
        'fees_total': 'المجموع، أي {s} من الثمن',
        'fees_note': 'المحافظة العقارية: 1,5٪ من الثمن + 100 درهم (حد أدنى 500 درهم)، إضافة إلى 100 درهم للشهادة. الرهن: 0,5٪ حتى 250.000 درهم مقترضة، و1,5٪ من 250.001 إلى 5.000.000 درهم، إضافة إلى 100 درهم. مصاريف الملف: 0,1٪ من القرض كحد أقصى مع الضريبة. تختلف أتعاب الموثق: اطلب عرض ثمن.',
        'aid_h': 'الدعم المباشر للسكن (دعم السكن)',
        'aid_p': 'تمنح الدولة دعمًا واحدًا لشراء سكن جديد مخصص لسكنك الرئيسي، دون شرط الدخل: 100.000 درهم إذا لم يتجاوز الثمن 300.000 درهم، و70.000 درهم إذا كان بين 300.000 و700.000 درهم. يمتد البرنامج من 2024 إلى 2028.',
        'aid_c': ['أن تكون مغربي الجنسية، مقيمًا في المغرب أو في الخارج؛', 'ألا تملك سكنًا في المغرب وألا تكون استفدت من أي دعم للسكن من الدولة؛',
                  'أن تشتري سكنًا جديدًا في أول بيع له؛', 'أن تسكنه كسكن رئيسي لمدة 5 سنوات مع رهن لفائدة الدولة؛ وإلا وجب إرجاع الدعم.'],
        'aid_how': 'يقدم الطلب على الموقع الرسمي daamsakane.ma قبل التوقيع عند الموثق.',
        'ir_h': 'فوائدك تخفض ضريبتك على الدخل',
        'ir_p': 'بالنسبة لسكنك الرئيسي، تخصم فوائد القرض (مع الضريبة) من دخلك الإجمالي الخاضع للضريبة في حدود 10٪ من هذا الدخل (المادة 28-II من المدونة العامة للضرائب). في مثالنا تؤدي {fy} من الفوائد في السنة الأولى: حسب راتبك، يمكن أن يسترجع جزء من ضريبتك على الدخل.',
        'ex_h': 'مثال كامل',
        'ex_p': 'سكن بثمن {p}، ومساهمة قدرها {d}، وقرض قدره {l} على 25 سنة بنسبة {r} دون الضريبة، وتأمين بنسبة {i} في السنة: القسط الشهري الإجمالي {mt} ({mp} للقرض و{mi} للتأمين). يكلف القرض {c} إجمالًا. براتب صافٍ قدره 12.000 درهم، تبلغ نسبة المديونية {dr}: يمكن للبنك أن يقرض حتى {mx}.',
        'faq': [('كم يمكن أن أقترض براتب صافٍ قدره 10.000 درهم؟', 'حسب قاعدة 40٪، يمكن أن يصل قسطك إلى 4.000 درهم. بنسبة 5٪ دون الضريبة، يسمح لك ذلك باقتراض حوالي {c10} على 25 سنة، دون قروض أخرى ودون التأمين.'),
                ('هل تشمل النسبة التي يعلنها البنك الضريبة؟', 'غالبًا لا: تعلن البنوك نسبة دون الضريبة. أضف 10٪ ضريبة على الفوائد: 5٪ دون الضريبة تصبح فعليًا 5,5٪.'),
                ('ما المساهمة الشخصية اللازمة للقرض العقاري؟', 'على الأقل ما يغطي مصاريف الشراء (7 إلى 8٪ من الثمن). تطلب بنوك كثيرة جزءًا من الثمن أيضًا، غالبًا 10 إلى 20٪. مساهمة أكبر تخفض القسط وكلفة القرض.'),
                ('هل يمكن الجمع بين الدعم المباشر للسكن والقرض؟', 'نعم. يخفض الدعم ما تؤديه أو تقترضه. ويمنح لسكن جديد يستعمل كسكن رئيسي لمدة 5 سنوات.')],
        'src': ['بنك المغرب، البحث الفصلي حول أسعار الفائدة المدينة، الفصل الثالث من 2026: القروض العقارية بمتوسط 4,99٪.',
                'المدونة العامة للضرائب: ضريبة على القيمة المضافة بنسبة 10٪ على العمليات البنكية والقروض؛ رسوم تسجيل بنسبة 4٪ على المساكن؛ خصم فوائد قرض السكن الرئيسي (المادة 28-II).',
                'تعريفة رسوم المحافظة العقارية، المرسوم رقم 2.16.375 الصادر في 18 يوليوز 2016 كما وقع تغييره (الوكالة الوطنية للمحافظة العقارية).',
                'برنامج الدعم المباشر للسكن 2024-2028: المنصة الرسمية daamsakane.ma؛ قواعد عدلها قانون المالية لسنة 2026.',
                'حسابات بمحرك MITHQAL، تم التحقق منها في 15 دجنبر 2026. محاكاة إرشادية: وحده عرض بنكك ملزم.'],
        'calc_l': 'لمعرفة راتبك الصافي انطلاقًا من الإجمالي:', 'calc_a': 'حاسبة الراتب الصافي',
        'tool': ('محاكي القرض العقاري', 'القسط الشهري وقدرة الاقتراض ومصاريف الشراء ودعم السكن.'),
    },
}
SRC_H = {'fr': 'Sources', 'en': 'Sources', 'ar': 'المصادر'}


def page(l):
    t = T[l]
    r, rt = pct(D['rate'], l), pct(D['rateTtc'], l)
    fl = {x['key']: x['amount'] for x in EX['fees']['lines']}
    c10 = next(x for x in D['capacity'] if x['net'] == 10000)['m25']
    faq = [(q, a.format(c10=m0(c10, l))) for q, a in t['faq']]
    fields = (num_field('h-p', t['f']['price'], 600000, 10000) + num_field('h-a', t['f']['down'], 120000, 10000) +
              year_select('h-y', t['f']['years'], [5, 7, 10, 12, 15, 20, 25, 30], 25) + num_field('h-r', t['f']['rate'], D['rate'], 0.05) +
              num_field('h-i', t['f']['ins'], D['insRate'], 0.05) + num_field('h-n', t['f']['income'], 12000, 500) + num_field('h-o', t['f']['other'], 0, 100))
    calc = (f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="calc" id="hloan">'
            f'<form class="form card" onsubmit="return false">{fields}<p class="fine" style="margin:0">{E(t["fine"])}</p></form>'
            f'<div class="res" id="result" aria-live="polite"></div></div>{G.share_box(l, "home_loan")}</div></section>\n')
    pay_rows = [[n0(x['loan'], l)] + [money(p, l, False) for p in x['p']] for x in D['payments']]
    cap_rows = [[n0(x['net'], l), n0(x['budget'], l), n0(x['m20'], l), n0(x['m25'], l)] for x in D['capacity']]
    rate_rows = [[pct(x['rate'], l), money(x['p'], l, False), n0(x['cost'], l)] for x in D['rateEffect']]
    fee_rows = [[E(t['res'][k]), m0(fl[k], l)] for k in ('registration', 'landRegistry', 'notary', 'mortgage', 'bankFile')]
    fee_rows.append([f'<b>{E(t["fees_total"].format(s=pct(EX["fees"]["share"] * 100, l)))}</b>', f'<b>{m0(EX["fees"]["total"], l)}</b>'])
    ex = t['ex_p'].format(p=m0(EX['price'], l), d=m0(EX['down'], l), l=m0(EX['loan'], l), r=r, i=pct(D['insRate'], l), mt=m(EX['monthly'], l),
                          mp=m(EX['payment'], l), mi=m(EX['insurance'], l), c=m0(EX['cost'], l), dr=pct(EX['debt']['ratio'] * 100, l), mx=m0(EX['debt']['maxLoan'], l))
    cur = f' ({CUR[l]})'
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{E(nb(t["h1"]) if l == "fr" else t["h1"])}</h1>'
            f'<p class="lede">{E(nb(t["lede"]) if l == "fr" else t["lede"])}</p></div></section>\n' + calc +
            f'<section class="sec paper"><div class="wrap prose">'
            f'<h2>{E(t["ex_h"])}</h2><p>{E(ex)}</p>'
            f'<h2>{E(t["pay_h"])}</h2>{G.table([h + (cur if i == 0 else "") for i, h in enumerate(t["pay_head"])], pay_rows)}'
            f'<p class="fine">{E(t["pay_note"].format(r=r, t=rt))}</p>'
            f'<h2>{E(t["cap_h"])}</h2><p>{E(t["cap_p"])}</p>{G.table([h + cur for h in t["cap_head"]], cap_rows)}'
            f'<p>{E(t["cap_link"])} <a href="/{l}/tools/salary-calculator/">{E(t["cap_a"])}</a>.</p>'
            f'<h2>{E(t["vat_h"])}</h2><p>{E(t["vat_p"].format(r=r, t=rt, v=m0(EX["vat"], l)))}</p>'
            f'<h2>{E(t["rate_h"])}</h2>{G.table([h + (cur if i else "") for i, h in enumerate(t["rate_head"])], rate_rows)}'
            f'<h2>{E(t["fees_h"])}</h2><p>{E(t["fees_p"].format(p=m0(EX["price"], l), l=m0(EX["loan"], l)))}</p>'
            f'{G.table(t["fees_head"], fee_rows)}<p class="fine">{E(t["fees_note"])}</p>'
            f'<h2>{E(t["aid_h"])}</h2><p>{E(t["aid_p"])}</p>{lst(t["aid_c"])}<p>{E(t["aid_how"])}</p>'
            f'<h2>{E(t["ir_h"])}</h2><p>{E(t["ir_p"].format(fy=m0(EX["firstYearInterest"], l)))}</p>'
            f'<p>{E(t["calc_l"])} <a href="/{l}/tools/salary-calculator/">{E(t["calc_a"])}</a>.</p>'
            f'<h2>FAQ</h2>{G.faq_html(faq)}<h2>{E(SRC_H[l])}</h2>{G.src_list(t["src"])}</div></section>\n' + G.related(l, 'loan'))
    url = f'https://mithqal.ma/{l}{PATH}'
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {'hloan': t['res']}}
    G.wr(f'{l}{PATH}index.html', G.build(l, PATH, t['title'], t['desc'], main, [G.app_ld(t['h1'], url, l), G.faq_ld(faq)], ['engine/rules.js', 'engine/payroll.js', 'grow.js', 'engine/loan.js', 'loan.js'], i18n))


# ================================================================== integration
def patch_sitemap():
    s = G.rd('sitemap.xml')
    for l in LANGS:
        u = f'https://mithqal.ma/{l}{PATH}'
        if f'<loc>{u}</loc>' not in s:
            s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>')
    G.wr('sitemap.xml', s)


def patch_footer():
    """Add the simulator to the footer calculators column of every page (grow.py does the same from TOOLS on its next run)."""
    import glob
    n = 0
    for f in glob.glob(os.path.join(G.ROOT, '*', '**', 'index.html'), recursive=True) + [os.path.join(G.ROOT, 'salary', 'privacy', 'index.html')]:
        rel = os.path.relpath(f, G.ROOT)
        l = rel.split('/')[0] if rel.split('/')[0] in LANGS else None
        if not l:
            continue
        s = open(f, encoding='utf-8').read()
        link = f"<li><a href='/{l}{PATH}'>{E(TOOL_TXT[l]['loan'][0])}</a></li>"
        if '<!--/mq-ftools-->' in s and link not in s:
            s = s.replace('</ul></div><!--/mq-ftools-->', link + '</ul></div><!--/mq-ftools-->', 1)
            open(f, 'w', encoding='utf-8').write(s)
            n += 1
    return n


if __name__ == '__main__':
    for l in LANGS:
        page(l)
    patch_sitemap()
    print('ok', len(LANGS), 'pages, footer patched on', patch_footer(), 'pages')
