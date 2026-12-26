// 27/12/2026: n48 (FR, paie de janvier 2027 avec 3 personnes à charge, 14:00, voix SIWIS) and n49 (darija, indemnité de licenciement, 20:00, sans voix).
// Written by the Publication (Rédacteur relaunched at 10:14 UTC, no commit). Darija CSS = posts13.js.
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
  const L = (v, c) => `<td${c ? ` class="${c}"` : ''} dir="ltr" style="text-align:left">${v}</td>`;
  return [
  // assets/engine/payroll.js, private sector, 3 dependants (spouse + 2 children), net per month 2026 -> 2027:
  // 8 000: 7 423,65 -> 7 550,40 (+126,75) ; 10 000: 9 053,64 -> 9 505,20 (+451,56) ; 12 000: 10 538,60 -> 11 063,60 (+525,00) ; 15 000: 12 473,85 -> 12 998,85 (+525,00).
  // Single at 10 000: 8 903,64 -> 9 346,35 (+442,71). Family reduction 600 -> 700 MAD per dependant per year (cap 6), LF 60-26 art. 74-I.
  { id: '48-janvier-2027-famille', slides: [
    T.cover('Ta paie de janvier 2027', 'Marié, 2 enfants : <em>+452 MAD net</em> par mois', 'À 10 000 MAD brut. Sans aucune augmentation.'),
    T.stat('9 054 → 9 505', 'MAD net par mois, 2026 puis 2027', 'Salarié du privé, 10 000 MAD brut, conjoint et 2 enfants à charge.', 'Le calcul', true),
    T.text('Pourquoi', 'Trois règles <em>changent en janvier</em>', 'La tranche à 0 % passe à 60 000 MAD par an. Les frais professionnels passent à 45 %. Et la réduction par personne à charge passe de 600 à 700 MAD par an.'),
    T.raw(`<div class="k">Net par mois, 3 personnes à charge</div><h2>Avant et après janvier</h2><table><tr><th>Brut</th><th>2026</th><th>2027</th></tr><tr><td>8 000</td><td>7 424</td><td style="color:#7FE0A8">7 550</td></tr><tr><td>10 000</td><td>9 054</td><td style="color:#7FE0A8">9 505</td></tr><tr><td>12 000</td><td>10 539</td><td style="color:#7FE0A8">11 064</td></tr><tr><td>15 000</td><td>12 474</td><td style="color:#7FE0A8">12 999</td></tr></table><div class="src">En MAD, arrondi. CNSS et AMO ne changent pas.</div>`),
    T.text('POV', 'La réduction par enfant monte de 100 MAD… <em>par an</em>', 'Soit 8,33 MAD par mois. Même pas un paquet de couches. Le vrai gain vient du nouveau barème.'),
    T.cta('Calcule ta paie de janvier', 'Calculateur de salaire net 2027 gratuit sur mithqal.ma, lien en bio. Choisis 2027 et ton nombre de personnes à charge.', 'Source : loi de finances n° 60-26 pour 2027 (BO n° 7568 bis du 11/12/2026), CGI art. 59 et 74. Calcul : salarié du privé, conjoint et 2 enfants à charge.'),
  ]},
  // Severance pay (Labour Code art. 52 to 55), assets/engine/jobloss.js: hourly = monthly / 191 h ; 96 h per year (years 1-5), 144 h (6-10), 192 h (11-15), 240 h (beyond).
  // CDI, at least 6 months, not for serious misconduct; base = average of the last 52 weeks.
  // 8 000 MAD gross: hourly 41,88 ; 3 years 288 h = 12 062,83 ; 7 years 768 h = 32 167,54 ; 12 years 1 584 h = 66 345,55.
  { id: '49-darija-indemnite-licenciement', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>جراو عليك من الخدمة... <em>ما عندك حتى درهم؟</em></h1><p>الجواب فالسلايد الجاية.</p>`),
    R(`<div class="k">غلط</div><div class="stat m">96</div><div class="lab">ساعة خلصة على كل عام خدمة</div><div class="note">فالخمس سنين الأولى. الحق كيبدا من بعد 6 شهور ديال الخدمة فـ CDI، إلا ما كانش خطأ جسيم.</div>`),
    R(`<div class="k">كل ما طالت الأقدمية، كيطلع</div><h2>شحال من ساعة <em>على كل عام</em></h2><table><tr><th>الأقدمية</th><th>ساعات</th></tr><tr><td>1 حتى 5 سنين</td>${L('96')}</tr><tr><td>6 حتى 10</td>${L('144')}</tr><tr><td>11 حتى 15</td>${L('192')}</tr><tr><td>كثر من 15</td>${L('240', 'up')}</tr></table>`),
    R(`<div class="k">مثال: 8.000 درهم بروت، 7 سنين</div><div class="stat m">32.167</div><div class="lab">درهم ديال التعويض</div><div class="note">ثمن الساعة (درهم):<div style="direction:ltr;unicode-bidi:isolate;text-align:right">8.000 ÷ 191 = 41,88</div>الساعات:<div style="direction:ltr;unicode-bidi:isolate;text-align:right">5 × 96 + 2 × 144 = 768</div></div>`),
    R(`<div class="k">POV</div><h2>الشاف: «سير، <em>ما عندك والو</em>»</h2><p>القانون: 32.167 درهم. والتعويض كيتحسب على معدل الخلصة ديال آخر 52 سيمانة.</p>`),
    R(`<h2>عرف شحال كيجيك <em>فابور</em></h2><p>حاسبة التعويض ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: كنتي عارف بهاد الحق؟</p><div class="src">مدونة الشغل، المواد 52 حتى 55. التعويض عن الضرر والإخطار ماشي محسوبين هنا.</div>`),
  ]},
  ];
};
