// 26/12/2026: n46 (FR, paie de janvier 2027 : seuil d'IR, 14:00, voix SIWIS) and n47 (darija, paie de décembre sur 35 jours, 22:00, sans voix).
// Darija post: Arabic script, right-to-left, Noto Sans Arabic (same CSS as posts10/11/12.js).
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
  // IR threshold, single employee, no dependant, private sector (assets/engine/payroll.js).
  // 2026: 0 % band 40 000, prof. expenses 35 % (cap 30 000) -> IR = 0 up to 5 721,49 MAD gross a month.
  // 2027 (LF 60-26, BO 7568 bis 11/12/2026): 0 % band 60 000, prof. expenses 45 % cap 35 000 -> IR = 0 up to 8 374,74 MAD gross.
  // Monthly IR 2026 -> 2027: 6 000: 16,23 -> 0 ; 7 000: 148,97 -> 0 ; 8 000: 276,75 -> 0 ; 10 000: 601,56 -> 158,85.
  { id: '46-seuil-ir-2027', slides: [
    T.cover('Ta paie de janvier 2027', 'Zéro IR jusqu’à <em>8 374 MAD brut</em> par mois', 'Tu es en dessous ? Ta ligne IR passe à 0.'),
    T.stat('5 721 → 8 374', 'MAD brut par mois sans IR', 'Seuil 2026, puis seuil 2027. Salarié du privé, sans personne à charge.', 'Le seuil monte de 2 653 MAD', true),
    T.text('Pourquoi', 'Deux règles <em>changent en 2027</em>', 'La tranche à 0 % passe de 40 000 à 60 000 MAD de revenu net imposable par an. Les frais professionnels passent à 45 %, plafonnés à 35 000 MAD par an.'),
    T.raw(`<div class="k">IR mensuel, en MAD</div><h2>Avant et après janvier</h2><table><tr><th>Brut</th><th>IR 2026</th><th>IR 2027</th></tr><tr><td>6 000</td><td>16</td><td style="color:#7FE0A8">0</td></tr><tr><td>7 000</td><td>149</td><td style="color:#7FE0A8">0</td></tr><tr><td>8 000</td><td>277</td><td style="color:#7FE0A8">0</td></tr><tr><td>10 000</td><td>602</td><td style="color:#7FE0A8">159</td></tr></table><div class="src">Sans personne à charge. CNSS et AMO ne changent pas.</div>`),
    T.text('POV', 'Ton net monte en janvier… <em>et ton chef pense que c’est grâce à lui</em>', 'Non : c’est la loi de finances. À 8 000 MAD brut, +276,75 MAD net par mois, sans aucune augmentation.'),
    T.cta('Vérifie ta paie de janvier', 'Calculateur de salaire net 2027 gratuit sur mithqal.ma, lien en bio. Tague le collègue qui va croire à une augmentation.', 'Source : loi de finances n° 60-26 pour 2027 (BO n° 7568 bis du 11/12/2026), CGI art. 59 et 73. Calcul : célibataire, sans personne à charge.'),
  ]},
  // December pay that must last until the January pay: paid on 26/12, next pay on 30/01 -> 26/12 to 29/01 = 6 + 29 = 35 days.
  // Example: 8 000 MAD gross, 2026 rules -> net 7 273,65 (payroll.js). Per day: /30 = 242,46 ; /35 = 207,82. Per week over 5 weeks: 1 454,73.
  // January 2027 (LF 60-26): same gross -> net 7 550,40 (+276,75).
  { id: '47-darija-paie-decembre', slides: [
    R(`<div class="k">POV: خلصوك قبل راس العام</div><h1>خلصة دجنبر خاصها تكفيك <em>35 يوم</em></h1><p>والخلصة الجاية حتى لآخر يناير.</p>`),
    R(`<div class="k">الحساب</div><div class="stat m">35</div><div class="lab">يوم بين خلصة وخلصة</div><div class="note">مثال: خلصوك 26 دجنبر، والخلصة الجاية 30 يناير. شهر عادي فيه 30 يوم، هاد المرة 5 أيام زايدين، وراس العام فالوسط.</div>`),
    R(`<div class="k">صافي 7.273,65 درهم (8.000 بروت)</div><h2>شحال عندك <em>فالنهار؟</em></h2><table><tr><th>المدة</th><th>فالنهار</th></tr><tr><td>30 يوم</td>${L('242,46')}</tr><tr><td>35 يوم</td>${L('207,82', 'up')}</tr></table><p>تقريبا 35 درهم أقل كل نهار.</p>`),
    R(`<div class="k">الطريقة</div><div class="stat m">1.454,73</div><div class="lab">درهم فالسيمانة، 5 سيمانات</div><div class="note">قسم الخلصة على 5 من النهار لي كتطيح. كل سيمانة بالفلوس ديالها، وما تقيسش ديال السيمانة الجاية.</div>`),
    R(`<div class="k">خبر مزيان</div><h2>خلصة يناير <em>كتطلع</em></h2><p>من يناير 2027 الضريبة كتنقص. ب 8.000 درهم بروت، الصافي كيطلع من 7.273,65 ل 7.550,40 درهم: <span dir="ltr">+276,75</span> درهم فالشهر.</p>`),
    R(`<h2>شوف خلصة يناير ديالك <em>فابور</em></h2><p>حاسبة الخلصة 2027 ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: الخلصة عندكم كتطيح قبل راس العام ولا فآخر الشهر؟</p><div class="src">الحساب: قواعد 2026 لخلصة دجنبر، وقانون المالية <span dir="ltr">60-26</span> لخلصة يناير 2027، بلا أشخاص فالتكفل. مثال: 8.000 درهم بروت.</div>`),
  ]},
  ];
};
