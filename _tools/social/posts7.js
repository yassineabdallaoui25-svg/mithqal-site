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
  { id: '34-darija-cout-credit', slides: [
    R(`<div class="k">كريدي الدار</div><h1>608.000 درهم من البنك: شحال غادي <em>ترجّع بصح؟</em></h1><p>سولتونا فالتعليقات. ها الحساب.</p>`),
    R(`<div class="k">على 25 عام · 5٪ بلا TVA</div><div class="stat m">3.734</div><div class="lab">درهم كل شهر</div><div class="note">فيها الفوائد والضريبة عليها (TVA 10٪). التأمين ما محسوبش.</div>`),
    R(`<div class="k">300 قسط من بعد</div><div class="stat" style="font-size:165px">1.120.000</div><div class="lab">درهم غادي ترجّع للبنك تقريبا</div><div class="note">خديتي 608.000 درهم فالأول.</div>`),
    R(`<div class="k">شحال كلّفك الكريدي؟</div><div class="stat m">512.000</div><div class="lab">درهم ديال الفوائد والضريبة عليها</div><div class="note">شريتي دار وحدة… وخلصتي تقريبا جوج.</div>`),
    R(`<div class="k">نفس 608.000 درهم</div><h2>المدة كتبدّل <em>كلشي</em></h2><table><tr><th>المدة</th><th>القسط</th><th>كلفة الكريدي</th></tr><tr><td>15 عام</td><td>4.968</td><td class="up" dir="ltr" style="text-align:left">286.000</td></tr><tr><td>20 عام</td><td>4.182</td><td dir="ltr" style="text-align:left">396.000</td></tr><tr><td>25 عام</td><td>3.734</td><td class="hot" dir="ltr" style="text-align:left">512.000</td></tr></table><p>15 عام فبلاصة 25: كتوفّر <b style="color:#E2BD62">226.000 درهم</b>.</p>`),
    R(`<h2>احسب الحالة ديالك <em>فابور</em></h2><p>محاكي الكريدي فـ mithqal.ma، الرابط فالبيو. وقول لينا فالتعليقات: 15 ولا 25 عام؟</p><div class="src">مثال تقديري: نسبة ثابتة 5٪ بلا TVA، ضريبة 10٪ على الفوائد، بلا تأمين وبلا مصاريف الملف. غير العرض ديال البنك لي كيحسب.</div>`),
  ]},
  { id: '35-quiz-prime-fin-annee', slides: [
    quiz('Quiz · Fiche de paie', 'Salaire <em>8 000 MAD brut</em>. Prime de fin d’année : <em>8 000 MAD brut</em>. Combien de plus sur ton compte ?', [
      ['A', '8 000 MAD, la prime entière'],
      ['B', '7 274 MAD, comme ton net habituel'],
      ['C', '5 695 MAD'],
    ], 'A, B ou C ? Réponds en commentaire avant de lire la légende.'),
  ]},
  ];
};
