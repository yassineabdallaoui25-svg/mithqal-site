# -*- coding: utf-8 -*-
"""Texts for the growth pass (27/11/2026): new pages, home quick calculator, related tools, beta page.
Numbers come from _tools/grow_numbers.js (the site's own engine), never typed by hand."""

LANGS = ['fr', 'en', 'ar']

# ---------------------------------------------------------------- tools (used by related blocks, home, footer, index)
TOOLS = [
    # key, path (after /lang), icon
    ('salary', '/tools/salary-calculator/', '⚖'),
    ('y2027', '/2027/', '✦'),
    ('raise', '/tools/raise/', '↗'),
    ('employer', '/tools/employer-cost/', '▦'),
    ('overtime', '/tools/overtime/', '⌛'),
    ('severance', '/tools/severance-job-loss/', '⇄'),
    ('pension', '/tools/cnss-pension/', '◷'),
    ('smig', '/smig-2026/', '◉'),
]
TOOL_TXT = {
    'fr': {
        'salary': ('Salaire net (brut ↔ net)', 'CNSS, AMO, IR et personnes à charge, règles 2027.'),
        'y2027': ('Ton gain avec la loi de finances 2027', 'Ce que la loi 2027 change sur ton net depuis janvier, au centime.'),
        'raise': ('Augmentation : combien en net ?', 'Ce qu’une hausse de brut rapporte vraiment chaque mois.'),
        'employer': ('Coût employeur', 'Charges patronales 2027 et coût total d’un salarié.'),
        'overtime': ('Heures supplémentaires', 'Majoration 25 %, 50 % ou 100 %, et ce qui reste en net.'),
        'severance': ('Indemnité de licenciement et IPE', 'Indemnité légale et indemnité pour perte d’emploi (CNSS).'),
        'pension': ('Pension de retraite CNSS', 'Estimation selon ton salaire moyen et tes jours cotisés.'),
        'smig': ('SMIG 2027', '17,92 DH de l’heure : brut, net et historique.'),
    },
    'en': {
        'salary': ('Net salary (gross ↔ net)', 'CNSS, AMO, income tax and dependants, 2027 rules.'),
        'y2027': ('Your 2027 Finance Law gain', 'What the 2027 law changes on your net pay since January.'),
        'raise': ('Pay rise: how much net?', 'What a gross raise really adds to your monthly pay.'),
        'employer': ('Employer cost', '2027 employer contributions and the total cost of an employee.'),
        'overtime': ('Overtime pay', '25%, 50% or 100% premiums, and what you keep.'),
        'severance': ('Severance pay and job-loss allowance', 'Legal severance and the CNSS job-loss allowance (IPE).'),
        'pension': ('CNSS retirement pension', 'Estimate from your average salary and contribution days.'),
        'smig': ('Minimum wage 2027 (SMIG)', '17.92 MAD an hour: gross, net and history.'),
    },
    'ar': {
        'salary': ('الراتب الصافي (إجمالي ↔ صافي)', 'الضمان الاجتماعي والتأمين عن المرض والضريبة على الدخل، قواعد 2027.'),
        'y2027': ('ربحك مع قانون المالية 2027', 'ما يغيّره قانون 2027 في راتبك الصافي منذ يناير، بالسنتيم.'),
        'raise': ('الزيادة في الأجر: كم تبقى صافيًا؟', 'ما تضيفه الزيادة الإجمالية فعلًا إلى راتبك كل شهر.'),
        'employer': ('تكلفة المشغّل', 'تحملات المشغّل لسنة 2027 والتكلفة الإجمالية للأجير.'),
        'overtime': ('الساعات الإضافية', 'زيادة 25٪ أو 50٪ أو 100٪، وما يبقى صافيًا.'),
        'severance': ('تعويض الفصل وفقدان الشغل', 'التعويض القانوني عن الفصل والتعويض عن فقدان الشغل.'),
        'pension': ('معاش التقاعد من الضمان الاجتماعي', 'تقدير حسب متوسط أجرك وأيام الاشتراك.'),
        'smig': ('الحد الأدنى للأجور 2027', '17,92 درهم للساعة: الإجمالي والصافي والتطور.'),
    },
}

UI = {
    'fr': {
        'related': 'À calculer aussi',
        'footTools': 'Calculateurs',
        'legal': 'Informations légales',
        'homeTools': 'Pas envie d’installer une app ? Tout tourne dans ton navigateur',
        'homeToolsLede': 'Les mêmes règles que les applications, sources à l’appui. Rien n’est envoyé.',
        'qcGross': 'Ton salaire brut mensuel (DH)', 'qcDep': 'Personnes à charge', 'qcNet': 'Ton net par mois en 2027',
        'qc27': 'En 2026 :', 'qcUp': 'avec la loi de finances 2027', 'qcCost': 'Ton employeur paie au total', 'qcGo': 'Voir le détail ligne par ligne',
        'qcApps': 'Voir les applications',
        'share': 'Fais-le calculer à un collègue', 'shareText': 'Calcule ton salaire net au Maroc (CNSS, AMO, IR 2027) en 10 secondes :',
        'copy': 'Copier le lien', 'copied': 'Lien copié', 'more': 'Partager',
        'betaBtn': 'Tester l’app gratuitement',
        'empLine': 'Ton employeur paie', 'empLine2': 'au total, charges patronales comprises.', 'empMore': 'Voir le détail',
    },
    'en': {
        'related': 'Also worth calculating',
        'footTools': 'Calculators',
        'legal': 'Legal',
        'homeTools': 'Don’t want to install an app? Everything runs in your browser',
        'homeToolsLede': 'Same rules as the apps, with sources. Nothing is sent anywhere.',
        'qcGross': 'Your monthly gross salary (MAD)', 'qcDep': 'Dependants', 'qcNet': 'Your net pay per month in 2027',
        'qc27': 'In 2026:', 'qcUp': 'with the 2027 Finance Law', 'qcCost': 'Your employer pays in total', 'qcGo': 'See it line by line',
        'qcApps': 'See the apps',
        'share': 'Send it to a colleague', 'shareText': 'Work out your net salary in Morocco (CNSS, AMO, 2027 income tax) in 10 seconds:',
        'copy': 'Copy link', 'copied': 'Link copied', 'more': 'Share',
        'betaBtn': 'Try the app for free',
        'empLine': 'Your employer pays', 'empLine2': 'in total, employer contributions included.', 'empMore': 'See the breakdown',
    },
    'ar': {
        'related': 'احسب أيضًا',
        'footTools': 'الحاسبات',
        'legal': 'معلومات قانونية',
        'homeTools': 'لا تريد تثبيت تطبيق؟ كل شيء يعمل في متصفحك',
        'homeToolsLede': 'نفس قواعد التطبيقات، مع المصادر. لا يُرسل أي شيء.',
        'qcGross': 'راتبك الإجمالي الشهري (درهم)', 'qcDep': 'الأشخاص المتكفل بهم', 'qcNet': 'صافيك الشهري في 2027',
        'qc27': 'في 2026:', 'qcUp': 'مع قانون المالية 2027', 'qcCost': 'يدفع مشغّلك في المجموع', 'qcGo': 'اطّلع على التفاصيل سطرًا بسطر',
        'qcApps': 'اطّلع على التطبيقات',
        'share': 'أرسلها لزميل', 'shareText': 'احسب راتبك الصافي في المغرب (الضمان الاجتماعي، التأمين عن المرض، الضريبة 2027) في 10 ثوانٍ:',
        'copy': 'نسخ الرابط', 'copied': 'تم نسخ الرابط', 'more': 'مشاركة',
        'betaBtn': 'جرّب التطبيق مجانًا',
        'empLine': 'يدفع مشغّلك', 'empLine2': 'في المجموع، مع تحملات المشغّل.', 'empMore': 'اطّلع على التفاصيل',
    },
}

# ---------------------------------------------------------------- new pages
# Values in {braces} are filled from grow_numbers.js and formatted per language.
PAGES = {}

