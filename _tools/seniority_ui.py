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
           'line': 'Prime d’ancienneté ({p})', 'raise': 'Augmentation prévue dans un an (facultatif)', 'units': ('%', 'DH par mois'), 'next': 'Dans un an, avec {p} d’augmentation et les règles {y} : ton brut passe à {g} et ton net à {n}, soit {d} de plus par mois ({a} par an).', 'bonus': 'Autres primes imposables (rendement, 13e mois…), DH par mois', 'amount': 'Salaire de base mensuel (DH)'},
    'en': {'label': 'Years with your employer', 'opts': ['Under 2 years (no bonus)', '2 to 5 years: 5% bonus', '5 to 12 years: 10% bonus', '12 to 20 years: 15% bonus', '20 to 25 years: 20% bonus', '25 years and more: 25% bonus'],
           'hint': 'Minimum seniority bonus under the Labour Code, calculated on the base salary you enter. If your contract already includes it in your pay, leave “Under 2 years”.',
           'line': 'Seniority bonus ({p})', 'raise': 'Expected raise in a year (optional)', 'units': ('%', 'MAD a month'), 'next': 'In a year, with a {p} raise and the {y} rules: your gross pay becomes {g} and your net pay {n}, i.e. {d} more a month ({a} a year).', 'bonus': 'Other taxable bonuses (performance, 13th month…), MAD per month', 'amount': 'Monthly base salary (MAD)'},
    'ar': {'label': 'الأقدمية لدى مشغّلك', 'opts': ['أقل من سنتين (دون منحة)', 'من 2 إلى 5 سنوات: منحة 5٪', 'من 5 إلى 12 سنة: منحة 10٪', 'من 12 إلى 20 سنة: منحة 15٪', 'من 20 إلى 25 سنة: منحة 20٪', '25 سنة فأكثر: منحة 25٪'],
           'hint': 'منحة الأقدمية الدنيا المنصوص عليها في مدونة الشغل، محسوبة على الأجر الأساسي الذي تدخله. إذا كان عقدك يدمجها في أجرك، اختر «أقل من سنتين».',
           'line': 'منحة الأقدمية ({p})', 'raise': 'الزيادة المتوقعة بعد سنة (اختياري)', 'units': ('٪', 'درهم في الشهر'), 'next': 'بعد سنة، مع زيادة {p} وقواعد {y}: يصبح أجرك الإجمالي {g} وصافيك {n}، أي {d} إضافية في الشهر ({a} في السنة).', 'bonus': 'منح أخرى خاضعة للضريبة (المردودية، الشهر الثالث عشر…)، بالدرهم في الشهر', 'amount': 'الأجر الأساسي الشهري (درهم)'},
}
YEARS = [0, 2, 5, 12, 20, 25]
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
    # i18n: label of the seniority line in the result
    k = s.find('"lines2": ') + len('"lines2": ')
    d, n = json.JSONDecoder().raw_decode(s[k:])
    d['seniority'] = t['line']
    d['nextYear'] = t['next']
    s = s[:k] + json.dumps(d, ensure_ascii=False) + s[k + n:]
    m = re.search(r'"amountGross": "[^"]*"', s)
    if m:
        s = s[:m.start()] + f'"amountGrossSen": {json.dumps(t["amount"], ensure_ascii=False)}, ' + s[m.start():] if '"amountGrossSen"' not in s else s
    open(p, 'w', encoding='utf-8').write(s)
print('ok 3 pages')
