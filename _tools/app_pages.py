# -*- coding: utf-8 -*-
"""App pages v3 (16/12/2026): both pages share one layout (two phones in the hero, real screens in the same phone frame,
live teaser under the promise, beta in 3 steps, cross-sell card). v2: /{l}/salary/ and /{l}/budget/ rebuilt as short sales pages (promise, 3 benefits with
screenshots, trust band, FAQ, one final call to action). Replaces the whole <main> of the 6 pages; the <head>
(title, meta, JSON-LD) is kept. FAQ answers are kept word for word so they still match the FAQ JSON-LD.
Idempotent. Run, then grow.py (it re-inserts the install box after the hero), then fake_door.py and
og.py --missing (grow.py resets the PDF test button and share-image tags), then build_search.py:
    python3 _tools/app_pages.py
"""
import html
import json
import os
import re
from urllib.parse import quote

ROOT = os.path.join(os.path.dirname(__file__), '..')
E = lambda s: html.escape(s, quote=True)
CONTACT = 'contact@mithqal.ma'
LANGS = ('fr', 'en', 'ar')
MAIL = {
    'fr': ('Bêta MITHQAL', 'Salam,\n\nJe veux tester {app}.\nMon adresse Gmail (compte Google Play) : \n\nMerci !'),
    'en': ('MITHQAL beta', 'Hi,\n\nI’d like to test {app}.\nMy Gmail address (Google Play account): \n\nThanks!'),
    'ar': ('تجربة MITHQAL', 'السلام عليكم،\n\nأريد تجربة {app}.\nعنوان Gmail الخاص بي (حساب Google Play): \n\nشكرًا!'),
}
PRIV = {'salary': {'fr': '/salary/privacy/#fr', 'en': '/salary/privacy/#en', 'ar': '/salary/privacy/#ar'},
        'budget': {l: f'/{l}/budget/privacy/' for l in LANGS}}
NUM = re.compile(r'(\d)\.(\d{3})')

