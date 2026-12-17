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
  return [
  { id: '32-darija-salaire-2027', slides: [
    R(`<div class="k">قانون المالية 2027</div><h1>يناير 2027: الخلصة ديالك <em>غادي تزيد</em>… ولا لا؟</h1><p>شوف شحال غادي تربح على حساب الصالير ديالك.</p>`),
    R(`<div class="k">شنو تبدّل؟</div><h2>الضريبة على الدخل <em>نقصات</em></h2><p>الجزء المعفي من الضريبة طلع من 40.000 حتى لـ <b style="color:#E2BD62">60.000 درهم فالعام</b>. يعني جزء أكبر من الصالير ما بقاش كيتخلص عليه الضريبة.</p>`),
    R(`<div class="k">الصالير البروت ← شحال كتربح فالشهر</div><h2>الفرق بين 2026 و 2027</h2><table><tr><th>البروت</th><th>الربح الصافي</th></tr><tr><td>6.000 درهم</td><td class="up" dir="ltr" style="text-align:left">+16</td></tr><tr><td>8.000 درهم</td><td class="up" dir="ltr" style="text-align:left">+277</td></tr><tr><td>10.000 درهم</td><td class="up" dir="ltr" style="text-align:left">+443</td></tr><tr><td>15.000 درهم</td><td class="up" dir="ltr" style="text-align:left">+500</td></tr></table>`),
    R(`<div class="k">6.000 درهم بروت</div><div class="stat">+16</div><div class="lab">درهم فالشهر… يعني جوج كيسان د أتاي</div><div class="note">علاش قليل؟ حيت هاد الصالير كان أصلا كيخلص ضريبة صغيرة بزاف.</div>`),
    R(`<div class="k">8.000 درهم بروت</div><div class="stat">+3.321</div><div class="lab">درهم فالعام</div><div class="note">277 درهم كل شهر: 7.273,65 فـ 2026، و 7.550,40 فـ 2027. ماشي بزاف، ولكن ماشي والو.</div>`),
    R(`<h2>احسب الخلصة ديالك <em>ديال 2027</em></h2><p>الحاسبة مجانية فـ mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: شنو غادي دير بالزيادة؟</p><div class="src">مثال: أجير فالقطاع الخاص، بلا أشخاص فالتكفل. المصدر: قانون المالية 60-26 لسنة 2027، الجريدة الرسمية 7568 مكرر (11/12/2026).</div>`),
  ]},
  { id: '33-quiz-tva-vendeur', slides: [
    quiz('Quiz · TVA', 'Le vendeur : « 1 200 MAD TTC, TVA 20 %, donc <em>960 HT</em>. » Il a raison ?', [
      ['A', 'Oui, 960 MAD HT'],
      ['B', 'Non, 1 000 MAD HT'],
      ['C', 'Non, 1 080 MAD HT'],
    ], 'A, B ou C ? Réponds en commentaire avant de lire la légende.'),
  ]},
  ];
};
