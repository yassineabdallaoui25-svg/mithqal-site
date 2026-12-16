# -*- coding: utf-8 -*-
"""Salary calculator (fr/en/ar): seniority bonus selector (prime d'ancienneté, Labour Code art. 350-353).
The engine (payroll.js, input seniorityYears) adds the legal minimum rate × base salary to the gross.
Idempotent (between <!--mq-sen--> markers). Run after grow.py (which rebuilds parts of the calculator page):
    python3 _tools/seniority_ui.py
"""
import json
import re

T = {
    'fr': {'label': 'Ancienneté chez ton employeur', 'opts': ['Moins de 2 ans (pas de prime)', '2 à 5 ans : prime de 5 %', '5 à 12 ans : prime de 10 %', '12 à 20 ans : prime de 15 %', '20 à 25 ans : prime de 20 %', '25 ans et plus : prime de 25 %'],
           'hint': 'Prime d’ancienneté minimale prévue par le Code du travail, calculée sur le salaire de base que tu entres. Si ton contrat la prévoit déjà dans ton salaire, laisse « Moins de 2 ans ».',
           'line': 'Prime d’ancienneté ({p})', 'raise': 'Augmentation (PAF) sur le salaire de base (facultatif)', 'units': ('%', 'DH par mois'), 'next': 'Sans l’augmentation, ton net serait de {n} : l’augmentation de {p} te rapporte {d} net de plus par mois ({a} par an).', 'nRaise': 'Avec l’augmentation de {p}, ton salaire de base passe à {s} et ton net à {n}, soit {d} de plus par mois ({a} par an).', 'lRaise': 'Augmentation ({p})', 'eRaise': 'Ton augmentation s’ajoute au salaire de base : {b} + {r} = {s}. La prime d’ancienneté, la CNSS, l’AMO et l’IR sont calculées sur ce nouveau salaire.', 'bonus': 'Autres primes imposables (rendement, 13e mois…), DH par mois', 'amount': 'Salaire de base mensuel (DH)'},
    'en': {'label': 'Years with your employer', 'opts': ['Under 2 years (no bonus)', '2 to 5 years: 5% bonus', '5 to 12 years: 10% bonus', '12 to 20 years: 15% bonus', '20 to 25 years: 20% bonus', '25 years and more: 25% bonus'],
           'hint': 'Minimum seniority bonus under the Labour Code, calculated on the base salary you enter. If your contract already includes it in your pay, leave “Under 2 years”.',
           'line': 'Seniority bonus ({p})', 'raise': 'Pay rise on the base salary (optional)', 'units': ('%', 'MAD a month'), 'next': 'Without the raise, your net pay would be {n}: the {p} raise brings you {d} more net a month ({a} a year).', 'nRaise': 'With the {p} raise, your base salary becomes {s} and your net pay {n}, i.e. {d} more a month ({a} a year).', 'lRaise': 'Pay rise ({p})', 'eRaise': 'Your raise is added to the base salary: {b} + {r} = {s}. The seniority bonus, CNSS, AMO and income tax are calculated on this new salary.', 'bonus': 'Other taxable bonuses (performance, 13th month…), MAD per month', 'amount': 'Monthly base salary (MAD)'},
    'ar': {'label': 'الأقدمية لدى مشغّلك', 'opts': ['أقل من سنتين (دون منحة)', 'من 2 إلى 5 سنوات: منحة 5٪', 'من 5 إلى 12 سنة: منحة 10٪', 'من 12 إلى 20 سنة: منحة 15٪', 'من 20 إلى 25 سنة: منحة 20٪', '25 سنة فأكثر: منحة 25٪'],
           'hint': 'منحة الأقدمية الدنيا المنصوص عليها في مدونة الشغل، محسوبة على الأجر الأساسي الذي تدخله. إذا كان عقدك يدمجها في أجرك، اختر «أقل من سنتين».',
           'line': 'منحة الأقدمية ({p})', 'raise': 'الزيادة في الأجر الأساسي (اختياري)', 'units': ('٪', 'درهم في الشهر'), 'next': 'دون الزيادة، يكون صافيك {n}: تضيف لك زيادة {p} مبلغ {d} صافيًا في الشهر ({a} في السنة).', 'nRaise': 'مع زيادة {p}، يصبح أجرك الأساسي {s} وصافيك {n}، أي {d} إضافية في الشهر ({a} في السنة).', 'lRaise': 'الزيادة ({p})', 'eRaise': 'تُضاف زيادتك إلى الأجر الأساسي: {b} + {r} = {s}. تُحسب منحة الأقدمية والضمان الاجتماعي والتأمين الإجباري عن المرض والضريبة على هذا الأجر الجديد.', 'bonus': 'منح أخرى خاضعة للضريبة (المردودية، الشهر الثالث عشر…)، بالدرهم في الشهر', 'amount': 'الأجر الأساسي الشهري (درهم)'},
}
YEARS = [0, 2, 5, 12, 20, 25]
SM = {'fr': {'ded': 'Retenues sur salaire', 'show': 'Voir le détail du calcul', 'cols': ['Rubrique', 'Base', 'Taux', 'Montant'],
           'short': {'base': 'Salaire de base', 'raise': 'Augmentation', 'sen': 'Prime d’ancienneté', 'bonus': 'Autres primes', 'excess': 'Indemnités imposables', 'gross': 'Salaire brut', 'cnss': 'CNSS', 'amo': 'AMO', 'ins': 'Mutuelle', 'cimr': 'CIMR', 'ir': 'IR', 'exempt': 'Indemnités exonérées'}},
      'en': {'ded': 'Deductions', 'show': 'See the calculation in detail', 'cols': ['Item', 'Base', 'Rate', 'Amount'],
           'short': {'base': 'Base salary', 'raise': 'Pay rise', 'sen': 'Seniority bonus', 'bonus': 'Other bonuses', 'excess': 'Taxable allowances', 'gross': 'Gross pay', 'cnss': 'CNSS', 'amo': 'AMO', 'ins': 'Top-up insurance', 'cimr': 'CIMR', 'ir': 'Income tax', 'exempt': 'Tax-free allowances'}},
      'ar': {'ded': 'الاقتطاعات من الأجر', 'show': 'عرض تفاصيل الحساب', 'cols': ['البند', 'الأساس', 'النسبة', 'المبلغ'],
           'short': {'base': 'الأجر الأساسي', 'raise': 'الزيادة', 'sen': 'منحة الأقدمية', 'bonus': 'منح أخرى', 'excess': 'تعويضات خاضعة', 'gross': 'الأجر الإجمالي', 'cnss': 'الضمان الاجتماعي', 'amo': 'التأمين الإجباري', 'ins': 'التأمين التكميلي', 'cimr': 'CIMR', 'ir': 'الضريبة على الدخل', 'exempt': 'تعويضات معفاة'}}}
