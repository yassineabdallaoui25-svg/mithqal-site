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
  // Numbers: assets/engine/payroll.js, year 2026 vs 2027, 10 000 MAD gross, private sector, no dependant, no bonus.
  // 2026: CNSS 268.80, AMO 226, IR 601.56, net 8 903.64. 2027: IR 158.85, net 9 346.35. Gain 442.71 / month, 5 312.52 / year.
  // Rules: LF 2027 n° 60-26 (BO n° 7568 bis, 11/12/2026): 0 % up to 60 000 MAD a year, professional expenses 45 % capped at 35 000 MAD.
  { id: '38-paie-janvier-2027', slides: [
    T.cover('Ta paie de janvier 2027', '10 000 MAD brut : ton IR passe de <em>602 à 159 MAD.</em>', '3 lignes à vérifier sur ta fiche de paie.'),
    T.stat('268,80', 'MAD de CNSS : ça ne bouge pas', '4,48 % du salaire, plafonné à 6 000 MAD. Même ligne en décembre et en janvier.', 'Ligne 1 · CNSS', true),
    T.stat('226', 'MAD d’AMO : ça ne bouge pas', '2,26 % de tout le brut, sans plafond.', 'Ligne 2 · AMO', true),
    T.stat('159', 'MAD d’IR, contre 602 en 2026', 'La part exonérée passe de 40 000 à 60 000 MAD par an, et les frais professionnels montent à 45 % (plafond 35 000 MAD).', 'Ligne 3 · IR', true),
    T.raw(`<div class="k">Ton net, en MAD</div><h2>Ce qui arrive <em>sur ton compte</em></h2>${sum([['', '2026', '2027'], ['Brut', '10 000', '10 000'], ['CNSS + AMO', '494,80', '494,80'], ['IR', '601,56', '158,85'], ['Net', '8 903,64', '9 346,35', 1]])}<p>+443 MAD par mois, soit 5 312 MAD par an.</p>`),
    T.text('Le test', 'Ton IR de janvier est le même qu’en décembre ? <em>Pose la question.</em>', 'Ce n’est pas un cadeau au fisc : c’est souvent le logiciel de paie pas encore mis à jour. Demande à ta RH, poliment, avant le café.'),
    T.cta('Vérifie ta fiche de paie gratuitement', 'Le calculateur de salaire 2027 de l’Académie Mithqal, lien en bio.', 'Source : loi de finances n° 60-26 pour 2027, BO n° 7568 bis du 11/12/2026 ; taux CNSS et AMO. Exemple : salarié du privé, sans personne à charge, sans prime.'),
  ]},
  // Numbers: assets/engine/loan.js. payment(455 000, 5 %, 25 years) = 2 794 MAD (VAT 10 % on interest, no insurance), total 838 229 MAD.
  // Saving 2 800 MAD a month with no return: 455 000 / 2 800 = 162.5 months = 13.5 years. Follows post 37 (7 000 MAD net -> 455 000 MAD).
  { id: '39-darija-dar-bla-kridi', slides: [
    R(`<div class="k">الدار: كريدي ولا توفير؟</div><h1>بغيتي دار <em>بلا كريدي؟</em> شحال خاصك تصبر؟</h1><p>سولتونا فالتعليقات. ها الحساب.</p>`),
    R(`<div class="k">المثال</div><div class="stat m">455.000</div><div class="lab">درهم: ثمن الدار فالمثال ديالنا</div><div class="note">هو الكريدي لي كيعطيه البنك لخلصة صافية ديال 7.000 درهم.</div>`),
    R(`<div class="k">الطريق 1 · الكريدي</div><div class="stat m">25 عام</div><div class="lab">قسط ديال 2.794 درهم فالشهر</div><div class="note">فالمجموع كترجّع 838.000 درهم تقريبا، منها 383.000 ديال الفوائد والضريبة عليها.</div>`),
    R(`<div class="k">الطريق 2 · التوفير</div><div class="stat m">13,5 عام</div><div class="lab">إلا حطيتي 2.800 درهم كل شهر</div><div class="note"><span dir="ltr">455.000 ÷ 2.800 = 162,5</span> شهر. بلا فوائد.</div>`),
    R(`<div class="k">ولكن رد البال</div><h2>حتى التوفير <em>عندو ثمن</em></h2><p>13 عام ونص وانت كتخلص الكرا، والثمن ديال الدار يقدر يطلع. والكريدي عندو ثمن ظاهر: 383.000 درهم.</p>`),
    R(`<h2>تصبر ولا <em>تسلف؟</em></h2><p>احسب الحالة ديالك فابور ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات شنو اخترتي.</p><div class="src">مثال تقديري: نسبة ثابتة 5٪ بلا TVA، ضريبة 10٪ على الفوائد، بلا تأمين، بلا مصاريف الشرا، وبلا ربح على التوفير.</div>`),
  ]},
  ];
};