PAGES['employer'] = {
    'path': '/tools/employer-cost/',
    'fr': {
        'title': 'Coût employeur au Maroc 2027 : charges patronales CNSS, AMO, TFP | MITHQAL',
        'desc': 'Calcule le coût total d’un salarié pour l’employeur : charges patronales 2027 (21,09 % jusqu’à 6 000 DH), CNSS, allocations familiales, AMO, taxe de formation professionnelle. Et le net du salarié.',
        'h1': 'Coût employeur et charges patronales',
        'lede': 'Entre un salaire brut : tu vois ce que l’employeur paie vraiment, ce qui part à la CNSS des deux côtés, et ce qui arrive sur le compte du salarié.',
        'form': {'gross': 'Salaire brut mensuel (DH)', 'dep': 'Personnes à charge du salarié'},
        'fine': 'Salarié du secteur privé affilié à la CNSS, règles 2027, sans CIMR ni mutuelle. Estimation informative, ce n’est pas un conseil fiscal ou social.',
        'res': {'k': 'Coût total pour l’employeur', 'perYear': 'par an', 'gross': 'Salaire brut', 'social': 'Prestations sociales (8,98 %, plafond 6 000 DH)', 'family': 'Allocations familiales (6,40 %)', 'amo': 'AMO patronale (4,11 %)', 'tfp': 'Taxe de formation professionnelle (1,60 %)', 'charges': 'Total des charges patronales', 'cost': 'Coût total employeur', 'net': 'Net du salarié', 'per100a': 'Sur 100 DH dépensés par l’employeur, le salarié touche', 'per100b': 'DH net.', 'calc': 'Détail du net du salarié'},
        'how_h': 'Comment le coût est calculé',
        'how': ['Prestations sociales : 8,98 % du brut, plafonné à 6 000 DH par mois (soit 538,80 DH au maximum).', 'Allocations familiales : 6,40 % du brut, sans plafond, payées par l’employeur seul.', 'AMO : 4,11 % du brut sans plafond (2,26 % d’AMO de base et 1,85 % de participation solidaire).', 'Taxe de formation professionnelle : 1,60 % du brut, sans plafond.', 'Coût total = brut + charges patronales. Le salarié, lui, paie 4,48 % de CNSS (plafonnée), 2,26 % d’AMO et l’IR sur son brut.'],
        'rates_h': 'Taux des cotisations en 2027',
        'rates_head': ['Cotisation', 'Employeur', 'Salarié', 'Assiette'],
        'rates': [['Prestations sociales (court et long terme, perte d’emploi)', '8,98 %', '4,48 %', 'Plafond 6 000 DH'], ['Allocations familiales', '6,40 %', '—', 'Totalité du brut'], ['AMO', '4,11 %', '2,26 %', 'Totalité du brut'], ['Taxe de formation professionnelle', '1,60 %', '—', 'Totalité du brut'], ['Total', '21,09 %', '6,74 %', '']],
        'ex_h': 'Exemples : ce qu’un salarié coûte vraiment',
        'ex_head': ['Salaire brut', 'Charges patronales', 'Coût total', 'Net du salarié', 'Net / coût'],
        'faq': [
            ['Les charges patronales sont-elles toujours de 21,09 % ?', 'Non. 21,09 % s’applique jusqu’à 6 000 DH brut. Au-delà, la part plafonnée (8,98 %) ne grossit plus : à {g30} brut, les charges ne pèsent plus que {r30} du salaire.'],
            ['Pourquoi le salarié ne touche-t-il que {p8} DH sur 100 DH ?', 'À 8 000 DH brut, l’employeur paie {c8} au total. Le salarié reçoit {n8} net : le reste part en cotisations (employeur et salarié) et en impôt sur le revenu.'],
            ['La CIMR et la mutuelle sont-elles comprises ?', 'Non. La retraite complémentaire (CIMR) et l’assurance maladie complémentaire dépendent de chaque entreprise. Elles s’ajoutent au coût montré ici.'],
            ['Certaines entreprises paient-elles moins d’AMO ?', 'Les entreprises qui avaient déjà une couverture médicale avant la généralisation de l’AMO peuvent relever d’un régime particulier. Vérifie ta situation avec la CNSS.'],
        ],
        'src': ['Taux de cotisation de la CNSS (régime général, AMO, taxe de formation professionnelle), recoupés avec plusieurs barèmes de paie 2026, inchangés en 2027. Vérifiés le 27 novembre 2026.', 'Loi de finances n° 60-26 pour 2027 (Bulletin officiel n° 7568 bis du 11 décembre 2026) et Code général des impôts, art. 59 et 73 (pour le net du salarié).'],
        'src_h': 'Sources et date de vérification',
    },
    'en': {
        'title': 'Employer cost in Morocco 2027: CNSS, AMO and TFP contributions | MITHQAL',
        'desc': 'Work out the total cost of an employee: 2027 employer contributions (21.09% up to 6,000 MAD), CNSS, family allowances, AMO, vocational training tax. And the employee’s net pay.',
        'h1': 'Employer cost and contributions',
        'lede': 'Enter a gross salary: see what the employer really pays, what goes to the CNSS on both sides, and what reaches the employee’s account.',
        'form': {'gross': 'Monthly gross salary (MAD)', 'dep': 'Employee’s dependants'},
        'fine': 'Private-sector employee registered with the CNSS, 2027 rules, no CIMR or top-up health cover. An estimate for information, not tax or social security advice.',
        'res': {'k': 'Total cost to the employer', 'perYear': 'per year', 'gross': 'Gross salary', 'social': 'Social benefits (8.98%, capped at 6,000 MAD)', 'family': 'Family allowances (6.40%)', 'amo': 'Employer AMO (4.11%)', 'tfp': 'Vocational training tax (1.60%)', 'charges': 'Total employer contributions', 'cost': 'Total employer cost', 'net': 'Employee’s net pay', 'per100a': 'For every 100 MAD the employer spends, the employee receives', 'per100b': 'MAD net.', 'calc': 'Employee’s net pay in detail'},
        'how_h': 'How the cost is calculated',
        'how': ['Social benefits: 8.98% of gross pay, capped at 6,000 MAD a month (538.80 MAD at most).', 'Family allowances: 6.40% of gross pay, no cap, paid by the employer only.', 'AMO: 4.11% of gross pay, no cap (2.26% basic AMO and 1.85% solidarity share).', 'Vocational training tax: 1.60% of gross pay, no cap.', 'Total cost = gross + employer contributions. The employee pays 4.48% CNSS (capped), 2.26% AMO and income tax on the gross.'],
        'rates_h': '2027 contribution rates',
        'rates_head': ['Contribution', 'Employer', 'Employee', 'Base'],
        'rates': [['Social benefits (short and long term, job loss)', '8.98%', '4.48%', 'Capped at 6,000 MAD'], ['Family allowances', '6.40%', '—', 'Full gross'], ['AMO', '4.11%', '2.26%', 'Full gross'], ['Vocational training tax', '1.60%', '—', 'Full gross'], ['Total', '21.09%', '6.74%', '']],
        'ex_h': 'Examples: what an employee really costs',
        'ex_head': ['Gross salary', 'Employer contributions', 'Total cost', 'Employee’s net', 'Net / cost'],
        'faq': [
            ['Are employer contributions always 21.09%?', 'No. 21.09% applies up to 6,000 MAD gross. Above that, the capped part (8.98%) stops growing: at {g30} gross, contributions are only {r30} of the salary.'],
            ['Why does the employee get only {p8} MAD out of every 100?', 'At 8,000 MAD gross, the employer pays {c8} in total. The employee receives {n8} net: the rest goes to contributions (both sides) and income tax.'],
            ['Are CIMR and top-up health cover included?', 'No. Supplementary pension (CIMR) and top-up health insurance depend on each company. They come on top of the cost shown here.'],
            ['Do some companies pay less AMO?', 'Companies that already had health cover before AMO became general may fall under a special arrangement. Check your situation with the CNSS.'],
        ],
        'src': ['CNSS contribution rates (general scheme, AMO, vocational training tax), cross-checked against several 2026 payroll tables, unchanged in 2027. Checked on 27 November 2026.', 'Finance Law no. 60-26 for 2027 (Official Bulletin no. 7568 bis, 11 December 2026) and General Tax Code, art. 59 and 73 (for the employee’s net pay).'],
        'src_h': 'Sources and date checked',
    },
    'ar': {
        'title': 'تكلفة المشغّل في المغرب 2027: اشتراكات الضمان الاجتماعي والتأمين عن المرض وضريبة التكوين | MITHQAL',
        'desc': 'احسب التكلفة الإجمالية للأجير بالنسبة للمشغّل: تحملات المشغّل لسنة 2027 (21,09٪ إلى غاية 6.000 درهم)، الضمان الاجتماعي، التعويضات العائلية، التأمين الإجباري عن المرض، ضريبة التكوين المهني. وصافي الأجير.',
        'h1': 'تكلفة المشغّل وتحملاته',
        'lede': 'أدخل أجرًا إجماليًا: سترى ما يدفعه المشغّل فعلًا، وما يذهب إلى الضمان الاجتماعي من الطرفين، وما يصل إلى حساب الأجير.',
        'form': {'gross': 'الأجر الإجمالي الشهري (درهم)', 'dep': 'الأشخاص المتكفل بهم من طرف الأجير'},
        'fine': 'أجير في القطاع الخاص منخرط في الضمان الاجتماعي، قواعد 2027، دون CIMR أو تأمين تكميلي. تقدير للإعلام فقط وليس استشارة ضريبية أو اجتماعية.',
        'res': {'k': 'التكلفة الإجمالية للمشغّل', 'perYear': 'في السنة', 'gross': 'الأجر الإجمالي', 'social': 'الخدمات الاجتماعية (8,98٪، سقف 6.000 درهم)', 'family': 'التعويضات العائلية (6,40٪)', 'amo': 'التأمين عن المرض، حصة المشغّل (4,11٪)', 'tfp': 'ضريبة التكوين المهني (1,60٪)', 'charges': 'مجموع تحملات المشغّل', 'cost': 'التكلفة الإجمالية للمشغّل', 'net': 'صافي الأجير', 'per100a': 'من كل 100 درهم يصرفها المشغّل، يتقاضى الأجير', 'per100b': 'درهم صافيًا.', 'calc': 'تفاصيل صافي الأجير'},
        'how_h': 'كيف تُحسب التكلفة',
        'how': ['الخدمات الاجتماعية: 8,98٪ من الأجر الإجمالي، في حدود 6.000 درهم شهريًا (538,80 درهم كحد أقصى).', 'التعويضات العائلية: 6,40٪ من الأجر الإجمالي دون سقف، يؤديها المشغّل وحده.', 'التأمين الإجباري عن المرض: 4,11٪ من الأجر الإجمالي دون سقف (2,26٪ أساسية و1,85٪ مساهمة تضامنية).', 'ضريبة التكوين المهني: 1,60٪ من الأجر الإجمالي دون سقف.', 'التكلفة الإجمالية = الأجر الإجمالي + تحملات المشغّل. أما الأجير فيؤدي 4,48٪ للضمان الاجتماعي (في حدود السقف) و2,26٪ للتأمين عن المرض والضريبة على الدخل.'],
        'rates_h': 'نسب الاشتراكات في 2027',
        'rates_head': ['الاشتراك', 'المشغّل', 'الأجير', 'الأساس'],
        'rates': [['الخدمات الاجتماعية (قصيرة وطويلة الأمد وفقدان الشغل)', '8,98٪', '4,48٪', 'سقف 6.000 درهم'], ['التعويضات العائلية', '6,40٪', '—', 'كامل الأجر'], ['التأمين الإجباري عن المرض', '4,11٪', '2,26٪', 'كامل الأجر'], ['ضريبة التكوين المهني', '1,60٪', '—', 'كامل الأجر'], ['المجموع', '21,09٪', '6,74٪', '']],
        'ex_h': 'أمثلة: كم يكلّف الأجير فعلًا',
        'ex_head': ['الأجر الإجمالي', 'تحملات المشغّل', 'التكلفة الإجمالية', 'صافي الأجير', 'الصافي / التكلفة'],
        'faq': [
            ['هل تحملات المشغّل دائمًا 21,09٪؟', 'لا. نسبة 21,09٪ تطبق إلى غاية 6.000 درهم إجمالي. فوق ذلك يتوقف الجزء المسقّف (8,98٪) عن الارتفاع: عند {g30} إجمالي لا تمثل التحملات سوى {r30} من الأجر.'],
            ['لماذا لا يتقاضى الأجير سوى {p8} درهم من كل 100 درهم؟', 'عند 8.000 درهم إجمالي، يدفع المشغّل {c8} في المجموع. ويتقاضى الأجير {n8} صافيًا: الباقي يذهب إلى الاشتراكات (من الطرفين) والضريبة على الدخل.'],
            ['هل يشمل الحساب CIMR والتأمين التكميلي؟', 'لا. التقاعد التكميلي (CIMR) والتأمين الصحي التكميلي يختلفان من مقاولة لأخرى، ويضافان إلى التكلفة المعروضة هنا.'],
            ['هل تؤدي بعض المقاولات نسبة أقل للتأمين عن المرض؟', 'المقاولات التي كانت تتوفر على تغطية صحية قبل تعميم التأمين الإجباري قد تخضع لنظام خاص. تحقق من وضعيتك لدى الضمان الاجتماعي.'],
        ],
        'src': ['نسب اشتراكات الصندوق الوطني للضمان الاجتماعي (النظام العام، التأمين الإجباري عن المرض، ضريبة التكوين المهني)، مقارنة بعدة جداول أجور لسنة 2026، دون تغيير في 2027. تم التحقق في 27 نونبر 2026.', 'قانون المالية رقم 50-25 لسنة 2026 والمدونة العامة للضرائب، المادتان 59 و73 (لصافي الأجير).'],
        'src_h': 'المصادر وتاريخ التحقق',
    },
}