INS = {'fr': {'sum': 'Assurance et retraite complémentaires (facultatif)', 'ins': 'Assurance maladie complémentaire (mutuelle), part salarié', 'u': ('% du brut', 'DH par mois'), 'cimr': 'Retraite complémentaire (CIMR), part salarié, DH par mois', 'hint': 'Ces retenues baissent ton net, mais elles se déduisent du revenu imposable : ton IR baisse un peu.', 'lIns': 'Assurance complémentaire (mutuelle)', 'lCimr': 'Retraite complémentaire (CIMR)', 'eIns': 'Ta part de l’assurance maladie complémentaire de groupe. Elle est déduite de ton revenu imposable (article 59 du Code des impôts), ce qui réduit ton IR.', 'eCimr': 'Ta cotisation de retraite complémentaire (CIMR ou autre caisse). Elle est déduite de ton revenu imposable, ce qui réduit ton IR.', 'comp': ' − assurance et retraite complémentaires'}, 'en': {'sum': 'Top-up insurance and pension (optional)', 'ins': 'Top-up health insurance, employee share', 'u': ('% of gross', 'MAD a month'), 'cimr': 'Supplementary pension (CIMR), employee share, MAD a month', 'hint': 'These deductions lower your net pay, but they are deducted from taxable income: your income tax falls a little.', 'lIns': 'Top-up health insurance', 'lCimr': 'Supplementary pension (CIMR)', 'eIns': 'Your share of the group top-up health insurance. It is deducted from your taxable income (tax code article 59), which lowers your income tax.', 'eCimr': 'Your supplementary pension contribution (CIMR or another fund). It is deducted from your taxable income, which lowers your income tax.', 'comp': ' − top-up insurance and pension'}, 'ar': {'sum': 'التأمين والتقاعد التكميليان (اختياري)', 'ins': 'التأمين التكميلي عن المرض، حصة الأجير', 'u': ('٪ من الإجمالي', 'درهم في الشهر'), 'cimr': 'التقاعد التكميلي (CIMR)، حصة الأجير، بالدرهم في الشهر', 'hint': 'تخفض هذه الاقتطاعات صافيك، لكنها تُخصم من الدخل الخاضع للضريبة: تنخفض ضريبتك قليلًا.', 'lIns': 'التأمين التكميلي عن المرض', 'lCimr': 'التقاعد التكميلي (CIMR)', 'eIns': 'حصتك في التأمين التكميلي الجماعي عن المرض. تُخصم من دخلك الخاضع للضريبة (المادة 59 من المدونة العامة للضرائب)، فتنخفض ضريبتك.', 'eCimr': 'اشتراكك في التقاعد التكميلي (CIMR أو صندوق آخر). يُخصم من دخلك الخاضع للضريبة، فتنخفض ضريبتك.', 'comp': ' − التأمين والتقاعد التكميليان'}}
DEP_OLD = {'fr': '<p>600 DH de réduction d’impôt par an et par personne à charge, dans la limite de 6 personnes.</p>',
           'en': '<p>MAD 600 tax reduction per year per dependant, up to 6 people.</p>',
           'ar': '<p>خصم ضريبي قدره 600 درهم سنويًا عن كل شخص متكفل به، في حدود 6 أشخاص.</p>'}
