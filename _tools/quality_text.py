# -*- coding: utf-8 -*-
"""Texts of _tools/quality.py. {placeholders} are filled with computed numbers."""

GUIDES_NAV = {'fr': 'Guides', 'en': 'Guides', 'ar': 'أدلة'}
MONTHS = {
    'fr': ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'],
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    'ar': ['يناير', 'فبراير', 'مارس', 'أبريل', 'ماي', 'يونيو', 'يوليوز', 'غشت', 'شتنبر', 'أكتوبر', 'نونبر', 'دجنبر'],
}
BYLINE = {
    'fr': {'who': 'MITHQAL, conçu à Tanger par un analyste financier', 'upd': 'Mis à jour le {d}', 'method': 'Notre méthode'},
    'en': {'who': 'MITHQAL, built in Tangier by a financial analyst', 'upd': 'Updated {d}', 'method': 'Our method'},
    'ar': {'who': 'MITHQAL، من تصميم محلل مالي في طنجة', 'upd': 'آخر تحديث: {d}', 'method': 'منهجيتنا'},
}

NET = {
    'fr': {
        'h1': 'Salaire brut en net au Maroc\u00a0: le tableau 2026 et 2027',
        'lede': 'Ce que touche chaque mois un salarié du privé, de 4.000 à 30.000 DH brut : le net 2026, le net 2027, chaque retenue, le coût pour l’employeur et l’effet des personnes à charge.',
        'h1c': ['Brut mensuel', 'Net 2026', 'Net 2027', 'Gain / mois'],
        'read_h': 'Ce que le tableau montre',
        'read': [
            'Plus le salaire monte, plus la part retenue augmente : {e4} du brut à 4.000 DH, {e10} à 10.000 DH, {e30} à 30.000 DH. C’est l’impôt sur le revenu (IR) qui fait la différence, pas la CNSS.',
            'La CNSS s’arrête à 6.000 DH de salaire : au-dessus, tu paies toujours 268,80 DH par mois. L’AMO (2,26 %) n’a pas de plafond.',
            'La loi de finances 2027 ne change rien à 4.000 et 5.000 DH, où l’IR est déjà nul. Dans ce tableau, le gain atteint son maximum, {cap} par mois, à partir de 12.000 DH.',
            'Attention au seuil de 6.500 DH brut. En 2026, 6.500 DH donnent {t1} net, mais 6.510 DH n’en donnent que {t2}, soit {td} de moins. Au-dessus du seuil, la déduction pour frais professionnels passe de 35 % à 25 %. Avant d’accepter une petite augmentation autour de ce montant, calcule ton net.'],
        'det_h': 'Le détail des retenues en 2026',
        'det': 'Montants mensuels en DH, sans personne à charge. La dernière colonne est ce que l’employeur dépense en tout, cotisations patronales comprises.',
        'h2c': ['Brut', 'CNSS', 'AMO', 'IR', 'Part retenue', 'Coût employeur'],
        'how_h': 'Le calcul pas à pas, avec 8.000 DH brut',
        'how': [
            'CNSS : 4,48 % de 6.000 DH (le plafond), soit {cnss} DH. AMO : 2,26 % de 8.000 DH, soit {amo} DH.',
            'Frais professionnels : 25 % de 8.000 DH, soit {pro} DH. Ils ne sont pas retirés de ta paie, ils réduisent seulement la base de l’impôt.',
            'Revenu net imposable : 8.000 − {pro} − {cnss} − {amo} = {tax}.',
            'IR : ce montant tombe dans la tranche à 20 %. On calcule 20 % de {tax}, puis on déduit 833,33 DH : il reste {ir}.',
            'Net à payer : 8.000 − {cnss} − {amo} − {ir} = {n8}.'],
        'dep_h': 'Net 2027 avec des personnes à charge',
        'dep': 'En 2027, chaque personne à charge (conjoint ou enfant) réduit l’IR de 700 DH par an, soit 58,33 DH par mois, dans la limite de 6 personnes. En 2026, c’est 600 DH par an. La réduction ne sert que si tu paies de l’IR : c’est pour cela que les lignes du haut ne bougent pas. Montants en DH par mois.',
        'h3c': 'Brut / personnes à charge',
        'lim_h': 'Ce que le tableau ne compte pas',
        'lim': 'Les montants sont ceux d’un salarié du secteur privé avec un salaire de base seul. Les primes, l’ancienneté, les heures supplémentaires, les indemnités de transport ou de panier, la retraite complémentaire et la mutuelle changent le résultat. Si ta fiche de paie contient l’un de ces éléments, utilise le calculateur plutôt que le tableau.',
        'faq': [('Combien fait 10.000 DH brut en net au Maroc ?', '{n10} par mois en 2026 et {n10b} à partir de janvier 2027, pour un salarié du privé sans personne à charge.'),
                ('Combien coûte un salarié à 10.000 DH brut pour l’employeur ?', '{c10} par mois, avec la CNSS patronale, les allocations familiales, l’AMO et la taxe de formation professionnelle.'),
                ('Une petite augmentation peut-elle faire baisser mon net ?', 'Oui, autour de 6.500 DH brut en 2026. De 6.500 à 6.510 DH, le net recule de {td}, parce que la déduction pour frais professionnels passe de 35 % à 25 %.')],
    },
    'en': {
        'h1': 'Gross to net salary in Morocco: the 2026 and 2027 table',
        'lede': 'What a private-sector employee takes home each month, from MAD 4,000 to 30,000 gross: net pay in 2026 and 2027, every deduction, the cost to the employer and the effect of dependants.',
        'h1c': ['Monthly gross', 'Net 2026', 'Net 2027', 'Gain / month'],
        'read_h': 'What the table shows',
        'read': [
            'The higher the salary, the larger the share withheld: {e4} of gross at MAD 4,000, {e10} at MAD 10,000 and {e30} at MAD 30,000. Income tax makes the difference, not CNSS.',
            'CNSS stops at MAD 6,000 of salary: above that you always pay MAD 268.80 a month. AMO (2.26%) has no cap.',
            'The 2027 Finance Law changes nothing at MAD 4,000 and 5,000, where income tax is already zero. In this table the gain reaches its maximum, {cap} a month, from MAD 12,000.',
            'Watch the MAD 6,500 gross threshold. In 2026, MAD 6,500 gives {t1} net, but MAD 6,510 gives only {t2}, which is {td} less. Above the threshold, the deduction for professional expenses drops from 35% to 25%. Work out your net pay before accepting a small raise around this amount.'],
        'det_h': 'Deductions in detail for 2026',
        'det': 'Monthly amounts in MAD, no dependants. The last column is what the employer spends in total, including employer contributions.',
        'h2c': ['Gross', 'CNSS', 'AMO', 'Income tax', 'Share withheld', 'Employer cost'],
        'how_h': 'The calculation step by step, on MAD 8,000 gross',
        'how': [
            'CNSS: 4.48% of MAD 6,000 (the cap), or MAD {cnss}. AMO: 2.26% of MAD 8,000, or MAD {amo}.',
            'Professional expenses: 25% of MAD 8,000, or MAD {pro}. They are not taken from your pay, they only lower the tax base.',
            'Net taxable income: 8,000 − {pro} − {cnss} − {amo} = {tax}.',
            'Income tax: this amount falls in the 20% bracket. Take 20% of {tax}, then subtract MAD 833.33: {ir} is left.',
            'Net pay: 8,000 − {cnss} − {amo} − {ir} = {n8}.'],
        'dep_h': '2027 net pay with dependants',
        'dep': 'In 2027, each dependant (spouse or child) lowers income tax by MAD 700 a year, or MAD 58.33 a month, for up to 6 people. In 2026 it is MAD 600 a year. The reduction only helps if you pay income tax, which is why the top rows do not move. Amounts in MAD per month.',
        'h3c': 'Gross / dependants',
        'lim_h': 'What the table leaves out',
        'lim': 'The amounts are for a private-sector employee with a base salary only. Bonuses, seniority, overtime, transport or meal allowances, supplementary pension and private health cover all change the result. If your payslip has any of these, use the calculator instead of the table.',
        'faq': [('How much is MAD 10,000 gross in net pay in Morocco?', '{n10} a month in 2026 and {n10b} from January 2027, for a private-sector employee with no dependants.'),
                ('What does an employee on MAD 10,000 gross cost the employer?', '{c10} a month, including employer CNSS, family allowances, AMO and the vocational training tax.'),
                ('Can a small raise lower my net pay?', 'Yes, around MAD 6,500 gross in 2026. From MAD 6,500 to 6,510, net pay falls by {td}, because the deduction for professional expenses drops from 35% to 25%.')],
    },
    'ar': {
        'h1': 'الراتب الإجمالي والصافي في المغرب: جدول 2026 و2027',
        'lede': 'ما يتقاضاه الأجير في القطاع الخاص كل شهر، من 4.000 إلى 30.000 درهم إجمالي: الصافي في 2026 و2027، وكل اقتطاع، والتكلفة على المشغّل، وأثر الأشخاص المتكفل بهم.',
        'h1c': ['الإجمالي الشهري', 'الصافي 2026', 'الصافي 2027', 'الربح / الشهر'],
        'read_h': 'ماذا يبيّن الجدول؟',
        'read': [
            'كلما ارتفع الراتب ارتفعت حصة الاقتطاعات: {e4} من الإجمالي عند 4.000 درهم، و{e10} عند 10.000 درهم، و{e30} عند 30.000 درهم. الضريبة على الدخل هي التي تصنع الفرق، وليس الضمان الاجتماعي.',
            'اشتراك الضمان الاجتماعي يتوقف عند 6.000 درهم من الراتب: فوق ذلك تؤدي دائمًا 268,80 درهم في الشهر. أما التأمين الإجباري عن المرض (2,26٪) فلا سقف له.',
            'قانون المالية 2027 لا يغيّر شيئًا عند 4.000 و5.000 درهم، لأن الضريبة منعدمة أصلًا. وفي هذا الجدول يبلغ الربح حده الأقصى، {cap} في الشهر، ابتداء من 12.000 درهم.',
            'انتبه لعتبة 6.500 درهم إجمالي. في 2026، راتب 6.500 درهم يعطي {t1} صافية، بينما 6.510 دراهم لا تعطي إلا {t2}، أي أقل بـ {td}. فوق هذه العتبة ينخفض خصم المصاريف المهنية من 35٪ إلى 25٪. احسب صافيك قبل قبول زيادة صغيرة حول هذا المبلغ.'],
        'det_h': 'تفاصيل الاقتطاعات في 2026',
        'det': 'مبالغ شهرية بالدرهم، دون أشخاص متكفل بهم. العمود الأخير هو مجموع ما ينفقه المشغّل، بما فيه اشتراكاته.',
        'h2c': ['الإجمالي', 'الضمان الاجتماعي', 'التأمين عن المرض', 'الضريبة على الدخل', 'حصة الاقتطاع', 'تكلفة المشغّل'],
        'how_h': 'الحساب خطوة بخطوة لراتب 8.000 درهم إجمالي',
        'how': [
            'الضمان الاجتماعي: 4,48٪ من 6.000 درهم (السقف)، أي {cnss} درهم. التأمين عن المرض: 2,26٪ من 8.000 درهم، أي {amo} درهم.',
            'المصاريف المهنية: 25٪ من 8.000 درهم، أي {pro} درهم. لا تُقتطع من أجرك، بل تخفض فقط أساس الضريبة.',
            'الدخل الصافي الخاضع للضريبة: نطرح من 8.000 درهم المصاريف المهنية والضمان الاجتماعي والتأمين عن المرض، فيبقى {tax}.',
            'الضريبة على الدخل: يقع هذا المبلغ في شريحة 20٪. نحسب 20٪ من {tax} ثم نخصم 833,33 درهم، فتبقى {ir}.',
            'الصافي: نطرح من 8.000 درهم الضمان الاجتماعي والتأمين عن المرض والضريبة، فيبقى {n8}.'],
        'dep_h': 'الصافي في 2027 مع الأشخاص المتكفل بهم',
        'dep': 'في 2027، كل شخص متكفل به (الزوج أو الابن) يخفض الضريبة على الدخل بـ 700 درهم في السنة، أي 58,33 درهم في الشهر، في حدود 6 أشخاص. وفي 2026 المبلغ هو 600 درهم في السنة. لا يفيد هذا الخصم إلا من يؤدي الضريبة، ولهذا لا تتغير السطور الأولى. المبالغ بالدرهم في الشهر.',
        'h3c': 'الإجمالي / الأشخاص المتكفل بهم',
        'lim_h': 'ما لا يحتسبه الجدول',
        'lim': 'المبالغ تخص أجيرًا في القطاع الخاص براتب أساسي فقط. المنح والأقدمية والساعات الإضافية وتعويضات النقل أو القفة والتقاعد التكميلي والتأمين الصحي التكميلي تغيّر النتيجة. إذا كانت ورقة أجرك تتضمن أحد هذه العناصر، فاستعمل الحاسبة بدل الجدول.',
        'faq': [('كم يصبح راتب 10.000 درهم إجمالي صافيًا في المغرب؟', '{n10} في الشهر سنة 2026 و{n10b} ابتداء من يناير 2027، لأجير في القطاع الخاص دون أشخاص متكفل بهم.'),
                ('كم يكلف أجير براتب 10.000 درهم إجمالي المشغّل؟', '{c10} في الشهر، بما فيها اشتراك المشغّل في الضمان الاجتماعي والتعويضات العائلية والتأمين عن المرض ورسم التكوين المهني.'),
                ('هل يمكن لزيادة صغيرة أن تخفض صافي راتبي؟', 'نعم، حول 6.500 درهم إجمالي في 2026. من 6.500 إلى 6.510 دراهم ينقص الصافي بـ {td}، لأن خصم المصاريف المهنية ينخفض من 35٪ إلى 25٪.')],
    },
}