T = {
    'salary': {
        'fr': {
            'eyebrow': 'MITHQAL Salary · Android, en bêta', 'h1': 'Sache exactement ce qui arrive sur ton compte.',
            'lede': 'Ton net au dirham près, ta fiche de paie vérifiée ligne par ligne, et le vrai effet d’une augmentation, d’un départ ou de la retraite. Avec les règles marocaines 2027 (et 2026 pour comparer).',
            'cta1': ('Calculer mon salaire maintenant', '/fr/tools/salary-calculator/'), 'cta2': 'Rejoindre la bêta Android',
            'under': 'Gratuit · sans compte · tes chiffres restent sur ton téléphone',
            'ben': [
                (2, 'Ton net, au dirham près', 'Entre ton brut : l’app détaille CNSS, AMO, frais professionnels et IR, avec tes personnes à charge.',
                 ['10 000 DH brut = 9 346,35 DH net en 2027', '+442,71 DH par mois par rapport à 2026, avec la loi de finances 2027']),
                (8, 'Ta fiche de paie, enfin claire', 'Prends ta fiche en photo : l’app la lit sur ton téléphone, contrôle chaque ligne et t’explique ce qu’elle veut dire.',
                 ['La photo n’est jamais envoyée ni gardée', 'Vérifie que ton employeur te déclare bien à la CNSS']),
                (3, 'Chaque décision, chiffrée avant de la prendre', 'Avant de signer, vois ce qui change vraiment dans ta poche.',
                 ['Augmentation : +1 000 DH brut = +759,18 DH net', 'Départ : indemnités et chômage CNSS estimés', 'Retraite : ta pension CNSS à 60 ans', 'Heures sup : ce qu’il te reste vraiment']),
            ],
            'more': 'D’autres écrans', 'shots': [4, 5, 6, 7],
            'trust_h': 'Pensée pour toi, pas pour tes données',
            'trust': [('Sans compte', 'Pas d’inscription, pas de mot de passe.'), ('Sur ton téléphone', 'Tes montants ne quittent pas ton appareil.'),
                      ('Règles sourcées', 'Code des impôts, CNSS, lois de finances 2027 et 2026.'), ('Ta langue', 'Français, darija et anglais.')],
            'priv': 'Politique de confidentialité de l’app', 'faq_h': 'Questions fréquentes',
            'final_h': 'Prêt à vérifier ta prochaine fiche de paie ?', 'final_p': 'Essaie le calcul tout de suite sur le site, ou rejoins la bêta pour avoir l’app complète sur Android.',
        },
        'en': {
            'eyebrow': 'MITHQAL Salary · Android, in beta', 'h1': 'Know exactly what lands in your account.',
            'lede': 'Your net pay to the dirham, your payslip checked line by line, and the real effect of a raise, leaving a job or retiring. With Morocco’s 2027 rules (and 2026 for comparison).',
            'cta1': ('Calculate my salary now', '/en/tools/salary-calculator/'), 'cta2': 'Join the Android beta',
            'under': 'Free · no account · your numbers stay on your phone',
            'ben': [
                (2, 'Your net pay, to the dirham', 'Enter your gross pay: the app breaks down CNSS, AMO, professional expenses and income tax, with your dependants.',
                 ['MAD 10,000 gross = MAD 9,346.35 net in 2027', 'MAD 442.71 more a month than in 2026, with the 2027 Finance Law']),
                (8, 'Your payslip, finally clear', 'Take a photo of your payslip: the app reads it on your phone, checks every line and explains what it means.',
                 ['The photo is never sent or kept', 'Check that your employer declares you to the CNSS']),
                (3, 'Every decision, in numbers before you make it', 'Before you sign, see what really changes in your pocket.',
                 ['Raise: MAD 1,000 more gross = MAD 759.18 more net', 'Leaving: severance and CNSS job-loss allowance estimated', 'Retirement: your CNSS pension at 60', 'Overtime: what you really keep']),
            ],
            'more': 'More screens', 'shots': [4, 5, 6, 7],
            'trust_h': 'Built for you, not for your data',
            'trust': [('No account', 'No sign-up, no password.'), ('On your phone', 'Your amounts never leave your device.'),
                      ('Sourced rules', 'Tax code, CNSS, 2027 and 2026 Finance Laws.'), ('Your language', 'French, Darija and English.')],
            'priv': 'App privacy policy', 'faq_h': 'Frequently asked questions',
            'final_h': 'Ready to check your next payslip?', 'final_p': 'Try the calculation right now on the website, or join the beta to get the full app on Android.',
        },
        'ar': {
            'eyebrow': 'MITHQAL Salary · أندرويد، نسخة تجريبية', 'h1': 'اعرف بالضبط ما يصل إلى حسابك.',
            'lede': 'راتبك الصافي بالدرهم، وورقة أجرك مراجعة سطرًا بسطر، والأثر الحقيقي للزيادة أو المغادرة أو التقاعد. بقواعد المغرب لسنة 2027 (و2026 للمقارنة).',
            'cta1': ('احسب راتبي الآن', '/ar/tools/salary-calculator/'), 'cta2': 'انضم إلى النسخة التجريبية على أندرويد',
            'under': 'مجاني · دون حساب · أرقامك تبقى في هاتفك',
            'ben': [
                (2, 'راتبك الصافي بالدرهم', 'أدخل راتبك الإجمالي: يفصّل التطبيق الضمان الاجتماعي والتأمين عن المرض والمصاريف المهنية والضريبة على الدخل، مع الأشخاص المتكفل بهم.',
                 ['10.000 درهم إجمالي = 9.346,35 درهم صافٍ في 2027', '442,71 درهم إضافية في الشهر مقارنة بسنة 2026، مع قانون المالية 2027']),
                (8, 'ورقة أجرك، واضحة أخيرًا', 'التقط صورة لورقة أجرك: يقرؤها التطبيق في هاتفك، ويراجع كل سطر، ويشرح لك معناه.',
                 ['لا تُرسل الصورة ولا تُحفظ أبدًا', 'تحقق من أن مشغّلك يصرّح بك لدى الضمان الاجتماعي']),
                (3, 'كل قرار، بالأرقام قبل أن تتخذه', 'قبل أن توقّع، اعرف ما الذي يتغير فعلًا في جيبك.',
                 ['الزيادة: 1.000 درهم إجمالي إضافية = 759,18 درهم صافية', 'المغادرة: تقدير التعويضات والتعويض عن فقدان الشغل', 'التقاعد: معاشك من الضمان الاجتماعي في 60 سنة', 'الساعات الإضافية: ما يبقى لك فعلًا']),
            ],
            'more': 'شاشات أخرى', 'shots': [4, 5, 6, 7],
            'trust_h': 'صُمّم من أجلك، لا من أجل بياناتك',
            'trust': [('دون حساب', 'لا تسجيل ولا كلمة مرور.'), ('في هاتفك', 'لا تغادر مبالغك جهازك.'),
                      ('قواعد موثقة', 'المدونة العامة للضرائب، الضمان الاجتماعي، قانونا المالية 2027 و2026.'), ('بلغتك', 'الفرنسية والدارجة والإنجليزية.')],
            'priv': 'سياسة خصوصية التطبيق', 'faq_h': 'أسئلة شائعة',
            'final_h': 'مستعد لمراجعة ورقة أجرك القادمة؟', 'final_p': 'جرّب الحساب الآن على الموقع، أو انضم إلى النسخة التجريبية للحصول على التطبيق كاملًا على أندرويد.',
        },
    },
    'budget': {
        'fr': {
            'eyebrow': 'MITHQAL Budget · Android, en bêta', 'h1': 'Sache où part ton argent, sans te compliquer la vie.',
            'lede': 'Note une dépense en quelques secondes, sois prévenu avant de dépasser ton budget, et garde la trace de tes dettes et de ton épargne. Sans compte, même sans internet.',
            'cta1': ('Voir l’app en images', '#ecrans'), 'cta2': 'Rejoindre la bêta Android', 'primary': 2,
            'under': 'Gratuit · sans compte · marche sans internet',
            'ben': [
                (2, 'Une dépense ? Quelques secondes', 'Des catégories pensées pour la vie au Maroc : loyer, courses, taxi, couffin, Aïd. L’app suit à la fois tes espèces et ta banque.',
                 ['Revenus, dépenses et transferts espèces ↔ banque', 'Ton solde du mois en un coup d’œil']),
                (3, 'Des budgets qui te préviennent', 'Choisis un modèle prêt à l’emploi ou fixe tes montants : l’app t’alerte avant qu’il soit trop tard.',
                 ['Alerte à 80 % du budget', 'Alerte en cas de dépassement']),
                (4, 'Dettes et épargne sous contrôle', 'Ce que tu dois, ce qu’on te doit, et ce que tu mets de côté pour tes projets.',
                 ['« Je dois » et « On me doit », remboursements partiels', 'Objectifs d’épargne : Aïd, vacances, voiture…']),
            ],
            'more': 'D’autres écrans', 'shots': [5, 6, 7, 8],
            'trust_h': 'Ton argent reste à toi',
            'trust': [('Sans internet', 'L’app marche hors connexion.'), ('Sans compte', 'Pas d’inscription, pas de mot de passe.'),
                      ('Sur ton téléphone', 'Tes chiffres ne sont envoyés à personne.'), ('Ta langue', 'Français, darija et anglais, en dirhams.')],
            'priv': 'Politique de confidentialité de l’app', 'faq_h': 'Questions fréquentes',
            'final_h': 'Prends le contrôle de ton mois', 'final_p': 'Rejoins la bêta : tu reçois le lien d’installation Google Play par e-mail. C’est gratuit.',
        },
        'en': {
            'eyebrow': 'MITHQAL Budget · Android, in beta', 'h1': 'See where your money goes, without the hassle.',
            'lede': 'Log a spend in seconds, get warned before you blow your budget, and keep track of your debts and savings. No account, even offline.',
            'cta1': ('See the app', '#ecrans'), 'cta2': 'Join the Android beta', 'primary': 2,
            'under': 'Free · no account · works offline',
            'ben': [
                (2, 'A spend? A few seconds', 'Categories made for life in Morocco: rent, groceries, taxi, couffin, Eid. The app tracks both your cash and your bank.',
                 ['Income, spending and cash ↔ bank transfers', 'Your month’s balance at a glance']),
                (3, 'Budgets that warn you', 'Pick a ready-made template or set your own amounts: the app alerts you before it is too late.',
                 ['Alert at 80% of the budget', 'Alert when you go over']),
                (4, 'Debts and savings under control', 'What you owe, what you are owed, and what you put aside for your plans.',
                 ['“I owe” and “Owed to me”, partial repayments', 'Savings goals: Eid, holidays, a car…']),
            ],
            'more': 'More screens', 'shots': [5, 6, 7, 8],
            'trust_h': 'Your money stays yours',
            'trust': [('Offline', 'The app works without internet.'), ('No account', 'No sign-up, no password.'),
                      ('On your phone', 'Your numbers are sent to no one.'), ('Your language', 'French, Darija and English, in dirhams.')],
            'priv': 'App privacy policy', 'faq_h': 'Frequently asked questions',
            'final_h': 'Take control of your month', 'final_p': 'Join the beta: you get the Google Play install link by email. It is free.',
        },
        'ar': {
            'eyebrow': 'MITHQAL Budget · أندرويد، نسخة تجريبية', 'h1': 'اعرف أين يذهب مالك، دون تعقيد.',
            'lede': 'سجّل مصروفًا في ثوانٍ، وتلقَّ تنبيهًا قبل تجاوز ميزانيتك، وتابع ديونك وادخارك. دون حساب، وحتى دون إنترنت.',
            'cta1': ('شاهد التطبيق', '#ecrans'), 'cta2': 'انضم إلى النسخة التجريبية على أندرويد', 'primary': 2,
            'under': 'مجاني · دون حساب · يعمل دون إنترنت',
            'ben': [
                (2, 'مصروف؟ بضع ثوانٍ', 'فئات مصممة للحياة في المغرب: الكراء، التقضية، الطاكسي، القفة، العيد. ويتابع التطبيق نقودك وحسابك البنكي معًا.',
                 ['المداخيل والمصاريف والتحويل بين النقد والبنك', 'رصيد الشهر في لمحة']),
                (3, 'ميزانيات تنبهك', 'اختر نموذجًا جاهزًا أو حدد مبالغك: ينبهك التطبيق قبل فوات الأوان.',
                 ['تنبيه عند 80٪ من الميزانية', 'تنبيه عند التجاوز']),
                (4, 'الديون والادخار تحت السيطرة', 'ما عليك، وما لك عند الآخرين، وما تدخره لمشاريعك.',
                 ['«عليّ» و«لي»، مع التسديد الجزئي', 'أهداف الادخار: العيد، العطلة، السيارة…']),
            ],
            'more': 'شاشات أخرى', 'shots': [5, 6, 7, 8],
            'trust_h': 'مالك يبقى لك',
            'trust': [('دون إنترنت', 'يعمل التطبيق دون اتصال.'), ('دون حساب', 'لا تسجيل ولا كلمة مرور.'),
                      ('في هاتفك', 'لا تُرسل أرقامك إلى أحد.'), ('بلغتك', 'الفرنسية والدارجة والإنجليزية، بالدرهم.')],
            'priv': 'سياسة خصوصية التطبيق', 'faq_h': 'أسئلة شائعة',
            'final_h': 'تحكّم في شهرك', 'final_p': 'انضم إلى النسخة التجريبية: يصلك رابط التثبيت من Google Play عبر البريد الإلكتروني. مجانًا.',
        },
    },
}
ALT = {'salary': {'fr': 'Écran de MITHQAL Salary', 'en': 'MITHQAL Salary screen', 'ar': 'شاشة من MITHQAL Salary'},
       'budget': {'fr': 'Écran de MITHQAL Budget', 'en': 'MITHQAL Budget screen', 'ar': 'شاشة من MITHQAL Budget'}}
