// 29/12/2026: n52 (darija, retraite CNSS plafonnée à 4 200 MAD, 14:00, voix ElevenLabs prévue) and n53 (darija, allocations familiales, 20:00).
// Written by the Direction (Rédacteur relaunched 08:38 UTC, no commit, tomorrow empty). Darija CSS = posts15.js.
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
.rtl table td{font:700 36px NA,Plex;padding:24px 10px}
.rtl table td:first-child{font:700 34px NA,Plex}
.rtl table th{font:700 28px NA,Plex;letter-spacing:0;text-transform:none}
.rtl td.up{color:#7FD99A}
.rtl table th:first-child,.rtl table td:first-child{text-align:right}
.rtl table th:last-child{text-align:left}
.rtl table td:last-child{text-align:left}
</style>`;

module.exports = (T) => {
  const R = (html) => T.raw(`${AR_CSS}<div class="rtl">${html}</div>`);
  return [
  // CNSS old-age pension (rules.js PENSION_CNSS, cnss.ma + decree 2.25.265): Pn = Tx x Sr, Sr = average of the last 96 months declared,
  // capped at 6 000 MAD; 50 % at 3 240 days, +1 point per full 216 days beyond, max 70 % (7 560 days). 312 days a year (26 x 12).
  // Sr = 6 000 (salary always above the ceiling): 20 years = 6 240 days -> 63 % -> 3 780 ; 25 years = 7 800 days -> 70 % -> 4 200 ;
  // 15 years = 4 680 days -> 56 % -> 3 360. Max = 70 % x 6 000 = 4 200 MAD gross per month.
  { id: '52-darija-retraite-cnss-plafond', slides: [
    R(`<div class="k">التقاعد ديال CNSS</div><h1>خلصتك 20.000 درهم... <em>التقاعد: 4.200 ماكسيموم</em></h1><p>واخا تخدم 40 عام.</p>`),
    R(`<div class="k">علاش؟</div><h2>CNSS كتحسب غير <em>حتى 6.000 درهم</em></h2><p>السقف ديال CNSS هو 6.000 درهم فالشهر. التقاعد كيتحسب على المعدل ديال آخر 96 شهر، وهاد المعدل ما كيفوتش 6.000.</p>`),
    R(`<div class="k">النسبة حسب أيام التصريح</div><h2>شحال <em>كتشد</em></h2><table><tr><th>سنين التصريح</th><th>النسبة</th><th>التقاعد</th></tr><tr><td>15 عام</td><td>56٪</td><td>3.360</td></tr><tr><td>20 عام</td><td>63٪</td><td>3.780</td></tr><tr><td>25 عام ولا كثر</td><td>70٪</td><td class="up">4.200</td></tr></table><div class="src">بالدرهم بروت فالشهر، على 6.000 درهم، 312 يوم مصرح بيهم فالعام.</div>`),
    R(`<div class="k">الحد الأقصى</div><div class="stat m">4.200</div><div class="lab">درهم فالشهر، 70٪ من 6.000</div><div class="note">50٪ من بعد 3.240 يوم (تقريبا 10 سنين ونص)، وكتزيد نقطة على كل 216 يوم، حتى 70٪.</div>`),
    R(`<div class="k">POV</div><h2>خدام 30 عام وكتسنى تقاعد كبير... <em>CNSS: «4.200، تفضل»</em></h2><p>الحل: توفير، ولا تقاعد تكميلي، من دابا ماشي من بعد.</p>`),
    R(`<h2>احسب التقاعد ديالك <em>فابور</em></h2><p>حاسبة التقاعد ديال CNSS ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: كنتي عارف بهاد السقف؟</p><div class="src">CNSS، معاش الشيخوخة (cnss.ma)، والمرسوم رقم <span dir="ltr" style="unicode-bidi:isolate">2.25.265</span>. القطاع الخاص، النظام العام، السن القانوني 60 عام.</div>`),
  ]},
  // CNSS family allowances (rules.js FAMILY_ALLOWANCES, decree 2.08.358 as amended by decree 2.23.715): 300 MAD per month for each of
  // the first 3 children, 100 MAD for the 4th to 6th. 4 children = 3 x 300 + 100 = 1 000 ; 6 children (max) = 1 200.
  // Conditions: 108 days declared over 6 months, salary >= 60 % of SMIG (0.60 x 17.92 x 191 = 2 053,63 MAD), children under 12
  // (18 apprentice, 21 student).
  { id: '53-darija-allocations-familiales', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>عندك 4 دراري... <em>CNSS كتعطيك 300 درهم على كل واحد؟</em></h1><p>الجواب فالسلايد الجاية.</p>`),
    R(`<div class="k">غلط</div><h2>300 درهم <em>غير للتلاتة الأولين</em></h2><p>من الولد الرابع حتى السادس: 100 درهم فالشهر لكل واحد.</p>`),
    R(`<div class="k">التعويضات العائلية فالشهر</div><h2>شحال <em>كتشد</em></h2><table><tr><th>الدراري</th><th>فالشهر</th></tr><tr><td>1</td><td>300</td></tr><tr><td>3</td><td>900</td></tr><tr><td>4</td><td>1.000</td></tr><tr><td>6 (الماكسيموم)</td><td class="up">1.200</td></tr></table><div class="src">بالدرهم. القطاع الخاص.</div>`),
    R(`<div class="k">الشروط</div><h2>باش <em>تستافد</em></h2><p>108 يوم مصرح بيهم ف 6 شهور، وخلصة على الأقل 60٪ من السميك (2.053 درهم). الدراري أقل من 12 عام، 18 إلا كان متدرب، 21 إلا كان كيقرا.</p>`),
    R(`<div class="k">POV</div><h2>الولد الرابع: <em>«علاش أنا غير 100 درهم؟»</em></h2><p>ماشي حنا، هادشي فالمرسوم.</p>`),
    R(`<h2>احسب التعويضات ديالك <em>فابور</em></h2><p>صفحة التعويضات العائلية ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: كنتي عارف بهاد الفرق؟</p><div class="src">المرسوم رقم <span dir="ltr" style="unicode-bidi:isolate">2.08.358</span> كما تم تغييره بالمرسوم رقم <span dir="ltr" style="unicode-bidi:isolate">2.23.715</span> (CNSS).</div>`),
  ]},
  ];
};
