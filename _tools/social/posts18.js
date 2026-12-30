// 31/12/2026: n56 (darija, paie de janvier 2027, 14:00, voix ElevenLabs) and n57 (darija, vrai/faux 1er janvier, 20:00, sans voix).
// Written by the Publication (Rédacteur relaunched 30/12 10:14 UTC, tomorrow empty). Darija CSS = posts16.js.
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
  const tbl = (rows) => `<table><tr><th>البروت</th><th>2026</th><th>2027</th></tr>${rows.map(([a, b, c]) => `<tr><td>${N(a)}</td><td>${N(b)}</td><td class="up">${N(c)}</td></tr>`).join('')}</table>`;
  return [
  // January 2027 pay, darija, 14:00, ElevenLabs voice. Finance Law 60-26 for 2027 (BO 7568 bis, 11/12/2026): exempt band 60 000 MAD/year
  // (40 000 in 2026), professional expenses 45 % capped 35 000. Net figures from assets/engine/payroll.js (private sector, no dependant):
  // 4 000: 3 730,40 -> 3 730,40 ; 6 000: 5 579,37 -> 5 595,60 (+16,23) ; 8 000: 7 273,65 -> 7 550,40 (+276,75) ; 10 000: 8 903,64 -> 9 346,35 (+442,71).
  { id: '56-darija-paie-janvier-2027', slides: [
    R(`<div class="k">الخلصة ديال يناير 2027</div><h1>خلصتك ${N('8.000')} درهم بروت... <em>+${N('276')} درهم صافية كل شهر</em></h1><p>بلا ما تطلب حتى زيادة من المدير.</p>`),
    R(`<div class="k">علاش؟</div><h2>قانون المالية 2027 <em>نقص الضريبة على الدخل</em></h2><p>الجزء اللي ما فيه حتى ضريبة طلع من ${N('40.000')} ل ${N('60.000')} درهم فالعام، والمصاريف المهنية ولات ${N('45')}٪.</p>`),
    R(`<div class="k">الصافي فالشهر، بالدرهم</div>${tbl([['6.000', '5.579,37', '5.595,60'], ['8.000', '7.273,65', '7.550,40'], ['10.000', '8.903,64', '9.346,35']])}<p>${N('10.000')} بروت: <em>+${N('442')} درهم</em> فالشهر.</p>`),
    R(`<div class="k">وخلصتك ${N('4.000')}؟</div><h2><em>والو</em> ما غادي يتبدل</h2><p>حيت أصلا ما كنتي كتخلص حتى ضريبة على الدخل: ${N('3.730,40')} درهم صافية ف 2026 و ف 2027.</p>`),
    R(`<div class="k">POV</div><h2>جات الخلصة ديال يناير... <em>«شكون زادني؟»</em></h2><p>ماشي المدير. قانون المالية.</p>`),
    R(`<h2>احسب الصافي ديالك ديال 2027 <em>فابور</em></h2><p>الحاسبة ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: كنتي عارف بهاد الزيادة؟</p><div class="src">قانون المالية رقم ${N('60.26')} لسنة 2027 (الجريدة الرسمية ${N('7568')} مكرر، ${N('11/12/2026')}). أجير فالقطاع الخاص، بلا تكاليف عائلية، مع CNSS و AMO.</div>`),
  ]},
  // 1 January, darija vrai/faux, 20:00, no voice. Private sector: 1 January is not a paid public holiday (only in public administrations):
  // decree 2-04-426 list (medias24.com 23/12/2015; upsilon-consulting.com/jours-feries-au-maroc-les-dates/, updated 21/11/2026: 14 paid
  // holidays in the private sector in 2026, 1 January "Non" for private). Employer may ask staff to work on 1 January unless a collective
  // agreement (e.g. banks) or internal rules say otherwise (medias24). Working a paid holiday: day's wage + indemnity of the same amount
  // (Labour Code art. 224 / 226, per upsilon).
  { id: '57-darija-1er-janvier', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>فاتح يناير: <em>عطلة مخلصة فالقطاع الخاص؟</em></h1><p>الجواب فالسلايد الجاية.</p>`),
    R(`<div class="k">غلط</div><h2>فالقطاع الخاص، فاتح يناير <em>ماشي عطلة مخلصة</em></h2><p>هو عطلة غير فالإدارات العمومية. فالشركة الخاصة، المشغل يقدر يطلب منك تجي تخدم.</p>`),
    R(`<div class="k">الاستثناء</div><h2>إلا كانت <em>الاتفاقية الجماعية</em> ولا النظام الداخلي كيعطيوه</h2><p>بحال بعض القطاعات (الأبناك مثلا). شوف شنو مكتوب عندكم.</p>`),
    R(`<div class="k">العطل المخلصة فالخاص</div><h2><em>${N('14')} يوم</em> ف 2026</h2><p>بحال 11 يناير، 14 يناير (إيض يناير)، فاتح ماي، عيد العرش، والأعياد الدينية.</p>`),
    R(`<div class="k">خدمتي نهار عطلة مخلصة؟</div><h2>خلصة النهار <em>+ تعويض بحالها</em></h2><p>يعني النهار كيتخلص جوج مرات.</p>`),
    R(`<div class="k">POV</div><h2>31 دجنبر فالليل... <em>المدير: «غدا خدمة عادية»</em></h2><p>شوف النظام الداخلي قبل ما تخطط للسهرة. وقول لينا فالتعليقات: غدا خدامين ولا لا؟</p><div class="src">مرسوم ${N('2.04.426')} (لائحة العطل المؤدى عنها) كما تغير، ومدونة الشغل (المواد ${N('217')} و ${N('224')} و ${N('226')}). فاتح يناير عطلة غير فالإدارات العمومية.</div>`),
  ]},
  ];
};