ICONS = ['◎', '▣', '✓', '✦']

X = {
    'fr': {'steps_h': 'La bêta en 3 étapes', 'steps': [('Envoie ton Gmail', 'Un clic sur « Rejoindre la bêta » ouvre un e-mail déjà rédigé.'),
                                                       ('Reçois le lien', 'Le lien d’installation Google Play t’arrive par e-mail.'),
                                                       ('Installe et teste', 'C’est gratuit. Ton avis aide à améliorer l’app.')],
           'other_k': 'L’autre app MITHQAL', 'num': 'fr-FR'},
    'en': {'steps_h': 'The beta in 3 steps', 'steps': [('Send your Gmail', 'One click on “Join the beta” opens a ready-written email.'),
                                                       ('Get the link', 'The Google Play install link reaches you by email.'),
                                                       ('Install and try it', 'It is free. Your feedback helps improve the app.')],
           'other_k': 'The other MITHQAL app', 'num': 'en-US'},
    'ar': {'steps_h': 'النسخة التجريبية في 3 خطوات', 'steps': [('أرسل بريدك Gmail', 'نقرة على «انضم إلى النسخة التجريبية» تفتح رسالة جاهزة.'),
                                                               ('استلم الرابط', 'يصلك رابط التثبيت من Google Play عبر البريد الإلكتروني.'),
                                                               ('ثبّت وجرّب', 'مجانًا. رأيك يساعد على تحسين التطبيق.')],
           'other_k': 'تطبيق MITHQAL الآخر', 'num': 'ar-MA'},
}
# interactive teaser in the hero (assets/hook.js). Salary: engine/payroll.js, single, no dependants. Budget: plain arithmetic.
HOOK = {
    'salary': {
        'fr': {'t': 'Essaie maintenant : ton brut, ton net', 'label': 'Salaire brut mensuel', 'unit': 'DH', 'res': 'Net par mois en 2027',
               'sub': 'En 2026 : {v} DH, soit +{d} DH par mois en 2027.', 'same': 'Même net qu’en 2026 pour ce salaire.', 'note': 'Célibataire, sans personne à charge. L’app gère enfants, primes, ancienneté et fiche de paie.'},
        'en': {'t': 'Try it now: your gross, your net', 'label': 'Monthly gross salary', 'unit': 'MAD', 'res': 'Net a month in 2027',
               'sub': 'In 2026: MAD {v}, so MAD {d} more a month in 2027.', 'same': 'Same net as in 2026 for this salary.', 'note': 'Single, no dependants. The app handles children, bonuses, seniority and your payslip.'},
        'ar': {'t': 'جرّب الآن: راتبك الإجمالي، راتبك الصافي', 'label': 'الراتب الإجمالي الشهري', 'unit': 'درهم', 'res': 'الصافي في الشهر سنة 2027',
               'sub': 'في 2026: {v} درهم، أي {d} درهم إضافية في الشهر سنة 2027.', 'same': 'نفس صافي 2026 بالنسبة لهذا الراتب.', 'note': 'أعزب، دون أشخاص متكفل بهم. التطبيق يتعامل مع الأطفال والمنح والأقدمية وورقة الأجر.'},
    },
    'budget': {
        'fr': {'t': 'Essaie maintenant : tes petites dépenses, sur un an', 'label': 'Une dépense de tous les jours', 'unit': 'DH / jour', 'res': 'Sur un an',
               'sub': 'Soit {m} DH par mois. Dans l’app, chaque dirham trouve sa catégorie.', 'note': 'Montants d’exemple : mets les tiens.',
               'chips': [('Café', 12), ('Taxi', 20), ('Snack', 30)]},
        'en': {'t': 'Try it now: your small daily spends, over a year', 'label': 'One everyday spend', 'unit': 'MAD / day', 'res': 'Over a year',
               'sub': 'That is MAD {m} a month. In the app, every dirham gets its category.', 'note': 'Example amounts: enter yours.',
               'chips': [('Coffee', 12), ('Taxi', 20), ('Snack', 30)]},
        'ar': {'t': 'جرّب الآن: مصاريفك الصغيرة على مدى سنة', 'label': 'مصروف يومي', 'unit': 'درهم / يوم', 'res': 'على مدى سنة',
               'sub': 'أي {m} درهم في الشهر. في التطبيق، كل درهم يجد فئته.', 'note': 'مبالغ على سبيل المثال: أدخل مبالغك.',
               'chips': [('قهوة', 12), ('طاكسي', 20), ('سناك', 30)]},
    },
}
NUDGE = {
    'salary': {'fr': ('Dans l’app : ce calcul avec tes enfants, tes primes, ta fiche de paie et ta retraite.', 'Je veux l’app'),
               'en': ('In the app: this calculation with your children, bonuses, payslip and pension.', 'I want the app'),
               'ar': ('في التطبيق: هذا الحساب مع أطفالك ومنحك وورقة أجرك وتقاعدك.', 'أريد التطبيق')},
    'budget': {'fr': ('Dans l’app : toutes tes dépenses, triées par catégorie, avec une alerte avant de dépasser ton budget.', 'Je veux l’app'),
               'en': ('In the app: all your spending, sorted by category, with an alert before you go over budget.', 'I want the app'),
               'ar': ('في التطبيق: كل مصاريفك مرتبة حسب الفئة، مع تنبيه قبل تجاوز ميزانيتك.', 'أريد التطبيق')},
}
STICKY = {'fr': ('Gratuit · Android', 'Rejoindre la bêta'), 'en': ('Free · Android', 'Join the beta'), 'ar': ('مجاني · أندرويد', 'انضم إلى النسخة التجريبية')}
CYCLE = {'salary': [2, 3, 4, 5, 6, 7], 'budget': [1, 3, 4, 5, 6]}  # screens the front phone of the hero plays through
OTHER = {  # cross-sell card at the end of each page: key = the page's app, value = the other app
    'salary': {'fr': ('MITHQAL Budget', 'Tu sais ce que tu gagnes. Sache maintenant où ça part.', 'Découvrir Budget'),
               'en': ('MITHQAL Budget', 'You know what you earn. Now see where it goes.', 'Discover Budget'),
               'ar': ('MITHQAL Budget', 'تعرف ما تربحه. اعرف الآن أين يذهب.', 'اكتشف Budget')},
    'budget': {'fr': ('MITHQAL Salary', 'Tu sais où part ton argent. Vérifie maintenant ce que tu gagnes.', 'Découvrir Salary'),
               'en': ('MITHQAL Salary', 'You know where your money goes. Now check what you earn.', 'Discover Salary'),
               'ar': ('MITHQAL Salary', 'تعرف أين يذهب مالك. تحقق الآن مما تربحه.', 'اكتشف Salary')},
}
SCRIPTS = {'salary': '<script src="/assets/engine/rules.js" defer></script><script src="/assets/engine/payroll.js" defer></script><script src="/assets/hook.js" defer></script>',
           'budget': '<script src="/assets/hook.js" defer></script>'}