PAGES['raise'] = {
    'path': '/tools/raise/',
    'fr': {
        'title': 'Augmentation de salaire au Maroc : combien en net ? (2027) | MITHQAL',
        'desc': 'Ton augmentation brute n’arrive pas entière sur ton compte. Calcule le gain net mensuel et annuel d’une augmentation en % ou en DH, avec CNSS, AMO et IR 2027 (loi de finances 2027).',
        'h1': 'Augmentation : combien en net ?',
        'lede': 'Entre ton brut actuel et l’augmentation proposée. Tu vois ce qui arrive vraiment chaque mois, la part qui part en cotisations et en impôt, et combien demander pour gagner 1 000 DH net de plus.',
        'form': {'gross': 'Salaire brut mensuel actuel (DH)', 'mode': 'Augmentation en', 'pct': '%', 'dh': 'DH brut', 'val': 'Montant de l’augmentation', 'dep': 'Personnes à charge'},
        'fine': 'Salarié du secteur privé affilié à la CNSS, règles 2027, sans prime ni mutuelle. Estimation informative, ce n’est pas un conseil fiscal.',
        'res': {'k': 'Gain net par mois', 'perYear': 'par an', 'before': 'Avant', 'after': 'Après', 'gross': 'Brut mensuel', 'net': 'Net mensuel', 'gGain': 'Hausse brute', 'nGain': 'Hausse nette', 'kept': 'Part que tu gardes', 'ask1': 'Pour gagner 1 000 DH net de plus par mois, il faut environ', 'ask2': 'DH brut de plus.', 'trap': 'Attention : en passant au-dessus de 6 500 DH brut, tes frais professionnels passent de 35 % à 25 %. Une petite augmentation autour de ce seuil rapporte très peu, et peut même faire baisser ton net.', 'neg': 'Ton net baisse avec cette augmentation : demande un peu plus pour dépasser le seuil.'},
        'how_h': 'Pourquoi tu ne gardes pas toute l’augmentation',
        'how': ['La CNSS prend 4,48 % tant que ton brut reste sous 6 000 DH. Au-dessus, elle ne bouge plus.', 'L’AMO prend 2,26 % de chaque dirham, sans plafond.', 'L’IR s’applique à ton taux marginal : chaque dirham en plus est taxé à la tranche la plus haute que tu atteins (jusqu’à 37 %).', 'Les frais professionnels sont de 45 % du brut, plafonnés à 35 000 DH par an (loi de finances 2027). Au-delà d’environ 6 480 DH brut par mois, le plafond est atteint : chaque dirham en plus entre alors en entier dans la base de l’IR (qui reste à 0 % jusqu’à environ 8 380 DH brut). Il n’y a plus de seuil où une hausse de brut fait baisser le net.'],
        'ex_h': 'Exemples d’augmentations en 2027',
        'ex_head': ['Brut avant', 'Brut après', 'Hausse brute', 'Hausse nette', 'Gardé'],
        'faq': [
            ['Une augmentation peut-elle faire baisser mon net ?', 'Plus depuis janvier 2027. En 2026, passer de 6 500 à 6 510 DH brut faisait tomber le net de {t6500} à {t6510}, parce que l’abattement passait de 35 % à 25 %. Avec la loi de finances 2027, l’abattement est de 45 % pour tous, plafonné à 35 000 DH par an : le net monte toujours avec le brut.'],
            ['Quelle part de mon augmentation je garde en général ?', 'En 2027 : autour de 93 % pour un petit salaire, environ 92 % à 8 000 DH, près de 80 % à 10 000 DH, et un peu plus de 60 % au-dessus de 15 000 DH brut.'],
            ['Comment négocier en net ?', 'Donne le net que tu veux à ton employeur, puis convertis-le en brut avec le calculateur « le net que je veux ». C’est le brut qui figure sur le contrat.'],
        ],
        'src': ['Loi de finances n° 60-26 pour 2027 (Bulletin officiel n° 7568 bis du 11 décembre 2026) et Code général des impôts, art. 59 (frais professionnels) et 73 (barème de l’IR).', 'Taux de cotisation salariale CNSS et AMO, inchangés en 2027. Vérifiés le 27 novembre 2026.'],
        'src_h': 'Sources et date de vérification',
    },
    'en': {
        'title': 'Pay rise in Morocco: how much net? (2027) | MITHQAL',
        'desc': 'Your gross raise doesn’t reach your account in full. Work out the monthly and yearly net gain of a raise in % or MAD, with 2027 CNSS, AMO and income tax (2027 Finance Law).',
        'h1': 'Pay rise: how much net?',
        'lede': 'Enter your current gross pay and the raise on offer. See what really reaches you each month, the share taken by contributions and tax, and how much to ask for to get 1,000 MAD more net.',
        'form': {'gross': 'Current monthly gross salary (MAD)', 'mode': 'Raise in', 'pct': '%', 'dh': 'MAD gross', 'val': 'Raise amount', 'dep': 'Dependants'},
        'fine': 'Private-sector employee registered with the CNSS, 2027 rules, no bonuses or top-up cover. An estimate for information, not tax advice.',
        'res': {'k': 'Net gain per month', 'perYear': 'per year', 'before': 'Before', 'after': 'After', 'gross': 'Monthly gross', 'net': 'Monthly net', 'gGain': 'Gross increase', 'nGain': 'Net increase', 'kept': 'Share you keep', 'ask1': 'To get 1,000 MAD more net a month, you need about', 'ask2': 'MAD more gross.', 'trap': 'Careful: above 6,500 MAD gross, the professional expenses allowance drops from 35% to 25%. A small raise around this threshold brings very little, and can even lower your net pay.', 'neg': 'Your net pay goes down with this raise: ask for a bit more to clear the threshold.'},
        'how_h': 'Why you don’t keep the whole raise',
        'how': ['CNSS takes 4.48% while your gross stays under 6,000 MAD. Above that, it stops growing.', 'AMO takes 2.26% of every dirham, with no cap.', 'Income tax applies at your marginal rate: each extra dirham is taxed at the highest bracket you reach (up to 37%).', 'Professional expenses are 45% of gross, capped at 35,000 MAD a year (2027 Finance Law). Above about 6,480 MAD gross a month the cap is reached, so each extra dirham goes in full into the income tax base (tax stays at 0% up to about 8,380 MAD gross). There is no longer a point where a higher gross lowers your net.'],
        'ex_h': 'Examples of raises in 2027',
        'ex_head': ['Gross before', 'Gross after', 'Gross increase', 'Net increase', 'Kept'],
        'faq': [
            ['Can a raise lower my net pay?', 'Not since January 2027. In 2026, going from 6,500 to 6,510 MAD gross cut net pay from {t6500} to {t6510}, because the allowance dropped from 35% to 25%. Under the 2027 Finance Law the allowance is 45% for everyone, capped at 35,000 MAD a year: net pay always rises with gross.'],
            ['How much of a raise do I usually keep?', 'In 2027: around 93% on a low salary, about 92% at 8,000 MAD, close to 80% at 10,000 MAD, and just over 60% above 15,000 MAD gross.'],
            ['How do I negotiate in net terms?', 'Decide the net you want, then convert it to gross with the calculator’s “the net I want” mode. The gross is what goes in the contract.'],
        ],
        'src': ['Finance Law no. 60-26 for 2027 (Official Bulletin no. 7568 bis, 11 December 2026) and General Tax Code, art. 59 (professional expenses) and 73 (income tax brackets).', 'Employee CNSS and AMO rates, unchanged in 2027. Checked on 27 November 2026.'],
        'src_h': 'Sources and date checked',
    },
    'ar': {
        'title': 'الزيادة في الأجر بالمغرب: كم تبقى صافيًا؟ (2027) | MITHQAL',
        'desc': 'زيادتك الإجمالية لا تصل كاملة إلى حسابك. احسب الربح الصافي الشهري والسنوي لزيادة بالنسبة المئوية أو بالدرهم، مع الضمان الاجتماعي والتأمين عن المرض والضريبة 2027 (قانون المالية 2027).',
        'h1': 'الزيادة في الأجر: كم تبقى صافيًا؟',
        'lede': 'أدخل أجرك الإجمالي الحالي والزيادة المقترحة. سترى ما يصلك فعلًا كل شهر، والحصة التي تذهب للاشتراكات والضريبة، وكم تطلب لتربح 1.000 درهم صافية إضافية.',
        'form': {'gross': 'الأجر الإجمالي الشهري الحالي (درهم)', 'mode': 'الزيادة بـ', 'pct': '٪', 'dh': 'درهم إجمالي', 'val': 'قيمة الزيادة', 'dep': 'الأشخاص المتكفل بهم'},
        'fine': 'أجير في القطاع الخاص منخرط في الضمان الاجتماعي، قواعد 2027، دون منح أو تأمين تكميلي. تقدير للإعلام فقط وليس استشارة ضريبية.',
        'res': {'k': 'الربح الصافي في الشهر', 'perYear': 'في السنة', 'before': 'قبل', 'after': 'بعد', 'gross': 'الإجمالي الشهري', 'net': 'الصافي الشهري', 'gGain': 'الزيادة الإجمالية', 'nGain': 'الزيادة الصافية', 'kept': 'الحصة التي تبقى لك', 'ask1': 'لتربح 1.000 درهم صافية إضافية في الشهر، تحتاج تقريبًا إلى', 'ask2': 'درهم إجمالي إضافي.', 'trap': 'انتبه: عند تجاوز 6.500 درهم إجمالي، ينخفض خصم المصاريف المهنية من 35٪ إلى 25٪. زيادة صغيرة حول هذه العتبة لا تضيف إلا القليل، وقد تخفض صافيك.', 'neg': 'صافيك ينخفض مع هذه الزيادة: اطلب أكثر قليلًا لتجاوز العتبة.'},
        'how_h': 'لماذا لا تحتفظ بالزيادة كاملة',
        'how': ['يقتطع الضمان الاجتماعي 4,48٪ ما دام أجرك الإجمالي أقل من 6.000 درهم. فوق ذلك لا يرتفع.', 'يقتطع التأمين عن المرض 2,26٪ من كل درهم دون سقف.', 'تطبق الضريبة على الدخل بسعرك الهامشي: كل درهم إضافي يخضع لأعلى شريحة تبلغها (حتى 37٪).', 'المصاريف المهنية 45٪ من الإجمالي، في حدود 35.000 درهم في السنة (قانون المالية 2027). فوق حوالي 6.480 درهم إجمالي في الشهر يُبلغ السقف، فيدخل كل درهم إضافي كاملًا في أساس الضريبة (التي تبقى 0٪ إلى حوالي 8.380 درهم إجمالي). لم تعد هناك نقطة يخفض فيها ارتفاع الإجمالي صافيك.'],
        'ex_h': 'أمثلة لزيادات في 2027',
        'ex_head': ['الإجمالي قبل', 'الإجمالي بعد', 'الزيادة الإجمالية', 'الزيادة الصافية', 'ما يبقى'],
        'faq': [
            ['هل يمكن أن تخفض الزيادة صافيّ؟', 'لم يعد ذلك ممكنًا منذ يناير 2027. في 2026، كان الانتقال من 6.500 إلى 6.510 درهم إجمالي يخفض الصافي من {t6500} إلى {t6510}، لأن الخصم كان ينزل من 35٪ إلى 25٪. مع قانون المالية 2027، أصبح الخصم 45٪ للجميع في حدود 35.000 درهم في السنة: الصافي يرتفع دائمًا مع الإجمالي.'],
            ['كم أحتفظ عادة من الزيادة؟', 'في 2027: حوالي 93٪ للأجور الصغيرة، ونحو 92٪ عند 8.000 درهم، وقرابة 80٪ عند 10.000 درهم، وأكثر بقليل من 60٪ فوق 15.000 درهم إجمالي.'],
            ['كيف أفاوض بالصافي؟', 'حدد الصافي الذي تريده، ثم حوّله إلى إجمالي باستعمال وضع «الصافي الذي أريده» في الحاسبة. الإجمالي هو ما يُكتب في العقد.'],
        ],
        'src': ['قانون المالية رقم 60.26 للسنة المالية 2027 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026) والمدونة العامة للضرائب، المادة 59 (المصاريف المهنية) والمادة 73 (جدول الضريبة على الدخل).', 'نسب اشتراكات الأجير في الضمان الاجتماعي والتأمين عن المرض، دون تغيير في 2027. تم التحقق في 27 نونبر 2026.'],
        'src_h': 'المصادر وتاريخ التحقق',
    },
}

