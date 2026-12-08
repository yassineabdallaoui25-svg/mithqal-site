/* MITHQAL website — content lot 3 calculators: family allowances (#afc), paid leave (#lvc), end of contract (#ecc),
   direct social aid (#asc). Rules from engine/rules.js (window.MQSalaryRules); end of contract uses engine/work.js and jobloss.js. */
(function () {
  'use strict';
  const RU = window.MQSalaryRules, G = window.MQ_GROW || {};
  if (!RU) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', T = G.t || {};
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const f1 = new Intl.NumberFormat(loc, { maximumFractionDigits: 1 });
  const dh = x => `${f2.format(x)} ${cur}`;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const num = el => { const v = parseFloat(String(el.value).replace(',', '.')); return v > 0 ? v : 0; };
  const int = el => Math.floor(num(el));
  const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;
  const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
  const track = tool => { try { window.mqTrack && window.mqTrack('calc_used', { tool }); } catch (e) {} };
  const wire = (box, run, tool) => { let used = false; const go = () => { if (run() && !used) { used = true; track(tool); } };
    box.addEventListener('input', go); box.addEventListener('change', go); run(); };
  const $ = (box, id) => box.querySelector(id);

  /* ---------- family allowances ---------- */
  const afc = document.getElementById('afc');
  if (afc) {
    const R = T.af || {}, A = RU.FAMILY_ALLOWANCES, out = $(afc, '#result'), smig = RU.JOB_LOSS.smig;
    wire(afc, () => {
      const kids = int($(afc, '#af-n')), g = num($(afc, '#af-g'));
      if (!(kids > 0)) { out.innerHTML = ''; return false; }
      const n13 = Math.min(kids, 3), n46 = Math.max(0, Math.min(kids, A.maxChildren) - 3);
      const total = n13 * A.ranks[0].monthly + n46 * A.ranks[1].monthly, low = g > 0 && g < smig.hourly * smig.hoursPerMonth * A.minSalaryShareOfSmig;
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(total)}</div><div class="muted num">${esc(R.y)} ${dh(total * 12)}</div>
        <table><tbody>${row(R.r13, `${n13} × ${dh(A.ranks[0].monthly)}`)}${n46 ? row(R.r46, `${n46} × ${dh(A.ranks[1].monthly)}`) : ''}</tbody></table>
        ${kids > A.maxChildren ? `<p class="fine">${esc(R.over)}</p>` : ''}${low ? `<p class="fine"><b>${esc(R.low)}</b></p>` : ''}`;
      return true;
    }, 'familyallowances');
  }

  /* ---------- paid leave ---------- */
  const lvc = document.getElementById('lvc');
  if (lvc) {
    const R = T.lv || {}, L = RU.WORK.leave, out = $(lvc, '#result');
    wire(lvc, () => {
      const g = num($(lvc, '#lv-g')), yrs = num($(lvc, '#lv-y')), months = Math.min(12, num($(lvc, '#lv-m'))), taken = num($(lvc, '#lv-t'));
      if (!(months > 0)) { out.innerHTML = ''; return false; }
      const yearly = Math.min(L.maxDays, L.daysPerMonth * 12 + L.bonusDays * Math.floor(yrs / L.bonusEveryYears));
      const earned = r2(Math.ceil(months) * yearly / 12), left = Math.max(0, r2(earned - taken)), day = r2(g / RU.WORK.workDaysPerMonth);
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${f1.format(earned)} ${esc(R.days)}</div><div class="muted num">${esc(R.year)} ${f1.format(yearly)} ${esc(R.days)}</div>
        <table><tbody>${row(R.left, `${f1.format(left)} ${esc(R.days)}`)}${g ? row(R.day, dh(day)) + row(R.value, dh(r2(left * day)), 'tot') : ''}</tbody></table>`;
      return true;
    }, 'paidleave');
  }

  /* ---------- end of contract ---------- */
  const ecc = document.getElementById('ecc'), W = window.MQWork;
  if (ecc && W) {
    const R = T.ec || {}, out = $(ecc, '#result'), smig = RU.JOB_LOSS.smig, ipe = RU.JOB_LOSS.ipe;
    wire(ecc, () => {
      const reason = $(ecc, '#ec-r').value, cat = $(ecc, '#ec-c').value, g = num($(ecc, '#ec-g')), yrs = num($(ecc, '#ec-y'));
      const dw = Math.min(26, int($(ecc, '#ec-d'))), lv = num($(ecc, '#ec-l'));
      if (!(g > 0)) { out.innerHTML = ''; return false; }
      const engReason = reason === 'cddEnd' ? 'resignation' : reason;
      const s = W.settlement({ grossMonthly: g, seniorityYears: yrs, category: cat, reason: engReason, daysWorked: dw, leaveDays: lv, noticeWorked: reason !== 'dismissal' });
      if (!s.ok) { out.innerHTML = ''; return false; }
      const L = k => s.lines.find(x => x.key === k);
      let rows = row(R.salary, dh(L('salary').amount)) + row(R.leave, dh(L('leave').amount)), total = L('salary').amount + L('leave').amount;
      if (reason === 'dismissal') {
        rows += row(R.notice.replace('{d}', s.noticeDays), dh(L('notice').amount)) + row(R.severance, dh(L('severance').amount));
        total += L('notice').amount + L('severance').amount;
      }
      const ipeM = r2(Math.min(g * ipe.rate, smig.hourly * smig.hoursPerMonth));
      const note = reason === 'dismissal' || reason === 'cddEnd' ? R.ipe.replace('{m}', dh(ipeM)) : R.noipe;
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(r2(total))}</div>
        <table><tbody>${rows}</tbody></table><p class="fine">${esc(note)}</p>
        ${reason === 'resignation' ? `<p class="fine">${esc(R.owed.replace('{d}', s.noticeDays))}</p>` : ''}${reason === 'cddEnd' ? `<p class="fine">${esc(R.cdd)}</p>` : ''}`;
      return true;
    }, 'endofcontract');
  }

  /* ---------- direct social aid ---------- */
  const asc = document.getElementById('asc');
  if (asc) {
    const R = T.as || {}, out = $(asc, '#result');
    wire(asc, () => {
      const A = RU.DIRECT_AID[$(asc, '#as-y').value] || RU.DIRECT_AID[2026];
      const kids = [].concat(Array(int($(asc, '#as-a'))).fill('young'), Array(int($(asc, '#as-s'))).fill('schooled'), Array(int($(asc, '#as-n'))).fill('notSchooled')).slice(0, A.maxChildren);
      const kidsAmt = kids.reduce((t, k, i) => t + A.child[k][i < 3 ? 0 : 1], 0);
      const orph = Math.min(int($(asc, '#as-o')), A.orphanMax, kids.length) * A.orphanSupplement;
      const total = Math.max(A.minimum, kidsAmt + orph);
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(total)}</div><div class="muted num">${esc(R.year)} ${dh(total * 12)}</div>
        <table><tbody>${row(R.kids, dh(kidsAmt))}${orph ? row(R.orph, dh(orph)) : ''}${row(R.min, dh(A.minimum))}</tbody></table>
        ${kidsAmt + orph < A.minimum ? `<p class="fine">${esc(R.applied.replace('{m}', dh(A.minimum)))}</p>` : ''}${A.status === 'draft' ? `<p class="fine">${esc(R.draft)}</p>` : ''}`;
      return true;
    }, 'directaid');
  }
})();