HOOK_START = {'salary': (10000, 8903.64, 9346.35), 'budget': 12}


CUR = {'fr': 'DH', 'en': 'MAD', 'ar': 'درهم'}


def fmt(l, x, dec=2):
    s = f'{x:,.{dec}f}'
    if l == 'en':
        return s
    s = s.replace(',', ' ').replace('.', ',')
    return s.replace(' ', ' ') if l == 'fr' else s.replace(' ', '.')


def hook(app, l, mail=''):
    h = HOOK[app][l]
    cfg = {'num': X[l]['num'], 'sub': h['sub'], 'same': h.get('same', '')}
    if app == 'salary':
        g, n26, n27 = HOOK_START['salary']
        start, big, sub, raw = '10000', fmt(l, n27), h['sub'].format(v=fmt(l, n26), d=fmt(l, n27 - n26)), n27  # 2027 first since 01/01/2027
        chips = ''
    else:
        d = HOOK_START['budget']
        start, big, sub, raw = str(d), fmt(l, d * 365, 0), h['sub'].format(m=fmt(l, d * 365 / 12, 0)), d * 365
        chips = '<div class="ap-chips">' + ''.join(f'<button type="button" class="ap-chip{" on" if v == d else ""}" data-v="{v}">{E(n)} · {v}</button>' for n, v in h['chips']) + '</div>'
    return (f'<div class="ap-hook" data-hook="{app}" data-cfg="{E(json.dumps(cfg, ensure_ascii=False))}"><p class="ap-hook-t"><span class="ap-live" aria-hidden="true"></span>{E(h["t"])}</p>'
            f'{chips}<div class="ap-hook-row"><label class="ap-hook-l"><span>{E(h["label"])}</span><span class="ap-hook-in"><input type="text" inputmode="decimal" value="{start}" aria-label="{E(h["label"])}"><i>{E(h["unit"])}</i></span></label>'
            f'<div class="ap-hook-res"><span>{E(h["res"])}</span><b class="ap-big"><output class="num" aria-live="polite" data-v="{raw}">{big}</output> <i>{CUR[l]}</i></b></div></div>'
            f'<p class="ap-hook-sub num">{E(sub)}</p><p class="ap-hook-note">{E(h["note"])}</p>'
            f'<div class="ap-nudge" hidden><span>{E(NUDGE[app][l][0])}</span><a class="btn" href="{E(mail)}" data-track="beta_mail" data-app="{app}" data-where="{app}_nudge">{E(NUDGE[app][l][1])}</a></div></div>')