PAGES['smig'] = {
    'path': '/smig-2026/',
    'fr': {
        'title': 'SMIG 2027 au Maroc : 17,92 DH/h, {m} brut, {n} net | MITHQAL',
        'desc': 'SMIG 2027 au Maroc : toujours 17,92 DH de l’heure, soit {m} brut et {n} net par mois, aucun nouveau décret n’étant paru au 1er janvier 2027. SMAG 97,44 DH par jour. Calcul du net et historique.',
        'h1': 'SMIG 2027 au Maroc : brut, net et historique',
        'lede': 'En janvier 2027, le salaire minimum dans l’industrie, le commerce et les services reste à 17,92 DH de l’heure, le montant fixé en janvier 2026. Voici ce que ça donne sur une fiche de paie.',
        'cards': [['17,92 DH', 'de l’heure depuis le 1er janvier 2026 (SMIG)'], ['{m}', 'brut par mois, sur la base de 191 heures'], ['{n}', 'net par mois après CNSS et AMO, sans IR'], ['97,44 DH', 'par jour dans l’agriculture depuis le 1er avril 2026 (SMAG)']],
        'net_h': 'Du SMIG brut au SMIG net',
        'net_rows': [['SMIG brut mensuel (17,92 × 191 h)', '{m}'], ['CNSS (4,48 %)', '− {cnss}'], ['AMO (2,26 %)', '− {amo}'], ['Impôt sur le revenu', '0,00 DH'], ['SMIG net mensuel', '{n}']],
        'net_note': 'Au SMIG, le revenu imposable reste sous la tranche exonérée de 60 000 DH par an : il n’y a pas d’IR. L’employeur paie en plus {emp} de charges patronales, soit un coût total de {cost} par mois.',
        'hist_h': 'Historique du SMIG et du SMAG',
        'hist_head': ['Année', 'SMIG horaire', 'SMIG mensuel (191 h)', 'SMAG journalier'],
        'hist_note': 'En 2022 et 2023, les hausses ont pris effet en septembre. En 2025 et 2026, le SMIG a augmenté en janvier et le SMAG en avril. Les montants de 2026 restent en vigueur en janvier 2027.',
        'links_h': 'Ce qui dépend aussi du SMIG',
        'links': [['La prime de panier exonérée vaut 2 × SMIG horaire, soit {panier} par jour travaillé.', '/tools/salary-calculator/', 'Calculer avec une prime de panier'], ['L’indemnité pour perte d’emploi (IPE) de la CNSS est plafonnée au SMIG.', '/tools/severance-job-loss/', 'Calculer l’IPE'], ['Y aura-t-il une hausse en 2027, et que faire si tu es payé en dessous ?', '/blog/smig-2027-hausse/', 'Lire l’analyse']],
        'faq': [
            ['Le SMIG est-il soumis à l’impôt sur le revenu ?', 'Non. Un salaire au SMIG reste sous la tranche exonérée du barème (60 000 DH de revenu imposable par an depuis janvier 2027). Seules la CNSS et l’AMO sont retenues.'],
            ['Pourquoi 191 heures par mois ?', 'La durée légale est de 2 288 heures par an dans les activités non agricoles (44 heures par semaine). Les fiches de paie utilisent couramment 191 heures par mois. Avec 2 288 / 12 = 190,67 heures, le SMIG mensuel serait de 3 416,75 DH.'],
            ['Le SMIG augmente-t-il en 2027 ?', 'Pas à ce jour. Au 1er janvier 2027, aucun décret n’a fixé de nouveau montant, à notre connaissance. Celui de 2026 reste en vigueur tant qu’un nouveau décret n’est pas publié.'],
        ],
        'src': ['Décret n° 2.25.983 (BO n° 7469 du 29 décembre 2025) : SMIG à 17,92 DH par heure au 1er janvier 2026, SMAG à 97,44 DH par jour au 1er avril 2026.', 'Décrets n° 2.19.422, 2.22.606, 2.23.799 et 2.24.1122 pour les montants antérieurs.', 'Code du travail (loi 65-99), art. 356 à 361.', 'Loi de finances n° 60-26 pour 2027 : tranche exonérée d’IR portée à 60 000 DH. Vérifié le 1er janvier 2027.'],
        'src_h': 'Sources et date de vérification',
    },
    'en': {
        'title': 'Morocco minimum wage 2027 (SMIG): 17.92 MAD/h, {m} gross, {n} net | MITHQAL',
        'desc': 'Morocco’s 2027 minimum wage (SMIG): still 17.92 MAD an hour, or {m} gross and {n} net a month, with no new decree as of 1 January 2027. Agricultural minimum (SMAG) 97.44 MAD a day. Net pay and history.',
        'h1': 'Minimum wage 2027 in Morocco: gross, net and history',
        'lede': 'In January 2027, the minimum wage in industry, trade and services stays at 17.92 MAD an hour, the amount set in January 2026. Here’s what that means on a payslip.',
        'cards': [['17.92 MAD', 'an hour since 1 January 2026 (SMIG)'], ['{m}', 'gross a month, based on 191 hours'], ['{n}', 'net a month after CNSS and AMO, no income tax'], ['97.44 MAD', 'a day in agriculture since 1 April 2026 (SMAG)']],
        'net_h': 'From gross to net minimum wage',
        'net_rows': [['Monthly gross SMIG (17.92 × 191 h)', '{m}'], ['CNSS (4.48%)', '− {cnss}'], ['AMO (2.26%)', '− {amo}'], ['Income tax', '0.00 MAD'], ['Monthly net SMIG', '{n}']],
        'net_note': 'At the minimum wage, taxable income stays below the 60,000 MAD exempt band, so there’s no income tax. The employer also pays {emp} in employer contributions, a total cost of {cost} a month.',
        'hist_h': 'SMIG and SMAG history',
        'hist_head': ['Year', 'Hourly SMIG', 'Monthly SMIG (191 h)', 'Daily SMAG'],
        'hist_note': 'In 2022 and 2023, increases took effect in September. In 2025 and 2026, the SMIG rose in January and the SMAG in April. The 2026 amounts remain in force in January 2027.',
        'links_h': 'What else depends on the SMIG',
        'links': [['The tax-free meal allowance is worth 2 × the hourly SMIG, or {panier} per day worked.', '/tools/salary-calculator/', 'Calculate with a meal allowance'], ['The CNSS job-loss allowance (IPE) is capped at the SMIG.', '/tools/severance-job-loss/', 'Calculate the IPE']],
        'faq': [
            ['Is the minimum wage subject to income tax?', 'No. A minimum-wage salary stays below the exempt band (60,000 MAD of taxable income a year since January 2027). Only CNSS and AMO are deducted.'],
            ['Why 191 hours a month?', 'The legal working time is 2,288 hours a year outside agriculture (44 hours a week). Payslips commonly use 191 hours a month. With 2,288 / 12 = 190.67 hours, the monthly SMIG would be 3,416.75 MAD.'],
            ['Is the minimum wage going up in 2027?', 'Not so far. As of 1 January 2027, to our knowledge, no decree has set a new amount. The 2026 amount stays in force until a new decree is published.'],
        ],
        'src': ['Decree no. 2.25.983 (Official Bulletin no. 7469, 29 December 2025): SMIG 17.92 MAD an hour from 1 January 2026, SMAG 97.44 MAD a day from 1 April 2026.', 'Decrees no. 2.19.422, 2.22.606, 2.23.799 and 2.24.1122 for earlier amounts.', 'Labour Code (law 65-99), art. 356 to 361.', 'Finance Law no. 60-26 for 2027: income-tax exempt band raised to 60,000 MAD. Checked on 1 January 2027.'],
        'src_h': 'Sources and date checked',
    },
    'ar': {
        'title': 'السميك 2027 بالمغرب، الحد الأدنى للأجور: 17,92 درهم للساعة، {m} إجمالي، {n} صافي | MITHQAL',
        'desc': 'السميك 2027 في المغرب: يبقى في 17,92 درهم للساعة، أي {m} إجمالي و{n} صافي في الشهر، إذ لم يصدر أي مرسوم جديد إلى غاية فاتح يناير 2027. الحد الأدنى الفلاحي SMAG 97,44 درهم لليوم. الصافي والتطور.',
        'h1': 'الحد الأدنى للأجور (السميك) 2027 بالمغرب: الإجمالي والصافي والتطور',
        'lede': 'في يناير 2027، يبقى الحد الأدنى للأجر في الصناعة والتجارة والخدمات 17,92 درهم للساعة، وهو المبلغ المحدد في يناير 2026. إليك ما يعنيه ذلك في ورقة الأجر.',
        'cards': [['17,92 درهم', 'للساعة منذ فاتح يناير 2026 (SMIG)'], ['{m}', 'إجمالي في الشهر على أساس 191 ساعة'], ['{n}', 'صافي في الشهر بعد الضمان الاجتماعي والتأمين عن المرض، دون ضريبة'], ['97,44 درهم', 'لليوم في الفلاحة منذ فاتح أبريل 2026 (SMAG)']],
        'net_h': 'من الحد الأدنى الإجمالي إلى الصافي',
        'net_rows': [['الحد الأدنى الإجمالي الشهري (17,92 × 191 ساعة)', '{m}'], ['الضمان الاجتماعي (4,48٪)', '− {cnss}'], ['التأمين عن المرض (2,26٪)', '− {amo}'], ['الضريبة على الدخل', '0,00 درهم'], ['الحد الأدنى الصافي الشهري', '{n}']],
        'net_note': 'عند الحد الأدنى، يبقى الدخل الخاضع للضريبة تحت الشريحة المعفاة (60.000 درهم سنويًا)، فلا ضريبة على الدخل. ويؤدي المشغّل إضافة إلى ذلك {emp} من التحملات، أي تكلفة إجمالية قدرها {cost} في الشهر.',
        'hist_h': 'تطور الحد الأدنى للأجور SMIG وSMAG',
        'hist_head': ['السنة', 'SMIG للساعة', 'SMIG الشهري (191 ساعة)', 'SMAG لليوم'],
        'hist_note': 'في 2022 و2023 دخلت الزيادات حيز التنفيذ في شتنبر. وفي 2025 و2026 ارتفع SMIG في يناير وSMAG في أبريل. وتبقى مبالغ 2026 سارية في يناير 2027.',
        'links_h': 'ما يرتبط أيضًا بالحد الأدنى للأجور',
        'links': [['منحة السلة المعفاة تساوي ضعف SMIG للساعة، أي {panier} عن كل يوم عمل.', '/tools/salary-calculator/', 'احسب مع منحة السلة'], ['التعويض عن فقدان الشغل من الضمان الاجتماعي محدود في سقف الحد الأدنى للأجور.', '/tools/severance-job-loss/', 'احسب التعويض عن فقدان الشغل'], ['هل هناك زيادة في 2027، وماذا تفعل إذا كان أجرك أقل؟', '/blog/smig-2027-hausse/', 'اقرأ التحليل']],
        'faq': [
            ['هل يخضع الحد الأدنى للأجور للضريبة على الدخل؟', 'لا. يبقى أجر الحد الأدنى تحت الشريحة المعفاة (60.000 درهم من الدخل الخاضع للضريبة سنويًا منذ يناير 2027). لا يُقتطع سوى الضمان الاجتماعي والتأمين عن المرض.'],
            ['لماذا 191 ساعة في الشهر؟', 'المدة القانونية للشغل هي 2.288 ساعة في السنة خارج الفلاحة (44 ساعة في الأسبوع). وتعتمد أوراق الأداء عادة 191 ساعة في الشهر. ومع 2.288 / 12 = 190,67 ساعة، يصبح الحد الأدنى الشهري 3.416,75 درهم.'],
            ['هل يرتفع السميك في 2027؟', 'ليس إلى حد الآن. إلى غاية فاتح يناير 2027، لم يحدد أي مرسوم مبلغًا جديدًا حسب علمنا. يبقى مبلغ 2026 ساريًا إلى أن يصدر مرسوم جديد.'],
        ],
        'src': ['المرسوم رقم 2.25.983 (الجريدة الرسمية عدد 7469 بتاريخ 29 دجنبر 2025): SMIG بـ 17,92 درهم للساعة ابتداء من فاتح يناير 2026، وSMAG بـ 97,44 درهم لليوم ابتداء من فاتح أبريل 2026.', 'المراسيم رقم 2.19.422 و2.22.606 و2.23.799 و2.24.1122 للمبالغ السابقة.', 'مدونة الشغل (القانون 65-99)، المواد من 356 إلى 361.', 'قانون المالية رقم 60.26 لسنة 2027: رفع الشريحة المعفاة من الضريبة على الدخل إلى 60.000 درهم. تم التحقق في فاتح يناير 2027.'],
        'src_h': 'المصادر وتاريخ التحقق',
    },
}