ABOUT = {
    'fr': [
        {'id': 'site', 'h': 'Ce que tu trouves ici', 'b': [
            'MITHQAL répond à des questions d’argent concrètes au Maroc : combien il te reste après les retenues, ce que coûte un crédit, ce que tu dois au fisc, ce que tu touches en quittant ton emploi.',
            ['[Des calculateurs gratuits](/tools/) pour le salaire, les heures supplémentaires, l’indemnité de licenciement ou la retraite CNSS.',
             '[Des guides et des analyses](/blog/) qui expliquent la règle, puis la montrent avec des chiffres.',
             '[Un espace pour les cabinets comptables](/accounting-firm/) : échéancier fiscal, pénalités, résultat fiscal, amortissements, plan comptable.']]},
        {'id': 'method', 'h': 'Comment nous calculons', 'b': [
            'Nous partons du texte officiel : Code général des impôts, lois de finances publiées au Bulletin officiel, Code du travail, règles de la CNSS. La règle est ensuite programmée une seule fois, puis utilisée par les calculateurs et par les tableaux des guides. Un même salaire donne donc le même net partout sur le site.',
            'Quand une règle change, par exemple avec la loi de finances 2027, nous gardons les deux années côte à côte pour que tu voies ce que cela change pour toi. Les sources et la date de vérification sont indiquées en bas des guides.']},
        {'id': 'limits', 'h': 'Les limites', 'b': [
            'Les résultats sont des estimations. Ta convention collective, ton contrat ou une situation particulière peuvent donner un autre montant. MITHQAL ne remplace ni un expert-comptable ni un avocat. Avant une décision importante, fais vérifier ton cas par un professionnel.']},
        {'id': 'errors', 'h': 'Tu as trouvé une erreur ?', 'b': [
            'Écris-nous à [contact@mithqal.ma](mailto:contact@mithqal.ma) avec l’adresse de la page et les montants que tu as saisis. Nous comparons avec le texte officiel et nous corrigeons la page si tu as raison.']},
        {'id': 'funding', 'h': 'Comment le site est financé', 'b': [
            'Les calculateurs et les guides sont gratuits et sans inscription. La publicité et un service payant destiné aux cabinets comptables servent à financer le site. Aucun annonceur n’intervient dans nos calculs ni dans nos textes.',
            'Les montants que tu saisis restent dans ton navigateur. Le détail est dans la [politique de confidentialité](/privacy/).']},
    ],
    'en': [
        {'id': 'site', 'h': 'What you will find here', 'b': [
            'MITHQAL answers practical money questions in Morocco: how much is left after deductions, what a loan costs, what you owe in tax, what you receive when you leave a job.',
            ['[Free calculators](/tools/) for salary, overtime, severance pay or the CNSS pension.',
             '[Guides and analyses](/blog/) that explain the rule, then show it with figures.',
             '[A section for accounting firms](/accounting-firm/): tax calendar, penalties, taxable result, depreciation, chart of accounts.']]},
        {'id': 'method', 'h': 'How we calculate', 'b': [
            'We start from the official text: the General Tax Code, finance laws published in the Official Bulletin, the Labour Code and CNSS rules. Each rule is then programmed once and used by both the calculators and the tables in the guides, so the same salary gives the same net pay everywhere on the site.',
            'When a rule changes, as with the 2027 Finance Law, we keep both years side by side so you can see what it changes for you. Sources and the date of the last check are given at the bottom of the guides.']},
        {'id': 'limits', 'h': 'The limits', 'b': [
            'Results are estimates. Your collective agreement, your contract or a special situation can give a different amount. MITHQAL does not replace an accountant or a lawyer. Before an important decision, have a professional check your case.']},
        {'id': 'errors', 'h': 'Found a mistake?', 'b': [
            'Write to [contact@mithqal.ma](mailto:contact@mithqal.ma) with the address of the page and the amounts you entered. We compare with the official text and correct the page if you are right.']},
        {'id': 'funding', 'h': 'How the site is funded', 'b': [
            'The calculators and guides are free, with no sign-up. Advertising and a paid service for accounting firms help fund the site. No advertiser has a say in our calculations or our texts.',
            'The amounts you enter stay in your browser. Details are in the [privacy policy](/privacy/).']},
    ],
    'ar': [
        {'id': 'site', 'h': 'ماذا تجد هنا؟', 'b': [
            'يجيب MITHQAL عن أسئلة مالية ملموسة في المغرب: كم يبقى لك بعد الاقتطاعات، وكم يكلف القرض، وكم تؤدي من الضرائب، وكم تتقاضى عند مغادرة عملك.',
            ['[حاسبات مجانية](/tools/) للراتب والساعات الإضافية والتعويض عن الفصل ومعاش الضمان الاجتماعي.',
             '[أدلة وتحليلات](/blog/) تشرح القاعدة ثم توضحها بالأرقام.',
             '[فضاء لمكاتب المحاسبة](/accounting-firm/): الرزنامة الضريبية، والغرامات، والنتيجة الضريبية، والاهتلاكات، والمخطط المحاسبي.']]},
        {'id': 'method', 'h': 'كيف نحسب؟', 'b': [
            'ننطلق من النص الرسمي: المدونة العامة للضرائب، وقوانين المالية المنشورة في الجريدة الرسمية، ومدونة الشغل، وقواعد الصندوق الوطني للضمان الاجتماعي. نبرمج كل قاعدة مرة واحدة، ثم تستعملها الحاسبات وجداول الأدلة معًا. لذلك يعطي الراتب نفسه الصافي نفسه في كل صفحات الموقع.',
            'عندما تتغير قاعدة، كما في قانون المالية 2027، نعرض السنتين جنبًا إلى جنب لترى ما الذي يتغير بالنسبة إليك. المصادر وتاريخ آخر تحقق مذكورة في أسفل الأدلة.']},
        {'id': 'limits', 'h': 'حدود النتائج', 'b': [
            'النتائج تقديرية. قد تعطي الاتفاقية الجماعية أو عقدك أو وضعية خاصة مبلغًا مختلفًا. لا يعوض MITHQAL خبيرًا محاسبًا ولا محاميًا. قبل أي قرار مهم، اعرض حالتك على مختص.']},
        {'id': 'errors', 'h': 'هل وجدت خطأ؟', 'b': [
            'راسلنا على [contact@mithqal.ma](mailto:contact@mithqal.ma) مع رابط الصفحة والمبالغ التي أدخلتها. نقارنها بالنص الرسمي ونصحح الصفحة إذا كنت على صواب.']},
        {'id': 'funding', 'h': 'كيف يُموَّل الموقع؟', 'b': [
            'الحاسبات والأدلة مجانية ودون تسجيل. تساهم الإعلانات وخدمة مؤدى عنها موجهة لمكاتب المحاسبة في تمويل الموقع. لا يتدخل أي معلن في حساباتنا ولا في نصوصنا.',
            'تبقى المبالغ التي تدخلها في متصفحك. التفاصيل في [سياسة الخصوصية](/privacy/).']},
    ],
}