def salary_img(l, n, sizes, lazy=True, alt=''):
    b = f'/assets/screens/salary/{l}/{n:02d}'
    return (f'<span class="device"><span class="dv-screen"><picture><source type="image/avif" srcset="{b}-270.avif 270w, {b}-405.avif 405w, {b}-540.avif 540w" sizes="{sizes}">'
            f'<img src="{b}-540.webp" srcset="{b}-270.webp 270w, {b}-405.webp 405w, {b}-540.webp 540w" sizes="{sizes}" alt="{E(alt)}" width="540" height="1200"'
            f'{" loading=\"lazy\"" if lazy else " fetchpriority=\"high\""} decoding="async"></picture></span></span>')


def budget_img(n, lazy=True, alt='', sizes='(max-width:820px) 64vw, 260px'):
    # real Budget screens re-framed to the same full phone (540x1200) as Salary: _tools/budget_screens.py
    b = f'/assets/screens/budget/full/{n:02d}'
    return (f'<span class="device"><span class="dv-screen"><img src="{b}-540.webp" srcset="{b}-270.webp 270w, {b}-405.webp 405w, {b}-540.webp 540w" sizes="{sizes}" alt="{E(alt)}" width="540" height="1200"'
            f'{" loading=\"lazy\"" if lazy else " fetchpriority=\"high\""} decoding="async"></span></span>')