PAGES['beta'] = {
    'path': '/beta/',
    'fr': {
        'title': 'Tester les applications MITHQAL avant leur sortie | MITHQAL',
        'desc': 'MITHQAL Salary et MITHQAL Budget sont en test sur Google Play. Rejoins la liste des testeurs : c’est gratuit, sans compte, sur Android.',
        'h1': 'Essaie les apps avant tout le monde',
        'lede': 'MITHQAL Salary et MITHQAL Budget sont en test fermé sur Google Play. Pour les installer, il suffit d’être sur la liste des testeurs. C’est gratuit.',
        'steps_h': 'Comment ça marche',
        'steps': [['Envoie ton adresse Gmail', 'C’est l’adresse de ton compte Google Play sur Android. Un seul message suffit pour les deux applications.'], ['Reçois le lien d’installation', 'Dès que ton adresse est ajoutée à la liste, tu reçois par mail le lien Google Play pour installer.'], ['Garde l’app au moins 14 jours', 'Google demande aux testeurs de garder l’application installée 14 jours avant la sortie publique. Si quelque chose cloche, réponds simplement au mail.']],
        'btn': 'Envoyer mon adresse Gmail',
        'mail_subject': 'Bêta MITHQAL',
        'mail_body': 'Salam,\n\nJe veux tester les applications MITHQAL.\nMon adresse Gmail (compte Google Play) : \nApplications qui m’intéressent : {apps}\n\nMerci !',
        'why_h': 'Pourquoi un test fermé ?',
        'why': 'Google oblige chaque nouvelle application à passer par un test avec au moins 12 testeurs pendant 14 jours avant d’être publiée pour tout le monde. Chaque testeur rapproche la sortie publique.',
        'know_h': 'Bon à savoir',
        'know': ['Android uniquement pour l’instant.', 'Aucune application ne demande de compte : tes chiffres restent sur ton téléphone.', 'Ton adresse sert seulement à t’ajouter à la liste des testeurs.'],
        'apps_h': 'Les deux applications',
        'apps': {'salary': ('MITHQAL Salary', 'Ton salaire, ligne par ligne.'), 'budget': ('MITHQAL Budget', 'Ton argent, sans connexion.')},
        'web': 'Tu préfères ne rien installer ? Les calculateurs marchent dans ton navigateur.',
        'webBtn': 'Ouvrir le calculateur de salaire',
    },
    'en': {
        'title': 'Try the MITHQAL apps before launch | MITHQAL',
        'desc': 'MITHQAL Salary and MITHQAL Budget are in testing on Google Play. Join the tester list: free, no account, on Android.',
        'h1': 'Try the apps before everyone else',
        'lede': 'MITHQAL Salary and MITHQAL Budget are in closed testing on Google Play. To install them, you just need to be on the tester list. It’s free.',
        'steps_h': 'How it works',
        'steps': [['Send your Gmail address', 'It’s the address of your Google Play account on Android. One message covers both apps.'], ['Get the install link', 'As soon as your address is on the list, you get the Google Play link by email.'], ['Keep the app for at least 14 days', 'Google asks testers to keep the app installed for 14 days before the public release. If something’s off, just reply to the email.']],
        'btn': 'Send my Gmail address',
        'mail_subject': 'MITHQAL beta',
        'mail_body': 'Hi,\n\nI’d like to test the MITHQAL apps.\nMy Gmail address (Google Play account): \nApps I’m interested in: {apps}\n\nThanks!',
        'why_h': 'Why a closed test?',
        'why': 'Google requires every new app to go through a test with at least 12 testers for 14 days before it can be released to everyone. Every tester brings the public launch closer.',
        'know_h': 'Good to know',
        'know': ['Android only for now.', 'None of the apps asks for an account: your figures stay on your phone.', 'Your address is only used to add you to the tester list.'],
        'apps_h': 'The two apps',
        'apps': {'salary': ('MITHQAL Salary', 'Your pay, line by line.'), 'budget': ('MITHQAL Budget', 'Your money, offline.')},
        'web': 'Rather not install anything? The calculators work in your browser.',
        'webBtn': 'Open the salary calculator',
    },
    'ar': {
        'title': 'جرّب تطبيقات MITHQAL قبل إطلاقها | MITHQAL',
        'desc': 'تطبيقا MITHQAL Salary وMITHQAL Budget في مرحلة الاختبار على Google Play. انضم إلى لائحة المختبرين: مجانًا، دون حساب، على أندرويد.',
        'h1': 'جرّب التطبيقات قبل الجميع',
        'lede': 'تطبيقا MITHQAL Salary وMITHQAL Budget في مرحلة اختبار مغلق على Google Play. لتثبيتهما يكفي أن تكون في لائحة المختبرين. الأمر مجاني.',
        'steps_h': 'كيف يتم ذلك',
        'steps': [['أرسل عنوان Gmail الخاص بك', 'هو عنوان حسابك في Google Play على أندرويد. رسالة واحدة تكفي للتطبيقين معًا.'], ['توصل برابط التثبيت', 'بمجرد إضافة عنوانك إلى اللائحة، تتوصل عبر البريد برابط Google Play للتثبيت.'], ['احتفظ بالتطبيق 14 يومًا على الأقل', 'تطلب Google من المختبرين الاحتفاظ بالتطبيق مثبتًا 14 يومًا قبل الإطلاق العام. إذا لاحظت خللًا، رُدّ فقط على الرسالة.']],
        'btn': 'أرسل عنوان Gmail',
        'mail_subject': 'تجربة MITHQAL',
        'mail_body': 'السلام عليكم،\n\nأريد تجربة تطبيقات MITHQAL.\nعنوان Gmail الخاص بي (حساب Google Play): \nالتطبيقات التي تهمني: {apps}\n\nشكرًا!',
        'why_h': 'لماذا اختبار مغلق؟',
        'why': 'تفرض Google على كل تطبيق جديد المرور باختبار يضم 12 مختبرًا على الأقل لمدة 14 يومًا قبل نشره للجميع. كل مختبر يقرّب موعد الإطلاق العام.',
        'know_h': 'معلومات مفيدة',
        'know': ['أندرويد فقط حاليًا.', 'لا يطلب أي تطبيق إنشاء حساب: أرقامك تبقى على هاتفك.', 'يُستعمل عنوانك فقط لإضافتك إلى لائحة المختبرين.'],
        'apps_h': 'التطبيقان',
        'apps': {'salary': ('MITHQAL Salary', 'راتبك، سطرًا بسطر.'), 'budget': ('MITHQAL Budget', 'مالك، دون حاجة إلى اتصال.')},
        'web': 'تفضّل عدم تثبيت أي شيء؟ الحاسبات تعمل في متصفحك.',
        'webBtn': 'افتح حاسبة الراتب',
    },
}

