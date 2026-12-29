// 30/12/2026: n54 (FR, "Le fisc ne reconnaît pas…" : le terrain d'un local ne s'amortit pas, 14:00, voix SIWIS) and n55 (darija, 13e mois, 20:00, sans voix).
// Written by the Publication (Rédacteur fired at 09:57 UTC on 29/12, no commit, tomorrow empty). Darija CSS = posts16.js.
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
  const sum = (rows) => `<style>td.tot{color:#E2BD62;font-weight:600;border-top:2px solid rgba(201,162,74,.5)}</style><table>${rows.map(([a, b, t]) => `<tr><td${t ? ' class="tot"' : ''}>${a}</td><td${t ? ' class="tot"' : ''}>${b}</td></tr>`).join('')}</table>`;
  return [
  // Rule: CGNC, land is not depreciable (except quarries and deposits); CGI 2026 art. 10-I-F-1°: only fixed assets that lose value
  // with time or use can be depreciated (upsilon-consulting.com/amortissements-comptables-maroc/, read 29/12/2026: "Ne sont pas
  // amortissables : les terrains (sauf carrières et gisements)"; constructions 4 % to 5 %).
  // Fictive SARL buys a shop for 1 200 000 MAD, of which land 300 000 (split written in the deed). At 4 %: 1 200 000 x 4 % = 48 000 booked;
  // allowed: 900 000 x 4 % = 36 000; added back 12 000 a year; IS 20 % = 2 400 a year; over 25 years: 300 000 never deducted, 60 000 MAD of IS.
  { id: '54-fisc-terrain', slides: [
    T.cover('Le fisc ne reconnaît pas…', 'Local à 1 200 000 MAD. <em>300 000 ne s’amortiront jamais.</em>', 'Le terrain ne vieillit pas.'),
    T.stat('0 MAD', 'd’amortissement sur un terrain', 'On n’amortit que ce qui perd de la valeur avec le temps ou l’usage. Le terrain, non (sauf carrières et gisements).', 'La règle', true),
    T.raw(`<div class="k">Le cas chiffré, en MAD</div><h2>Atlas Négoce, PME fictive</h2>${sum([['Prix du local', '1 200 000'], ['dont terrain (acte)', '300 000'], ['Base amortissable', '900 000', 1], ['Amortissement à 4 % par an', '36 000', 1]])}<p>Et pas 48 000 sur le prix total.</p>`),
    T.stat('2 400', 'MAD d’IS en plus, chaque année', 'Si tu amortis les 1 200 000 MAD : 12 000 MAD réintégrés par an, à 20 % d’IS.', 'L’erreur', true),
    T.text('Le bon réflexe', 'Sépare le terrain <em>dès l’achat</em>', 'Fais écrire la part du terrain et celle de la construction dans l’acte, ou fais-la évaluer. C’est la décision qui fixe ta base amortissable pour 25 ans.'),
    T.text('POV', 'Le terrain dans ton bilan : <em>« moi, je ne vieillis pas »</em>', 'Ton comptable, lui, vieillit à chaque contrôle fiscal.'),
    T.cta('Tague l’ami qui veut acheter son local', 'Les amortissements sont dans l’Académie Mithqal. Lien en bio.', 'Source : CGNC (terrains non amortissables, sauf carrières et gisements) et CGI 2026, art. 10-I-F-1°. Entreprise fictive, constructions à 4 %, IS à 20 %.'),
  ]},
  // 13th month: the Code du travail (loi 65-99) does not impose it; it is due when the employment contract, a collective agreement,
  // the internal rules or a company usage provides it (rekrute.com, consultant: no obligation "sauf dispositions contraires" of the contract,
  // collective agreement or internal rules; sources include "simples usages et coutumes"). Taxed like salary (IR, social contributions).
  { id: '55-darija-13e-mois', slides: [
    R(`<div class="k">صحيح ولا غلط؟</div><h1>خلصتك 8.000 درهم... <em>الشهر 13 واجب: 8.000 درهم زايدين؟</em></h1><p>الجواب فالسلايد الجاية.</p>`),
    R(`<div class="k">غلط</div><h2>مدونة الشغل <em>ما كتفرضوش</em></h2><p>ما كاين حتى فصل فالقانون كيفرض على الشركة تعطي الشهر 13 ولا منحة آخر العام.</p>`),
    R(`<div class="k">ولكن</div><h2>كيولي <em>حق ديالك</em> إلا كان:</h2><p>مكتوب فعقد الخدمة، ولا فالاتفاقية الجماعية، ولا فالنظام الداخلي، ولا ولا عادة فالشركة: كيتعطى كل عام.</p>`),
    R(`<div class="k">وإلا خلصوك بيه</div><h2>ماشي صافي <em>كامل</em></h2><p>كيتقطع منو الضريبة على الدخل والاقتطاعات الاجتماعية، بحال الخلصة ديال الشهر.</p>`),
    R(`<div class="k">POV</div><h2>كتسنى الشهر 13 فدجنبر... <em>المدير: «حنا خدامين ب 12 شهر»</em></h2><p>شوف العقد ديالك قبل ما تحسب عليه.</p>`),
    R(`<h2>احسب الصافي ديال المنحة <em>فابور</em></h2><p>حاسبة منحة آخر العام ف mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: عندكم الشهر 13 فالخدمة؟</p><div class="src">مدونة الشغل (القانون <span dir="ltr" style="unicode-bidi:isolate">65.99</span>) ما كتفرضش الشهر 13. الحق كيجي من العقد، الاتفاقية الجماعية، النظام الداخلي ولا العرف ديال الشركة.</div>`),
  ]},
  ];
};