DEP_NEW = {'fr': '<p>Réduction d’impôt par personne à charge, dans la limite de 6 personnes : 600 DH par an en 2026, 700 DH par an à partir de 2027 (loi de finances 2027).</p>',
           'en': '<p>Tax reduction per dependant, up to 6 people: MAD 600 a year in 2026, MAD 700 a year from 2027 (2027 Finance Law).</p>',
           'ar': '<p>خصم ضريبي عن كل شخص متكفل به، في حدود 6 أشخاص: 600 درهم سنويًا في 2026، و700 درهم سنويًا ابتداء من 2027 (قانون المالية 2027).</p>'}
FICHE = {'fr': {'title': 'Ta fiche de paie simulée · règles {y}', 'hint': 'Touche une ligne pour comprendre d’où vient le montant.', 'cols': ['Rubrique', 'Montant'], 'base': 'Ton salaire de base, tel que prévu par ton contrat. C’est sur lui que se calcule la prime d’ancienneté.', 'sen': 'Le Code du travail impose une prime minimale selon ton ancienneté : {p} de ton salaire de base ({b}).', 'bonus': 'Primes que tu as indiquées (rendement, 13e mois…). Elles s’ajoutent au brut et supportent CNSS, AMO et IR.', 'excess': 'Partie de tes indemnités au-dessus du plafond exonéré : elle devient du salaire imposable.', 'gross': 'Tout ce qui est soumis aux cotisations et à l’impôt : salaire de base + primes imposables.', 'cnss': 'Caisse nationale de sécurité sociale (retraite, allocations familiales, perte d’emploi) : 4,48 % de ton brut, calculés au plus sur 6 000 DH. Ici : {r} × {b}.', 'amo': 'Assurance maladie obligatoire : 2,26 % de tout ton brut, sans plafond. Ici : {r} × {b}.', 'ir': 'Brut {g} − frais professionnels {fp} ({fr}) − CNSS − AMO = revenu net imposable {ni} par mois. On applique le barème {y} sur l’année (taux marginal {m}), moins {fam} par an pour tes personnes à charge, puis on divise par 12.', 'exempt': 'Indemnités exonérées (transport, panier…) dans la limite des plafonds : elles s’ajoutent au net sans cotisation ni impôt.', 'net': 'Ce qui arrive sur ton compte : brut − CNSS − AMO − IR{x}.', 'netx': ' + indemnités exonérées', 'baseL': 'base {b} × {r}'}, 'en': {'title': 'Your simulated payslip · {y} rules', 'hint': 'Tap a line to see where the amount comes from.', 'cols': ['Item', 'Amount'], 'base': 'Your base salary under your contract. The seniority bonus is calculated on it.', 'sen': 'The Labour Code sets a minimum bonus by years of service: {p} of your base salary ({b}).', 'bonus': 'Bonuses you entered (performance, 13th month…). They are added to gross pay and bear CNSS, AMO and income tax.', 'excess': 'Part of your allowances above the tax-free cap: it becomes taxable salary.', 'gross': 'Everything subject to contributions and tax: base salary + taxable bonuses.', 'cnss': 'National social security fund (pension, family allowances, job loss): 4.48% of your gross, on at most MAD 6,000. Here: {r} × {b}.', 'amo': 'Compulsory health insurance: 2.26% of your whole gross, no cap. Here: {r} × {b}.', 'ir': 'Gross {g} − professional expenses {fp} ({fr}) − CNSS − AMO = net taxable income {ni} a month. The {y} scale is applied over the year (marginal rate {m}), minus {fam} a year for your dependants, then divided by 12.', 'exempt': 'Tax-free allowances (transport, meals…) within the caps: added to net pay with no contribution or tax.', 'net': 'What lands in your account: gross − CNSS − AMO − income tax{x}.', 'netx': ' + tax-free allowances', 'baseL': 'base {b} × {r}'}, 'ar': {'title': 'ورقة أجرك المحاكاة · قواعد {y}', 'hint': 'المس سطرًا لتفهم مصدر المبلغ.', 'cols': ['البند', 'المبلغ'], 'base': 'أجرك الأساسي كما ينص عليه عقدك. وعليه تُحسب منحة الأقدمية.', 'sen': 'تفرض مدونة الشغل منحة دنيا حسب أقدميتك: {p} من أجرك الأساسي ({b}).', 'bonus': 'المنح التي أدخلتها (المردودية، الشهر الثالث عشر…). تضاف إلى الأجر الإجمالي وتخضع للضمان الاجتماعي والتأمين عن المرض والضريبة.', 'excess': 'الجزء من تعويضاتك الذي يتجاوز السقف المعفى: يصبح أجرًا خاضعًا للضريبة.', 'gross': 'كل ما يخضع للاشتراكات والضريبة: الأجر الأساسي + المنح الخاضعة.', 'cnss': 'الصندوق الوطني للضمان الاجتماعي (التقاعد، التعويضات العائلية، فقدان الشغل): 4,48٪ من أجرك الإجمالي، في حدود 6.000 درهم. هنا: {r} × {b}.', 'amo': 'التأمين الإجباري عن المرض: 2,26٪ من كامل أجرك الإجمالي، دون سقف. هنا: {r} × {b}.', 'ir': 'الإجمالي {g} − المصاريف المهنية {fp} ({fr}) − الضمان الاجتماعي − التأمين عن المرض = الدخل الصافي الخاضع {ni} في الشهر. يطبق جدول {y} على السنة (السعر الهامشي {m})، ناقص {fam} في السنة عن الأشخاص المتكفل بهم، ثم يقسم على 12.', 'exempt': 'التعويضات المعفاة (النقل، السلة…) في حدود السقوف: تضاف إلى الصافي دون اشتراك ولا ضريبة.', 'net': 'ما يصل إلى حسابك: الإجمالي − الضمان الاجتماعي − التأمين عن المرض − الضريبة{x}.', 'netx': ' + التعويضات المعفاة', 'baseL': 'الأساس {b} × {r}'}}
OLD_BONUS = {'fr': 'Primes imposables (ancienneté, rendement, 13e mois…), DH par mois', 'en': 'Taxable bonuses (seniority, performance, 13th month…), MAD per month',
             'ar': 'منح خاضعة للضريبة (الأقدمية، المردودية، الشهر الثالث عشر…)، بالدرهم في الشهر'}

