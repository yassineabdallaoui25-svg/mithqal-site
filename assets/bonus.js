/* MITHQAL website — year-end bonus calculator (/xx/year-end-bonus/).
   The bonus is added to the month's salary and taxed on the monthly scale (no annual regularisation).
   Maths come from engine/payroll.js (window.MQSalary). */
(function () {
  'use strict';
  const S = window.MQSalary, G = window.MQ_GROW || {}, box = document.getElementById('bonus');
  if (!S || !box) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', R = (G.t || {}).bonus || {};
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const f0 = new Intl.NumberFormat(loc, { maximumFractionDigits: 0 });
  const dh = x => `${f2.format(x)} ${cur}`;
  const pc = x => loc.startsWith('en') ? `${f0.format(x)}%` : loc.startsWith('ar') ? `${f0.format(x)}٪` : `${f0.format(x)} %`;
  const PLUS = loc.startsWith('ar') ? '‎+' : '+', MINUS = loc.startsWith('ar') ? '‎−' : '−';
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const num = el => { const v = parseFloat(String(el.value).replace(',', '.')); return v > 0 ? v : 0; };
  const r2 = x => Math.round(x * 100) / 100;
  const ded = (r, k) => (r.deductions.find(x => x.key === k) || { monthly: 0 }).monthly;
  const g = box.querySelector('#b-g'), b = box.querySelector('#b-b'), d = box.querySelector('#b-d'), y = box.querySelector('#b-y'), out = box.querySelector('#result');
  let used = false, touched = false;
  b.addEventListener('input', () => { touched = true; });
  g.addEventListener('input', () => { if (!touched) b.value = g.value; });
  const run = () => {
    const gross = num(g), bonus = num(b), dep = +d.value || 0, year = +y.value || 2026;
    if (!(gross > 0) || !(bonus > 0)) { out.innerHTML = ''; return; }
    const a = S.calculate({ grossMonthly: gross, dependants: dep, year }), c = S.calculate({ grossMonthly: gross + bonus, dependants: dep, year });
    if (!a.ok || !c.ok) { out.innerHTML = ''; return; }
    const nb = r2(c.net.monthly - a.net.monthly), kept = nb / bonus * 100;
    const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
    out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(nb)}</div><div class="muted num">${esc(R.kept)} ${pc(kept)}</div>
      <table><tbody>${row(R.bonus, dh(bonus))}${row(R.cnss, `${MINUS} ${dh(r2(ded(c, 'cnss') - ded(a, 'cnss')))}`)}${row(R.amo, `${MINUS} ${dh(r2(ded(c, 'amo') - ded(a, 'amo')))}`)}${row(R.ir, `${MINUS} ${dh(r2(ded(c, 'incomeTax') - ded(a, 'incomeTax')))}`)}${row(R.net, dh(nb), 'tot')}</tbody></table>
      <table><tbody>${row(R.month, dh(c.net.monthly))}${row(R.usual, dh(a.net.monthly))}</tbody></table>${c.isEstimate ? `<p class="fine">${esc(R.draft)}</p>` : ''}`;
    if (!used) { used = true; try { window.mqTrack && window.mqTrack('calc_used', { tool: 'bonus' }); } catch (e) {} }
  };
  box.addEventListener('input', run); box.addEventListener('change', run); run();
})();
