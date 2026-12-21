/* MITHQAL website — home loan simulator (#hloan). Maths and rules come from engine/loan.js (window.MQLoan). */
(function () {
  'use strict';
  const L = window.MQLoan, G = window.MQ_GROW || {};
  const box = document.getElementById('hloan');
  if (!L || !box) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', R = (G.t || {}).hloan || {};
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const f0 = new Intl.NumberFormat(loc, { maximumFractionDigits: 0 });
  const f1 = new Intl.NumberFormat(loc, { maximumFractionDigits: 1 });
  const en = loc.startsWith('en'), ar = loc.startsWith('ar');
  const dh = x => en ? `MAD ${f2.format(x)}` : `${f2.format(x)} ${cur}`;
  const dh0 = x => en ? `MAD ${f0.format(x)}` : `${f0.format(x)} ${cur}`;
  const pc = x => en ? `${f1.format(x)}%` : ar ? `${f1.format(x)}٪` : `${f1.format(x)} %`;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const num = el => { const v = parseFloat(String(el.value).replace(',', '.')); return v > 0 ? v : 0; };
  const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
  const $ = id => box.querySelector('#' + id), out = box.querySelector('#result');
  const q = new URLSearchParams(window.mqQuery || location.search);
  [['p', 'h-p'], ['a', 'h-a'], ['n', 'h-n']].forEach(([k, id]) => { if (+q.get(k) > 0) $(id).value = +q.get(k); });
  if (+q.get('y') > 0 && [...$('h-y').options].some(o => +o.value === +q.get('y'))) $('h-y').value = q.get('y');

  const run = () => {
    const r = L.simulate({ price: num($('h-p')), down: num($('h-a')), years: +$('h-y').value, rate: num($('h-r')), insRate: num($('h-i')),
      income: num($('h-n')), otherLoans: num($('h-o')) });
    if (!r.ok) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
    let h = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(r.monthly)}</div>
      <div class="muted num">${esc(R.sub.replace('{p}', dh(r.payment)).replace('{i}', dh(r.insurance)))}</div>
      <table><tbody>${row(R.loan, dh0(r.loan))}${row(R.pay, dh(r.payment))}${row(R.ins, dh(r.insurance))}
      ${row(R.cost, dh0(r.cost), 'tot')}${row(R.vat, dh0(r.vat))}${row(R.fy, dh0(r.firstYearInterest))}</tbody></table>`;
    if (r.debt) {
      const over = r.debt.ratio > L.RULES.maxDebtRatio + 1e-9;
      h += `<h3 style="margin-top:20px">${esc(R.debt_h)}</h3><table><tbody>${row(R.ratio, pc(r.debt.ratio * 100), over ? 'tot warn' : 'tot')}
        ${row(R.budget, dh(r.debt.budget))}${row(R.max, dh0(r.debt.maxLoan))}</tbody></table><p class="fine">${esc(over ? R.over : R.ok)}</p>`;
    }
    h += `<h3 style="margin-top:20px">${esc(R.fees_h)}</h3><table><tbody>${r.fees.lines.map(x => row(R[x.key], dh0(x.amount))).join('')}
      ${row(R.feesTotal, dh0(r.fees.total), 'tot')}${row(R.cash, dh0(r.cashNeeded), 'tot')}</tbody></table>`;
    h += `<p class="fine">${esc(r.aid ? R.aid.replace('{a}', dh0(r.aid)) : R.noaid)}</p>`;
    out.innerHTML = h;
    return true;
  };
  let used = false;
  const go = () => { if (run() && !used) { used = true; try { window.mqTrack && window.mqTrack('calc_used', { tool: 'home_loan' }); } catch (e) {} } };
  box.addEventListener('input', go); box.addEventListener('change', go); run();
})();