for l, t in T.items():
    p = f'{l}/tools/salary-calculator/index.html'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!--mq-sen-->[\s\S]*?<!--/mq-sen-->', '', s)
    opts = ''.join(f'<option value="{y}"{" selected" if y == 0 else ""}>{o}</option>' for y, o in zip(YEARS, t['opts']))
    block = (f'<!--mq-sen--><label class="fld"><span>{t["label"]}</span><select id="seniority">{opts}</select></label>'
             f'<small class="fine" style="margin-top:-10px">{t["hint"]}</small>'
             f'<label class="fld"><span>{t["raise"]}</span><span style="display:flex;gap:8px"><input id="x-raise" type="number" inputmode="decimal" min="0" step="0.5" value="" placeholder="5" style="flex:1">'
             f'<select id="x-raise-u" style="width:auto" aria-label="{t["raise"]}"><option value="pct" selected>{t["units"][0]}</option><option value="dh">{t["units"][1]}</option></select></span></label><!--/mq-sen-->')
    i = s.find('<label class="fld"><span>', s.find('<select id="dependants">') - 80)
    j = s.find('</label>', s.find('<select id="dependants">')) + len('</label>')
    assert i > 0 and j > i, p
    s = s[:j] + block + s[j:]
    s = s.replace(OLD_BONUS[l], t['bonus'])
    s = re.sub(r'<!--mq-ins-->[\s\S]*?<!--/mq-ins-->', '', s)
    I = INS[l]
    ins = (f'<!--mq-ins--><details class="extras"><summary>{I["sum"]}</summary><div class="form extras-body">'
           f'<label class="fld"><span>{I["ins"]}</span><span style="display:flex;gap:8px"><input id="x-ins" type="number" inputmode="decimal" min="0" step="0.1" value="" placeholder="0" style="flex:1">'
           f'<select id="x-ins-u" style="width:auto" aria-label="{I["ins"]}"><option value="pct" selected>{I["u"][0]}</option><option value="dh">{I["u"][1]}</option></select></span></label>'
           f'<label class="fld"><span>{I["cimr"]}</span><input id="x-cimr" type="number" inputmode="decimal" min="0" step="10" value="" placeholder="0"></label>'
           f'<p class="fine" style="margin:0">{I["hint"]}</p></div></details><!--/mq-ins-->')
    k = s.find('</div></details>', s.find('<details class="extras">')) + len('</div></details>')
    s = s[:k] + ins + s[k:]
    s = s.replace(DEP_OLD[l], DEP_NEW[l])
    # i18n: label of the seniority line in the result
    k = s.find('"lines2": ') + len('"lines2": ')
    d, n = json.JSONDecoder().raw_decode(s[k:])
    d['seniority'] = t['line']
    d['nextYear'] = t['next']
    d['lRaise'] = t['lRaise']
    d['nRaise'] = t['nRaise']
    d['eRaise'] = t['eRaise']
    d['fiche'] = FICHE[l]
    d['ins'] = INS[l]
    d['sm'] = SM[l]
    s = s[:k] + json.dumps(d, ensure_ascii=False) + s[k + n:]
    m = re.search(r'"amountGross": "[^"]*"', s)
    if m:
        s = s[:m.start()] + f'"amountGrossSen": {json.dumps(t["amount"], ensure_ascii=False)}, ' + s[m.start():] if '"amountGrossSen"' not in s else s
    open(p, 'w', encoding='utf-8').write(s)
print('ok 3 pages')