# ---------------------------------------------------------------- pass 2 (27/11/2026 evening): payslip checker, PWA, result visual
TOOLS.insert(1, ('payslip', '/tools/payslip-check/', '✓'))
TOOL_TXT['fr']['payslip'] = ('Vérifier ma fiche de paie', 'CNSS, AMO, IR et net : chaque ligne contrôlée.')
TOOL_TXT['en']['payslip'] = ('Check my payslip', 'CNSS, AMO, income tax and net pay, line by line.')
TOOL_TXT['ar']['payslip'] = ('تحقق من ورقة أجرك', 'الضمان الاجتماعي والتأمين عن المرض والضريبة والصافي، سطرًا بسطر.')
# home loan simulator (content lot 4, 15/12/2026)
TOOLS.append(('loan', '/home-loan/', '⌂'))
TOOL_TXT['fr']['loan'] = ('Simulateur de crédit immobilier', 'Mensualité, capacité d’emprunt, frais d’achat et aide au logement.')
TOOL_TXT['en']['loan'] = ('Home loan calculator', 'Monthly payment, borrowing capacity, buying costs and housing aid.')
TOOL_TXT['ar']['loan'] = ('محاكي القرض العقاري', 'القسط الشهري وقدرة الاقتراض ومصاريف الشراء ودعم السكن.')
# vehicle tax (vignette) and tax on rental income (content lot 6, 15/12/2026)
TOOLS.append(('vtax', '/vehicle-tax/', '◈'))
TOOL_TXT['fr']['vtax'] = ('Vignette 2027', 'Tarif selon les chevaux et le carburant, pénalités de retard.')
TOOL_TXT['en']['vtax'] = ('Vehicle tax (vignette) 2027', 'Rate by horsepower and fuel, late penalties.')
TOOL_TXT['ar']['vtax'] = ('لافينييت 2027', 'التعريفة حسب القوة الجبائية والوقود، وغرامات التأخير.')
TOOLS.append(('rtax', '/rental-income-tax/', '⌂'))
TOOL_TXT['fr']['rtax'] = ('Impôt sur les loyers', 'IR sur tes revenus fonciers, avec ton salaire, en 2027 et 2026.')
TOOL_TXT['en']['rtax'] = ('Tax on rental income', 'Income tax on your rent, with your salary, in 2027 and 2026.')
TOOL_TXT['ar']['rtax'] = ('الضريبة على الكراء', 'الضريبة على دخولك العقارية مع راتبك، في 2027 و2026.')
# tax on the sale of a property and VAT calculator (content lot 7, 15/12/2026)
TOOLS.append(('ptax', '/property-sale-tax/', '⌂'))
TOOL_TXT['fr']['ptax'] = ('Impôt sur la vente d’un bien', 'Profit foncier : 20 % du profit ou 3 % du prix, exonérations.')
TOOL_TXT['en']['ptax'] = ('Tax on selling a property', 'Property gain: 20% of the gain or 3% of the price, exemptions.')
TOOL_TXT['ar']['ptax'] = ('الضريبة على بيع عقار', 'الربح العقاري: 20٪ من الربح أو 3٪ من الثمن، والإعفاءات.')
TOOLS.append(('vatc', '/vat-calculator/', '%'))
TOOL_TXT['fr']['vatc'] = ('Calcul de la TVA', 'HT en TTC et TTC en HT, à 20 % et 10 %.')
TOOL_TXT['en']['vatc'] = ('VAT calculator', 'Before tax to tax-inclusive and back, at 20% and 10%.')
TOOL_TXT['ar']['vatc'] = ('حساب الضريبة على القيمة المضافة', 'من دون ضريبة إلى مع الضريبة والعكس، بسعر 20٪ و10٪.')

WHERE = {
    'fr': {'title': 'Sur 100 DH payés par ton employeur', 'net': 'Pour toi (net)', 'cnss': 'CNSS', 'ir': 'Impôt (IR)', 'amo': 'AMO', 'emp': 'Charges patronales', 'aria': 'Répartition de 100 DH de coût employeur'},
    'en': {'title': 'Out of every 100 MAD your employer pays', 'net': 'For you (net)', 'cnss': 'CNSS', 'ir': 'Income tax', 'amo': 'AMO', 'emp': 'Employer contributions', 'aria': 'Split of 100 MAD of employer cost'},
    'ar': {'title': 'من كل 100 درهم يدفعها مشغّلك', 'net': 'لك (صافي)', 'cnss': 'الضمان الاجتماعي', 'ir': 'الضريبة على الدخل', 'amo': 'التأمين عن المرض', 'emp': 'تحملات المشغّل', 'aria': 'توزيع 100 درهم من تكلفة المشغّل'},
}

PWA = {
    'fr': {'name': 'MITHQAL : salaire net et calculateurs Maroc', 'short': 'MITHQAL', 'desc': 'Salaire net, coût employeur, augmentation, SMIG : les calculateurs MITHQAL, même hors connexion.',
           'btn': 'Installer MITHQAL sur mon téléphone', 'lede': 'Gratuit, sans compte, marche hors connexion. En attendant la sortie des apps sur Google Play.',
           'ios': 'Sur iPhone : touche le bouton Partager de Safari, puis « Sur l’écran d’accueil ».', 'done': 'MITHQAL est installé.', 'offline': 'Hors connexion : tu vois la dernière version enregistrée.'},
    'en': {'name': 'MITHQAL: net salary and calculators for Morocco', 'short': 'MITHQAL', 'desc': 'Net salary, employer cost, pay rise, minimum wage: the MITHQAL calculators, even offline.',
           'btn': 'Install MITHQAL on my phone', 'lede': 'Free, no account, works offline. Until the apps launch on Google Play.',
           'ios': 'On iPhone: tap Safari’s Share button, then “Add to Home Screen”.', 'done': 'MITHQAL is installed.', 'offline': 'Offline: you’re seeing the last saved version.'},
    'ar': {'name': 'MITHQAL: الراتب الصافي وحاسبات المغرب', 'short': 'MITHQAL', 'desc': 'الراتب الصافي، تكلفة المشغّل، الزيادة، الحد الأدنى للأجور: حاسبات MITHQAL حتى دون اتصال.',
           'btn': 'ثبّت MITHQAL على هاتفي', 'lede': 'مجاني، دون حساب، ويعمل دون اتصال. في انتظار إطلاق التطبيقات على Google Play.',
           'ios': 'على iPhone: اضغط زر المشاركة في Safari، ثم «إضافة إلى الشاشة الرئيسية».', 'done': 'تم تثبيت MITHQAL.', 'offline': 'دون اتصال: تشاهد آخر نسخة محفوظة.'},
}

