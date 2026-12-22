// Darija posts: Arabic script, right-to-left, Noto Sans Arabic (body) + Amiri (titles).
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
.rtl table td:first-child{font:700 38px NA,Plex}
.rtl table th{font:700 28px NA,Plex;letter-spacing:0;text-transform:none}
.rtl td.up{color:#7FD99A}
.rtl table th:first-child,.rtl table td:first-child{text-align:right}
.rtl table th:last-child{text-align:left}
</style>`;


module.exports = (T) => {
  const R = (html) => T.raw(`${AR_CSS}<div class="rtl">${html}</div>`);
  const sum = (rows) => `<style>td.tot{color:#E2BD62;font-weight:600;border-top:2px solid rgba(201,162,74,.5)}</style><table>${rows.map(([a, b, c, t]) => `<tr><td${t ? ' class="tot"' : ''}>${a}</td><td${t ? ' class="tot"' : ''}>${b}</td><td${t ? ' class="tot"' : ''}>${c}</td></tr>`).join('')}</table>`;
  const L = (v, c) => `<td${c ? ` class="${c}"` : ''} dir="ltr" style="text-align:left">${v}</td>`;
  return [
  // Numbers: assets/engine/payroll.js (2027, private sector, no dependant). CNSS 4.48 % capped at 6 000 MAD/month, AMO 2.26 % uncapped (rules.js, cnss-rates).
  // 5 000: CNSS 224, AMO 113. 10 000: CNSS 268.80, AMO 226. 20 000: CNSS 268.80, AMO 452.
  { id: '40-darija-cnss-plafond', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>الـ CNSS كتقطع ليك <em>4,48٪ من الخلصة كاملة</em></h1><p>فكر مزيان قبل ما تشوف الجواب.</p>`),
    R(`<div class="k">الجواب: غلط</div><div class="stat m">6.000</div><div class="lab">درهم: هادا هو السقف ديال CNSS</div><div class="note">4,48٪ كتتحسب غير على 6.000 درهم الأولى من الخلصة البروت. داكشي لي فوقها ما كيتقطع منو والو ديال CNSS.</div>`),
    R(`<div class="k">شحال كيتقطع فالشهر؟</div><h2>نفس CNSS <em>من 6.000 لفوق</em></h2>${sum([['البروت', 'CNSS', 'AMO'], ['5.000', '224', '113'], ['10.000', '268,80', '226'], ['20.000', '268,80', '452', 1]])}`),
    R(`<div class="k">ولكن رد البال</div><div class="stat m">2,26٪</div><div class="lab">ديال AMO: بلا سقف</div><div class="note">AMO كتتحسب على الخلصة كاملة. ب 20.000 درهم بروت، AMO كتولي كثر من CNSS.</div>`),
    R(`<div class="k">الخلاصة</div><h2>خلصتك 20.000؟ <em>CNSS كتشوف غير 6.000</em></h2><p>والتقاعد ديال CNSS حتى هو كيتحسب على هاد السقف. يعني الفرق ما كيبانش نهار الخلصة... كيبان نهار التقاعد.</p>`),
    R(`<h2>شوف الخلصة ديالك <em>سطر بسطر</em></h2><p>حاسبة الخلصة 2027 فابور ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: كنتي عارف هاد السقف؟</p><div class="src">المصدر: CNSS، نسب الاشتراكات (4,48٪ بسقف 6.000 درهم فالشهر، AMO 2,26٪ بلا سقف). مثال: أجير فالقطاع الخاص.</div>`),
  ]},
  // Numbers: assets/engine/payroll.js, year 2027, private sector, no dependant, no bonus.
  // 8 000 gross: CNSS 268.80, AMO 180.80, IR 0, net 7 550.40. 9 000 gross: CNSS 268.80, AMO 203.40, IR 61.11, net 8 466.69. Gain 916.29.
  // Annual net taxable 67 333.60: (67 333.60 - 60 000) x 10 % = 733.36 / 12 = 61.11. LF 2027 n° 60-26 (BO n° 7568 bis, 11/12/2026).
  { id: '41-darija-zyada-dariba', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>زادوك 1.000 درهم ودخلتي فالضريبة: <em>غادي تخسر؟</em></h1><p>جملة كتسمعها فكل قهوة.</p>`),
    R(`<div class="k">الجواب: غلط</div><div class="stat m">+916</div><div class="lab">درهم صافية كتزيد ليك فالشهر</div><div class="note">من 8.000 ل 9.000 درهم بروت، بالقواعد ديال 2027.</div>`),
    R(`<div class="k">الحساب، بالدرهم</div><h2>قبل و <em>من بعد</em></h2>${sum([['', 'قبل', 'من بعد'], ['البروت', '8.000', '9.000'], ['CNSS', '268,80', '268,80'], ['AMO', '180,80', '203,40'], ['الضريبة', '0', '61,11'], ['الصافي', '7.550,40', '8.466,69', 1]])}`),
    R(`<div class="k">علاش؟</div><h2>الضريبة كتاخد غير <em>داكشي لي فات السقف</em></h2><p>فالعام، الدخل الخاضع ديالك ولّى 67.334 درهم. 60.000 الأولى معفية، و 10٪ كتطيح غير على 7.334 لي فاتوها: 61 درهم فالشهر.</p>`),
    R(`<div class="k">الخلاصة</div><h2>الزيادة <em>ماشي فخ</em></h2><p>حتى فالشطر ديال 37٪، كل درهم زايد كيبقى ليك منو أكثر من النص. واللي كيقول ليك «ما تقبلش الزيادة»... قول ليه يعطيك هو الزيادة ديالو.</p>`),
    R(`<h2>شحال كتبقى ليك <em>من الزيادة ديالك؟</em></h2><p>احسبها فابور ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: شكون قال ليك هاد الجملة؟</p><div class="src">المصدر: قانون المالية رقم 60-26 لسنة 2027، ج.ر عدد 7568 مكرر (11/12/2026). مثال: أجير فالقطاع الخاص، بلا أشخاص فالتكفل، بلا منح.</div>`),
  ]},
  ];
};
