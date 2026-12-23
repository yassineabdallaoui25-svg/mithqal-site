// 24/12/2026: n42 (FR, "Le fisc ne reconnaît pas…", 14:00) and n43 (darija, overtime, 20:00).
// Darija posts: Arabic script, right-to-left, Noto Sans Arabic (same CSS as posts10.js).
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
  // Rule: CGI 2026, art. 11-I: fines, penalties and surcharges of any kind (tax, labour law, traffic, exchange or price control) are not deductible.
  // Fictive SARL: 7 000 MAD traffic fines + 5 000 MAD late-filing surcharges = 12 000 MAD booked as expenses. Added back 12 000; IS 20 % = 2 400; real cost 14 400.
  { id: '42-fisc-amendes', slides: [
    T.cover('Le fisc ne reconnaît pas…', '12 000 MAD d’amendes. <em>Tu les paies deux fois.</em>', 'Une fois à l’État. Une fois à l’IS.'),
    T.stat('0 MAD', 'déductible', 'Amendes, pénalités et majorations de toute nature ne sont pas déductibles. CGI, article 11-I.', 'La règle', true),
    T.text('Ce qui est visé', 'PV, retards, <em>majorations</em>', 'Les PV de circulation de tes véhicules, les majorations pour déclaration ou paiement en retard, les amendes du droit du travail. Même s’ils sont bien comptabilisés en charges.'),
    T.raw(`<div class="k">Le cas chiffré, en MAD</div><h2>Souss Express, PME fictive</h2>${sum([['PV de circulation (livreurs)', '7 000'], ['Majorations de retard (TVA)', '5 000'], ['À réintégrer', '12 000', 1], ['IS en plus (20 %)', '2 400', 1]])}<p>Tout était passé en charges dans les comptes.</p>`),
    T.stat('14 400', 'MAD de coût réel', 'Les 12 000 MAD d’amendes, plus 2 400 MAD d’IS sur une charge que le fisc refuse.', 'L’addition', true),
    T.text('Le bon réflexe', 'Déclarer à l’heure, <em>c’est déjà économiser</em>', 'Calendrier fiscal suivi, déclarations faites avant l’échéance, et un rappel à tes livreurs : le feu rouge coûte 20 % plus cher que prévu.'),
    T.cta('Tague le collègue qui déclare toujours le dernier jour', 'La fiscalité des charges est dans l’Académie Mithqal. Lien en bio.', 'Source : CGI 2026, article 11-I. Entreprise fictive, IS à 20 %.'),
  ]},
  // Overtime (Code du travail, loi 65-99): beyond 44 h a week. Non-agricultural: +25 % between 6 h and 21 h, +50 % between 21 h and 6 h;
  // on the weekly rest day: +50 % and +100 %. Example: normal hour = 40 MAD gross. 10 extra hours by day: 10 x 50 = 500 MAD instead of 400.
  { id: '43-darija-heures-sup', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>الساعة الإضافية كتخلص <em>بحال الساعة العادية</em></h1><p>فكر مزيان قبل ما تشوف الجواب.</p>`),
    R(`<div class="k">الجواب: غلط</div><div class="stat m">+25%</div><div class="lab">على كل ساعة إضافية فالنهار</div><div class="note">الساعة الإضافية هي لي كتفوت 44 ساعة فالسيمانة. ومن 9 الليل ل 6 الصباح، الزيادة كتولي 50٪.</div>`),
    R(`<div class="k">ساعة عادية ب 40 درهم بروت</div><h2>شحال كتسوى <em>الساعة الإضافية؟</em></h2><table><tr><th>الوقت</th><th>الزيادة</th><th>الساعة</th></tr><tr><td>نهار عادي، فالنهار</td>${L('+25%')}${L('50', 'up')}</tr><tr><td>نهار عادي، فالليل</td>${L('+50%')}${L('60', 'up')}</tr><tr><td>نهار الراحة، فالنهار</td>${L('+50%')}${L('60', 'up')}</tr><tr><td>نهار الراحة، فالليل</td>${L('+100%')}${L('80', 'up')}</tr></table>`),
    R(`<div class="k">مثال</div><div class="stat m">500</div><div class="lab">درهم بروت على 10 ساعات إضافية</div><div class="note">ماشي 400. يعني 100 درهم كتزيد ليك، غير على الزيادة ديال 25٪.</div>`),
    R(`<div class="k">رد البال</div><h2>«غير شي ساعة صغيرة»... <em>حتى هي عندها ثمن</em></h2><p>الساعات الإضافية كتدخل فالخلصة البروت: كيتقطع منها CNSS و AMO والضريبة بحال الخلصة. شوفها فالبولتان ديالك.</p>`),
    R(`<h2>شوف الخلصة ديالك <em>سطر بسطر</em></h2><p>حاسبة الخلصة فابور ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: الساعات الإضافية عندكم كتخلص ولا كتمشي «فابور»؟</p><div class="src">المصدر: مدونة الشغل (القانون 65-99)، الساعات الإضافية. مثال: نشاط غير فلاحي، ساعة عادية ب 40 درهم بروت.</div>`),
  ]},
  ];
};