PAGES['payslip'] = {
    'path': '/tools/payslip-check/',
    'fr': {
        'title': 'Vérifier sa fiche de paie au Maroc : CNSS, AMO, IR 2027 | MITHQAL',
        'desc': 'Recopie les lignes de ta fiche de paie : MITHQAL recalcule la CNSS, l’AMO, l’IR et le net selon les règles 2027 (ou 2026 pour une ancienne fiche), et te montre chaque écart avec sa cause probable. Gratuit, rien n’est envoyé.',
        'h1': 'Ta fiche de paie est-elle juste ?',
        'lede': 'Recopie quelques lignes de ton bulletin. On recalcule chaque retenue avec les règles 2027 (ou 2026 pour une paie de 2026) et on te dit ligne par ligne si c’est bon, et sinon pourquoi.',
        'f': {'base': 'Ce qui est sur ta fiche', 'gross': 'Salaire brut imposable (DH)', 'dep': 'Personnes à charge déclarées', 'year': 'Année de la fiche de paie', 'lines': 'Les retenues de ta fiche', 'cnss': 'Retenue CNSS (DH)', 'amo': 'Retenue AMO (DH)', 'ir': 'Impôt sur le revenu retenu (DH)', 'net': 'Net à payer (DH)', 'opt': 'Si ta fiche en a (facultatif)', 'cimr': 'Retraite complémentaire CIMR retenue (DH)', 'mut': 'Mutuelle retenue (DH)', 'exempt': 'Indemnités exonérées versées : transport, panier… (DH)', 'example': 'Remplir avec un exemple', 'empty': 'Laisse vide une ligne que tu ne veux pas vérifier.'},
        'r': {'ok': 'Correct', 'off': 'À vérifier', 'exp': 'attendu', 'got': 'sur ta fiche', 'diff': 'écart', 'allOk': 'Ta fiche de paie est cohérente avec les règles de l’année choisie.', 'some': 'ligne(s) à vérifier avec ton service paie.', 'none': 'Entre ton brut imposable et au moins une retenue pour lancer la vérification.', 'print': 'Imprimer ou enregistrer en PDF',
              'why': {'cnss_hi': 'La retenue CNSS ne peut pas dépasser 268,80 DH : 4,48 % plafonné à 6 000 DH de salaire.', 'cnss_lo': 'Retenue plus basse que prévu : un mois incomplet, une absence ou un brut déclaré plus bas peuvent l’expliquer.', 'amo': 'L’AMO est de 2,26 % de tout le brut, sans plafond. Vérifie que le brut utilisé est le même.', 'ir_hi': 'IR plus élevé que prévu : vérifie que tes personnes à charge sont bien déclarées à ton employeur (58,33 DH d’impôt en moins par mois et par personne en 2027, 50 DH en 2026).', 'ir_lo': 'IR plus bas que prévu : ton employeur déduit peut-être une retraite, une mutuelle ou un intérêt de prêt logement que tu n’as pas saisi.', 'net': 'Le net inclut aussi les avances, prêts, oppositions ou indemnités exonérées. Si l’écart correspond à l’un d’eux, c’est normal.'},
              'tol': 'Tolérance : 1 DH sur la CNSS et l’AMO, 3 DH sur l’IR et le net (arrondis mensuels).'},
        'h_read': 'Comment lire ta fiche de paie',
        'read': [['Salaire brut imposable', 'Ton salaire de base plus les primes imposables (ancienneté, rendement, heures supplémentaires). C’est la base de l’AMO et de l’IR.'], ['CNSS', '4,48 % du brut, mais calculée sur 6 000 DH au maximum. La retenue ne dépasse donc jamais 268,80 DH.'], ['AMO', '2,26 % de tout le brut, sans plafond.'], ['Frais professionnels', 'Un abattement de 45 %, plafonné à 35 000 DH par an, qui réduit la base de l’IR (en 2026 : 35 %, ou 25 % au-delà de 6 500 DH brut par mois). Il n’apparaît pas toujours sur la fiche.'], ['IR', 'Calculé sur le salaire net imposable avec le barème progressif, moins 58,33 DH par mois et par personne à charge en 2027 (50 DH en 2026), 6 au plus.'], ['Net à payer', 'Le brut moins les retenues, plus les indemnités exonérées, moins les avances et autres retenues.']],
        'h_err': 'Les erreurs les plus fréquentes',
        'err': ['Personnes à charge non déclarées à l’employeur : l’IR est trop élevé.', 'CNSS calculée sur tout le salaire au lieu du plafond de 6 000 DH.', 'Prime de panier ou de transport au-dessus du plafond traitée comme exonérée.', 'Ancien barème de l’IR encore utilisé après une loi de finances.'],
        'faq': [['Mes données sont-elles envoyées ?', 'Non. Le calcul se fait dans ton navigateur. Rien n’est enregistré ni envoyé.'], ['La vérification vaut-elle pour les fonctionnaires ?', 'Non. Elle suit les règles des salariés du privé affiliés à la CNSS.'], ['Que faire si une ligne est fausse ?', 'Imprime ou enregistre le rapport en PDF et montre-le à ton service paie. Le calcul est une estimation informative, pas un avis juridique.']],
        'src': ['Loi de finances n° 60-26 pour 2027 (Bulletin officiel n° 7568 bis du 11 décembre 2026), loi de finances n° 50-25 pour 2026 et Code général des impôts, art. 59 et 73.', 'Taux de cotisation salariale CNSS (4,48 %, plafond 6 000 DH) et AMO (2,26 %). Vérifiés le 27 novembre 2026.'],
        'src_h': 'Sources et date de vérification',
    },
    'en': {
        'title': 'Check your payslip in Morocco: CNSS, AMO, 2027 income tax | MITHQAL',
        'desc': 'Copy a few lines from your payslip: MITHQAL recalculates CNSS, AMO, income tax and net pay under the 2027 rules (or 2026 for an older payslip), and shows each gap with its likely cause. Free, nothing is sent.',
        'h1': 'Is your payslip right?',
        'lede': 'Copy a few lines from your payslip. We recalculate each deduction under the 2027 rules (or 2026 for 2026 pay) and tell you, line by line, whether it’s right and if not, why.',
        'f': {'base': 'What’s on your payslip', 'gross': 'Taxable gross salary (MAD)', 'dep': 'Dependants declared', 'year': 'Year of the payslip', 'lines': 'The deductions on your payslip', 'cnss': 'CNSS deduction (MAD)', 'amo': 'AMO deduction (MAD)', 'ir': 'Income tax withheld (MAD)', 'net': 'Net pay (MAD)', 'opt': 'If your payslip has them (optional)', 'cimr': 'CIMR supplementary pension deducted (MAD)', 'mut': 'Top-up health insurance deducted (MAD)', 'exempt': 'Tax-free allowances paid: transport, meals… (MAD)', 'example': 'Fill in an example', 'empty': 'Leave a line empty if you don’t want to check it.'},
        'r': {'ok': 'Correct', 'off': 'Check this', 'exp': 'expected', 'got': 'on your payslip', 'diff': 'gap', 'allOk': 'Your payslip is consistent with the rules of the year selected.', 'some': 'line(s) to check with your payroll team.', 'none': 'Enter your taxable gross and at least one deduction to run the check.', 'print': 'Print or save as PDF',
              'why': {'cnss_hi': 'The CNSS deduction can’t exceed 268.80 MAD: 4.48% capped at 6,000 MAD of salary.', 'cnss_lo': 'Lower than expected: a partial month, an absence or a lower declared gross can explain it.', 'amo': 'AMO is 2.26% of the full gross, with no cap. Check the same gross was used.', 'ir_hi': 'Income tax higher than expected: check your dependants are declared to your employer (58.33 MAD less tax a month per person in 2027, 50 MAD in 2026).', 'ir_lo': 'Income tax lower than expected: your employer may deduct a pension, health insurance or home-loan interest you didn’t enter.', 'net': 'Net pay also includes advances, loans, garnishments or tax-free allowances. If the gap matches one of them, it’s normal.'},
              'tol': 'Tolerance: 1 MAD on CNSS and AMO, 3 MAD on income tax and net pay (monthly rounding).'},
        'h_read': 'How to read your payslip',
        'read': [['Taxable gross salary', 'Your base salary plus taxable bonuses (seniority, performance, overtime). It’s the base for AMO and income tax.'], ['CNSS', '4.48% of gross pay, calculated on 6,000 MAD at most. So the deduction never exceeds 268.80 MAD.'], ['AMO', '2.26% of the full gross, with no cap.'], ['Professional expenses', 'A 45% allowance, capped at 35,000 MAD a year, that reduces the income tax base (in 2026: 35%, or 25% above 6,500 MAD gross a month). It doesn’t always appear on the payslip.'], ['Income tax', 'Calculated on net taxable salary using the progressive brackets, minus 58.33 MAD a month per dependant in 2027 (50 MAD in 2026), up to 6.'], ['Net pay', 'Gross minus deductions, plus tax-free allowances, minus advances and other deductions.']],
        'h_err': 'The most common mistakes',
        'err': ['Dependants not declared to the employer: income tax is too high.', 'CNSS calculated on the whole salary instead of the 6,000 MAD cap.', 'Meal or transport allowance above the cap treated as tax-free.', 'An old income tax scale still in use after a finance law.'],
        'faq': [['Is my data sent anywhere?', 'No. The calculation runs in your browser. Nothing is saved or sent.'], ['Does the check apply to civil servants?', 'No. It follows the rules for private-sector employees registered with the CNSS.'], ['What if a line is wrong?', 'Print or save the report as a PDF and show it to your payroll team. The calculation is an estimate for information, not legal advice.']],
        'src': ['Finance Law no. 60-26 for 2027 (Official Bulletin no. 7568 bis, 11 December 2026), Finance Law no. 50-25 for 2026 and General Tax Code, art. 59 and 73.', 'Employee CNSS rate (4.48%, capped at 6,000 MAD) and AMO rate (2.26%). Checked on 27 November 2026.'],
        'src_h': 'Sources and date checked',
    },
    'ar': {
        'title': 'تحقق من ورقة أجرك في المغرب: الضمان الاجتماعي، التأمين عن المرض، الضريبة 2027 | MITHQAL',
        'desc': 'انقل بعض أسطر ورقة أجرك: يعيد MITHQAL حساب الضمان الاجتماعي والتأمين عن المرض والضريبة والصافي وفق قواعد 2027 (أو 2026 لورقة قديمة)، ويُظهر كل فرق مع سببه المحتمل. مجاني، ولا يُرسل أي شيء.',
        'h1': 'هل ورقة أجرك صحيحة؟',
        'lede': 'انقل بعض أسطر ورقة أجرك. نعيد حساب كل اقتطاع وفق قواعد 2027 (أو 2026 لأجر سنة 2026) ونخبرك سطرًا بسطر إن كان صحيحًا، وإن لم يكن فلماذا.',
        'f': {'base': 'ما يوجد في ورقة أجرك', 'gross': 'الأجر الإجمالي الخاضع للضريبة (درهم)', 'dep': 'الأشخاص المتكفل بهم المصرّح بهم', 'year': 'سنة ورقة الأجر', 'lines': 'الاقتطاعات في ورقة أجرك', 'cnss': 'اقتطاع الضمان الاجتماعي (درهم)', 'amo': 'اقتطاع التأمين عن المرض (درهم)', 'ir': 'الضريبة على الدخل المقتطعة (درهم)', 'net': 'الصافي المؤدى (درهم)', 'opt': 'إن وُجدت في ورقتك (اختياري)', 'cimr': 'اقتطاع التقاعد التكميلي CIMR (درهم)', 'mut': 'اقتطاع التأمين التكميلي (درهم)', 'exempt': 'التعويضات المعفاة المدفوعة: النقل، السلة… (درهم)', 'example': 'املأ بمثال', 'empty': 'اترك السطر فارغًا إذا لم ترد التحقق منه.'},
        'r': {'ok': 'صحيح', 'off': 'يجب التحقق', 'exp': 'المتوقع', 'got': 'في ورقتك', 'diff': 'الفرق', 'allOk': 'ورقة أجرك متوافقة مع قواعد السنة المختارة.', 'some': 'سطر (أسطر) يجب التحقق منها مع مصلحة الأجور.', 'none': 'أدخل أجرك الإجمالي الخاضع للضريبة واقتطاعًا واحدًا على الأقل لبدء التحقق.', 'print': 'طباعة أو حفظ بصيغة PDF',
              'why': {'cnss_hi': 'لا يمكن أن يتجاوز اقتطاع الضمان الاجتماعي 268,80 درهم: 4,48٪ في حدود 6.000 درهم من الأجر.', 'cnss_lo': 'أقل من المتوقع: قد يفسره شهر غير كامل أو غياب أو أجر مصرح به أقل.', 'amo': 'التأمين عن المرض 2,26٪ من كامل الأجر الإجمالي دون سقف. تحقق من أن نفس الأجر الإجمالي استُعمل.', 'ir_hi': 'الضريبة أعلى من المتوقع: تحقق من التصريح بالأشخاص المتكفل بهم لدى مشغّلك (58,33 درهم أقل من الضريبة شهريًا عن كل شخص في 2027، و50 درهم في 2026).', 'ir_lo': 'الضريبة أقل من المتوقع: قد يخصم مشغّلك تقاعدًا أو تأمينًا تكميليًا أو فوائد قرض سكني لم تُدخلها.', 'net': 'يشمل الصافي أيضًا التسبيقات والقروض والحجوزات أو التعويضات المعفاة. إذا طابق الفرق أحدها فهذا عادي.'},
              'tol': 'هامش التسامح: درهم واحد للضمان الاجتماعي والتأمين عن المرض، و3 دراهم للضريبة والصافي (تقريب شهري).'},
        'h_read': 'كيف تقرأ ورقة أجرك',
        'read': [['الأجر الإجمالي الخاضع للضريبة', 'أجرك الأساسي مع المنح الخاضعة للضريبة (الأقدمية، المردودية، الساعات الإضافية). وهو أساس التأمين عن المرض والضريبة.'], ['الضمان الاجتماعي', '4,48٪ من الأجر الإجمالي، تُحسب على 6.000 درهم كحد أقصى. لذا لا يتجاوز الاقتطاع 268,80 درهم.'], ['التأمين عن المرض', '2,26٪ من كامل الأجر الإجمالي دون سقف.'], ['المصاريف المهنية', 'خصم بنسبة 45٪ في حدود 35.000 درهم في السنة يخفض أساس الضريبة (في 2026: 35٪، أو 25٪ فوق 6.500 درهم إجمالي شهريًا). لا يظهر دائمًا في الورقة.'], ['الضريبة على الدخل', 'تُحسب على الأجر الصافي الخاضع للضريبة وفق الجدول التصاعدي، ناقص 58,33 درهم شهريًا عن كل شخص متكفل به في 2027 (50 درهم في 2026)، 6 كحد أقصى.'], ['الصافي المؤدى', 'الأجر الإجمالي ناقص الاقتطاعات، زائد التعويضات المعفاة، ناقص التسبيقات والاقتطاعات الأخرى.']],
        'h_err': 'الأخطاء الأكثر شيوعًا',
        'err': ['عدم التصريح بالأشخاص المتكفل بهم لدى المشغّل: الضريبة مرتفعة أكثر من اللازم.', 'حساب الضمان الاجتماعي على كامل الأجر بدل سقف 6.000 درهم.', 'منحة السلة أو النقل فوق السقف معاملة كمعفاة.', 'استعمال جدول ضريبي قديم بعد صدور قانون مالية جديد.'],
        'faq': [['هل تُرسل معطياتي إلى أي جهة؟', 'لا. يتم الحساب في متصفحك. لا يُحفظ أي شيء ولا يُرسل.'], ['هل يصلح التحقق للموظفين العموميين؟', 'لا. يتبع قواعد أجراء القطاع الخاص المنخرطين في الضمان الاجتماعي.'], ['ماذا أفعل إذا كان سطر خاطئًا؟', 'اطبع التقرير أو احفظه بصيغة PDF واعرضه على مصلحة الأجور. الحساب تقدير للإعلام وليس رأيًا قانونيًا.']],
        'src': ['قانون المالية رقم 60.26 للسنة المالية 2027 (الجريدة الرسمية عدد 7568 مكرر بتاريخ 11 دجنبر 2026)، وقانون المالية رقم 50-25 لسنة 2026 والمدونة العامة للضرائب، المادتان 59 و73.', 'نسبة اشتراك الأجير في الضمان الاجتماعي (4,48٪، سقف 6.000 درهم) والتأمين عن المرض (2,26٪). تم التحقق في 27 نونبر 2026.'],
        'src_h': 'المصادر وتاريخ التحقق',
    },
}

