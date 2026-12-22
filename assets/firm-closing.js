/* MITHQAL website — year-end tools for accounting firms (#fres, #fdep, #fpcm, #fpro). Rules and maths: engine/closing.js (window.MQClosing).
   The asset register stays in this browser (localStorage); nothing is sent.
   Only 'input' is listened to: redrawing on 'change' (fired when a field loses focus) would swallow the click that follows. */
(function () {
  'use strict';
  const K = window.MQClosing, G = window.MQ_GROW || {};
  if (!K) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', T = G.t || {};
  const en = loc.startsWith('en'), ar = loc.startsWith('ar');
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 }), f1 = new Intl.NumberFormat(loc, { maximumFractionDigits: 2 });
  const n2 = x => (x < 0 ? '−' : '') + f2.format(Math.abs(x));
  const dh = x => (x < 0 ? '− ' : '') + (en ? `MAD ${f2.format(Math.abs(x))}` : `${f2.format(Math.abs(x))} ${cur}`);
  const pc = x => { const v = f1.format(Math.round(x * 1e6) / 1e4); return en ? `${v}%` : ar ? `${v}٪` : `${v}\u00a0%`; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const raw = el => parseFloat(String(el.value).replace(',', '.')) || 0;
  const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
  const fill = (s, o) => String(s).replace(/\{(\w+)\}/g, (m, k) => k in o ? o[k] : m);
  const D = s => new Date(s + 'T12:00:00Z');
  const df = o => new Intl.DateTimeFormat(loc === 'fr-MA' ? 'fr-FR' : loc, Object.assign({ timeZone: 'UTC' }, o));
  const dNum = en ? new Intl.DateTimeFormat('en-GB', { timeZone: 'UTC', day: '2-digit', month: '2-digit', year: 'numeric' }) : df({ day: '2-digit', month: '2-digit', year: 'numeric' }), dLong = df({ day: 'numeric', month: 'long', year: 'numeric' }), mLong = df({ month: 'long', year: 'numeric' });
  const day = s => dNum.format(D(s)).replace(/[\u200e\u200f]/g, '');
  const track = tool => { let used = false; return ok => { if (ok && !used) { used = true; try { window.mqTrack && window.mqTrack('calc_used', { tool }); } catch (e) {} } }; };
  /* CSV for Excel: numbers with the decimal mark of the page language; a leading = + - @ in a text would be run as a formula */
  const cell = v => {
    if (typeof v === 'number') return en ? v.toFixed(2) : v.toFixed(2).replace('.', ',');
    let s = String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s;
    return '"' + s.replace(/"/g, '""') + '"';
  };
  const csv = (name, lines) => {
    const a = document.createElement('a'), u = URL.createObjectURL(new Blob(['\ufeff' + lines.map(l => l.map(cell).join(';')).join('\r\n')], { type: 'text/csv;charset=utf-8' }));
    a.href = u; a.download = name + '.csv'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 4000);
    try { window.mqTrack && window.mqTrack('firm_export', { kind: 'csv' }); } catch (e) {}
  };

  /* ------------------------------------------------ taxable result */
  const rb = document.getElementById('fres');
  if (rb) {
    const R = T.fres, $ = id => document.getElementById(id), tr = track('firm_taxable_result');
    let last = null;
    const run = () => {
      const p = { paidUp: $('r-paidUp').checked, carSince2025: $('r-carSince').value === '1' };
      ['result', 'cit', 'fines', 'cash', 'noInvoice', 'gifts', 'provisions', 'otherAdd', 'carPrice', 'carMonths', 'donations', 'turnover', 'interest', 'balance', 'capital', 'rate', 'gains', 'losses', 'gainsBefore', 'lossesBefore', 'dividends', 'reversals', 'otherLess', 'deficits', 'deferred', 'depreciation']
        .forEach(k => { p[k] = raw($('r-' + k)); });
      const r = last = K.taxable(p);
      ['car', 'donations', 'interest'].forEach(k => { const x = r.add.find(a => a.id === k); $('r-s-' + k).textContent = x ? '+ ' + dh(x.v) : ''; });
      const more = r.add.filter(a => ['cash', 'noInvoice', 'gifts', 'provisions', 'otherAdd'].includes(a.id)).reduce((s, a) => s + a.v, 0);
      $('r-s-add').textContent = more ? '+ ' + dh(more) : '';
      const used = r.usedDeficits + r.usedDeferred;
      rb.querySelector('#result').innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(r.net)}</div><div class="muted">${esc(r.net > 0 ? R.profit : r.net < 0 ? R.loss : R.nil)}</div>
        <table><tbody>${row(R.start, dh(r.result))}${row(R.addT, '+ ' + dh(r.addTotal))}${row(R.lessT, '− ' + dh(r.lessTotal))}${row(R.gross, dh(r.gross), 'tot')}${used ? (r.usedDeficits ? row(R.useD, '− ' + dh(r.usedDeficits)) : '') + (r.usedDeferred ? row(R.useA, '− ' + dh(r.usedDeferred)) : '') : ''}</tbody></table>
        ${r.leftDeficits || r.lossOther || r.leftDeferred ? `<p class="cmp"><b>${esc(R.left)}</b></p><table><tbody>${r.leftDeficits ? row(R.leftD, dh(r.leftDeficits)) : ''}${r.lossOther ? row(R.leftL, dh(r.lossOther)) : ''}${r.leftDeferred ? row(R.leftA, dh(r.leftDeferred)) : ''}</tbody></table>` : ''}`;
      const line = (l, a, b, c) => `<tr${c ? ' class="tot"' : ''}><td>${esc(l)}</td><td class="num">${a}</td><td class="num">${b}</td></tr>`;
      const two = v => v < 0 ? ['', n2(-v)] : [n2(v), ''];
      $('r-table').innerHTML = `<thead><tr><th>${esc(R.head[0])}</th><th class="num">${esc(R.head[1])}</th><th class="num">${esc(R.head[2])}</th></tr></thead><tbody>
        ${line(R.start, ...two(r.result))}${r.add.map(x => line(R.id[x.id], n2(x.v), '')).join('')}${line(R.addT, n2(r.addTotal), '', true)}
        ${r.less.map(x => line(R.id[x.id], '', n2(x.v))).join('')}${line(R.lessT, '', n2(r.lessTotal), true)}${line(R.gross, ...two(r.gross), true)}
        ${r.usedDeficits ? line(R.useD, '', n2(r.usedDeficits)) : ''}${r.usedDeferred ? line(R.useA, '', n2(r.usedDeferred)) : ''}${line(R.net, ...two(r.net), true)}</tbody>`;
      return true;
    };
    $('r-csv').addEventListener('click', () => {
      const r = last, two = v => v < 0 ? ['', -v] : [v, ''];
      csv(R.file, [R.head, [R.start, ...two(r.result)]].concat(r.add.map(x => [R.id[x.id], x.v, '']), [[R.addT, r.addTotal, '']], r.less.map(x => [R.id[x.id], '', x.v]), [[R.lessT, '', r.lessTotal], [R.gross, ...two(r.gross)]],
        r.usedDeficits ? [[R.useD, '', r.usedDeficits]] : [], r.usedDeferred ? [[R.useA, '', r.usedDeferred]] : [], [[R.net, ...two(r.net)]]));
    });
    $('r-print').addEventListener('click', () => window.print());
    /* hands the result to the corporate tax page through this browser, never in the address */
    $('r-tocit').addEventListener('click', () => { try { sessionStorage.setItem('mq_firm_result', String(last.net)); } catch (e) {} });
    const go = () => tr(run());
    rb.addEventListener('input', go); run();
  }

  /* ------------------------------------------------ depreciation */
  const db = document.getElementById('fdep');
  if (db) {
    const R = T.fdep, $ = id => document.getElementById(id), KEY = 'mq_firm_assets', tr = track('firm_depreciation');
    let assets = [], plan = null, close = 12;
    try {
      const x = JSON.parse(localStorage.getItem(KEY) || '{}');
      if (Array.isArray(x.assets)) assets = x.assets.filter(a => a && typeof a.name === 'string' && R.kinds[a.kind] && K.depreciation(of(a, 12)).ok).slice(0, 500);
      if (x.close >= 1 && x.close <= 12) $('d-e').value = String(x.close);
    } catch (e) { assets = []; }
    function of(a, c) { return { cost: a.cost, date: a.date, years: a.years, method: a.method === 'declining' && R.kinds[a.kind][4] ? 'declining' : 'linear', close: c, car: a.kind === 'car' }; }
    const save = () => { try { localStorage.setItem(KEY, JSON.stringify({ assets, close })); } catch (e) {} };
    const read = () => ({ name: $('d-n').value.trim(), kind: $('d-k').value, cost: raw($('d-c')), date: $('d-d').value, method: $('d-m').value, years: raw($('d-y')) });
    const sync = () => {
      const car = $('d-k').value === 'car';
      $('d-y').closest('label').hidden = car; $('d-m').closest('label').hidden = !R.kinds[$('d-k').value][4];
      $('d-c').closest('label').querySelector('span').textContent = car ? R.priceTtc : R.price;
    };
    const run = () => {
      sync();
      close = +$('d-e').value;
      const a = read(), p = plan = K.depreciation(of(a, close)), out = db.querySelector('#result'), kind = R.kinds[a.kind];
      $('d-add').disabled = !p.ok; $('d-csv').disabled = !p.ok;
      if (!p.ok) { out.innerHTML = `<p class="muted">${esc(p.why === 'short' ? R.short : R.none)}</p>`; $('d-table').innerHTML = ''; register(); return false; }
      const f = p.rows[0], z = p.rows[p.rows.length - 1], block = p.blocked > 0;
      const lin = p.declining ? K.depreciation(Object.assign(of(a, close), { method: 'linear' })).rows[0].annuity : 0;
      /* straight-line ends after the full number of months, declining balance at the last year end */
      const endM = +a.date.slice(5, 7) - 1 + p.years * 12, end = p.declining ? z.end : K.eom(+a.date.slice(0, 4) + Math.floor((endM - 1) / 12), (endM - 1) % 12 + 1);
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(f.annuity)}</div><div class="muted">${esc(fill(R.sub, { m: f.months, d: dLong.format(D(f.end)) }))}</div>
        <table><tbody>${row(R.rate, pc(p.rate) + (p.declining ? ` (× ${f1.format(p.coef)})` : ''))}${row(R.years, p.rows.length)}${row(R.end, esc(day(end)))}${row(R.entry, esc(fill(R.dc, { d: kind[3], c: kind[2] })))}${block ? row(R.blocked, dh(p.blocked), 'tot') : ''}</tbody></table>
        ${block ? `<p class="cmp">${esc(fill(R.carNote, { c: dh(p.cap) }))}</p>` : ''}${p.declining && f.annuity > lin ? `<p class="cmp">${esc(fill(R.gain, { a: dh(f.annuity - lin) }))}</p>` : ''}`;
      const H = R.head.concat(block ? [R.blockedH] : []);
      $('d-table').innerHTML = `<thead><tr>${H.map((h, i) => `<th${i ? ' class="num"' : ''}>${esc(h)}</th>`).join('')}</tr></thead><tbody>${p.rows.map(r => `<tr><td>${esc(day(r.end))}</td><td class="num">${n2(r.base)}</td><td class="num">${pc(r.rate)}${r.equal ? `<small class="eq">${esc(R.equal)}</small>` : ''}</td><td class="num">${n2(r.annuity)}</td><td class="num">${n2(r.total)}</td><td class="num">${n2(r.left)}</td>${block ? `<td class="num">${n2(r.blocked)}</td>` : ''}</tr>`).join('')}
        <tr class="tot"><td>${esc(R.total)}</td><td></td><td></td><td class="num">${n2(p.cost)}</td><td></td><td></td>${block ? `<td class="num">${n2(p.blocked)}</td>` : ''}</tr></tbody>`;
      register();
      return true;
    };
    const plans = () => assets.map(a => ({ a, p: K.depreciation(of(a, close)) })).filter(x => x.p.ok);
    function register() {
      const list = plans(), sel = $('d-year');
      $('d-reg').hidden = !list.length; $('d-empty').hidden = !!list.length;
      if (!list.length) return;
      const ends = Array.from(new Set(list.reduce((s, x) => s.concat(x.p.rows.map(r => r.end)), []))).sort(), now = new Date().toISOString().slice(0, 10);
      const keep = ends.includes(sel.value) ? sel.value : ends.find(e => e >= now) || ends[ends.length - 1];
      sel.innerHTML = ends.map(e => `<option value="${e}">${esc(mLong.format(D(e)))}</option>`).join(''); sel.value = keep;
      const sum = [0, 0, 0, 0];
      const body = list.map(({ a, p }) => {
        const i = assets.indexOf(a), s = K.at(p, keep), v = [p.cost, s.annuity, s.total, s.left];
        if (a.date > keep) return '';
        v.forEach((x, j) => { sum[j] += x; });
        return `<tr><td><button type="button" class="firm-del" data-del="${i}" aria-label="${esc(fill(R.del, { c: a.name }))}">×</button><bdi>${esc(a.name)}</bdi></td><td class="num">${R.kinds[a.kind][1]}</td><td class="num">${esc(day(a.date))}</td>${v.map(x => `<td class="num">${n2(x)}</td>`).join('')}</tr>`;
      }).join('');
      $('d-regt').innerHTML = `<thead><tr>${R.regHead.map((h, i) => `<th${i ? ' class="num"' : ''}>${esc(h)}</th>`).join('')}</tr></thead><tbody>${body}<tr class="tot"><td>${esc(R.total)}</td><td></td><td></td>${sum.map(x => `<td class="num">${n2(x)}</td>`).join('')}</tr></tbody>`;
    }
    const lines = (a, p) => p.rows.map(r => [a.name, R.kinds[a.kind][1], day(a.date), p.cost, R.m[p.declining ? 'declining' : 'linear'], day(r.end), r.annuity, r.total, r.left, r.blocked]);
    $('d-csv').addEventListener('click', () => { const a = read(); if (plan && plan.ok) csv(R.file, [R.csvHead].concat(lines(Object.assign(a, { name: a.name || $('d-k').selectedOptions[0].textContent }), plan))); });
    $('d-regcsv').addEventListener('click', () => csv(R.regFile, [R.csvHead].concat(...plans().map(x => lines(x.a, x.p)))));
    $('d-print').addEventListener('click', () => window.print());
    $('d-add').addEventListener('click', () => {
      const a = read(), msg = $('d-msg');
      if (!a.name) { msg.textContent = R.needName; msg.hidden = false; $('d-n').focus(); return; }
      if (!plan || !plan.ok) return;
      msg.hidden = true; if (a.kind === 'car') a.years = 5;
      const i = assets.findIndex(x => x.name.toLowerCase() === a.name.toLowerCase());
      if (i >= 0) assets[i] = a; else assets.push(a);
      $('d-n').value = ''; save(); tr(run()); $('d-n').focus();
    });
    $('d-n').addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); $('d-add').click(); } });
    $('d-regt').addEventListener('click', e => { const b = e.target.closest('[data-del]'); if (b) { assets.splice(+b.dataset.del, 1); save(); register(); } });
    $('d-year').addEventListener('change', register);
    $('d-k').addEventListener('input', () => { $('d-y').value = R.kinds[$('d-k').value][0]; });
    const go = e => { if (e && e.target.id === 'd-n') return; tr(run()); if (assets.length) save(); };
    db.addEventListener('input', go); run();
  }

  /* ------------------------------------------------ chart of accounts */
  const cb = document.getElementById('fpcm');
  if (cb) {
    const R = T.fpcm, $ = id => document.getElementById(id), out = cb.querySelector('#result'), tr = track('firm_chart_of_accounts');
    const norm = s => String(s).normalize('NFD').replace(/[\u0300-\u036f\u064b-\u0652\u0640]/g, '').toLowerCase().replace(/œ/g, 'oe').replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي');
    const STOP = new Set('de du des la le les l d un une et a au aux en sur pour of the and to for on من في على و'.split(' '));
    const words = s => norm(s).split(/[^a-z0-9\u0621-\u064a]+/).filter(w => w && !STOP.has(w)).map(w => w.length > 4 && w.startsWith('ال') ? w.slice(2) : w);
    const all = Array.from(document.querySelectorAll('#p-l [data-a]')).map(li => {
      const g = li.querySelector('small');
      return { code: li.dataset.a, name: li.querySelector('span').textContent, gloss: g ? g.textContent : '', known: 'w' in li.dataset, label: words(li.querySelector('span').textContent), extra: words(li.dataset.w || '') };
    });
    const entries = Array.from(document.querySelectorAll('.pcm-e'));
    const search = (q, cls) => {
      const text = q.trim(), list = cls ? all.filter(x => x.code[0] === cls) : all;
      if (/^\d+$/.test(text)) return list.filter(x => x.code.startsWith(text) || text.length > 4 && x.code === text.slice(0, 4));
      const w = words(text);
      if (!w.length || w.join('').length < 2) return cls ? list : null;
      /* every word must start a word of the account; exact words, then the everyday words, then the shortest number come first */
      return list.map(x => {
        let s = x.known ? 2 : 0;
        for (const t of w) {
          const e = x.extra.includes(t), l = x.label.includes(t);
          if (e || l) s += (e ? 6 : 4) + (x.extra[0] === t ? 1 : 0);
          else if (x.extra.some(y => y.startsWith(t)) || x.label.some(y => y.startsWith(t))) s += 2;
          else if (/s$/.test(t) && t.length > 3 && (x.extra.includes(t.slice(0, -1)) || x.label.includes(t.slice(0, -1)))) s += 2;
          else return null;
        }
        return { x, s: s - (x.code.length - 4) * 0.5 };
      }).filter(Boolean).sort((a, b) => b.s - a.s || (a.x.code < b.x.code ? -1 : 1)).map(o => o.x);
    };
    const run = () => {
      const r = search($('p-q').value, $('p-c').value);
      if (!r) { out.innerHTML = `<p class="muted">${esc(R.start)}</p>`; return false; }
      if (!r.length) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return true; }
      const top = r.slice(0, 12), typed = $('p-q').value.trim(), dir = ar || en ? ' lang="fr" dir="ltr"' : '';
      const near = c => typed ? entries.filter(e => e.dataset.codes.split(' ').some(k => k.startsWith(c) || c.startsWith(k))).slice(0, 5) : [];
      const use = near(top[0].code);
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${r.length}</div><ul class="pcm-r">${top.map(x => `<li><b>${x.code}</b><span${dir}>${esc(x.name)}</span>${x.gloss ? `<small>${esc(x.gloss)}</small>` : ''}</li>`).join('')}</ul>
        ${r.length > top.length ? `<p class="muted">${esc(fill(R.more, { n: r.length - top.length }))}</p>` : ''}
        ${use.length ? `<p class="cmp"><b>${esc(R.entries)} (${top[0].code})</b></p><div class="pcm-l">${use.map(e => `<a href="#${e.id}" data-e="${e.id}">${esc(e.querySelector('summary').textContent)}</a>`).join('')}</div>` : ''}`;
      return true;
    };
    out.addEventListener('click', e => { const a = e.target.closest('[data-e]'); if (a) document.getElementById(a.dataset.e).open = true; });
    const open = () => { const e = /^#e-\d+$/.test(location.hash) && document.getElementById(location.hash.slice(1)); if (e) { e.open = true; e.scrollIntoView(); } };
    /* entries follow the amount and the VAT rate */
    const amounts = () => {
      const h = Math.max(0, raw($('p-h'))), v = Math.round(h * +$('p-t').value) / 100;
      document.querySelectorAll('#p-e [data-h]').forEach(td => {
        const x = Math.round((h * +td.dataset.h + v * +td.dataset.v) * 100) / 100;
        td.textContent = n2(x); td.dataset.x = x; td.closest('tr').hidden = !x && !+td.dataset.h && h > 0;   // no VAT line at 0%
      });
    };
    $('p-e').addEventListener('click', e => {
      const b = e.target.closest('[data-copy]'); if (!b) return;
      const text = Array.from(b.closest('details').querySelectorAll('tbody tr')).filter(r => !r.hidden).map(r => Array.from(r.children).map(td => td.dataset.x !== undefined ? (en ? td.dataset.x : td.dataset.x.replace('.', ',')) : td.textContent.trim()).join('\t')).join('\n');
      const done = () => { const o = b.dataset.o = b.dataset.o || b.textContent; b.textContent = R.copied; setTimeout(() => { b.textContent = o; }, 1500); };
      const old = () => { const a = document.createElement('textarea'); a.value = text; document.body.appendChild(a); a.select(); try { document.execCommand('copy') && done(); } catch (x) {} a.remove(); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, old); else old();
    });
    $('p-h').addEventListener('input', amounts); $('p-t').addEventListener('change', amounts);
    const go = () => tr(run());
    cb.addEventListener('input', go); window.addEventListener('hashchange', open);
    amounts(); run(); open();
  }

  /* ------------------------------------------------ VAT pro rata */
  const vb = document.getElementById('fpro');
  if (vb) {
    const R = T.fpro, $ = id => document.getElementById(id), out = vb.querySelector('#result'), tr = track('firm_vat_pro_rata');
    const run = () => {
      const g = k => raw($('v-' + k)), r = K.prorata({ taxable: g('taxable'), vat: g('vat'), credit: g('credit'), rate: g('rate'), exempt: g('exempt'), outside: g('outside') });
      if (!r.ok) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
      const buy = Math.max(0, g('buy')), ded = Math.round(buy * r.ratio * 100) / 100, first = Math.min(100, Math.max(0, g('first'))) / 100, v = Math.max(0, g('assetVat'));
      let h = `<div class="k">${esc(R.k)}</div><div class="big num">${pc(r.ratio)}</div><div class="muted">${esc(R.sub)}</div><table><tbody>${row(R.top, dh(r.top))}${r.notional ? row(R.notional, dh(r.notional)) : ''}${row(R.out, dh(r.out))}${row(R.all, dh(r.all), 'tot')}</tbody></table>`;
      if (buy) h += `<table><tbody>${row(R.ded, dh(ded))}${row(R.lost, dh(buy - ded))}</tbody></table>`;
      if (v) {
        const a = K.adjust(v, first, r.ratio);
        h += `<p class="cmp"><b>${esc(R.adjH)}</b></p><table><tbody>${row(R.taken, dh(a.taken))}${row(R.full, dh(a.full))}${row(R.gap, esc(fill(R.pts, { g: (a.gap < 0 ? '− ' : '+ ') + f1.format(Math.abs(a.gap * 100)) })))}${a.moves ? row(a.amount > 0 ? R.more : R.back, dh(Math.abs(a.amount)), 'tot') : ''}</tbody></table><p class="cmp">${esc(a.moves ? R.fifth : R.stay)}</p>`;
      }
      out.innerHTML = h;
      return true;
    };
    const go = () => tr(run());
    vb.addEventListener('input', go); run();
  }
})();
