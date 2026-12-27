// 28/12/2026: n50 (FR, paie de janvier 2027 : le gain plafonne à 500 MAD net, 14:00, voix SIWIS) and n51 (darija, démission et préavis, 20:00, sans voix).
// Written by the Publication (Rédacteur fired at 09:57 UTC, no commit, tomorrow empty). Darija CSS = posts13.js / posts14.js.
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
  // assets/engine/payroll.js, private sector, single, 0 dependants, net per month 2026 -> 2027:
  // 8 000: 7 273,65 -> 7 550,40 (+276,75) ; 10 000: 8 903,64 -> 9 346,35 (+442,71) ; 11 800: 10 259,58 -> 10 759,58 (+500,00) ;
  // 12 000: 10 388,60 -> 10 888,60 (+500) ; 20 000: 15 508,40 -> 16 008,40 (+500) ; 50 000: 33 981,26 -> 34 481,26 (+500).
  // Why: IR on 100 000 MAD of RNI = 12 000 (2026 scale) vs 6 000 (2027 scale); above 100 000 the 34 % and 37 % bands are unchanged,
  // and professional expenses are capped at 35 000 MAD in both years -> max saving 6 000 MAD a year = 500 MAD a month.
  { id: '50-janvier-2027-plafond-500', slides: [
    T.cover('Ta paie de janvier 2027', 'À 12 000 ou à 50 000 MAD brut : <em>+500 MAD net</em>', 'Le même gain. Pas un dirham de plus.'),
    T.stat('+500', 'MAD net par mois, au maximum', 'Dès 11 800 MAD brut par mois environ. Salarié du privé, sans personne à charge.', 'Le plafond', true),
    T.raw(`<div class="k">Net par mois, sans personne à charge</div><h2>Le gain <em>s’arrête net</em></h2><table><tr><th>Brut</th><th>Net 2027</th><th>Gain</th></tr><tr><td>8 000</td><td>7 550</td><td style="color:#7FE0A8">+277</td></tr><tr><td>10 000</td><td>9 346</td><td style="color:#7FE0A8">+443</td></tr><tr><td>12 000</td><td>10 889</td><td style="color:#7FE0A8">+500</td></tr><tr><td>20 000</td><td>16 008</td><td style="color:#7FE0A8">+500</td></tr><tr><td>50 000</td><td>34 481</td><td style="color:#7FE0A8">+500</td></tr></table><div class="src">En MAD, arrondi. Gain = net 2027 moins net 2026.</div>`),
    T.text('Pourquoi', 'Le nouveau barème s’arrête <em>à 100 000 MAD</em>', 'Sur 100 000 MAD de revenu net imposable par an, l’IR passe de 12 000 à 6 000 MAD. Au-delà, les taux de 34 % et 37 % ne bougent pas. Et les frais professionnels restent plafonnés à 35 000 MAD.'),
    T.text('POV', 'Ton directeur gagne 4 fois plus que toi… <em>En janvier, il gagne le même +500.</em>', 'Pour une fois, tout le monde est à égalité sur la fiche de paie.'),
    T.cta('Calcule ta paie de janvier', 'Calculateur de salaire net 2027 gratuit sur mithqal.ma, lien en bio. Choisis 2027.', 'Source : loi de finances n° 60-26 pour 2027 (BO n° 7568 bis du 11/12/2026), CGI art. 59 et 73. Avec des personnes à charge : +8,33 MAD par mois et par personne en plus.'),
  ]},
  // Notice period, CDI (décret n° 2-04-469 du 29/12/2004 ; Code du travail art. 43 and 51), rules.js WORK.notice:
  // employees and workers: 8 days (< 1 year), 1 month (1 to 5 years), 2 months (> 5 years) ; cadres: 1 / 2 / 3 months.
  // Leaving without working the notice: indemnity = pay of the notice not worked (art. 51). Example: 8 000 MAD gross, employee, 3 years -> 1 month = 8 000 MAD gross.
  { id: '51-darija-demission-preavis', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>استقلتي اليوم... <em>تقدر ما تجيش غدا؟</em></h1><p>الجواب فالسلايد الجاية.</p>`),
    R(`<div class="k">غلط</div><h2>خاصك تخدم <em>مدة الإخطار</em></h2><p>فـ CDI، الاستقالة كتبدا بالإخطار (préavis). إلا مشيتي بلا ما تكملو، الشركة تقدر تطالبك بخلصة هاديك المدة.</p>`),
    R(`<div class="k">مدة الإخطار حسب الأقدمية</div><h2>شحال <em>خاصك تبقى</em></h2><table><tr><th>الأقدمية</th><th>موظف</th><th>إطار</th></tr><tr><td>أقل من عام</td><td>8 أيام</td><td>شهر</td></tr><tr><td>1 حتى 5 سنين</td><td>شهر</td><td>2 شهور</td></tr><tr><td>كثر من 5 سنين</td><td>2 شهور</td><td class="up">3 شهور</td></tr></table>`),
    R(`<div class="k">مثال: 8.000 درهم بروت، 3 سنين، موظف</div><div class="stat m">8.000</div><div class="lab">درهم تقدر تطالبك بيها الشركة</div><div class="note">الإخطار هنا شهر واحد. إلا مشيتي غدا بلا ما تخدمو، التعويض = خلصة شهر بروت.</div>`),
    R(`<div class="k">POV</div><h2>صيفطتي الاستقالة فالواتساب: <em>«غدا ما جايش»</em></h2><p>الشركة: «مبروك... ولكن عندك شهر ديال الإخطار». إلا تافقتي مع الشركة كتابة، تقدر تمشي قبل.</p>`),
    R(`<h2>عرف الحقوق ديالك <em>فابور</em></h2><p>صفحة الاستقالة ونهاية العقد ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: كنتي عارف بهاد القاعدة؟</p><div class="src">المرسوم رقم <span dir="ltr" style="unicode-bidi:isolate">2-04-469</span> (<span dir="ltr" style="unicode-bidi:isolate">29/12/2004</span>)، مدونة الشغل المادتين 43 و 51. العقد أو الاتفاقية الجماعية يقدرو يعطيو مدة أحسن.</div>`),
  ]},
  ];
};
