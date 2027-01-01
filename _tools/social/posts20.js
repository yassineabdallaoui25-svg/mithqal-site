// 02/01/2027: n60 (darija, paie de janvier 2027, marié avec 2 enfants, 14:00, voix ElevenLabs) and n61 (darija, vrai/faux SMIG 2027, 20:00, sans voix).
// Written by the Publication (Rédacteur relancé le 01/01 à 10:15 UTC, aucun commit depuis le 14/12 ; demain vide). Darija CSS = posts16.js.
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
  const N = (s) => `<span dir="ltr" style="unicode-bidi:isolate">${s}</span>`;
  const tbl = (rows) => `<table><tr><th>البروت</th><th>2026</th><th>2027</th><th>الفرق</th></tr>${rows.map(([a, b, c, d]) => `<tr><td>${N(a)}</td><td>${N(b)}</td><td>${N(c)}</td><td class="up">${N(d)}</td></tr>`).join('')}</table>`;
  return [
  // January 2027 pay, darija, 14:00, ElevenLabs voice. Finance Law 60-26 for 2027 (BO 7568 bis, 11/12/2026). All figures from
  // assets/engine/payroll.js (private sector, 2 dependants, CNSS + AMO), run on 01/01/2027 (_tools/articles_jan27_numbers.js "ex"):
  // 10 000 gross: CNSS 268,80 ; AMO 226 ; IR 501,56 (2026) -> 42,19 (2027) ; net 9 003,64 -> 9 463,01 (+459,37).
  // 8 000: 7 373,65 -> 7 550,40 (+176,75) ; 12 000: 10 488,60 -> 11 005,27 (+516,67).
  { id: '60-darija-paie-janvier-famille', slides: [
    R(`<div class="k">الخلصة ديال يناير 2027</div><h1>مزوج وعندك ${N('2')} دراري، خلصتك ${N('10.000')}... <em>+${N('459')} درهم صافية</em></h1><p>كل شهر، بلا ما تطلب حتى زيادة.</p>`),
    R(`<div class="k">علاش؟</div><h2>الضريبة على الدخل: <em>${N('501,56')} ← ${N('42,19')} درهم</em></h2><p>فالشهر. قانون المالية 2027 طلع الجزء اللي ما فيه حتى ضريبة ل ${N('60.000')} درهم فالعام.</p>`),
    R(`<div class="k">الصافي فالشهر، مزوج و ${N('2')} دراري</div>${tbl([['8.000', '7.373,65', '7.550,40', '+176'], ['10.000', '9.003,64', '9.463,01', '+459'], ['12.000', '10.488,60', '11.005,27', '+516']])}<p>بالدرهم، فالقطاع الخاص.</p>`),
    R(`<div class="k">و CNSS و AMO؟</div><h2><em>ما تبدلوش</em></h2><p>على ${N('10.000')} بروت: ${N('268,80')} + ${N('226')} = ${N('494,80')} درهم، بحال 2026. الزيادة كاملة جات من الضريبة.</p>`),
    R(`<div class="k">POV</div><h2>جات الخلصة ديال يناير... <em>الدراري عرفو قبل منك</em></h2><p>«بابا، فين الزيادة؟»</p>`),
    R(`<h2>احسب الصافي ديالك ديال 2027 <em>فابور</em></h2><p>الحاسبة ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: كنتي عارف بلي الدراري كينقصو من الضريبة؟</p><div class="src">قانون المالية رقم ${N('60.26')} لسنة 2027 (الجريدة الرسمية ${N('7568')} مكرر، ${N('11/12/2026')}). أجير فالقطاع الخاص، مزوج و ${N('2')} دراري، مع CNSS و AMO. حساب مثقال.</div>`),
  ]},
  // SMIG January 2027, darija vrai/faux, 20:00, no voice. No decree has raised the SMIG on 1 January 2027 (site article
  // /blog/smig-2027-hausse/, 01/01/2027; web search 01/01/2027: latest decree = 2-25-983, BO 7469 of 29/12/2025, SMIG 17,92 DH/h from
  // 01/01/2026). 191 h: gross 3 422,72 ; net 3 192,03 (engine, 2026 = 2027, IR 0). Increases need a decree (Labour Code art. 356).
  { id: '61-darija-smig-2027', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>السميك <em>زاد فيناير 2027</em></h1><p>الجواب فالسلايد الجاية.</p>`),
    R(`<div class="k">غلط، حتى ل اليوم</div><h2>ما خرج حتى مرسوم جديد. <em>السميك باقي ${N('17,92')} درهم للساعة</em></h2><p>بحال 2026. الزيادة ديال السميك ما كتجيش أوتوماتيكيا: خاصها مرسوم.</p>`),
    R(`<div class="k">شحال كتقبض بالسميك؟</div><h2><em>${N('3.192,03')} درهم صافية</em></h2><p>فالشهر، على ${N('191')} ساعة: ${N('3.422,72')} درهم بروت، ناقص CNSS و AMO.</p>`),
    R(`<div class="k">وقانون المالية 2027؟</div><h2><em>والو</em> ما تبدل فالسميك</h2><p>حيت أصلا ما كانش فيه ضريبة على الدخل. الصافي بقى هو هو، بالسنتيم.</p>`),
    R(`<div class="k">POV</div><h2>بديتي 2027 كتسنى الزيادة... <em>الخلصة: «نفس الشي»</em></h2><p>وقول لينا فالتعليقات: شنو خاص يتبدل ف 2027؟</p><div class="src">مرسوم ${N('2.25.983')} (الجريدة الرسمية ${N('7469')}، ${N('29/12/2025')}): ${N('17,92')} درهم للساعة خارج الفلاحة. مدونة الشغل، المادة ${N('356')}.</div>`),
  ]},
  ];
};
