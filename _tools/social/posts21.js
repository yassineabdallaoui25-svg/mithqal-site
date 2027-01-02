// 03/01/2027: n62 (FR, "Le fisc ne reconnaît pas…" : dons à une association hors liste, 14:00, voix SIWIS) and n63 (darija, vrai/faux absence injustifiée, 20:00, sans voix).
// Written by the Publication (Rédacteur fired at 10:15 UTC on 02/01, no commit since 14/12, tomorrow empty). Darija CSS = posts16.js.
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
  // Rule: CGI art. 10-I-B-2° lists the gifts deductible from IS: habous publics, Entraide nationale, associations reconnues d'utilité
  // publique (charitable, scientifique, culturel, artistique, littéraire, éducatif, sportif, enseignement, santé, environnement) with no
  // ceiling; associations having a partnership convention with the State (projects of general interest) and œuvres sociales: 2 ‰ of the
  // donor's turnover. Other gifts = libéralités, not deductible (art. 11-IV). Read in CGI 2023 (casainvest.ma/sites/default/files/CGI2023FR.pdf)
  // on 02/01/2027; ecoactu.ma (2019): the list is limitative. Fictive SARL: 50 000 MAD to the neighbourhood association (not RUP, no
  // convention) -> 0 deductible, IS 20 % -> 10 000 MAD more IS. Convention case: CA 8 000 000 x 2 ‰ = 16 000 MAD ceiling.
  { id: '62-fisc-dons', slides: [
    T.cover('Le fisc ne reconnaît pas…', '50 000 MAD donnés à l’association du quartier. <em>Déductibles : 0.</em>', 'Ton don, côté impôt.'),
    T.stat('0 MAD', 'déductible si l’association n’est pas dans la liste', 'Le CGI donne une liste précise. Un don hors liste est une libéralité : il est réintégré.', 'La règle', true),
    T.text('Ce qui passe', 'Association reconnue <em>d’utilité publique</em> : déductible', 'Aussi les Habous publics et l’Entraide nationale. Sans plafond en pourcentage.'),
    T.text('Le cas à part', 'Convention avec l’État : <em>2 ‰ du chiffre d’affaires</em>', 'Une association qui a signé une convention de partenariat avec l’État : plafond de 2 pour mille.'),
    T.raw(`<div class="k">Le cas chiffré, en MAD</div><h2>Dar Sanaa, SARL fictive</h2>${sum([['Don à l’association du quartier', '50 000'], ['Déductible', '0'], ['Réintégré au résultat', '50 000'], ['IS en plus, à 20 %', '10 000', 1]])}<p>Avec une association reconnue d’utilité publique : 10 000 MAD d’IS économisés.</p>`),
    T.text('POV', 'Tu donnes 50 000 MAD : <em>« c’est pour la bonne cause »</em>', 'Le fisc : « la cause est bonne, mais elle n’est pas sur ma liste ».'),
    T.cta('Tague le patron qui donne chaque année', 'Avant de signer le chèque, demande le statut de l’association. L’Académie Mithqal, lien en bio.', 'Source : CGI, art. 10-I-B-2° et art. 11-IV. Entreprise fictive, IS à 20 %.'),
  ]},
  // Labour Code (loi 65-99) art. 39: gross misconduct includes "l'absence non justifiée de plus de quatre jours ou de huit demi-journées
  // sur douze mois" (upsilon-consulting.com/licenciement-pour-faute-grave/, read 02/01/2027). Faute grave: no notice, no severance, no
  // damages; earned salary and untaken leave still due. Art. 62: hearing within 8 days, assisted by a staff delegate or union rep.
  // Severance avoided (art. 53): 96 h per year for years 1-5; hourly = monthly / 191 (humantal.ma). 8 000 x 96 x 5 / 191 = 20 104 MAD.
  { id: '63-darija-absence', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>غبتي <em>${N('5')} أيام</em> بلا مبرر فالعام: <em>المشغل يقدر يجريك؟</em></h1><p>الجواب فالسلايد الجاية.</p>`),
    R(`<div class="k">صحيح</div><h2>أكثر من <em>${N('4')} أيام</em> ولا <em>${N('8')} نص نهارات</em> ف ${N('12')} شهر</h2><p>الغياب بلا مبرر كيولي خطأ جسيم. والطرد بخطأ جسيم: بلا إخطار، بلا تعويض.</p>`),
    R(`<div class="k">شحال تقدر تخسر؟</div><h2>خلصتك ${N('8.000')} درهم و ${N('5')} سنين: <em>${N('20.104')} درهم</em></h2><p>هادا التعويض على الطرد اللي كيطيح. ولكن الخلصة والعطلة اللي ما خديتيش باقيين ديالك.</p>`),
    R(`<div class="k">ولكن</div><h2>خاصو يسمع ليك <em>قبل ${N('8')} أيام</em></h2><p>من نهار عرف بالغياب، ومعاك مندوب الأجراء ولا الممثل النقابي. مرض ولا ظرف؟ برر الغياب ديالك.</p>`),
    R(`<div class="k">POV</div><h2>الاثنين: «الماتش». الجمعة: «الكسكسو»... <em>الخامس: المدير كيحسب معاك</em></h2><p>قول لينا فالتعليقات: واش كتبرر الغياب ديالك ديما؟</p><div class="src">مدونة الشغل (القانون ${N('65.99')})، المواد ${N('39')} و ${N('53')} و ${N('62')}. مثال: ${N('96')} ساعة فالعام × ${N('5')} × ${N('8.000')} ÷ ${N('191')}.</div>`),
  ]},
  ];
};
