/* MITHQAL website — tools for accounting firms (#fcal, #fpen, #fwht, #fcit). Rules and maths: engine/firm.js (window.MQFirm).
   The client list of the calendar stays in this browser (localStorage); nothing is sent. */
(function () {
  'use strict';
  const F = window.MQFirm, G = window.MQ_GROW || {};
  if (!F) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', T = G.t || {};
  const en = loc.startsWith('en'), ar = loc.startsWith('ar');
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 }), f1 = new Intl.NumberFormat(loc, { maximumFractionDigits: 2 });
  const dh = x => en ? `MAD ${f2.format(x)}` : `${f2.format(x)} ${cur}`;
  const pc = x => { const v = f1.format(Math.round(x * 1e6) / 1e4); return en ? `${v}%` : ar ? `${v}٪` : `${v}\u00a0%`; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const num = el => { const v = parseFloat(String(el.value).replace(',', '.')); return v > 0 ? v : 0; };
  const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
  const fill = (s, o) => String(s).replace(/\{(\w+)\}/g, (m, k) => k in o ? o[k] : m);
  const D = s => new Date(s + 'T12:00:00Z');
  const df = o => new Intl.DateTimeFormat(loc === 'fr-MA' ? 'fr-FR' : loc, Object.assign({ timeZone: 'UTC' }, o));
  const dLong = df({ day: 'numeric', month: 'long', year: 'numeric' }), dDay = df({ weekday: 'short', day: 'numeric', month: 'short' }), mLong = df({ month: 'long', year: 'numeric' }), mShort = df({ month: 'short' }), mShortY = df({ month: 'short', year: 'numeric' });
  const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
  const track = tool => { let used = false; return ok => { if (ok && !used) { used = true; try { window.mqTrack && window.mqTrack('calc_used', { tool }); } catch (e) {} } }; };
  const show = (el, on) => { el.closest('label').hidden = !on; };

  /* ------------------------------------------------ tax calendar */
  const cb = document.getElementById('fcal');
  if (cb) {
    const R = T.fcal, $ = id => document.getElementById(id), KEY = 'mq_firm_clients', YEAR = +cb.dataset.year, tr = track('firm_calendar');
    let clients = [];
    try { const x = JSON.parse(localStorage.getItem(KEY) || '[]'); if (Array.isArray(x)) clients = x.filter(c => c && typeof c.name === 'string').slice(0, 300); } catch (e) {}
    const save = () => { try { localStorage.setItem(KEY, JSON.stringify(clients)); } catch (e) {} };
    const read = () => ({ name: $('k-n').value.trim(), close: +$('k-c').value, vat: $('k-v').value, staff: $('k-s').checked, wht: $('k-w').checked, delay: $('k-d').checked, prorata: $('k-p').checked, cars: $('k-a').checked });
    const period = e => {
      if (!e.from) return '';
      const a = D(e.from + '-01'), b = D(e.to + '-01'), ya = e.from.slice(0, 4), yb = e.to.slice(0, 4);
      if (e.from === e.to) return mShortY.format(a);
      if (ya === yb && e.from.endsWith('-01') && e.to.endsWith('-12')) return ya;
      return ya === yb ? `${mShort.format(a)} – ${mShortY.format(b)}` : `${mShortY.format(a)} – ${mShortY.format(b)}`;
    };
    const label = e => fill(R.ob[e.id], { p: period(e), n: e.n || '', y: YEAR }).replace(/\s+/g, ' ').trim();
    /* same date and same obligation for several clients = one line */
    const merged = () => {
      const m = new Map(), list = clients.length ? clients : [read()];
      list.forEach(c => F.schedule(c, YEAR).forEach(e => {
        const k = e.date + '|' + label(e);
        if (!m.has(k)) m.set(k, { date: e.date, id: e.id, title: label(e), who: [] });
        if (c.name) m.get(k).who.push(c.name);
      }));
      return Array.from(m.values()).sort((a, b) => a.date < b.date ? -1 : a.date > b.date ? 1 : 0);
    };
    const we = d => F.weekend(d) ? ` <small class="we">${esc(R.we)}</small>` : '';
    const run = () => {
      const all = merged(), now = today(), next = all.filter(e => e.date >= now).slice(0, 4);
      $('k-list').innerHTML = clients.map((c, i) => `<li><bdi>${esc(c.name)}</bdi><button type="button" data-del="${i}" aria-label="${esc(fill(R.del, { c: c.name }))}">×</button></li>`).join('');
      $('k-list').hidden = !clients.length;
      cb.querySelector('#result').innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${all.length}</div>
        <div class="muted">${esc(clients.length ? fill(R.sub, { c: clients.length, y: YEAR }) : fill(R.sub0, { y: YEAR }))}</div>
        ${next.length ? `<p class="cmp"><b>${esc(R.next)}</b></p><table><tbody>${next.map(e => row(e.title, esc(dDay.format(D(e.date))))).join('')}</tbody></table>` : ''}`;
      let h = '', month = '';
      all.forEach(e => {
        const mo = e.date.slice(0, 7);
        if (mo !== month) { h += `${month ? '</tbody>' : ''}<tbody><tr><th colspan="3" scope="rowgroup">${esc(mLong.format(D(e.date)))}</th></tr>`; month = mo; }
        h += `<tr${e.date < now ? ' class="past"' : ''}><td class="num">${esc(dDay.format(D(e.date)))}${we(e.date)}</td><td>${esc(e.title)}</td><td>${e.who.map(w => `<bdi>${esc(w)}</bdi>`).join(', ')}</td></tr>`;
      });
      $('k-table').innerHTML = `<thead><tr>${R.head.map(x => `<th>${esc(x)}</th>`).join('')}</tr></thead>${h}</tbody>`;
      $('k-table').classList.toggle('solo', !clients.length);
      return true;
    };
    const dl = (name, type, text) => {
      const a = document.createElement('a'), u = URL.createObjectURL(new Blob([text], { type }));
      a.href = u; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 4000);
      try { window.mqTrack && window.mqTrack('firm_export', { kind: name.split('.').pop() }); } catch (e) {}
    };
    const hash = s => { let x = 5381; for (const c of s) x = ((x * 33) ^ c.codePointAt(0)) >>> 0; return x.toString(36); };
    $('k-ics').addEventListener('click', () => {
      const stamp = new Date().toISOString().replace(/[-:]|\.\d+/g, '');
      dl(`echeancier-${YEAR}.ics`, 'text/calendar;charset=utf-8', F.ics(merged().map(e => ({ date: e.date, title: e.title + (e.who.length ? ' · ' + e.who.join(', ') : ''), note: R.icsNote, uid: e.date + '-' + hash(e.title) })), +$('k-r').value, stamp));
    });
    $('k-csv').addEventListener('click', () => {
      /* a leading = + - @ would be run as a formula by Excel */
      const q = s => { s = String(s); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; return '"' + s.replace(/"/g, '""') + '"'; };
      const lines = [R.head].concat(merged().map(e => [e.date, e.title, e.who.join(', ')]));
      dl(`echeancier-${YEAR}.csv`, 'text/csv;charset=utf-8', '\ufeff' + lines.map(l => l.map(q).join(';')).join('\r\n'));
    });
    $('k-print').addEventListener('click', () => window.print());
    $('k-add').addEventListener('click', () => {
      const c = read(), msg = $('k-msg');
      if (!c.name) { msg.textContent = R.needName; msg.hidden = false; $('k-n').focus(); return; }
      msg.hidden = true;
      const i = clients.findIndex(x => x.name.toLowerCase() === c.name.toLowerCase());
      if (i >= 0) clients[i] = c; else clients.push(c);
      save(); $('k-n').value = ''; tr(run()); $('k-n').focus();
    });
    $('k-n').addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); $('k-add').click(); } });
    $('k-list').addEventListener('click', e => { const b = e.target.closest('[data-del]'); if (b) { clients.splice(+b.dataset.del, 1); save(); run(); } });
    cb.addEventListener('change', e => { if (e.target.id !== 'k-n' && e.target.id !== 'k-r') tr(run()); });
    run();
  }

  /* ------------------------------------------------ late payment */
  const pb = document.getElementById('fpen');
  if (pb) {
    const R = T.fpen, $ = id => pb.querySelector('#' + id), out = $('result'), tr = track('firm_penalties');
    if (!$('l-p').value) $('l-p').value = today();
    const run = () => {
      const type = $('l-t').value, cn = type === 'cnss';
      show($('l-m'), cn); show($('l-f'), !cn && type !== 'inst');
      $('l-a').closest('label').querySelector('span').textContent = cn ? R.amountCnss : R.amount;
      const r = F.penalties({ type, amount: num($('l-a')), amo: num($('l-m')), due: $('l-d').value, paid: $('l-p').value, filed: $('l-f').value });
      if (!r.ok) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
      if (!r.total) { out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(0)}</div><p class="cmp">${esc(R.onTime)}</p>`; return true; }
      const lateTxt = r.days ? fill(R.late, { d: r.days, m: r.months }) : '';
      let h = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(r.total)}</div>${lateTxt ? `<div class="muted">${esc(lateTxt)}</div>` : ''}<table><tbody>`;
      if (r.cnss) h += row(fill(R.general, { r: pc(r.rate) }), dh(r.general)) + (r.amo ? row(fill(R.amo, { r: pc(r.amoRate) }), dh(r.amo)) : '');
      else h += (r.days ? row(fill(R.pen, { r: pc(r.penRate) }), dh(r.penalty)) + row(fill(R.sur, { r: pc(r.surRate) }), dh(r.surcharge)) : '') + (r.fileDays ? row(fill(R.file, { r: pc(r.fileRate) }), dh(r.filing)) : '');
      h += row(R.toPay, dh(r.toPay), 'tot') + '</tbody></table>';
      if (r.strict) h += `<p class="warn">${esc(fill(R.strict, { t: dh(r.strict) }))}</p>`;
      if (r.fileDays && r.filing === 500) h += `<p class="cmp">${esc(R.min500)}</p>`;
      out.innerHTML = h;
      return true;
    };
    const go = () => tr(run());
    pb.addEventListener('input', go); pb.addEventListener('change', go); run();
  }

  /* ------------------------------------------------ withholding */
  const wb = document.getElementById('fwht');
  if (wb) {
    const R = T.fwht, $ = id => wb.querySelector('#' + id), out = $('result'), tr = track('firm_withholding');
    const WHO = { service: ['company', 'pro', 'occasional', 'ae', 'foreign'], works: ['company', 'pro'], rent: ['landlord', 'company', 'pro'] };
    const sync = () => {
      const kind = $('w-k').value, keep = $('w-w').value, list = WHO[kind], y = +$('w-y').value;
      const want = list.map(k => `<option value="${k}">${esc(R.who[k])}</option>`).join('');
      if ($('w-w').dataset.kind !== kind) { $('w-w').innerHTML = want; $('w-w').dataset.kind = kind; $('w-w').value = list.includes(keep) ? keep : list[0]; }
      const who = $('w-w').value, biz = who === 'company' || who === 'pro';
      const op = $('w-p').querySelector('[value=big]'); op.textContent = fill(R.big, { s: f1.format(F.RULES.bigPayer[y] / 1e6) });
      show($('w-p'), biz); show($('w-v'), biz || who === 'foreign'); show($('w-c'), biz); show($('w-u'), who === 'ae'); show($('w-n'), who === 'landlord'); show($('w-o'), who === 'landlord');
    };
    const run = () => {
      sync();
      const y = +$('w-y').value, a = F.RULES.ae[y];
      const r = F.withholding({ year: y, kind: $('w-k').value, who: $('w-w').value, payer: $('w-p').value, ht: num($('w-a')), vatRate: +$('w-v').value, cert: $('w-c').checked, cum: num($('w-u')), annual: num($('w-n')), flat: $('w-o').checked });
      if (!r.ok) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
      const x = { s: f1.format(F.RULES.bigPayer[y] / 1e6), c: dh(a.cap), r: pc(r.taxRate), e: dh(F.RULES.rent.exemptUpTo[y]), v: dh(r.self), age: R.age[y] };
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(r.net)}</div><table><tbody>
        ${row(R.ht, dh(r.ht))}${r.vatAmount ? row(R.vat, dh(r.vatAmount)) + row(R.ttc, dh(r.ttc)) : ''}
        ${row(r.taxRate ? fill(R.tax, { r: pc(r.taxRate) }) : R.tax0, '− ' + dh(r.tax))}${r.vatAmount ? row(r.vatShare ? fill(R.wvat, { r: pc(r.vatShare) }) : R.wvat0, '− ' + dh(r.vat)) : ''}
        ${row(R.treasury, dh(r.withheld), 'tot')}</tbody></table>
        <p class="cmp"><b>${esc(R.why)}</b> ${esc(fill(R.w[r.whyTax], x))}</p>${r.whyVat !== 'noVat' ? `<p class="cmp">${esc(fill(R.w[r.whyVat], x))}</p>` : ''}
        ${r.withheld ? `<p class="cmp">${esc(R.when)}</p>` : ''}`;
      return true;
    };
    const go = () => tr(run());
    wb.addEventListener('input', go); wb.addEventListener('change', go); run();
  }

  /* ------------------------------------------------ corporate tax */
  const ib = document.getElementById('fcit');
  if (ib) {
    const R = T.fcit, $ = id => ib.querySelector('#' + id), out = $('result'), tr = track('firm_corporate_tax');
    /* result handed over by the taxable result page (firm-closing.js), used once */
    try { const x = sessionStorage.getItem('mq_firm_result'); if (x && isFinite(+x)) { $('i-r').value = x; sessionStorage.removeItem('mq_firm_result'); } } catch (e) {}
    const run = () => {
      const res = parseFloat(String($('i-r').value).replace(',', '.')) || 0;
      const r = F.corporate({ base: num($('i-b')), result: res, paid: num($('i-p')), sector: $('i-s').value, reduced: $('i-l').checked, exempt: $('i-x').checked, closeYear: +$('i-y').value, closeMonth: +$('i-m').value });
      if (!r.ok) { out.innerHTML = `<p class="muted">${esc(R.none)}</p>`; return false; }
      const d = s => dLong.format(D(s));
      let h = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(r.due)}</div><div class="muted">${esc(r.due ? (r.min ? R.isMin : R.isTax) : R.zero)}</div><table><tbody>
        ${row(fill(R.tax, { r: pc(r.rate) }), dh(r.tax))}${row(fill(R.cm, { r: pc(r.cmRate) }), $('i-x').checked ? esc(R.exo) : dh(r.cm))}
        ${row(R.paid, '− ' + dh(r.paid))}${r.excess ? row(R.excess, dh(r.excess), 'tot') : row(R.balance, dh(r.balance), 'tot')}</tbody></table>
        <p class="cmp"><b>${esc(fill(R.cash, { d: d(r.deadline) }))}</b></p><table><tbody>${row(R.balance, dh(r.balance))}${r.css ? row(fill(R.css, { r: pc(r.cssRate) }), dh(r.css)) : ''}
        ${r.inst.length ? row(R.first, dh(r.inst[0].net)) : ''}${row(R.total, dh(r.cash), 'tot')}</tbody></table>`;
      if (r.inst.length) h += `<p class="cmp"><b>${esc(r.single ? R.single : R.inst)}</b></p><table><tbody>${r.inst.map(x => row(d(x.date), dh(x.net))).join('')}</tbody></table>`;
      if (r.excess) h += `<p class="cmp">${esc(r.creditLeft ? fill(R.left, { a: dh(r.creditLeft) }) : R.used)}</p>`;
      out.innerHTML = h;
      return true;
    };
    const go = () => tr(run());
    ib.addEventListener('input', go); ib.addEventListener('change', go); run();
  }
})();