_L = ['/tools/salary-calculator/', '/net-salary/', '/blog/loi-de-finances-2027-salaire-net/', '/income-tax-scale/', '/home-loan/', '/end-of-contract/', '/accounting-firm/', '/blog/']
ROOT_TXT = {
    'fr': {'h': 'Salaire, impôts et crédit au Maroc, chiffres à l’appui',
           'p': 'MITHQAL propose des calculateurs gratuits et des guides sourcés sur le salaire net, l’impôt sur le revenu, la CNSS, le crédit immobilier et la fiscalité au Maroc, avec les règles 2026 et la loi de finances 2027.',
           'links': list(zip(_L, ['Calculer un salaire net', 'Tableau brut en net 2026 et 2027', 'Loi de finances 2027 : ce que gagne chaque salaire', 'Barème de l’impôt sur le revenu', 'Simuler un crédit immobilier', 'Démission, licenciement, fin de CDD : ce que tu touches', 'Outils pour les cabinets comptables', 'Tous les guides'])),
           'about': 'À propos et méthode', 'contact': 'Contact', 'privacy': 'Confidentialité'},
    'en': {'h': 'Pay, tax and home loans in Morocco, with the numbers',
           'p': 'MITHQAL offers free calculators and sourced guides on net pay, income tax, CNSS, home loans and taxation in Morocco, with the 2026 rules and the 2027 Finance Law.',
           'links': list(zip(_L, ['Calculate net pay', 'Gross to net table 2026 and 2027', '2027 Finance Law: what each salary gains', 'Income tax scale', 'Simulate a home loan', 'Resignation, dismissal, end of contract: what you receive', 'Tools for accounting firms', 'All guides'])),
           'about': 'About and method', 'contact': 'Contact', 'privacy': 'Privacy'},
    'ar': {'h': 'الراتب والضرائب والقروض في المغرب بالأرقام',
           'p': 'يقدم MITHQAL حاسبات مجانية وأدلة موثقة بالمصادر حول الراتب الصافي والضريبة على الدخل والضمان الاجتماعي والقرض العقاري والجبايات في المغرب، بقواعد 2026 وقانون المالية 2027.',
           'links': list(zip(_L, ['احسب الراتب الصافي', 'جدول الإجمالي والصافي 2026 و2027', 'قانون المالية 2027: ماذا يربح كل راتب', 'جدول الضريبة على الدخل', 'محاكاة قرض عقاري', 'الاستقالة أو الفصل أو نهاية العقد: ماذا تتقاضى', 'أدوات لمكاتب المحاسبة', 'كل الأدلة'])),
           'about': 'من نحن ومنهجيتنا', 'contact': 'اتصل بنا', 'privacy': 'الخصوصية'},
}
