/* MITHQAL website — tax on the sale of a property (#ptax) and VAT calculator (#vatc). Maths from engine/property.js (window.MQProperty). */
(function () {
  'use strict';
  const P = window.MQProperty, G = window.MQ_GROW || {};
  if (!P) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', T = G.t || {};
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const en = loc.startsWith('en');
  const dh = x => en ? `MAD ${f2.format(x)}` : `${f2.format(x)} ${cur}`;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const num = el => { const v = parseFloat(String(el.value).replace(',', '.')); return v > 0 ? v : 0; };
  const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
  const track = tool => { let used = false; return ok => { if (ok && !used) { used = true; try { window.mqTrack && window.mqTrack('calc_used', { tool }); } catch (e) {} } }; };

  const pb = document.getElementById('ptax');
  if (pb) {
    const R = T.ptax || {}, $ = id => pb.querySelector('#' + id), out = pb.querySelector('#result'), tr = track('property_sale_tax');
    if (Date.now() >= Date.UTC(2026, 11, 31, 23, 0, 0)) $('p-y').value = '2027';
    const run = () => {
      const bc = $('p-bc').value.trim();
      const r = P.profit({ year: +$('p-y').value, sale: num($('p-s')), sellCosts: num($('p-sc')), buy: num($('p-b')), buyCosts: bc === '' ? null : num($('p-bc')),
        coef: num($('p-k')), works: num($('p-w')), interest: num($('p-i')), mainResidence: $('p-m').checked, smallSale: $('p-small').checked });
      if (!r.ok) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
      let h = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(r.tax)}</div><div class="muted">${esc(R.basis[r.basis])}</div>
        <table><tbody>${row(R.sale, dh(r.sale))}${row(R.cost, '− ' + dh(r.cost))}${row(R.net, dh(r.net), 'tot')}
        ${r.exempt ? '' : row(R.tax20, dh(r.tax20)) + row(R.min3, dh(r.min3))}${row(R.left, dh(r.afterTax), 'tot')}</tbody></table>
        <p class="fine">${esc(bc === '' ? R.flatNote.replace('{a}', dh(r.buyCosts)) : R.realNote)}</p>`;
      out.innerHTML = h;
      return true;
    };
    const go = () => tr(run());
    pb.addEventListener('input', go); pb.addEventListener('change', go); run();
  }

  const vb = document.getElementById('vatc');
  if (vb) {
    const R = T.vatc || {}, $ = id => vb.querySelector('#' + id), out = vb.querySelector('#result'), tr = track('vat');
    const run = () => {
      const a = num($('t-a'));
      if (!a) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
      const from = $('t-f').value, rate = $('t-r').value === 'other' ? num($('t-o')) : +$('t-r').value;
      const r = P.vat(a, rate, from), o = $('t-c').selectedOptions[0], reg = (R.reg || {})[o.value];
      const info = reg ? `<p class="cmp"><b>${esc(o.textContent)}</b><br>${esc(reg)}${o.dataset.a ? ' ' + esc(R.art.replace('{a}', '\u2066' + o.dataset.a + '\u2069')) : ''}</p>` : '';
      if (!rate) {
        out.innerHTML = `<div class="k">${esc(R.price)}</div><div class="big num">${dh(r.ht)}</div><table><tbody>${row(R.vat0, dh(0))}</tbody></table>${info}`;
        return true;
      }
      out.innerHTML = `<div class="k">${esc(from === 'ttc' ? R.kHt : R.kTtc)}</div><div class="big num">${dh(from === 'ttc' ? r.ht : r.ttc)}</div>
        <table><tbody>${row(R.ht, dh(r.ht))}${row(R.vat.replace('{r}', String(rate).replace('.', en ? '.' : ',')), dh(r.vat))}${row(R.ttc, dh(r.ttc), 'tot')}</tbody></table>${info}`;
      return true;
    };
    const sync = () => { $('t-o').closest('label').hidden = $('t-r').value !== 'other'; };
    const go = () => { sync(); tr(run()); };
    // The category sets the rate; changing the rate by hand clears the category.
    $('t-c').addEventListener('input', () => { const o = $('t-c').selectedOptions[0]; if (o.value) $('t-r').value = o.dataset.r; });
    $('t-r').addEventListener('input', () => { $('t-c').value = ''; });
    vb.addEventListener('input', go); vb.addEventListener('change', go); sync(); run();

    // Search in the table of categories (accents and capitals ignored)
    const q = document.getElementById('t-q'), none = document.getElementById('t-q0');
    const plain = s => s.toLowerCase().replace(/œ/g, 'oe').normalize('NFD').replace(/[\u0300-\u036f\u064b-\u065f\u0670]/g, '').replace(/[أإآ]/g, 'ا');
    if (q) q.addEventListener('input', () => {
      const w = plain(q.value).split(/\s+/).filter(Boolean); let any = false;
      document.querySelectorAll('.vat-tbl tbody').forEach(b => {
        const head = plain(b.rows[0].textContent); let seen = false;
        b.querySelectorAll('tr[data-c]').forEach(tr => { const s = head + ' ' + plain(tr.textContent), ok = w.every(x => s.includes(x)); tr.hidden = !ok; seen = seen || ok; });
        b.hidden = !seen; any = any || seen;
      });
      none.hidden = any;
    });
  }
})();
