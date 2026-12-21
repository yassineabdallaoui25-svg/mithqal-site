/* MITHQAL website — tax on rental income calculator (#rtax). Rules and maths come from engine/rent.js (window.MQRent). */
(function () {
  'use strict';
  const RT = window.MQRent, G = window.MQ_GROW || {};
  const box = document.getElementById('rtax');
  if (!RT || !box) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', R = (G.t || {}).rtax || {};
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const f1 = new Intl.NumberFormat(loc, { maximumFractionDigits: 1 });
  const en = loc.startsWith('en'), ar = loc.startsWith('ar');
  const dh = x => en ? `MAD ${f2.format(x)}` : `${f2.format(x)} ${cur}`;
  const pc = x => en ? `${f1.format(x)}%` : ar ? `${f1.format(x)}٪` : `${f1.format(x)} %`;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const num = el => { const v = parseFloat(String(el.value).replace(',', '.')); return v > 0 ? v : 0; };
  const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
  const $ = id => box.querySelector('#' + id), out = box.querySelector('#result');
  const q = new URLSearchParams(window.mqQuery || location.search);
  if (+q.get('r') > 0) $('r-r').value = +q.get('r');
  if (+q.get('b') > 0) $('r-b').value = +q.get('b');
  // from 1 January 2027 (Morocco time) the 2027 rules are the ones in force
  if (q.get('y') === '2026' || q.get('y') === '2027') $('r-y').value = q.get('y');
  else if (Date.now() >= Date.UTC(2026, 11, 31, 23, 0, 0)) $('r-y').value = '2027';

  const run = () => {
    const year = +$('r-y').value, rent = num($('r-r')), gross = num($('r-b')), dep = +$('r-d').value || 0;
    const r = RT.simulate({ year, rentAnnual: rent * 12, grossMonthly: gross, dependants: dep });
    if (!r.ok) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
    let h = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(r.scaleTax)}</div>
      <div class="muted num">${esc(R.sub.replace('{m}', dh(r.scaleTax / 12)).replace('{p}', pc(r.scaleRate * 100)))}</div>
      <table><tbody>${row(R.gross, dh(r.rentAnnual))}${row(R.allow, '− ' + dh(r.rentAnnual - r.netRent))}${row(R.net, dh(r.netRent), 'tot')}
      ${gross > 0 ? row(R.marginal, pc(r.marginalRate * 100)) : ''}${row(R.flat, dh(r.flatTax))}</tbody></table>
      <p class="fine">${esc(r.best === 'flat' ? R.bestFlat : R.bestScale)}</p>`;
    h += `<p class="fine">${esc(r.withholding.rate ? R.wh.replace('{p}', pc(r.withholding.rate * 100)).replace('{a}', dh(r.withholding.amount))
      : R.noWh.replace('{s}', dh(r.withholding.exemptUpTo)))}</p>`;
    out.innerHTML = h;
    return true;
  };
  let used = false;
  const go = () => { if (run() && !used) { used = true; try { window.mqTrack && window.mqTrack('calc_used', { tool: 'rental_income_tax' }); } catch (e) {} } };
  box.addEventListener('input', go); box.addEventListener('change', go); run();
})();