def img(app, l, n, sizes='(max-width:820px) 64vw, 260px', lazy=True, alt=''):
    return salary_img(l, n, sizes, lazy, alt) if app == 'salary' else budget_img(n, lazy, alt, sizes)


def mailto(l, app):
    subj, body = MAIL[l]
    return f'mailto:{CONTACT}?subject={quote(subj)}&body={quote(body.format(app="MITHQAL " + app.capitalize()))}'


def main(app, l, faq):
    t = T[app][l]
    alt = ALT[app][l]
    mail = mailto(l, app)
    beta = f'<a class="btn{{c}}" href="{E(mail)}" data-track="beta_mail" data-app="{app}" data-where="{app}_{{w}}">{E(t["cta2"])}</a>'
    other = f'<a class="btn{{c}}" href="{E(t["cta1"][1])}" data-track="{"cta_calc" if app == "salary" else "see_screens"}" data-where="{app}_{{w}}">{E(t["cta1"][0])}</a>'
    beta_first = t.get('primary') == 2

    def ctas(w):
        a, b = (beta, other) if beta_first else (other, beta)
        return f'<div class="ap-ctas">{a.format(c="", w=w)}{b.format(c=" ghost", w=w)}</div>'

    back, front = (1, 2) if app == 'salary' else (2, 1)
    visual = (f'<div class="ap-phones"><div class="ap-back">{img(app, l, back, "(max-width:820px) 46vw, 220px", True, alt)}</div>'
              f'<div class="ap-front" data-cycle="{",".join(f"{n:02d}" for n in CYCLE[app])}" data-base="{"/assets/screens/salary/" + l if app == "salary" else "/assets/screens/budget/full"}">'
              f'{img(app, l, front, "(max-width:820px) 52vw, 260px", False, alt)}</div></div>')
    hero = (f'<section class="sec hero ap-hero"><div class="wrap"><div class="ap-copy"><p class="ap-eyebrow">{E(t["eyebrow"])}</p>'
            f'<h1>{E(t["h1"])}</h1><p class="lede">{E(t["lede"])}</p>{hook(app, l, mail)}{ctas("hero")}<p class="ap-under">{E(t["under"])}</p></div>{visual}</div></section>\n')
    rows = ''
    for i, (n, h, p, pts) in enumerate(t['ben']):
        li = ''.join(f'<li>{E(x)}</li>' for x in pts)
        rows += (f'<div class="ap-ben{" rev" if i % 2 else ""}"><div class="ap-ben-img">{img(app, l, n, alt=alt)}</div>'
                 f'<div class="ap-ben-txt"><span class="ap-num">{i + 1:02d}</span><h2>{E(h)}</h2><p>{E(p)}</p><ul class="ap-pts">{li}</ul></div></div>')
    bens = f'<section class="sec paper ap-bens"><div class="wrap">{rows}</div></section>\n'
    shots = ''.join(f'<li>{img(app, l, n, "(max-width:600px) 56vw, 200px", True, alt)}</li>' for n in t['shots'])
    gallery = (f'<section class="sec tight shots-sec" id="ecrans"><div class="wrap"><h2>{E(t["more"])}</h2>'
               f'<ul class="shots ap-shots" tabindex="0" aria-label="{E(t["more"])}">{shots}</ul></div></section>\n')
    trust = ''.join(f'<li><span class="ap-ic" aria-hidden="true">{ICONS[i]}</span><b>{E(a)}</b><span>{E(b)}</span></li>' for i, (a, b) in enumerate(t['trust']))
    faqh = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    x = X[l]
    steps = ''.join(f'<li><span class="ap-step">{i + 1}</span><b>{E(a)}</b><span>{E(b)}</span></li>' for i, (a, b) in enumerate(x['steps']))
    steps_sec = (f'<section class="sec paper ap-steps-sec"><div class="wrap"><h2>{E(x["steps_h"])}</h2><ol class="ap-steps">{steps}</ol>'
                 f'<div class="ap-ctas ap-steps-cta">{beta.format(c="", w="steps")}</div></div></section>\n')
    oname, op, obtn = OTHER[app][l]
    oapp = 'budget' if app == 'salary' else 'salary'
    other_card = (f'<a class="ap-other" href="/{l}/{oapp}/" data-track="cross_app" data-app="{oapp}" data-where="{app}_final">'
                  f'<span class="ap-other-img">{img(oapp, l, 1 if oapp == "budget" else 2, "120px", True, ALT[oapp][l])}</span>'
                  f'<span class="ap-other-txt"><small>{E(x["other_k"])}</small><b>{E(oname)}</b><span>{E(op)}</span><em>{E(obtn)} {'←' if l == 'ar' else '→'}</em></span></a>')
    tail = (steps_sec + f'<section class="sec ap-trust-sec"><div class="wrap"><h2>{E(t["trust_h"])}</h2><ul class="ap-trust">{trust}</ul>'
            f'<p class="fine"><a href="{PRIV[app][l]}">{E(t["priv"])}</a></p></div></section>\n'
            f'<section class="sec paper"><div class="wrap prose"><h2>{E(t["faq_h"])}</h2>{faqh}</div></section>\n'
            f'<section class="sec ap-final"><div class="wrap"><h2>{E(t["final_h"])}</h2><p class="lede">{E(t["final_p"])}</p>{ctas("final")}{other_card}</div></section>\n'
            f'<div class="ap-sticky" hidden><span>{E(STICKY[l][0])}</span><a class="btn" href="{E(mail)}" data-track="beta_mail" data-app="{app}" data-where="{app}_sticky">{E(STICKY[l][1])}</a></div>\n'
            f'{SCRIPTS[app]}')
    return '<main id="main">\n' + hero + bens + gallery + tail + '</main>'


if __name__ == '__main__':
    faqs = json.load(open('/tmp/app_faq.json', encoding='utf-8')) if os.path.exists('/tmp/app_faq.json') else {}
    for app in ('salary', 'budget'):
        for l in LANGS:
            p = os.path.join(ROOT, l, app, 'index.html')
            s = open(p, encoding='utf-8').read()
            m = re.search(r'<main[\s\S]*?</main>', s)
            faq = faqs.get(f'{l}/{app}') or re.findall(r'<details[^>]*><summary>([\s\S]*?)</summary><p>([\s\S]*?)</p></details>', m.group(0))
            s = s[:m.start()] + main(app, l, faq) + s[m.end():]
            open(p, 'w', encoding='utf-8').write(s)
    print('ok 6 pages')
