// 01/01/2027: n58 (FR, "Le fisc ne reconnaît pas…" : intérêts de compte courant d'associé, 14:00, voix SIWIS) and n59 (darija, vrai/faux période d'essai, 20:00, sans voix).
// Written by the Publication (Rédacteur fired at 09:57 UTC on 31/12, no commit, tomorrow empty). Darija CSS = posts16.js.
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
  const sum = (rows) => `<style>td.tot{color:#E2BD62;font-weight:600;border-top:2px solid rgba(201,162,74,.5)}</style><table>${rows.map(([a, b, t]) => `<tr><td${t ? ' class="tot"' : ''}>${a}</td><td${t ? ' class="tot"' : ''}>${b}</td></tr>`).join('')}</table>`;
  return [
  // Rule: CGI art. 10-II-A-2°: interest on shareholder advances is deductible only if the capital is fully paid up, on advances up to the
  // share capital, at a rate not above the yearly arrêté rate (based on 6-month Treasury bills of the previous year). Rate 2026: 2,15 %
  // (arrêté n° 231-26 du 06/02/2026, per upsilon-consulting.com/interets-comptes-courants-associes-maroc/, read 31/12/2026; 2025: 2,74 %).
  // Excess is added back to taxable profit (DGI). Fictive SARL: capital 300 000 fully paid, partner lends 500 000 at 6 % = 30 000 interest.
  // Deductible: 300 000 x 2,15 % = 6 450 ; added back 23 550 ; IS 20 % = 4 710 MAD.
  { id: '58-fisc-compte-courant', slides: [
    T.cover('Le fisc ne reconnaît pas…', '30 000 MAD d’intérêts versés à toi-même. <em>Le fisc en accepte 6 450.</em>', 'Ton compte courant d’associé.'),
    T.stat('2,15 %', 'taux maximum déductible en 2026', 'Tu prêtes à ta propre SARL ? Les intérêts ne sont déductibles qu’à ce taux, fixé chaque année par arrêté.', 'La règle', true),
    T.text('Deux autres limites', 'Capital <em>entièrement libéré</em>', 'Sinon, aucun intérêt n’est déductible. Et seules les avances jusqu’au montant du capital social comptent.'),
    T.raw(`<div class="k">Le cas chiffré, en MAD</div><h2>Riad Bois, SARL fictive</h2>${sum([['Capital (libéré)', '300 000'], ['Avance de l’associé à 6 %', '500 000'], ['Intérêts versés', '30 000'], ['Déductibles : 300 000 × 2,15 %', '6 450', 1]])}<p>Le reste, 23 550 MAD, est réintégré.</p>`),
    T.stat('4 710', 'MAD d’IS en plus, chaque année', '23 550 MAD réintégrés au résultat fiscal, à 20 % d’IS.', 'L’addition', true),
    T.text('POV', 'Tu te prêtes de l’argent à 6 % : <em>« c’est moi la banque »</em>', 'Le fisc : « d’accord, mais une banque à 2,15 % ».'),
    T.cta('Tague l’associé qui finance sa SARL', 'Le résultat fiscal est dans l’Académie Mithqal. Lien en bio.', 'Source : CGI 2026, art. 10-II-A-2° ; taux 2026 de 2,15 % (arrêté n° 231-26). Entreprise fictive, IS à 20 %.'),
  ]},
  // Probation (CDI), Labour Code (loi 65-99) art. 13-14, per upsilon-consulting.com/periode-essai-maroc/ (read 31/12/2026):
  // cadres 3 months, employés 1,5 month, ouvriers 15 days, renewable once. Either party may end it without indemnity; no notice in the
  // first week; after at least one week of work: 2 days' notice (paid by day, week or fortnight), 8 days (paid monthly).
  // Notice not respected = indemnity equal to the notice pay.
  { id: '59-darija-periode-essai', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>فترة التجربة: <em>المشغل يجريك نهار ما بغا، بلا إخطار؟</em></h1><p>الجواب فالسلايد الجاية.</p>`),
    R(`<div class="k">غلط، من بعد سيمانة</div><h2>فالسيمانة الأولى: إيه. <em>من بعدها: خاصو يعلمك قبل</em></h2><p>يقدر يوقف التجربة بلا تعويض ديال الطرد، ولكن من بعد سيمانة ديال الخدمة كاين الإخطار.</p>`),
    R(`<div class="k">شحال ديال الإخطار؟</div><h2><em>${N('8')} أيام</em> إلا كنتي كتخلص بالشهر</h2><p>و ${N('2')} أيام إلا كنتي كتخلص بالنهار، بالسيمانة ولا ب ${N('15')} يوم. وإلا ما احترمهش: يخلصك الأيام ديال الإخطار.</p>`),
    R(`<div class="k">شحال كتدوم التجربة؟</div><h2>الإطار: <em>${N('3')} شهور</em></h2><p>الموظف: شهر ونص. العامل: ${N('15')} يوم. وتقدر تتجدد غير مرة وحدة.</p>`),
    R(`<div class="k">POV</div><h2>النهار الثامن فالتجربة... <em>المدير: «غدا ما تجيش»</em></h2><p>نتا: «مزيان، ولكن عطيني ${N('8')} أيام ديال الإخطار». وقول لينا فالتعليقات: شحال دامت التجربة ديالك؟</p><div class="src">مدونة الشغل (القانون ${N('65.99')})، المواد ${N('13')} و ${N('14')}. عقد غير محدد المدة.</div>`),
  ]},
  ];
};