# ---------------------------------------------------------------- pass 3: home "payslip" section
SLIP = {
    'fr': {'h2': 'Tout se calcule ici, sans rien installer', 'lede': 'Les mêmes règles que les applications, sources à l’appui. Ce que tu tapes ne quitte pas ton téléphone.',
           'title': 'Ton salaire, ligne par ligne', 'for': 'Pour un brut de', 'per': 'DH par mois', 'tap': 'Touche une ligne pour le détail complet.',
           'lines': {'net': 'Salaire net en 2027', 'y2027': 'En 2026, avant la loi de finances 2027', 'employer': 'Ce que paie ton employeur', 'raise': 'Si tu obtiens +10 %', 'smig': 'SMIG net 2027'},
           'raiseSuffix': 'net', 'feat': 'Ta fiche de paie est-elle juste ?', 'featText': 'Recopie tes retenues : chaque ligne est vérifiée avec les règles 2027, et chaque écart est expliqué.',
           'featBtn': 'Vérifier ma fiche de paie', 'prev': [['CNSS', '268,80', 'ok', 'Correct'], ['AMO', '180,80', 'ok', 'Correct'], ['IR', '+50,00', 'off', 'À vérifier']],
           'other': 'Autres situations'},
    'en': {'h2': 'Everything works right here, nothing to install', 'lede': 'Same rules as the apps, with sources. What you type never leaves your phone.',
           'title': 'Your pay, line by line', 'for': 'For a gross of', 'per': 'MAD a month', 'tap': 'Tap a line for the full breakdown.',
           'lines': {'net': 'Net salary in 2027', 'y2027': 'In 2026, before the 2027 Finance Law', 'employer': 'What your employer pays', 'raise': 'If you get +10%', 'smig': 'Net minimum wage 2027'},
           'raiseSuffix': 'net', 'feat': 'Is your payslip right?', 'featText': 'Copy your deductions: each line is checked against the 2027 rules, and every gap is explained.',
           'featBtn': 'Check my payslip', 'prev': [['CNSS', '268.80', 'ok', 'Correct'], ['AMO', '180.80', 'ok', 'Correct'], ['Tax', '+50.00', 'off', 'Check this']],
           'other': 'Other situations'},
    'ar': {'h2': 'كل شيء يُحسب هنا، دون تثبيت أي شيء', 'lede': 'نفس قواعد التطبيقات، مع المصادر. ما تكتبه لا يغادر هاتفك.',
           'title': 'راتبك، سطرًا بسطر', 'for': 'لأجر إجمالي قدره', 'per': 'درهم في الشهر', 'tap': 'اضغط على سطر للاطلاع على التفاصيل الكاملة.',
           'lines': {'net': 'الراتب الصافي في 2027', 'y2027': 'في 2026، قبل قانون المالية 2027', 'employer': 'ما يدفعه مشغّلك', 'raise': 'إذا حصلت على +10٪', 'smig': 'الحد الأدنى الصافي 2027'},
           'raiseSuffix': 'صافي', 'feat': 'هل ورقة أجرك صحيحة؟', 'featText': 'انقل اقتطاعاتك: يُتحقق من كل سطر وفق قواعد 2027، ويُشرح كل فرق.',
           'featBtn': 'تحقق من ورقة أجري', 'prev': [['الضمان', '268,80', 'ok', 'صحيح'], ['التأمين', '180,80', 'ok', 'صحيح'], ['الضريبة', '‎+50,00', 'off', 'يجب التحقق']],
           'other': 'حالات أخرى'},
}

# lot 8 (21/12/2026): tools for accounting firms (hub page)
TOOLS.append(('firm', '/accounting-firm/', '▤'))
TOOL_TXT['fr']['firm'] = ('Espace cabinet comptable', 'Échéancier 2027, pénalités, IS, résultat fiscal, amortissements, plan comptable.')
TOOL_TXT['en']['firm'] = ('Accounting firm tools', '2027 calendar, penalties, corporate tax, depreciation, chart of accounts.')
TOOL_TXT['ar']['firm'] = ('فضاء مكاتب المحاسبة', 'آجال 2027 والغرامات والنتيجة الجبائية والاهتلاكات والمخطط المحاسبي.')
