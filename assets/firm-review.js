/* MITHQAL website — review tools for accounting firms (#fdel, #fmat, #fchk). Rules and maths: engine/review.js (window.MQReview).
   Invoices, pasted lists and client files stay in this browser (localStorage for #fdel and #fchk); nothing is sent.
   Forms listen to 'input' only: redrawing on 'change' (fired when a field loses focus) would swallow the click that follows. */
(function () {
  'use strict';
  const V = window.MQReview, G = window.MQ_GROW || {};
  if (!V) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', T = G.t || {};
  const en = loc.startsWith('en'), ar = loc.startsWith('ar');
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 }), f1 = new Intl.NumberFormat(loc, { maximumFractionDigits: 2 });
  const n2 = x => (x < 0 ? '−' : '') + f2.format(Math.abs(x));
  const dh = x => en ? `MAD ${f2.format(x)}` : `${f2.format(x)} ${cur}`;
  const pc = x => { const v = f1.format(Math.round(x * 1e6) / 1e4); return en ? `${v}%` : ar ? `${v}٪` : `${v}\u00a0%`; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const raw = el => parseFloat(String(el.value).replace(',', '.')) || 0;
  const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
  const fill = (s, o) => String(s).replace(/\{(\w+)\}/g, (m, k) => k in o ? o[k] : m);
  const D = s => new Date(s + 'T12:00:00Z');
  const df = (o, l) => new Intl.DateTimeFormat(l || (loc === 'fr-MA' ? 'fr-FR' : loc), Object.assign({ timeZone: 'UTC' }, o));
  const dNum = df({ day: '2-digit', month: '2-digit', year: 'numeric' }, en ? 'en-GB' : ''), dLong = df({ day: 'numeric', month: 'long', year: 'numeric' }, en ? 'en-GB' : ''), mLong = df({ month: 'long', year: 'numeric' });
  const day = s => s ? dNum.format(D(s)).replace(/[\u200e\u200f]/g, '') : '';
  const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
  const track = tool => { let used = false; return ok => { if (ok && !used) { used = true; try { window.mqTrack && window.mqTrack('calc_used', { tool }); } catch (e) {} } }; };
  const load = (key, none) => { try { const x = JSON.parse(localStorage.getItem(key)); return x === null ? none : x; } catch (e) { return none; } };
  const store = (key, v) => { try { localStorage.setItem(key, JSON.stringify(v)); } catch (e) {} };
  /* CSV for Excel: numbers with the decimal mark of the page language; a leading = + - @ in a text would be run as a formula */
  const cell = v => {
    if (typeof v === 'number') return en ? String(v) : String(v).replace('.', ',');
    let s = String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s;
    return '"' + s.replace(/"/g, '""') + '"';
  };
  const csv = (name, lines) => {
    const a = document.createElement('a'), u = URL.createObjectURL(new Blob(['\ufeff' + lines.map(l => l.map(cell).join(';')).join('\r\n')], { type: 'text/csv;charset=utf-8' }));
    a.href = u; a.download = name + '.csv'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 4000);
    try { window.mqTrack && window.mqTrack('firm_export', { kind: 'csv' }); } catch (e) {}
  };
  /* amounts as Excel shows them: 12 000,50 ; 12.000,50 ; 12,000.50 ; (150) or -150 */
  const amount = s => {
    let t = String(s).replace(/[^\d,.\-()−]/g, ''); if (!/\d/.test(t)) return NaN;
    const neg = /[-−(]/.test(t); t = t.replace(/[-−()]/g, '');
    const c = t.lastIndexOf(','), p = t.lastIndexOf('.'), last = Math.max(c, p);
    if (last >= 0) {
      const sep = t[last], many = t.split(sep).length > 2, both = c >= 0 && p >= 0;
      /* one kind of separator followed by exactly 3 digits is read as thousands */
      const thousands = many || !both && t.length - last === 4 && last <= 3 && t[0] !== '0';
      t = thousands ? t.replace(/[.,]/g, '') : t.slice(0, last).replace(/[.,]/g, '') + '.' + t.slice(last + 1);
    }
    return (neg ? -1 : 1) * parseFloat(t);
  };
  const date = s => {
    const t = String(s || '').trim(); let m = /^(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})/.exec(t);
    if (!m) { m = /^(\d{1,2})[-/.](\d{1,2})[-/.](\d{4}|\d{2})$/.exec(t); if (m) m = [0, m[3].length === 2 ? '20' + m[3] : m[3], m[2], m[1]]; }
    const d = m ? `${m[1]}-${String(m[2]).padStart(2, '0')}-${String(m[3]).padStart(2, '0')}` : '';
    return V.valid(d) ? d : '';
  };
  const table = text => String(text).split(/\r?\n/).filter(l => l.trim()).map(l => l.split(l.includes('\t') ? '\t' : ';').map(c => c.trim().replace(/^"|"$/g, '')));

  /* ------------------------------------------------ payment terms */
  const pb = document.getElementById('fdel');
  if (pb) {
    const R = T.fdel, $ = id => document.getElementById(id), KEY = 'mq_firm_invoices', tr = track('firm_payment_terms'), out = pb.querySelector('#result');
    const clean = x => x && typeof x === 'object' && V.payment({ issued: x.i, delivered: x.l || '', amount: x.a, days: x.d, paid: x.p || '' }, 's').ok;
    let saved = load(KEY, {}), list = Array.isArray(saved.list) ? saved.list.filter(clean).slice(0, 5000) : [];
    if (V.RULES.bands[saved.band]) $('y-b').value = saved.band;
    const save = () => store(KEY, { list, band: $('y-b').value });
    const inv = x => ({ issued: x.i, delivered: x.l || '', amount: x.a, days: x.d, paid: x.p || '' });
    const read = () => ({ s: $('y-s').value.trim(), n: $('y-n').value.trim(), i: $('y-i').value, a: raw($('y-a')), d: raw($('y-d')), p: $('y-p').value, l: $('y-l').value });
    const qName = q => fill(R.q, { q: q.slice(5), y: q.slice(0, 4) });
    const filing = q => { const e = V.quarterEnd(q); return mLong.format(new Date(Date.UTC(+e.slice(0, 4), +e.slice(5, 7), 15))); };
    const run = () => {
      const x = read(), band = $('y-b').value, r = V.payment(inv(x), band, today());
      if (!r.ok) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
      const qs = Object.keys(r.quarters);
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big">${esc(dLong.format(D(r.due)))}</div>
        <div class="muted">${esc(r.late ? fill(R.late, { d: r.late, m: r.months.length }) : x.p || today() > r.due ? R.ok : R.wait)}</div>
        <table><tbody>${row(R.days, esc(fill(R.dayN, { n: r.days })))}${r.months.length && !r.excluded ? r.months.map(m => row(mLong.format(D(m.ym + '-15')), pc(m.rate))).slice(0, 12).join('') : ''}${r.late && !r.excluded ? row(R.fine, dh(r.total), 'tot') : ''}</tbody></table>
        ${qs.length ? `<table><tbody>${qs.map(q => row(fill(R.before, { q: qName(q), m: filing(q) }), dh(r.quarters[q]))).join('')}</tbody></table>` : ''}
        ${r.cut ? `<p class="warn">${esc(R.cut)}</p>` : ''}${r.due !== r.legal ? `<p class="cmp">${esc(fill(R.moved, { d: day(r.legal) }))}</p>` : ''}${r.excluded ? `<p class="cmp">${esc(R.ex[r.excluded])}</p>` : ''}${r.late && !x.p && !r.excluded ? `<p class="cmp">${esc(R.unpaid)}</p>` : ''}
        <table><tbody>${row(R.sanction, dh(V.RULES.bands[band][1]))}</tbody></table>`;
      return true;
    };
    const now = () => V.quarter(today().slice(0, 7));
    let rows = [], total = 0;
    const draw = () => {
      const band = $('y-b').value, sel = $('y-q'), end = V.quarterEnd(now());
      $('y-empty').hidden = !!list.length; $('y-box').hidden = !list.length;
      if (!list.length) return;
      const res = list.map(x => V.payment(inv(x), band, end)), qs = new Set([now()]);
      res.forEach(r => Object.keys(r.quarters).forEach(q => qs.add(q)));
      const all = Array.from(qs).sort().reverse(), past = all.find(q => q < now());
      const keep = all.includes(sel.value) ? sel.value : past && res.some(r => r.quarters[past]) ? past : all[0];
      sel.innerHTML = all.map(q => `<option value="${q}">${esc(qName(q))}</option>`).join(''); sel.value = keep;
      rows = []; list.forEach((x, k) => { const r = res[k]; if (r.quarters[keep]) { const ms = r.months.filter(m => V.quarter(m.ym) === keep); rows.push({ x, k, r, m: ms.length, rate: ms.reduce((s, m) => s + m.rate, 0), fine: r.quarters[keep] }); } });
      total = V.roundUp(rows.reduce((s, z) => s + z.fine, 0));
      $('y-count').textContent = fill(R.count, { n: list.length });
      $('y-table').innerHTML = `<thead><tr>${R.head.map((h, i) => `<th${i > 1 ? ' class="num"' : ''}>${esc(h)}</th>`).join('')}</tr></thead><tbody>${rows.length ? rows.map(z => `<tr><td><button type="button" class="firm-del" data-del="${z.k}" aria-label="${esc(fill(R.del, { c: z.x.n || z.x.s }))}">×</button><bdi>${esc(z.x.s)}</bdi></td><td><bdi>${esc(z.x.n)}</bdi></td><td class="num">${day(z.x.i)}</td><td class="num">${day(z.r.due)}</td><td class="num">${day(z.x.p) || '—'}</td><td class="num">${n2(z.x.a)}</td><td class="num">${z.m}</td><td class="num">${pc(z.rate)}</td><td class="num">${n2(z.fine)}</td></tr>`).join('') : `<tr><td colspan="9">${esc(R.nil)}</td></tr>`}
        <tr class="tot"><td>${esc(R.total)}</td>${'<td></td>'.repeat(7)}<td class="num">${n2(total)}</td></tr></tbody>`;
    };
    $('y-add').addEventListener('click', () => {
      const x = read(), msg = $('y-msg');
      if (!clean(x)) { msg.textContent = R.need; msg.hidden = false; return; }
      msg.hidden = true; list.push(x); save(); draw(); tr(true);
      ['y-n', 'y-a', 'y-p', 'y-l'].forEach(i => { $(i).value = ''; }); run(); $('y-n').focus();
    });
    $('y-import').addEventListener('click', () => {
      let n = 0, skipped = 0;
      table($('y-paste').value).forEach(c => {
        const x = { s: (c[0] || '').slice(0, 80), n: (c[1] || '').slice(0, 60), i: date(c[2]), a: amount(c[3] || ''), d: Math.max(0, parseInt(c[4], 10) || 0), p: date(c[5]), l: date(c[6]) };
        /* an unreadable payment or delivery date must not turn a paid invoice into an unpaid one */
        if (clean(x) && !(c[5] && !x.p) && !(c[6] && !x.l) && list.length < 5000) { list.push(x); n++; } else skipped++;
      });
      $('y-pmsg').textContent = fill(R.added, { n, x: skipped }); $('y-pmsg').hidden = false;
      if (n) { $('y-paste').value = ''; save(); draw(); tr(true); }
    });
    $('y-csv').addEventListener('click', () => csv(`${R.file}-${$('y-q').value}`, [R.head].concat(rows.map(z => [z.x.s, z.x.n, day(z.x.i), day(z.r.due), day(z.x.p), z.x.a, z.m, Math.round(z.rate * 1e4) / 100, z.fine]), [[R.total, '', '', '', '', '', '', '', total]])));
    $('y-print').addEventListener('click', () => window.print());
    $('y-clear').addEventListener('click', () => { if (window.confirm(R.clearQ)) { list = []; save(); draw(); } });
    $('y-table').addEventListener('click', e => { const b = e.target.closest('[data-del]'); if (b) { list.splice(+b.dataset.del, 1); save(); draw(); } });
    $('y-q').addEventListener('input', draw);
    pb.addEventListener('input', e => { if (['y-s', 'y-n', 'y-paste'].includes(e.target.id)) return; tr(run()); if (e.target.id === 'y-b') { save(); draw(); } });
    run(); draw();
  }

  /* ------------------------------------------------ materiality and sample */
  const mb = document.getElementById('fmat');
  if (mb) {
    const R = T.fmat, $ = id => document.getElementById(id), tr = track('firm_materiality'), out = mb.querySelector('#result');
    let items = [], bad = 0, sum = 0, picked = [], now = null;
    const run = () => {
      const b = $('m-base').value, value = raw($('m-' + b)), [lo, hi] = V.BASES[b], pct = raw($('m-pct'));
      const m = V.materiality(value, pct, Math.min(100, raw($('m-work'))), Math.min(100, raw($('m-trivial'))));
      now = null;
      if (!m.ok) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; pick(); return false; }
      const lim = v => Math.abs(value) * v;
      let h = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(m.overall)}</div><table><tbody>${row(R.work, dh(m.work))}${row(R.trivial, dh(m.trivial))}</tbody></table><p class="cmp">${esc(fill(R.range, { a: dh(lim(lo)), b: dh(lim(hi)) }))}</p>`;
      if (value < 0) h += `<p class="warn">${esc(R.loss)}</p>`;
      if (pct < lo * 100 - 1e-9 || pct > hi * 100 + 1e-9) h += `<p class="warn">${esc(fill(R.out, { a: pc(lo), b: pc(hi) }))}</p>`;
      const book = sum || raw($('m-book')), s = V.sample({ book, tolerable: m.work, expected: raw($('m-exp')), confidence: +$('m-conf').value });
      h += `<p class="cmp"><b>${esc(R.sh)}</b></p>`;
      if (!s.ok) h += `<p class="cmp">${esc(s.why === 'expected' ? R.expected : R.noBook)}</p>`;
      else {
        now = Object.assign({ m, book, b, pct }, s);
        h += `<table><tbody>${row(R.bookL, dh(book))}${row(R.factor, f2.format(s.factor))}${row(R.interval, dh(s.interval))}${row(R.size, s.size, 'tot')}</tbody></table>${book < m.work ? `<p class="cmp">${esc(R.cover)}</p>` : ''}`;
      }
      out.innerHTML = h; pick();
      return true;
    };
    const seed = () => { if (now) $('m-start').value = (Math.max(1, Math.ceil((crypto.getRandomValues(new Uint32Array(1))[0] + 1) / 4294967296 * now.interval * 100)) / 100).toFixed(2); };
    const pick = () => {
      picked = [];
      $('m-tools').hidden = !(now && items.length); $('m-wait').hidden = !!items.length;
      $('m-read').textContent = items.length || bad ? fill(R.read, { n: items.length, t: dh(sum) }) + (bad ? ' ' + fill(R.skip, { n: bad }) : '') : '';
      if (!now || !items.length) { $('m-table').innerHTML = ''; $('m-sel').textContent = ''; return; }
      let s = raw($('m-start')); if (!(s > 0) || s > now.interval) { seed(); s = raw($('m-start')); }
      picked = V.select(items, now.interval, s);
      const got = picked.reduce((t, x) => t + x.amount, 0);
      $('m-sel').textContent = fill(R.sel, { n: picked.length, p: pc(got / sum) });
      $('m-table').innerHTML = `<thead><tr>${R.head.map((h, i) => `<th${i === 2 || i === 3 ? ' class="num"' : ''}>${esc(h)}</th>`).join('')}</tr></thead><tbody>${picked.map(x => `<tr><td>${x.line}</td><td><bdi>${esc(x.ref)}</bdi></td><td class="num">${n2(x.amount)}</td><td class="num">${n2(x.cum)}</td><td>${esc(x.full ? R.full : R.rand)}</td></tr>`).join('')}</tbody>`;
    };
    const paste = () => {
      items = []; bad = 0;
      table($('m-items').value).slice(0, 20000).forEach((c, i) => {
        const a = c.length > 1 ? amount(c[c.length - 1]) : amount(c[0]), ref = c.length > 1 ? c.slice(0, -1).join(' ') : String(i + 1);
        if (a > 0) items.push({ ref: ref.slice(0, 120), amount: Math.round(a * 100) / 100 });
        else if (!(i === 0 && isNaN(a))) bad++;      // the first line may be the column titles
      });
      sum = Math.round(items.reduce((s, x) => s + x.amount, 0) * 100) / 100;
      $('m-book').disabled = !!sum; if (sum) $('m-book').value = sum; tr(run());
    };
    $('m-items').addEventListener('input', paste);
    $('m-start').addEventListener('input', () => { const s = raw($('m-start')); if (now && s > 0 && s <= now.interval) pick(); });
    $('m-random').addEventListener('click', () => { seed(); pick(); });
    $('m-csv').addEventListener('click', () => { if (!now) return;
      const name = id => $(id).selectedOptions[0].textContent;
      csv(R.file, [[R.baseL, name('m-base')], [R.pctL, now.pct], [R.k, now.m.overall], [R.work, now.m.work], [R.trivial, now.m.trivial], [R.confL, name('m-conf')], [R.expL, raw($('m-exp'))], [R.bookL, now.book], [R.factor, Math.round(now.factor * 100) / 100], [R.interval, now.interval], [R.size, now.size], [R.startL, raw($('m-start'))], [], R.head]
        .concat(picked.map(x => [x.line, x.ref, x.amount, x.cum, x.full ? R.full : R.rand])));
    });
    $('m-print').addEventListener('click', () => window.print());
    $('m-base').addEventListener('input', () => { $('m-pct').value = V.BASES[$('m-base').value][2] * 100; });
    mb.addEventListener('input', () => tr(run())); run();
  }

  /* ------------------------------------------------ closing checklist */
  const kb = document.getElementById('fchk');
  if (kb) {
    const R = T.fchk, $ = id => document.getElementById(id), KEY = 'mq_firm_closing', tr = track('firm_closing_checklist'), out = kb.querySelector('#result');
    const OPTS = ['vat', 'staff', 'stock', 'loan', 'cac'], rows = Array.from(document.querySelectorAll('#c-list [data-c]'));
    const blank = () => ({ name: '', year: $('c-y').value, opts: { vat: 1, staff: 1, stock: 1, loan: 0, cac: 0 }, items: {} });
    let files = load(KEY, []); files = Array.isArray(files) ? files.filter(f => f && typeof f.name === 'string' && f.name && f.items && f.opts).slice(0, 300) : [];
    let f = files[0] || blank();
    const save = () => store(KEY, files);
    const shown = li => !li.dataset.if || !!f.opts[li.dataset.if];
    const paint = () => {   // file -> page
      OPTS.forEach(o => { $('c-o-' + o).checked = !!f.opts[o]; });
      rows.forEach(li => { const x = f.items[li.dataset.c] || []; li.querySelector('select').value = ['ok', 'ko', 'na'].includes(x[0]) ? x[0] : ''; li.querySelector('input').value = x[1] || ''; });
      sum();
    };
    const sum = () => {
      let done = 0, all = 0; const bad = [], left = [];
      document.querySelectorAll('#c-list section').forEach(s => {
        let todo = 0, vis = 0, ok = 0;
        s.querySelectorAll('[data-c]').forEach(li => {
          const on = shown(li), v = li.querySelector('select').value; li.hidden = !on; li.dataset.s = v; if (!on) return;
          vis++; if (v === 'ok' || v === 'na') ok++; else if (v === 'ko') bad.push(li); else todo++;
        });
        s.hidden = !vis; all += vis; done += ok; s.querySelector('.chk-n').textContent = vis ? `${ok}/${vis}` : '';
        if (todo) left.push([s.querySelector('h3 span').textContent, todo]);
      });
      $('c-files').innerHTML = files.map((x, i) => `<li${x === f ? ' class="on"' : ''}><button type="button" class="chk-open" data-open="${i}"><bdi>${esc(x.name)}</bdi> ${esc(x.year)}</button><button type="button" data-del="${i}" aria-label="${esc(fill(R.del, { c: x.name }))}">×</button></li>`).join('');
      $('c-files').hidden = !files.length;
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${pc(all ? Math.floor(done / all * 100) / 100 : 0)}</div><div class="muted">${esc(fill(R.sub, { d: done, t: all }))}</div>
        <p class="cmp">${f.name ? fill(esc(R.cur), { c: `<bdi>${esc(f.name)}</bdi>`, y: esc(f.year) }) : esc(R.noFile)}</p>
        ${bad.length ? `<p class="warn"><b>${esc(R.bad)}</b></p><ul>${bad.map(li => `<li>${esc(li.querySelector('.chk-t').textContent)}</li>`).join('')}</ul>` : ''}
        ${left.length ? `<p class="cmp"><b>${esc(R.todo)}</b></p><table><tbody>${left.map(x => row(x[0], x[1])).join('')}</tbody></table>` : bad.length ? '' : `<p class="cmp"><b>${esc(R.done)}</b></p>`}`;
    };
    const touch = () => { if (f.name) save(); sum(); tr(true); };
    $('c-list').addEventListener('input', e => {
      const li = e.target.closest('[data-c]'); if (!li) return;
      const v = li.querySelector('select').value, n = li.querySelector('input').value.slice(0, 300);
      if (v || n) f.items[li.dataset.c] = [v, n]; else delete f.items[li.dataset.c];
      if (e.target.tagName === 'INPUT') { if (f.name) save(); } else touch();
    });
    const openFile = () => {
      const name = $('c-n').value.trim(), year = $('c-y').value, msg = $('c-msg');
      if (!name) { msg.textContent = R.needName; msg.hidden = false; $('c-n').focus(); return; }
      msg.hidden = true;
      const old = files.find(x => x.name.toLowerCase() === name.toLowerCase() && x.year === year);
      /* work started before typing a name goes with the new file */
      if (old) f = old; else { f = f.name ? Object.assign(blank(), { opts: Object.assign({}, f.opts) }) : f; f.name = name; f.year = year; files.unshift(f); }
      $('c-n').value = ''; save(); paint(); tr(true);
    };
    $('c-open').addEventListener('click', openFile);
    $('c-n').addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); openFile(); } });
    $('c-files').addEventListener('click', e => {
      const o = e.target.closest('[data-open]'), d = e.target.closest('[data-del]');
      if (o) { f = files[+o.dataset.open]; paint(); }
      if (d && window.confirm(fill(R.delQ, { c: files[+d.dataset.del].name }))) { const x = files.splice(+d.dataset.del, 1)[0]; if (x === f) f = files[0] || blank(); save(); paint(); }
    });
    OPTS.forEach(o => $('c-o-' + o).addEventListener('input', () => { f.opts[o] = $('c-o-' + o).checked ? 1 : 0; touch(); }));
    $('c-csv').addEventListener('click', () => csv(R.file + (f.name ? '-' + f.year : ''), [[f.name, f.name ? f.year : ''], R.head].concat(rows.filter(shown).map(li => [li.closest('section').querySelector('h3 span').textContent, li.querySelector('.chk-t').textContent, li.dataset.a, li.querySelector('select').selectedOptions[0].textContent, li.querySelector('input').value]))));
    $('c-print').addEventListener('click', () => window.print());
    paint();
  }
})();
