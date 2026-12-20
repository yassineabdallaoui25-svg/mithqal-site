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
  const tbl = (rows, cls) => `<style>.opt td{text-align:left;font:500 34px/1.35 Plex;padding:20px 10px}.opt td:first-child{font:600 36px Mono;color:#C9A24A;width:70px}</style><table class="${cls}">${rows.map(r => `<tr>${r.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</table>`;
  const quiz = (k, h, opts, q) => T.raw(`<div class="k">${k}</div><h2 style="font-size:58px">${h}</h2>${tbl(opts, 'opt')}<p>${q}</p>`);
  const sum = (rows) => `<style>td.tot{color:#E2BD62;font-weight:600;border-top:2px solid rgba(201,162,74,.5)}</style><table>${rows.map(([a, b, t]) => `<tr><td${t ? ' class="tot"' : ''}>${a}</td><td${t ? ' class="tot"' : ''}>${b}</td></tr>`).join('')}</table>`;
  const L = (v, c) => `<td${c ? ` class="${c}"` : ''} dir="ltr" style="text-align:left">${v}</td>`;
  return [
  // Rule: CGI 2026 art. 11-II (5 000 MAD a day and 50 000 MAD a month per supplier; only the excess is added back). Supplier without VAT, so the amount paid = the expense.
  { id: '36-fisc-especes', slides: [
    T.cover('Le fisc ne reconnaît pas…', '30 000 MAD payés en espèces. <em>Le fisc en reconnaît 5 000.</em>', 'Le piège du cash entre entreprises.'),
    T.stat('5 000', 'MAD par jour et par fournisseur', 'Le maximum déductible quand tu paies en espèces. Et pas plus de 50 000 MAD par mois et par fournisseur. CGI, article 11-II.', 'La règle', true),
    T.text('Le piège', 'La facture est vraie. <em>Ça ne suffit pas.</em>', 'Travail fait, facture signée, cachet bien bleu. Mais tout ce qui dépasse le plafond est réintégré au résultat fiscal.'),
    T.raw(`<div class="k">Le cas chiffré, en MAD</div><h2>Atlas Négoce, PME fictive</h2>${sum([['Réparation payée en espèces', '30 000'], ['Part déductible', '5 000'], ['À réintégrer', '25 000', 1], ['IS en plus (20 %)', '5 000', 1]])}<p>Un seul paiement, le même jour, à un artisan sans TVA.</p>`),
    T.stat('5 000', 'MAD d’IS en plus', 'Et si la facture porte de la TVA, le droit de la récupérer est limité lui aussi (CGI, article 106-II).', 'L’addition', true),
    T.text('Le bon réflexe', 'Un virement, et <em>0 MAD</em> à réintégrer', 'Virement ou chèque barré non endossable : les 30 000 MAD sont déductibles. La liasse de billets impressionne ton cousin, pas le fisc.'),
    T.cta('Tague un entrepreneur qui paie tout en cash', 'La fiscalité des charges est dans l’Académie Mithqal. Lien en bio.', 'Source : CGI 2026, articles 11-II et 106-II. Entreprise fictive, fournisseur non soumis à la TVA, IS à 20 %.'),
  ]},
  // Numbers: assets/engine/loan.js maxLoan(40 % of net, 5 %, 25 years, no insurance), rounded down to the thousand.
  { id: '37-darija-salaire-credit', slides: [
    R(`<div class="k">الخلصة وكريدي الدار</div><h1>5.000، 7.000 ولا 9.000 درهم: شحال <em>كيسلفك البنك؟</em></h1><p>سولتونا فالتعليقات. ها الجواب.</p>`),
    R(`<div class="k">القاعدة</div><div class="stat m">40%</div><div class="lab">من الخلصة الصافية: أقصى قسط فالشهر</div><div class="note">البنك كيحسب كاع الأقساط ديالك: الدار، الطوموبيل، وحتى التيليفون.</div>`),
    R(`<div class="k">على 25 عام · 5٪ بلا TVA</div><h2>شحال تقدر <em>تاخد</em></h2><table><tr><th>الخلصة الصافية</th><th>أقصى قسط</th><th>الكريدي</th></tr><tr><td>5.000</td>${L('2.000')}${L('325.000', 'up')}</tr><tr><td>7.000</td>${L('2.800')}${L('455.000', 'up')}</tr><tr><td>9.000</td>${L('3.600')}${L('586.000', 'up')}</tr></table><p>بالدرهم، وبلا حتى كريدي آخر.</p>`),
    R(`<div class="k">عندك كريدي ديال الطوموبيل؟</div><div class="stat m">−162.000</div><div class="lab">درهم على كريدي الدار</div><div class="note">خلصة 7.000 وقسط آخر ديال 1.000 درهم: من 455.000 كتهبط لـ 293.000. الطوموبيل كلات الصالون.</div>`),
    R(`<div class="k">رد البال</div><div class="stat m">838.000</div><div class="lab">درهم لي غادي ترجّع على 455.000</div><div class="note">هادشي لي كيسلفك البنك، ماشي بالضرورة لي خاصك تاخد.</div>`),
    R(`<h2>احسب الحالة ديالك <em>فابور</em></h2><p>محاكي الكريدي فـ mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: الكرا ولا الكريدي؟</p><div class="src">مثال تقديري: نسبة ثابتة 5٪ بلا TVA، ضريبة 10٪ على الفوائد، بلا تأمين وبلا مصاريف. غير العرض ديال البنك لي كيحسب.</div>`),
  ]},
  ];
};
