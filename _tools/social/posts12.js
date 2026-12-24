// 25/12/2026: n44 (darija, seniority bonus, 14:00) and n45 (darija, paid leave, 20:00). Same Arabic CSS as posts10/11.js.
const path = require('path');
const F = p => 'file://' + path.join(__dirname, 'node_modules/@fontsource', p);
const AR_CSS = `<style>
@font-face{font-family:NA;font-weight:500;src:url(${F('noto-sans-arabic/files/noto-sans-arabic-arabic-500-normal.woff2')})}
@font-face{font-family:NA;font-weight:700;src:url(${F('noto-sans-arabic/files/noto-sans-arabic-arabic-700-normal.woff2')})}
.rtl{direction:rtl;text-align:right;display:flex;flex-direction:column;gap:34px}
.rtl .k{font:700 30px NA,Plex;letter-spacing:0;text-transform:none}
.rtl h1{font:700 96px/1.35 NA,Plex}
.rtl h2{font:700 66px/1.4 NA,Plex}
.rtl p{font:500 38px/1.7 NA,Plex;max-width:none}
.rtl .stat{direction:ltr;text-align:right}
.rtl .lab{font:700 48px/1.5 NA,Plex}
.rtl .note{font:500 34px/1.7 NA,Plex;border-left:none;border-right:4px solid #C9A24A;padding-left:0;padding-right:24px}
.rtl .src{font:500 25px/1.6 NA,Plex}
.rtl table td{font:600 40px Mono;padding:24px 10px}
.rtl table td:first-child{font:700 34px NA,Plex}
.rtl table th{font:700 28px NA,Plex;letter-spacing:0;text-transform:none}
.rtl td.up{color:#7FD99A}
.rtl table th:first-child,.rtl table td:first-child{text-align:right}
.rtl table th:last-child{text-align:left}
</style>`;

