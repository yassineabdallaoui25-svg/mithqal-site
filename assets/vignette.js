/* MITHQAL website — vehicle tax (vignette) calculator (#vtax). Rules and maths come from engine/vehicle.js (window.MQVehicle). */
(function () {
  'use strict';
  const V = window.MQVehicle, G = window.MQ_GROW || {};
  const box = document.getElementById('vtax');
  if (!V || !box) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', R = (G.t || {}).vtax || {};
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const en = loc.startsWith('en');
  const dh = x => en ? `MAD ${f2.format(x)}` : `${f2.format(x)} ${cur}`;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
  const $ = id => box.querySelector('#' + id), out = box.querySelector('#result');
  const q = new URLSearchParams(window.mqQuery || location.search);
  if (+q.get('cv') > 0) $('v-cv').value = +q.get('cv');
  if (['petrol', 'diesel', 'hybrid', 'electric'].includes(q.get('f'))) $('v-f').value = q.get('f');

  const run = () => {
    const cv = parseInt($('v-cv').value, 10), fuel = $('v-f').value, days = Math.max(0, parseInt($('v-d').value, 10) || 0);
    if (!(cv > 0)) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
    const r = V.simulate({ cv, fuel, daysLate: days });
    if (r.exempt) { out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(0)}</div><p>${esc(R.exempt)}</p>`; return true; }
    let h = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(r.tax)}</div><div class="muted">${esc(R.bands[r.band])}</div>`;
    if (days > 0) {
      h += `<table><tbody>${row(R.tax, dh(r.tax))}${row(R.penalty, dh(r.late.penalty))}${row(R.surcharge, dh(r.late.surcharge))}
        ${r.late.extra > r.late.penalty + r.late.surcharge + 0.001 ? row(R.min, dh(r.late.extra)) : ''}${row(R.total, dh(r.late.total), 'tot warn')}</tbody></table>
        <p class="fine">${esc(R.lateNote)}</p>`;
    } else h += `<p class="fine">${esc(R.onTime)}</p>`;
    out.innerHTML = h;
    return true;
  };
  let used = false;
  const go = () => { if (run() && !used) { used = true; try { window.mqTrack && window.mqTrack('calc_used', { tool: 'vehicle_tax' }); } catch (e) {} } };
  box.addEventListener('input', go); box.addEventListener('change', go); run();
})();
