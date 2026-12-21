# -*- coding: utf-8 -*-
"""Content lot 7 (15/12/2026): tax on the sale of a property (profit foncier) and VAT calculator, in fr/en/ar.
Idempotent. Run after any change to assets/engine/property.js or to the texts below:

    node _tools/grow_numbers.js > /tmp/mq_numbers.json
    node _tools/lot7_numbers.js > /tmp/mq_lot7.json
    python3 _tools/lot7.py /tmp/mq_numbers.json /tmp/mq_lot7.json
    then og.py --missing (share images) and build_search.py, in that order.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
_argv = sys.argv
sys.argv = [_argv[0], _argv[1]]
import grow as G  # noqa: E402
sys.argv = _argv
from grow_text import LANGS, TOOL_TXT  # noqa: E402
import vat_categories as V  # noqa: E402

D = json.load(open(sys.argv[2]))
E, money, CUR, LOCALE = G.E, G.money, G.CUR, G.LOCALE
TODAY = '2026-12-15'
VAT_DAY = '2026-12-21'  # last change of the VAT page
PPATH, TPATH = '/property-sale-tax/', '/vat-calculator/'


def n0(x, l):
    return re.sub(r'[.,]00$', '', money(round(x), l, False))


def m0(x, l):
    return n0(x, l) + ' ' + CUR[l] if l != 'en' else 'MAD ' + n0(x, l)


def nb(s):
    return re.sub(r' ([:?!%;])', ' \\1', s)


def fix(s, l):
    return E(nb(s)) if l == 'fr' else E(s)


def lst(items, l):
    return '<ul>' + ''.join(f'<li>{fix(x, l)}</li>' for x in items) + '</ul>'


def num_field(id_, label, value, step=1, ph=''):
    v = f' value="{value}"' if value != '' else ''
    p = f' placeholder="{E(ph)}"' if ph else ''
    return f'<label class="fld"><span>{E(label)}</span><input id="{id_}" type="number" inputmode="decimal" min="0" step="{step}"{v}{p}></label>'


def select(id_, label, opts, sel):
    o = ''.join(f'<option value="{v}"{" selected" if v == sel else ""}>{E(t)}</option>' for v, t in opts)
    return f'<label class="fld"><span>{E(label)}</span><select id="{id_}">{o}</select></label>'


def check(id_, label):
    return f'<label class="fld chk" style="display:flex;gap:10px;align-items:flex-start"><input id="{id_}" type="checkbox" style="width:auto;margin-top:4px"><span>{E(label)}</span></label>'


P = {
    'fr': {
        'title': 'Impôt sur la vente d’un bien immobilier au Maroc (profit foncier) 2026-2027 : calcul | MITHQAL',
        'desc': 'Calcule l’impôt à payer quand tu vends un appartement, une maison ou un terrain au Maroc : 20 % du profit, minimum 3 % du prix, exonérations résidence principale et petites ventes (200 000 DH en 2027).',
        'h1': 'Impôt sur la vente d’un bien immobilier au Maroc : combien tu paies',
        'lede': 'Entre le prix de vente et le prix d’achat : tu vois le profit imposable, l’impôt de 20 % ou le minimum de 3 % du prix, et ce qu’il te reste.',
        'f': {'year': 'Année de la vente', 'sale': 'Prix de vente (DH)', 'sellCosts': 'Frais de vente (DH, ex. agence)', 'buy': 'Prix d’achat (DH)',
              'buyCosts': 'Frais d’achat réels (DH, vide = forfait de 15 %)', 'coef': 'Coefficient de réévaluation (année d’achat, publié par la DGI)', 'works': 'Travaux d’amélioration justifiés (DH)',
              'interest': 'Intérêts du crédit payés (DH)', 'main': 'Résidence principale occupée depuis au moins 5 ans', 'small': 'Mes ventes immobilières de l’année ne dépassent pas 140 000 DH (200 000 DH en 2027)'},
        'years': [('2026', '2026'), ('2027', '2027')],
        'fine': 'Personne physique, bien situé au Maroc. Le coefficient de réévaluation augmente ton prix d’achat selon l’inflation : laisse 1 si tu ne le connais pas (le calcul est alors un peu plus élevé que la réalité).',
        'res': {'k': 'Impôt à payer', 'none': 'Entre le prix de vente.', 'sale': 'Prix de vente', 'cost': 'Coût d’acquisition retenu (et frais de vente)', 'net': 'Profit net imposable',
                'tax20': '20 % du profit', 'min3': 'Minimum : 3 % du prix de vente', 'left': 'Ce qu’il te reste après impôt',
                'basis': {'rate': 'Tu paies 20 % du profit, plus élevé que le minimum de 3 %.', 'minimum': 'Le minimum de 3 % du prix s’applique : 20 % du profit serait moins élevé.',
                          'exempt': 'Vente exonérée.', 'mainOver': 'Résidence principale : exonérée jusqu’à 4 000 000 DH, minimum de 3 % sur la partie du prix au-delà.'},
                'flatNote': 'Frais d’achat comptés au forfait de 15 % du prix d’achat ({a}). Si tes frais réels (droits, conservation, notaire) sont plus élevés, entre-les.',
                'realNote': 'Frais d’achat réels retenus : garde les justificatifs (acte, quittances).'},
        'how_h': 'Comment se calcule l’impôt', 'how': ['Profit net = prix de vente − frais de vente − coût d’acquisition.',
                                                   'Coût d’acquisition = (prix d’achat + frais d’achat) × coefficient de réévaluation + travaux d’amélioration + intérêts du crédit.',
                                                   'Les frais d’achat sont comptés pour leur montant réel, ou au forfait de 15 % du prix d’achat si tu n’as pas de justificatifs.',
                                                   'Impôt = 20 % du profit net, jamais moins de 3 % du prix de vente.'],
        'ex_h': 'Exemple', 'ex_p': 'Tu as acheté un appartement {b} et tu le revends {s} en 2027. Avec le forfait de 15 % ({c}) et sans coefficient, le coût d’acquisition est de {k}. Le profit net est de {n}, l’impôt de {t} (20 %), plus élevé que le minimum de {m} (3 %).',
        'tbl_h': 'Impôt selon le prix de vente et le prix d’achat', 'tbl_head': ['Prix de vente', 'Prix d’achat', 'Profit net', 'Impôt', 'Mode'], 'mode': {'rate': '20 %', 'minimum': 'minimum 3 %'},
        'tbl_note': 'Frais d’achat au forfait de 15 %, coefficient de 1, sans travaux ni intérêts. Avec le coefficient réel, le profit et l’impôt sont plus faibles.',
        'exo_h': 'Les ventes exonérées', 'exo': ['Ta résidence principale, si tu l’occupes depuis au moins 5 ans au jour de la vente : exonérée jusqu’à un prix de 4 000 000 DH ; au-delà, tu paies 3 % sur la partie du prix qui dépasse.',
                                               'Les ventes de l’année dont le total ne dépasse pas 140 000 DH ; ce plafond passe à 200 000 DH pour les ventes faites à partir du 1er janvier 2027 (loi de finances 2027).',
                                               'Les donations entre parents et enfants, entre époux et entre frères et sœurs.'],
        'main_head': ['Prix de vente de la résidence principale', 'Impôt'],
        'decl_h': 'Déclarer et payer', 'decl_p': 'Tu déclares la vente et tu paies l’impôt dans les 30 jours qui suivent l’acte, en ligne sur le portail de la DGI. En pratique, le notaire s’en charge souvent et retient l’impôt sur le prix.',
        'faq': [('Quel est le taux de l’impôt sur la vente d’un appartement au Maroc ?', '20 % du profit net, avec un minimum de 3 % du prix de vente même si tu vends sans profit ou à perte.'),
                ('Combien d’années pour ne pas payer d’impôt sur la vente de sa résidence principale ?', 'Au moins 5 ans d’occupation comme résidence principale au jour de la vente. L’exonération couvre un prix jusqu’à 4 000 000 DH.'),
                ('Qu’est-ce que le coefficient de réévaluation ?', 'Un coefficient publié chaque année par la DGI qui augmente ton prix d’achat selon l’inflation depuis l’année d’achat. Plus l’achat est ancien, plus il est élevé et plus ton profit imposable baisse.'),
                ('Qu’est-ce qui change en 2027 ?', 'La loi de finances 2027 relève de 140 000 à 200 000 DH le total annuel de ventes immobilières exonéré, pour les ventes faites à partir du 1er janvier 2027.')],
        'src': ['Code général des impôts, articles 61 à 65 (profit foncier, coût d’acquisition), 63 (exonérations), 73-II-F (taux de 20 %) et 144-II (minimum de 3 %).',
                'Loi de finances n° 60-26 pour 2027 (Bulletin officiel n° 7568 bis du 11 décembre 2026) : plafond des petites ventes porté à 200 000 DH (article 63).',
                'Calculs faits avec le moteur MITHQAL, vérifiés le 15 décembre 2026. Estimation : terrains urbains non bâtis et cas particuliers non couverts.'],
    },
    'en': {
        'title': 'Tax on selling a property in Morocco (capital gains) 2026-2027: calculator | MITHQAL',
        'desc': 'Work out the tax when you sell a flat, a house or land in Morocco: 20% of the gain, at least 3% of the price, main-residence and small-sale exemptions (MAD 200,000 in 2027).',
        'h1': 'Tax on selling a property in Morocco: how much you pay',
        'lede': 'Enter the sale price and the purchase price: you see the taxable gain, the 20% tax or the 3% minimum of the price, and what you keep.',
        'f': {'year': 'Year of sale', 'sale': 'Sale price (MAD)', 'sellCosts': 'Selling costs (MAD, e.g. agency)', 'buy': 'Purchase price (MAD)',
              'buyCosts': 'Actual purchase costs (MAD, empty = flat 15%)', 'coef': 'Revaluation coefficient (year of purchase, published by the DGI)', 'works': 'Documented improvement works (MAD)',
              'interest': 'Loan interest paid (MAD)', 'main': 'Main residence lived in for at least 5 years', 'small': 'My property sales this year do not exceed MAD 140,000 (MAD 200,000 in 2027)'},
        'years': [('2026', '2026'), ('2027', '2027')],
        'fine': 'Individual seller, property in Morocco. The revaluation coefficient raises your purchase price in line with inflation: leave 1 if you do not know it (the result is then slightly higher than reality).',
        'res': {'k': 'Tax to pay', 'none': 'Enter the sale price.', 'sale': 'Sale price', 'cost': 'Acquisition cost used (and selling costs)', 'net': 'Net taxable gain',
                'tax20': '20% of the gain', 'min3': 'Minimum: 3% of the sale price', 'left': 'What you keep after tax',
                'basis': {'rate': 'You pay 20% of the gain, higher than the 3% minimum.', 'minimum': 'The 3% minimum of the price applies: 20% of the gain would be lower.',
                          'exempt': 'Exempt sale.', 'mainOver': 'Main residence: exempt up to MAD 4,000,000, 3% minimum on the part of the price above.'},
                'flatNote': 'Purchase costs counted at the flat 15% of the purchase price ({a}). If your actual costs (duties, land registry, notary) are higher, enter them.',
                'realNote': 'Actual purchase costs used: keep the receipts (deed, duty receipts).'},
        'how_h': 'How the tax is worked out', 'how': ['Net gain = sale price − selling costs − acquisition cost.',
                                                   'Acquisition cost = (purchase price + purchase costs) × revaluation coefficient + improvement works + loan interest.',
                                                   'Purchase costs count at their actual amount, or at a flat 15% of the purchase price if you have no receipts.',
                                                   'Tax = 20% of the net gain, never less than 3% of the sale price.'],
        'ex_h': 'Example', 'ex_p': 'You bought a flat for {b} and sell it for {s} in 2027. With the flat 15% ({c}) and no coefficient, the acquisition cost is {k}. The net gain is {n}, the tax {t} (20%), higher than the {m} minimum (3%).',
        'tbl_h': 'Tax by sale price and purchase price', 'tbl_head': ['Sale price', 'Purchase price', 'Net gain', 'Tax', 'Basis'], 'mode': {'rate': '20%', 'minimum': '3% minimum'},
        'tbl_note': 'Purchase costs at the flat 15%, coefficient of 1, no works or interest. With the real coefficient, the gain and the tax are lower.',
        'exo_h': 'Exempt sales', 'exo': ['Your main residence, if you have lived in it for at least 5 years on the day of sale: exempt up to a MAD 4,000,000 price; above that, you pay 3% on the part of the price over it.',
                                     'Sales in a year totalling no more than MAD 140,000; the cap rises to MAD 200,000 for sales from 1 January 2027 (2027 Finance Law).',
                                     'Gifts between parents and children, between spouses and between brothers and sisters.'],
        'main_head': ['Sale price of the main residence', 'Tax'],
        'decl_h': 'Declaring and paying', 'decl_p': 'You declare the sale and pay the tax within 30 days of the deed, online on the DGI portal. In practice the notary often does it and withholds the tax from the price.',
        'faq': [('What is the tax rate on selling a flat in Morocco?', '20% of the net gain, with a minimum of 3% of the sale price even if you sell with no gain or at a loss.'),
                ('How many years to pay no tax on selling my main residence?', 'At least 5 years living in it as your main residence on the day of sale. The exemption covers a price up to MAD 4,000,000.'),
                ('What is the revaluation coefficient?', 'A coefficient published every year by the DGI that raises your purchase price in line with inflation since the year of purchase. The older the purchase, the higher it is and the lower your taxable gain.'),
                ('What changes in 2027?', 'The 2027 Finance Law raises the exempt yearly total of property sales from MAD 140,000 to 200,000, for sales from 1 January 2027.')],
        'src': ['Tax code (CGI), articles 61 to 65 (property gains, acquisition cost), 63 (exemptions), 73-II-F (20% rate) and 144-II (3% minimum).',
                'Finance Law no. 60-26 for 2027 (Official Bulletin no. 7568 bis of 11 December 2026): small-sale cap raised to MAD 200,000 (article 63).',
                'Computed with the MITHQAL engine, checked on 15 December 2026. Estimate: undeveloped urban land and special cases not covered.'],
    },
    'ar': {
        'title': 'الضريبة على بيع عقار في المغرب (الربح العقاري) 2026-2027: الحساب | MITHQAL',
        'desc': 'احسب الضريبة عند بيع شقة أو منزل أو أرض في المغرب: 20٪ من الربح، بحد أدنى 3٪ من الثمن، وإعفاء السكن الرئيسي والبيوع الصغيرة (200.000 درهم في 2027).',
        'h1': 'الضريبة على بيع عقار في المغرب: كم تؤدي',
        'lede': 'أدخل ثمن البيع وثمن الشراء: ترى الربح الخاضع للضريبة، والضريبة بنسبة 20٪ أو الحد الأدنى 3٪ من الثمن، وما يبقى لك.',
        'f': {'year': 'سنة البيع', 'sale': 'ثمن البيع (درهم)', 'sellCosts': 'مصاريف البيع (درهم، مثل الوكالة)', 'buy': 'ثمن الشراء (درهم)',
              'buyCosts': 'مصاريف الشراء الفعلية (درهم، فارغ = جزافي 15٪)', 'coef': 'معامل إعادة التقييم (سنة الشراء، تنشره المديرية العامة للضرائب)', 'works': 'أشغال التحسين المثبتة (درهم)',
              'interest': 'فوائد القرض المؤداة (درهم)', 'main': 'سكن رئيسي مشغول منذ 5 سنوات على الأقل', 'small': 'لا تتجاوز بيوعي العقارية هذه السنة 140.000 درهم (200.000 درهم في 2027)'},
        'years': [('2026', '2026'), ('2027', '2027')],
        'fine': 'بائع شخص ذاتي، عقار في المغرب. يرفع معامل إعادة التقييم ثمن الشراء حسب التضخم: اترك 1 إذا لم تكن تعرفه (تكون النتيجة حينها أعلى قليلًا من الواقع).',
        'res': {'k': 'الضريبة الواجب أداؤها', 'none': 'أدخل ثمن البيع.', 'sale': 'ثمن البيع', 'cost': 'كلفة الاقتناء المعتمدة (ومصاريف البيع)', 'net': 'الربح الصافي الخاضع للضريبة',
                'tax20': '20٪ من الربح', 'min3': 'الحد الأدنى: 3٪ من ثمن البيع', 'left': 'ما يبقى لك بعد الضريبة',
                'basis': {'rate': 'تؤدي 20٪ من الربح، وهي أعلى من الحد الأدنى 3٪.', 'minimum': 'يطبق الحد الأدنى 3٪ من الثمن: 20٪ من الربح أقل منه.',
                          'exempt': 'بيع معفى.', 'mainOver': 'سكن رئيسي: معفى إلى غاية 4.000.000 درهم، والحد الأدنى 3٪ على الجزء من الثمن الذي يتجاوزها.'},
                'flatNote': 'مصاريف الشراء محسوبة جزافيًا بنسبة 15٪ من ثمن الشراء ({a}). إذا كانت مصاريفك الفعلية (الرسوم، المحافظة، الموثق) أعلى، أدخلها.',
                'realNote': 'اعتمدت مصاريف الشراء الفعلية: احتفظ بالوثائق المثبتة (العقد، الوصولات).'},
        'how_h': 'كيف تُحسب الضريبة', 'how': ['الربح الصافي = ثمن البيع − مصاريف البيع − كلفة الاقتناء.',
                                            'كلفة الاقتناء = (ثمن الشراء + مصاريف الشراء) × معامل إعادة التقييم + أشغال التحسين + فوائد القرض.',
                                            'تحسب مصاريف الشراء بمبلغها الفعلي، أو جزافيًا بنسبة 15٪ من ثمن الشراء إذا لم تكن لديك وثائق.',
                                            'الضريبة = 20٪ من الربح الصافي، ولا تقل أبدًا عن 3٪ من ثمن البيع.'],
        'ex_h': 'مثال', 'ex_p': 'اشتريت شقة بـ {b} وتبيعها بـ {s} في 2027. مع الجزافي 15٪ ({c}) ودون معامل، تبلغ كلفة الاقتناء {k}. الربح الصافي {n}، والضريبة {t} (20٪)، وهي أعلى من الحد الأدنى {m} (3٪).',
        'tbl_h': 'الضريبة حسب ثمن البيع وثمن الشراء', 'tbl_head': ['ثمن البيع', 'ثمن الشراء', 'الربح الصافي', 'الضريبة', 'الأساس'], 'mode': {'rate': '20٪', 'minimum': 'حد أدنى 3٪'},
        'tbl_note': 'مصاريف الشراء جزافية 15٪، معامل 1، دون أشغال ولا فوائد. مع المعامل الحقيقي يكون الربح والضريبة أقل.',
        'exo_h': 'البيوع المعفاة', 'exo': ['سكنك الرئيسي، إذا كنت تشغله منذ 5 سنوات على الأقل يوم البيع: معفى إلى غاية ثمن 4.000.000 درهم؛ وفوق ذلك تؤدي 3٪ على الجزء من الثمن الذي يتجاوزها.',
                                         'بيوع السنة التي لا يتجاوز مجموعها 140.000 درهم؛ ويرتفع هذا السقف إلى 200.000 درهم للبيوع المنجزة ابتداء من فاتح يناير 2027 (قانون المالية 2027).',
                                         'الهبات بين الآباء والأبناء، وبين الأزواج، وبين الإخوة والأخوات.'],
        'main_head': ['ثمن بيع السكن الرئيسي', 'الضريبة'],
        'decl_h': 'التصريح والأداء', 'decl_p': 'تصرح بالبيع وتؤدي الضريبة داخل 30 يومًا من العقد، عبر بوابة المديرية العامة للضرائب. وعمليًا يتكفل الموثق بذلك غالبًا ويقتطع الضريبة من الثمن.',
        'faq': [('ما هو سعر الضريبة على بيع شقة في المغرب؟', '20٪ من الربح الصافي، بحد أدنى 3٪ من ثمن البيع حتى لو بعت دون ربح أو بخسارة.'),
                ('كم سنة حتى لا أؤدي الضريبة على بيع سكني الرئيسي؟', '5 سنوات على الأقل من السكن الرئيسي يوم البيع. ويشمل الإعفاء ثمنًا إلى غاية 4.000.000 درهم.'),
                ('ما هو معامل إعادة التقييم؟', 'معامل تنشره المديرية العامة للضرائب كل سنة يرفع ثمن الشراء حسب التضخم منذ سنة الشراء. كلما كان الشراء أقدم، كان المعامل أعلى والربح الخاضع أقل.'),
                ('ما الذي يتغير في 2027؟', 'يرفع قانون المالية 2027 المجموع السنوي المعفى من البيوع العقارية من 140.000 إلى 200.000 درهم، للبيوع ابتداء من فاتح يناير 2027.')],
        'src': ['المدونة العامة للضرائب، المواد 61 إلى 65 (الربح العقاري وكلفة الاقتناء)، و63 (الإعفاءات)، و73-II-F (سعر 20٪)، و144-II (الحد الأدنى 3٪).',
                'قانون المالية رقم 60.26 للسنة المالية 2027 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026): رفع سقف البيوع الصغيرة إلى 200.000 درهم (المادة 63).',
                'حسابات بمحرك MITHQAL، تم التحقق منها في 15 دجنبر 2026. تقدير: الأراضي الحضرية غير المبنية والحالات الخاصة غير مشمولة.'],
    },
}

T = {
    'fr': {
        'title': 'Calcul TVA Maroc 2026 : HT en TTC et TTC en HT (20 % et 10 %) | MITHQAL',
        'desc': 'Calculateur de TVA au Maroc : choisis ton produit ou service, son taux s’applique tout seul (20 %, 10 % ou exonéré). HT en TTC, TTC en HT et liste des taux.',
        'h1': 'Calcul de la TVA au Maroc : HT en TTC et TTC en HT',
        'lede': 'Entre un montant, dis s’il est hors taxe (HT) ou toutes taxes comprises (TTC), puis choisis ton produit ou service : le bon taux s’applique tout seul.',
        'f': {'amount': 'Montant (DH)', 'from': 'Ce montant est', 'rate': 'Taux de TVA', 'other': 'Autre taux (%)'},
        'from': [('ht', 'Hors taxe (HT)'), ('ttc', 'Toutes taxes comprises (TTC)')], 'rates': [('20', '20 % (taux normal)'), ('10', '10 % (taux réduit)'), ('0', V.TXT['fr']['zero']), ('other', 'Autre taux')],
        'fine': 'Depuis la fin de la réforme de 2024-2026, la TVA marocaine n’a plus que deux taux : 20 % et 10 %. Les taux de 7 % et 14 % ont disparu.',
        'res': {'none': 'Entre un montant.', 'kTtc': 'Prix TTC', 'kHt': 'Prix hors taxe (HT)', 'ht': 'Hors taxe (HT)', 'vat': 'TVA à {r} %', 'ttc': 'Toutes taxes comprises (TTC)'},
        'f_h': 'Les formules', 'f_l': ['HT → TTC : TTC = HT × 1,20 à 20 % (× 1,10 à 10 %).', 'TTC → HT : HT = TTC ÷ 1,20 à 20 % (÷ 1,10 à 10 %).',
                                       'TVA contenue dans un prix TTC : TTC × 20 ÷ 120 à 20 % (soit 16,67 % du TTC), TTC × 10 ÷ 110 à 10 % (soit 9,09 % du TTC).'],
        'tbl_h': 'Tableau de conversion', 'tbl_head': ['Montant', 'TTC si HT (20 %)', 'HT si TTC (20 %)', 'TTC si HT (10 %)', 'HT si TTC (10 %)'],
        'faq': [('Comment calculer le prix TTC au Maroc ?', 'Multiplie le prix hors taxe par 1,20 pour une TVA de 20 %, ou par 1,10 pour 10 %. Exemple : 1 000 DH HT donnent 1 200 DH TTC à 20 %.'),
                ('Comment retrouver le prix HT à partir du TTC ?', 'Divise le prix TTC par 1,20 (TVA de 20 %) ou par 1,10 (TVA de 10 %). Exemple : 1 200 DH TTC correspondent à 1 000 DH HT à 20 %.'),
                ('Le taux de 7 % existe-t-il encore au Maroc ?', 'Non. La réforme engagée par la loi de finances 2024 a supprimé les taux de 7 % et 14 % en 2026 : les produits concernés sont passés à 10 %, à 20 % ou en exonération.'),
                ('Les taux de TVA changent-ils en 2027 ?', 'Non. La loi de finances 2027 garde les deux taux de 20 % et 10 %.'),
                ('Un auto-entrepreneur facture-t-il la TVA ?', 'Non. L’auto-entrepreneur est hors du champ de la TVA : il facture sans TVA.')],
        'src': ['Code général des impôts, édition 2026 (DGI) : articles 89 (opérations imposables), 91 et 92 (exonérations), 99 (taux de 20 % et 10 %).',
                'Réforme de la TVA engagée par la loi de finances 2024 (loi-cadre n° 69-19), achevée en 2026 : deux taux, 20 % et 10 %.', 'Calculs faits avec le moteur MITHQAL, vérifiés le 21 décembre 2026.'],
    },
    'en': {
        'title': 'Morocco VAT calculator 2026: before tax to tax-inclusive and back (20% and 10%) | MITHQAL',
        'desc': 'VAT calculator for Morocco: pick your product or service and its rate is applied for you (20%, 10% or exempt). Before tax to tax-inclusive and back, with the list of rates.',
        'h1': 'Morocco VAT calculator: before tax and tax-inclusive',
        'lede': 'Enter an amount, say whether it is before tax (HT) or tax-inclusive (TTC), then pick your product or service: the right rate is applied for you.',
        'f': {'amount': 'Amount (MAD)', 'from': 'This amount is', 'rate': 'VAT rate', 'other': 'Other rate (%)'},
        'from': [('ht', 'Before tax (HT)'), ('ttc', 'Tax-inclusive (TTC)')], 'rates': [('20', '20% (standard rate)'), ('10', '10% (reduced rate)'), ('0', V.TXT['en']['zero']), ('other', 'Other rate')],
        'fine': 'Since the 2024-2026 reform ended, Moroccan VAT has only two rates: 20% and 10%. The 7% and 14% rates are gone.',
        'res': {'none': 'Enter an amount.', 'kTtc': 'Tax-inclusive price', 'kHt': 'Price before tax', 'ht': 'Before tax (HT)', 'vat': 'VAT at {r}%', 'ttc': 'Tax-inclusive (TTC)'},
        'f_h': 'The formulas', 'f_l': ['Before tax → inclusive: TTC = HT × 1.20 at 20% (× 1.10 at 10%).', 'Inclusive → before tax: HT = TTC ÷ 1.20 at 20% (÷ 1.10 at 10%).',
                                       'VAT inside a tax-inclusive price: TTC × 20 ÷ 120 at 20% (16.67% of the total), TTC × 10 ÷ 110 at 10% (9.09% of the total).'],
        'tbl_h': 'Conversion table', 'tbl_head': ['Amount', 'Inclusive if pre-tax (20%)', 'Pre-tax if inclusive (20%)', 'Inclusive if pre-tax (10%)', 'Pre-tax if inclusive (10%)'],
        'faq': [('How do I work out a tax-inclusive price in Morocco?', 'Multiply the pre-tax price by 1.20 for 20% VAT, or by 1.10 for 10%. Example: MAD 1,000 before tax gives MAD 1,200 at 20%.'),
                ('How do I find the pre-tax price from a tax-inclusive price?', 'Divide the tax-inclusive price by 1.20 (20% VAT) or by 1.10 (10% VAT). Example: MAD 1,200 inclusive is MAD 1,000 before tax at 20%.'),
                ('Does the 7% rate still exist in Morocco?', 'No. The reform launched by the 2024 Finance Law removed the 7% and 14% rates by 2026: the products concerned moved to 10%, 20% or exemption.'),
                ('Do VAT rates change in 2027?', 'No. The 2027 Finance Law keeps the two rates of 20% and 10%.'),
                ('Does a self-employed auto-entrepreneur charge VAT?', 'No. The auto-entrepreneur is outside VAT: they invoice without VAT.')],
        'src': ['Tax code (CGI), 2026 edition (DGI): articles 89 (taxable operations), 91 and 92 (exemptions), 99 (20% and 10% rates).',
                'VAT reform launched by the 2024 Finance Law (framework law no. 69-19), completed in 2026: two rates, 20% and 10%.', 'Computed with the MITHQAL engine, checked on 21 December 2026.'],
    },
    'ar': {
        'title': 'حساب الضريبة على القيمة المضافة في المغرب 2026: من دون ضريبة إلى مع الضريبة والعكس (20٪ و10٪) | MITHQAL',
        'desc': 'حاسبة الضريبة على القيمة المضافة في المغرب: اختر المنتج أو الخدمة فيطبق السعر المناسب تلقائيًا (20٪ أو 10٪ أو معفى)، من دون ضريبة إلى مع الضريبة والعكس، مع لائحة الأسعار.',
        'h1': 'حساب الضريبة على القيمة المضافة في المغرب: دون ضريبة ومع الضريبة',
        'lede': 'أدخل مبلغًا، وحدد هل هو دون احتساب الضريبة أو مع احتسابها، ثم اختر المنتج أو الخدمة: يطبق السعر المناسب تلقائيًا.',
        'f': {'amount': 'المبلغ (درهم)', 'from': 'هذا المبلغ', 'rate': 'سعر الضريبة', 'other': 'سعر آخر (٪)'},
        'from': [('ht', 'دون احتساب الضريبة'), ('ttc', 'مع احتساب الضريبة')], 'rates': [('20', '20٪ (السعر العادي)'), ('10', '10٪ (السعر المخفض)'), ('0', V.TXT['ar']['zero']), ('other', 'سعر آخر')],
        'fine': 'منذ نهاية إصلاح 2024-2026، لم يعد للضريبة على القيمة المضافة في المغرب سوى سعرين: 20٪ و10٪. واختفى سعرا 7٪ و14٪.',
        'res': {'none': 'أدخل مبلغًا.', 'kTtc': 'الثمن مع الضريبة', 'kHt': 'الثمن دون ضريبة', 'ht': 'دون احتساب الضريبة', 'vat': 'الضريبة بنسبة {r}٪', 'ttc': 'مع احتساب الضريبة'},
        'f_h': 'المعادلات', 'f_l': ['من دون ضريبة إلى مع الضريبة: المبلغ × 1,20 بسعر 20٪ (× 1,10 بسعر 10٪).', 'من مع الضريبة إلى دون ضريبة: المبلغ ÷ 1,20 بسعر 20٪ (÷ 1,10 بسعر 10٪).',
                                    'الضريبة داخل ثمن مع الضريبة: المبلغ × 20 ÷ 120 بسعر 20٪ (أي 16,67٪ من المجموع)، والمبلغ × 10 ÷ 110 بسعر 10٪ (أي 9,09٪).'],
        'tbl_h': 'جدول التحويل', 'tbl_head': ['المبلغ', 'مع الضريبة إذا كان دونها (20٪)', 'دون ضريبة إذا كان معها (20٪)', 'مع الضريبة إذا كان دونها (10٪)', 'دون ضريبة إذا كان معها (10٪)'],
        'faq': [('كيف أحسب الثمن مع الضريبة في المغرب؟', 'اضرب الثمن دون ضريبة في 1,20 لضريبة 20٪، أو في 1,10 لـ10٪. مثال: 1.000 درهم دون ضريبة تعطي 1.200 درهم بسعر 20٪.'),
                ('كيف أستخرج الثمن دون ضريبة من الثمن مع الضريبة؟', 'اقسم الثمن مع الضريبة على 1,20 (ضريبة 20٪) أو على 1,10 (ضريبة 10٪). مثال: 1.200 درهم مع الضريبة تقابل 1.000 درهم دون ضريبة بسعر 20٪.'),
                ('هل ما زال سعر 7٪ موجودًا في المغرب؟', 'لا. ألغى الإصلاح الذي أطلقه قانون المالية 2024 سعري 7٪ و14٪ في 2026: انتقلت المنتجات المعنية إلى 10٪ أو 20٪ أو الإعفاء.'),
                ('هل تتغير أسعار الضريبة على القيمة المضافة في 2027؟', 'لا. يحتفظ قانون المالية 2027 بالسعرين 20٪ و10٪.'),
                ('هل يفوتر المقاول الذاتي الضريبة على القيمة المضافة؟', 'لا. المقاول الذاتي خارج نطاق هذه الضريبة: يفوتر دونها.')],
        'src': ['المدونة العامة للضرائب، نسخة 2026 (المديرية العامة للضرائب): المواد 89 (العمليات الخاضعة) و91 و92 (الإعفاءات) و99 (سعرا 20٪ و10٪).',
                'إصلاح الضريبة على القيمة المضافة الذي أطلقه قانون المالية 2024 (القانون الإطار رقم 69.19)، واكتمل في 2026: سعران، 20٪ و10٪.', 'حسابات بمحرك MITHQAL، تم التحقق منها في 21 دجنبر 2026.'],
    },
}
SRC_H = {'fr': 'Sources', 'en': 'Sources', 'ar': 'المصادر'}


def m2(x, l):
    return money(x, l)


def page_property(l):
    t = P[l]
    f = t['f']
    fields = (select('p-y', f['year'], t['years'], '2026') + num_field('p-s', f['sale'], 1200000, 10000) + num_field('p-b', f['buy'], 800000, 10000) +
              num_field('p-bc', f['buyCosts'], '', 1000, '15 %' if l != 'ar' else '15٪') + num_field('p-k', f['coef'], 1, 0.001) + num_field('p-w', f['works'], 0, 1000) +
              num_field('p-i', f['interest'], 0, 1000) + num_field('p-sc', f['sellCosts'], 0, 1000) + check('p-m', f['main']) + check('p-small', f['small']))
    calc = (f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="calc" id="ptax">'
            f'<form class="form card" onsubmit="return false">{fields}<p class="fine" style="margin:0">{E(t["fine"])}</p></form>'
            f'<div class="res" id="result" aria-live="polite"></div></div>{G.share_box(l, "property_sale_tax")}</div></section>\n')
    ex = D['example']
    exp = t['ex_p'].format(b=m0(800000, l), s=m0(ex['sale'], l), c=m0(ex['buyCosts'], l), k=m0(ex['cost'], l), n=m0(ex['net'], l), t=m0(ex['tax'], l), m=m0(ex['min3'], l))
    rows = [[n0(c['s'], l), n0(c['b'], l), n0(c['net'], l), n0(c['tax'], l), E(t['mode'][c['basis']])] for c in D['cases']]
    mrows = [[n0(x['s'], l), n0(x['tax'], l)] for x in D['main']]
    cur = f' ({CUR[l]})'
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{fix(t["h1"], l)}</h1><p class="lede">{fix(t["lede"], l)}</p></div></section>\n' + calc +
            f'<section class="sec paper"><div class="wrap prose">'
            f'<h2>{E(t["how_h"])}</h2>{lst(t["how"], l)}<h2>{E(t["ex_h"])}</h2><p>{fix(exp, l)}</p>'
            f'<h2>{E(t["tbl_h"])}</h2>{G.table([h + (cur if i < 4 else "") for i, h in enumerate(t["tbl_head"])], rows)}<p class="fine">{fix(t["tbl_note"], l)}</p>'
            f'<h2>{E(t["exo_h"])}</h2>{lst(t["exo"], l)}{G.table([h + cur for h in t["main_head"]], mrows)}'
            f'<h2>{E(t["decl_h"])}</h2><p>{fix(t["decl_p"], l)}</p>'
            f'<h2>FAQ</h2>{G.faq_html(t["faq"])}<h2>{E(SRC_H[l])}</h2>{G.src_list(t["src"])}</div></section>\n' + G.related(l, 'ptax'))
    url = f'https://mithqal.ma/{l}{PPATH}'
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {'ptax': t['res']}}
    G.wr(f'{l}{PPATH}index.html', finish(G.build(l, PPATH, t['title'], t['desc'], main, [G.app_ld(t['h1'], url, l), G.faq_ld(t['faq'])],
                                          ['engine/rules.js', 'engine/payroll.js', 'grow.js', 'engine/property.js', 'property.js'], i18n), l, PPATH))


def rate_txt(code, l):
    v = V.TXT[l]
    return v['out'] if code == 'h' else v['exo'] if code in 'dx' else v['pct'].format(r=V.RATE[code])


def cat_select(l):
    v, k = V.TXT[l], V.IDX[l]
    o = f'<option value="" selected>{E(v["manual"])}</option>'
    for theme, items in V.CATS:
        o += f'<optgroup label="{E(theme[k])}">' + ''.join(
            f'<option value="{c[0]}" data-r="{V.RATE[c[0]]}" data-a="{E(c[1])}">{E(c[2 + k])} · {E(rate_txt(c[0], l))}</option>' for c in items) + '</optgroup>'
    return f'<label class="fld"><span>{E(v["cat"])}</span><select id="t-c">{o}</select></label>'


CAT_CSS = ('<style>#vatc .fld[hidden]{display:none}.vat-find{display:block;width:100%;min-height:52px;padding:0 16px;margin:0 0 14px;border-radius:14px;border:1.5px solid var(--text-dark-muted);background:#fff;color:var(--text-dark);font:500 1rem var(--f)}'
           '.vat-find:focus{outline:3px solid var(--gold);outline-offset:1px}.vat-tbl th[colspan]{padding-top:22px;font-size:1rem;font-weight:700;color:var(--petrol)}'
           '.vat-tbl td:nth-child(2){font-weight:700;white-space:nowrap}.vat-tbl td:nth-child(3){white-space:nowrap;color:var(--text-dark-muted);font-size:.88rem}'
           '@media (max-width:560px){.vat-tbl th,.vat-tbl td{padding:10px 6px}.vat-tbl td:nth-child(3){white-space:normal}}</style>')


def cat_table(l):
    v, k = V.TXT[l], V.IDX[l]
    body = ''
    for theme, items in V.CATS:
        body += f'<tbody><tr><th colspan="3" scope="rowgroup">{E(theme[k])}</th></tr>' + ''.join(
            f'<tr data-c><td>{E(c[2 + k])}</td><td>{E(rate_txt(c[0], l))}</td><td>{"<bdi dir=ltr>" + E(c[1]) + "</bdi>" if c[1] else ""}</td></tr>' for c in items) + '</tbody>'
    return (f'{CAT_CSS}<h2 id="categories">{E(v["h"])}</h2><p>{fix(v["p"], l)}</p>'
            f'<input class="vat-find" id="t-q" type="search" autocomplete="off" placeholder="{E(v["find"])}" aria-label="{E(v["find"])}">'
            f'<div class="scroll-x"><table class="tbl vat-tbl"><thead><tr>{"".join("<th>" + E(h) + "</th>" for h in v["head"])}</tr></thead>{body}</table></div>'
            f'<p id="t-q0" role="status" hidden>{fix(v["none"], l)}</p><p class="fine">{fix(v["note"], l)}</p>')


def finish(html, l, path):
    """What later scripts add to every page: its own share image and the app script."""
    img = f'assets/og/{l}-{path.strip("/")}.jpg'
    if os.path.exists(os.path.join(os.path.dirname(__file__), '..', img)):
        html = re.sub(r'(<meta property="og:image" content=")[^"]*', rf'\g<1>https://mithqal.ma/{img}', html, count=1)
    if '/assets/pwa.js' not in html:
        html = html.replace('</body>', '<script src="/assets/pwa.js" defer></script>\n</body>', 1)
    return html


def page_vat(l):
    t = T[l]
    f = t['f']
    fields = (num_field('t-a', f['amount'], 1000, 1) + select('t-f', f['from'], t['from'], 'ht') + cat_select(l) + select('t-r', f['rate'], t['rates'], '20') + num_field('t-o', f['other'], 20, 0.1))
    calc = (f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="calc" id="vatc">'
            f'<form class="form card" onsubmit="return false">{fields}<p class="fine" style="margin:0">{E(t["fine"])}</p></form>'
            f'<div class="res" id="result" aria-live="polite"></div></div>{G.share_box(l, "vat")}</div></section>\n')
    rows = [[n0(x['a'], l), m2(x['ht20']['ttc'], l), m2(x['ttc20']['ht'], l), m2(x['ht10']['ttc'], l), m2(x['ttc10']['ht'], l)] for x in D['vat']]
    cur = f' ({CUR[l]})'
    main = (f'<section class="sec hero tight"><div class="wrap" style="display:block"><h1>{fix(t["h1"], l)}</h1><p class="lede">{fix(t["lede"], l)}</p></div></section>\n' + calc +
            f'<section class="sec paper"><div class="wrap prose">'
            f'{cat_table(l)}'
            f'<h2>{E(t["f_h"])}</h2>{lst(t["f_l"], l)}<h2>{E(t["tbl_h"])}</h2>{G.table([h + cur for h in t["tbl_head"]], rows)}'
            f'<h2>FAQ</h2>{G.faq_html(t["faq"])}<h2>{E(SRC_H[l])}</h2>{G.src_list(t["src"])}</div></section>\n' + G.related(l, 'vatc'))
    url = f'https://mithqal.ma/{l}{TPATH}'
    i18n = {'numLocale': LOCALE[l], 'currency': CUR[l], 't': {'vatc': dict(t['res'], price=V.TXT[l]['price'], vat0=V.TXT[l]['vat0'], reg=V.TXT[l]['reg'], art=V.TXT[l]['art'])}}
    G.wr(f'{l}{TPATH}index.html', finish(G.build(l, TPATH, t['title'], t['desc'], main, [G.app_ld(t['h1'], url, l), G.faq_ld(t['faq'])],
                                          ['engine/rules.js', 'engine/payroll.js', 'grow.js', 'engine/property.js', 'property.js'], i18n), l, TPATH))


def patch_sitemap():
    s = G.rd('sitemap.xml')
    for path in (PPATH, TPATH):
        for l in LANGS:
            u = f'https://mithqal.ma/{l}{path}'
            if f'<loc>{u}</loc>' not in s:
                s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>')
            if path == TPATH:
                s = re.sub(rf'(<loc>{re.escape(u)}</loc>(?:(?!</url>).)*?<lastmod>)[^<]*', rf'\g<1>{VAT_DAY}', s, flags=re.S)
    G.wr('sitemap.xml', s)


if __name__ == '__main__':
    for l in LANGS:
        page_property(l)
        page_vat(l)
    patch_sitemap()
    print('ok', 2 * len(LANGS), 'pages')