module.exports = (T) => {
  const R = (html) => T.raw(`${AR_CSS}<div class="rtl">${html}</div>`);
  const sum = (rows) => `<style>td.tot{color:#E2BD62;font-weight:600;border-top:2px solid rgba(201,162,74,.5)}</style><table>${rows.map(([a, b, t]) => `<tr><td${t ? ' class="tot"' : ''}>${a}</td><td${t ? ' class="tot"' : ''}>${b}</td></tr>`).join('')}</table>`;
  const L = (v, c) => `<td${c ? ` class="${c}"` : ''} dir="ltr" style="text-align:left">${v}</td>`;
  return [
  // Seniority bonus (Code du travail, loi 65-99, art. 350-353): 5 % after 2 years, 10 % after 5, 15 % after 12, 20 % after 20, 25 % after 25.
  // Net with 2027 rules (LF 60-26), no dependants, payroll.js: base 6 000 -> 1 year 5 595,60 net; 7 years (+600) 6 182,04 net (+586,44).
  // 8 000 base: 11 years (10 %) 8 290,75 net; 12 years (15 %) 8 642,62 net (+351,87).
  { id: '44-darija-anciennete', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>البريم ديال الأقدمية <em>كتبدا من بعد 5 سنين</em></h1><p>فكر مزيان قبل ما تشوف الجواب.</p>`),
    R(`<div class="k">الجواب: غلط</div><div class="stat m">+5%</div><div class="lab">من بعد عامين فنفس الشركة</div><div class="note">المادة 350 من مدونة الشغل. والنسبة كتطلع مع السنين، وكتحسب على الخلصة كاملة.</div>`),
    R(`<div class="k">خلصة أساسية ب 6.000 درهم بروت</div><h2>شحال <em>البريم فالشهر؟</em></h2><table><tr><th>الأقدمية</th><th>النسبة</th><th>البريم</th></tr><tr><td>من بعد 2 سنين</td>${L('5%')}${L('300', 'up')}</tr><tr><td>من بعد 5 سنين</td>${L('10%')}${L('600', 'up')}</tr><tr><td>من بعد 12 سنة</td>${L('15%')}${L('900', 'up')}</tr><tr><td>من بعد 20 سنة</td>${L('20%')}${L('1.200', 'up')}</tr><tr><td>من بعد 25 سنة</td>${L('25%')}${L('1.500', 'up')}</tr></table>`),
    R(`<div class="k">مثال 2027: 6.000 درهم، 7 سنين</div><div class="stat m">+586</div><div class="lab">درهم صافي فالشهر</div><div class="note">البريم 600 درهم بروت، كيتقطع منها AMO والضريبة. الصافي كيطلع من 5.595,60 ل 6.182,04 درهم.</div>`),
    R(`<div class="k">رد البال</div><h2>خدام 11 عام و 11 شهر؟ <em>صبر شهر واحد</em></h2><p>ف 12 عام، النسبة كتطلع من 10٪ ل 15٪. ب 8.000 درهم بروت: تقريبا 352 درهم صافي زايدة فالشهر.</p>`),
    R(`<h2>احسب البريم ديالك <em>فابور</em></h2><p>حاسبة البريم ديال الأقدمية ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: البريم باينة فالبولتان ديالك ولا لا؟</p><div class="src">المصدر: مدونة الشغل (القانون 65-99)، المواد 350 إلى 353. الصافي: قواعد 2027 (قانون المالية 60-26)، بلا أشخاص فالتكفل.</div>`),
  ]},
  // Paid leave (Code du travail, art. 231-255): 1,5 working day per month of service = 18 days a year, after 6 months of continuous service;
  // +1,5 day per full 5 years of service, max 30 working days. Day value = monthly salary / 26 (8 000 / 26 = 307,69). Unused days paid at the end of the contract.
  { id: '45-darija-conge', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>عندك الحق ف <em>30 يوم ديال الكونجي</em> فالعام</h1><p>فكر مزيان قبل ما تشوف الجواب.</p>`),
    R(`<div class="k">الجواب: غلط</div><div class="stat m">18</div><div class="lab">يوم ديال الخدمة فالعام</div><div class="note">يوم ونص على كل شهر خدمة (المادة 231). والحق كيبدا من بعد 6 شهور فنفس الشركة.</div>`),
    R(`<div class="k">الأيام كتزيد مع الأقدمية</div><h2>شحال من يوم <em>فالعام؟</em></h2><table><tr><th>الأقدمية</th><th>الأيام</th></tr><tr><td>أقل من 5 سنين</td>${L('18', 'up')}</tr><tr><td>5 سنين</td>${L('19,5', 'up')}</tr><tr><td>10 سنين</td>${L('21', 'up')}</tr><tr><td>20 سنة</td>${L('24', 'up')}</tr><tr><td>الحد الأقصى</td>${L('30', 'up')}</tr></table>`),
    R(`<div class="k">خلصة ب 8.000 درهم بروت</div><div class="stat m">307,69</div><div class="lab">درهم بروت لكل يوم كونجي</div><div class="note">الخلصة ÷ 26 يوم. والأيام لي ما خديتيهاش كتخلص ليك ملي تخرج من الخدمة، حتى إلا كانت استقالة.</div>`),
    R(`<div class="k">POV</div><h2>خديتي 3 أيام ديال الكونجي... <em>والشاف فالواتساب: «غير سؤال صغير»</em></h2><p>الكونجي حق ديالك، والمشغل ما يقدرش يعوضو بالفلوس وانت باقي خدام.</p>`),
    R(`<h2>احسب الأيام ديالك <em>وشحال كيسواو</em></h2><p>حاسبة الكونجي فابور ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: الكونجي ديالك كتاخدو مرة وحدة ولا مقسم؟</p><div class="src">المصدر: مدونة الشغل (القانون 65-99)، المواد 231 إلى 255. مثال: خلصة ب 8.000 درهم بروت.</div>`),
  ]},
  ];
};
