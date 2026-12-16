/* MITHQAL website — salary calculator UI. All maths come from engine/payroll.js (window.MQSalary), the same
   file the MITHQAL Salary app ships. This file only reads inputs, calls the engine and renders. */
(function () {
  'use strict';
  const S = window.MQSalary, L = window.MQ_CALC_I18N, root = document.getElementById('calc');
  if (!S || !L || !root) return;
  const $ = s => root.querySelector(s);
  const fmt = new Intl.NumberFormat(L.numLocale, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const pct = new Intl.NumberFormat(L.numLocale, { style: 'percent', maximumFractionDigits: 1 });
  const dh = x => `${fmt.format(x)} ${L.currency}`;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const day = iso => { try { return new Intl.DateTimeFormat(L.numLocale, { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }).format(new Date(iso + 'T00:00:00Z')); } catch (e) { return iso; } };
  const num = sel => { const el = $(sel); if (!el) return 0; const v = parseFloat(String(el.value).replace(',', '.')); return v > 0 ? v : 0; };
  const L2 = L.lines2 || {}, LA = L.allow || {};

  // restore from URL (?b=8000&d=2&y=2027&m=net&pr=500&pa=900&j=26&tr=500&tz=outside&re=0) so results are shareable
  const q = new URLSearchParams(location.search);
  if (q.get('m') === 'net') $('input[name=mode][value=net]').checked = true;
  if (+q.get('b') > 0) $('#amount').value = +q.get('b');
  if (q.get('d') !== null && +q.get('d') >= 0) $('#dependants').value = Math.min(6, +q.get('d') | 0);
  if ($('#x-ins') && +q.get('mu') > 0) { $('#x-ins').value = +q.get('mu'); if (q.get('muu') === 'dh') $('#x-ins-u').value = 'dh'; }
  if ($('#x-cimr') && +q.get('ci') > 0) $('#x-cimr').value = +q.get('ci');
  if ($('#x-raise') && +q.get('au') > 0) $('#x-raise').value = +q.get('au');
  if ($('#x-raise-u') && q.get('auu') === 'dh') $('#x-raise-u').value = 'dh';
  if ($('#seniority') && q.get('an') && $('#seniority option[value="' + (+q.get('an')) + '"]')) $('#seniority').value = String(+q.get('an'));
  // from 1 January 2027 (Morocco time) the 2027 Finance Law is the one in force: open on 2027 unless the link asks for 2026
  const y27 = Date.now() >= Date.UTC(2026, 11, 31, 23, 0, 0);
  if (q.get('y') === '2027' || (q.get('y') !== '2026' && y27 && $('#year option[value="2027"]'))) $('#year').value = '2027';
  const URLX = { pr: '#x-bonus', pa: '#x-panier', j: '#x-days', tr: '#x-transport', re: '#x-repr' };
  let hasExtras = false;
  Object.entries(URLX).forEach(([k, sel]) => { if ($(sel) && q.get(k) !== null && +q.get(k) >= 0) { $(sel).value = +q.get(k); if (k !== 'j' && +q.get(k) > 0) hasExtras = true; } });
  if ($('#x-zone') && q.get('tz') === 'outside') $('#x-zone').value = 'outside';
  if (hasExtras && $('details.extras')) $('details.extras').open = true;

  let tracked = false;
  function run() {
    const mode = $('input[name=mode]:checked').value;
    const amount = parseFloat(String($('#amount').value).replace(',', '.'));
    const dependants = +$('#dependants').value || 0;
    const year = +$('#year').value;
    const seniorityYears = $('#seniority') ? +$('#seniority').value || 0 : 0;
    const daysRaw = $('#x-days') ? parseInt($('#x-days').value, 10) : NaN;
    const extras = {
      taxableAllowancesMonthly: num('#x-bonus'),
      panierMonthly: num('#x-panier'),
      workedDays: Number.isInteger(daysRaw) && daysRaw >= 0 && daysRaw <= 31 ? daysRaw : null,
      transportMonthly: num('#x-transport'),
      transportZone: $('#x-zone') ? $('#x-zone').value : 'urban',
      representationMonthly: num('#x-repr')
    };
    const anyExtra = extras.taxableAllowancesMonthly + extras.panierMonthly + extras.transportMonthly + extras.representationMonthly + num('#x-ins') + num('#x-cimr') > 0 || seniorityYears > 0 || (mode !== 'net' && num('#x-raise') > 0);
    $('#amount-label').textContent = mode === 'net' ? L.amountNet : (seniorityYears > 0 && L.amountGrossSen ? L.amountGrossSen : L.amountGross);
    const out = $('#result');
    if (!(amount > 0)) { out.innerHTML = ''; return; }

    // pay rise (PAF): added to the base salary in gross mode, so seniority, CNSS, AMO and IR follow it
    const raiseVal = num('#x-raise'), raiseDh = $('#x-raise-u') && $('#x-raise-u').value === 'dh';
    const raisePct = raiseDh ? 0 : Math.min(100, raiseVal);
    const raiseAmt = mode === 'net' || !(raiseVal > 0) ? 0 : S.round2(raiseDh ? raiseVal : amount * raisePct / 100);
    const grossIn = S.round2(amount + raiseAmt);
    // top-up health insurance (% of gross or DH a month) and supplementary pension (DH a month): deductible before income tax
    const insVal = num('#x-ins'), insDh = $('#x-ins-u') && $('#x-ins-u').value === 'dh', cimr = num('#x-cimr');
    const common = Object.assign({ dependants, year, seniorityYears, retirementMonthly: cimr, insuranceRate: insDh ? 0 : Math.min(20, insVal) }, extras);
    if (insDh && insVal > 0) { // convert DH into a share of the gross the engine works with
      const p0 = mode === 'net' ? S.grossFromNet(amount, common) : { ok: true, result: S.calculate(Object.assign({ grossMonthly: grossIn }, common)) };
      const g0 = p0.ok && p0.result.ok ? p0.result.gross.monthly : 0;
      if (g0 > 0) common.insuranceRate = Math.min(20, insVal / g0 * 100);
    }
    let r, note = '';
    if (mode === 'net') {
      const g = S.grossFromNet(amount, common);
      if (!g.ok) { out.innerHTML = ''; return; }
      r = g.result;
      if (!g.exact) note = `<p class="warn">${esc(L.inexact)} <b class="num">${dh(r.net.monthly)}</b></p>`;
    } else {
      r = S.calculate(Object.assign({ grossMonthly: grossIn }, common));
      if (!r.ok) { out.innerHTML = ''; return; }
    }
    const d = Object.fromEntries(r.deductions.map(x => [x.key, x.monthly]));
    const g = r.gross.monthly, base = r.components ? r.components.baseMonthly : g;
    const exempt = r.allowances ? r.allowances.exemptMonthly : 0;
    const whole = g + exempt, w = x => (whole > 0 ? Math.max(0, x / whole * 100) : 0).toFixed(2) + '%';

    // compare with the other year (2026 ↔ 2027) — the most asked question this season
    let cmpYear = '', cmp = '';
    if (year === 2026 && S.SUPPORTED_YEARS.includes(2027)) {
      const o = S.calculate(Object.assign({}, common, { grossMonthly: base, year: 2027 }));
      if (o.ok) {
        const diff = S.round2(o.net.monthly - r.net.monthly);
        const word = diff > 0 ? `+${dh(diff)} ${L.diffMore}` : diff < 0 ? `${dh(diff)} ${L.diffLess}` : L.diffSame;
        cmpYear = `<p class="cmp">${esc(L.vs2027)} <b class="num">${dh(o.net.monthly)}</b> (${esc(word)}).</p>`;
      }
    }

    // what the employer pays in total (2026 employer rates: 8.98 % capped at 6 000 DH, 6.40 % + 4.11 % + 1.60 % uncapped)
    const capB = Math.min(g, 6000), charges = S.round2(S.round2(capB * 0.0898) + S.round2(g * 0.064) + S.round2(g * 0.0411) + S.round2(g * 0.016));
    const cost = S.round2(g + exempt + charges);
    // with a raise: how much it adds to the net (same year, same rules)
    if (raiseAmt > 0 && L2.nextYear) {
      const o = S.calculate(Object.assign({}, common, { grossMonthly: amount }));
      if (o.ok) {
        const dm = S.round2(r.net.monthly - o.net.monthly);
        const pTxt = raiseDh ? dh(raiseVal) : pct.format(raisePct / 100);
        cmp = `<p class="cmp">${esc(L2.nextYear).replace('{p}', esc(pTxt)).replace('{n}', `<b class="num">${dh(o.net.monthly)}</b>`)
          .replace('{d}', `<b class="num">${dh(dm)}</b>`).replace('{a}', dh(S.round2(dm * 12)))}</p>`;
      }
    }
    // net mode: the base needed today, then what the raise does to it
    if (mode === 'net' && raiseVal > 0 && L2.nRaise) {
      const b2 = S.round2(raiseDh ? base + raiseVal : base * (1 + raisePct / 100));
      const o = S.calculate(Object.assign({}, common, { grossMonthly: b2 }));
      if (o.ok) {
        const dm = S.round2(o.net.monthly - r.net.monthly);
        cmp = `<p class="cmp">${esc(L2.nRaise).replace('{p}', esc(raiseDh ? dh(raiseVal) : pct.format(raisePct / 100))).replace('{s}', `<b class="num">${dh(b2)}</b>`)
          .replace('{n}', `<b class="num">${dh(o.net.monthly)}</b>`).replace('{d}', `<b class="num">${dh(dm)}</b>`).replace('{a}', dh(S.round2(dm * 12)))}</p>`;
      }
    }
    let emp = '';
    if (L.emp) emp = `<p class="cmp">${esc(L.emp.a)} <b class="num">${dh(cost)}</b> ${esc(L.emp.b)} <a href="${esc(L.emp.href)}?b=${S.round2(g)}&amp;d=${dependants}">${esc(L.emp.more)}</a></p>`;

    // "out of 100 DH your employer pays": one tall segmented bar (net · CNSS · IR · AMO · employer charges)
    let where = '';
    const WH = L.where;
    if (WH && cost > 0) {
      const one = new Intl.NumberFormat(L.numLocale, { minimumFractionDigits: 1, maximumFractionDigits: 1 });
      const parts = [['net', r.net.monthly], ['cnss', d.cnss], ['ir', d.incomeTax], ['amo', d.amo], ['emp', charges]].filter(p => p[1] > 0)
        .map(([k, v]) => ({ k, v, p: v / cost * 100 }));
      const blocks = parts.map(x => `<span class="wb wb-${x.k}" style="flex-grow:${x.p.toFixed(3)}" title="${esc(WH[x.k])} : ${one.format(x.p)} (${dh(x.v)})">${x.p >= 9 ? `<i>${one.format(x.p)}</i>` : ''}</span>`).join('');
      const legend = parts.map(x => `<span><i class="wb-${x.k}"></i>${esc(WH[x.k])}${x.p < 9 ? ` <b class="num">${one.format(x.p)}</b>` : ''}</span>`).join('');
      const label = parts.map(x => `${WH[x.k]} ${one.format(x.p)}`).join(', ');
      where = `<div class="where"><p class="wt">${esc(WH.title)}</p><div class="wbar" role="img" aria-label="${esc(WH.aria)} : ${esc(label)}">${blocks}</div><div class="wlegend">${legend}</div></div>`;
    }

    const netLabel = anyExtra ? (L2.netPay || L.net) : L.net;
    const SM = L2.sm || {};
    const headline = mode === 'net'
      ? `<div class="k">${esc(anyExtra ? (L.baseNeeded || L.gross) : L.gross)}</div><div class="big num">${dh(base)}</div><div class="muted num">${esc(netLabel)} : ${dh(r.net.monthly)}</div>`
      : `<div class="k">${esc(netLabel)}</div><div class="big num">${dh(r.net.monthly)}</div><div class="muted num">${dh(r.net.annual)} ${esc(L.perYear)}</div>`;

    // 1) short summary: gross, total deductions, net
    const dd = Object.fromEntries(r.deductions.map(x => [x.key, x]));
    const totalDed = S.round2(r.deductions.reduce((t, x) => t + x.monthly, 0));
    const short = SM.short || {};
    const dedParts = [['cnss', short.cnss], ['amo', short.amo], ['insurance', short.ins], ['retirement', short.cimr], ['incomeTax', short.ir]]
      .filter(([k]) => dd[k] && dd[k].monthly > 0).map(([k, n]) => `<span class="nw">${esc(n || k)} ${dh(dd[k].monthly)}</span>`).join(' · ');
    const srow = (label, value, cls, sub) => `<div class="sm-r${cls ? ' ' + cls : ''}"><span>${esc(label)}${sub ? `<small>${sub}</small>` : ''}</span><b class="num">${value}</b></div>`;
    let summary = `<div class="sm">` + srow(short.gross || L.gross, dh(g)) + srow(SM.ded || '', `− ${dh(totalDed)}`, 'sm-ded', dedParts)
      + (exempt ? srow(short.exempt || L2.exempt, `+ ${dh(exempt)}`) : '') + srow(netLabel, dh(r.net.monthly), 'sm-net') + `</div>`;

    // 2) the detail, behind one button: a compact payslip (item · base · rate · amount)
    const p2 = new Intl.NumberFormat(L.numLocale, { style: 'percent', maximumFractionDigits: 2 });
    const c = r.components || {}, cols = SM.cols || ['', '', '', ''];
    const trow = (label, b, rt, amount, sign, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(label)}</td><td class="num sm-hide">${b == null ? '' : dh(b)}</td><td class="num">${rt == null ? '' : p2.format(rt)}</td><td class="num">${sign || ''}${dh(amount)}</td></tr>`;
    let rows = trow(short.base || L.gross, null, null, base - raiseAmt);
    if (raiseAmt > 0) rows += trow(short.raise || 'Augmentation', raiseDh ? null : amount, raiseDh ? null : raisePct / 100, raiseAmt, '+ ');
    if (c.seniorityMonthly) rows += trow(short.sen || '', base, c.seniorityRate, c.seniorityMonthly, '+ ');
    if (c.taxableBonusesMonthly) rows += trow(short.bonus || L2.bonuses, null, null, c.taxableBonusesMonthly, '+ ');
    if (c.allowanceExcessMonthly) rows += trow(short.excess || L2.excess, null, null, c.allowanceExcessMonthly, '+ ');
    rows += trow(short.gross || L.gross, null, null, g, '', 'sub');
    rows += trow(short.cnss, dd.cnss.base, dd.cnss.rate, dd.cnss.monthly, '− ');
    rows += trow(short.amo, dd.amo.base, dd.amo.rate, dd.amo.monthly, '− ');
    if (dd.insurance) rows += trow(short.ins, dd.insurance.base, dd.insurance.rate, dd.insurance.monthly, '− ');
    if (dd.retirement) rows += trow(short.cimr, null, null, dd.retirement.monthly, '− ');
    const T = r.tax;
    rows += trow(short.ir, T.netTaxableIncomeMonthly, T.marginalRate, dd.incomeTax.monthly, '− ');
    if (exempt) rows += trow(short.exempt || L2.exempt, null, null, exempt, '+ ');
    rows += trow(netLabel, null, null, r.net.monthly, '', 'tot');
    let allow = '';
    if (r.allowances && r.allowances.items.length) {
      const capText = it => it.key === 'panier' ? `${LA.cap} ${dh(it.cap)}, ${r.allowances.workedDays} ${LA.days}`
                         : it.key === 'representation' ? `${LA.cap} ${dh(it.cap)}, 10 % ${LA.base}` : `${LA.cap} ${dh(it.cap)}`;
      allow = `<h3 class="rh">${esc(L.allowTitle)}</h3><ul class="checks">` + r.allowances.items.map(it =>
        `<li class="${it.excess > 0 ? 'no' : 'ok'}">${esc(LA[it.key] || it.key)} : <span class="num">${dh(it.amount)}</span>, ${esc(LA.of)} <span class="num">${dh(it.exempt)}</span> ${esc(LA.exempt)} <small>(${esc(capText(it))})</small></li>`).join('') + '</ul>';
    }
    const F = L2.fiche || {}, fill = (t, o) => esc(t || '').replace(/\{(\w+)\}/g, (m, k) => (k in o ? o[k] : m));
    const irNote = F.ir ? `<p class="sm-note">${fill(F.ir, { g: dh(g), fp: dh(S.round2(T.professionalExpensesAnnual / 12)), fr: pct.format(T.professionalExpensesRate), ni: dh(T.netTaxableIncomeMonthly),
      y: year, m: pct.format(T.marginalRate), fam: dh(T.familyReductionAnnual) }).replace(' − AMO =', ' − AMO' + ((dd.insurance || dd.retirement) && (L2.ins || {}).comp ? esc(L2.ins.comp) : '') + ' =')}</p>` : '';
    const detail = `<details class="sm-d"><summary>${esc(SM.show || L.breakdown)}</summary>
      <table class="sm-t"><thead><tr><th>${esc(cols[0])}</th><th class="sm-hide">${esc(cols[1])}</th><th>${esc(cols[2])}</th><th>${esc(cols[3])}</th></tr></thead><tbody>${rows}</tbody></table>
      ${irNote}${where}${allow}${cmpYear}${emp}
      <p class="src">${esc(L.verified)} ${esc(day(r.rules.verifiedOn))}.</p></details>`;

    out.innerHTML = `
      ${r.isEstimate ? `<p class="warn">${esc(L.draftBanner)}</p>` : ''}
      ${headline}
      ${note}
      ${summary}
      ${cmp}
      ${detail}`;

    if (!tracked) { tracked = true; window.mqTrack && window.mqTrack('calc_used', { tool: 'salary', mode, year }); }
    try { // shareable URL; some embedded viewers forbid history changes
      const u = new URL(location.href);
      u.searchParams.set('b', amount); u.searchParams.set('d', dependants); u.searchParams.set('y', year);
      mode === 'net' ? u.searchParams.set('m', 'net') : u.searchParams.delete('m');
      const xv = { pr: extras.taxableAllowancesMonthly, pa: extras.panierMonthly, tr: extras.transportMonthly, re: extras.representationMonthly };
      Object.entries(xv).forEach(([k, v]) => v > 0 ? u.searchParams.set(k, v) : u.searchParams.delete(k));
      seniorityYears > 0 ? u.searchParams.set('an', seniorityYears) : u.searchParams.delete('an');
      insVal > 0 ? u.searchParams.set('mu', insVal) : u.searchParams.delete('mu'); insVal > 0 && insDh ? u.searchParams.set('muu', 'dh') : u.searchParams.delete('muu');
      cimr > 0 ? u.searchParams.set('ci', cimr) : u.searchParams.delete('ci');
      raiseVal > 0 ? u.searchParams.set('au', raiseVal) : u.searchParams.delete('au');
      raiseVal > 0 && raiseDh ? u.searchParams.set('auu', 'dh') : u.searchParams.delete('auu');
      if (anyExtra) { u.searchParams.set('j', extras.workedDays == null ? 26 : extras.workedDays); extras.transportZone === 'outside' ? u.searchParams.set('tz', 'outside') : u.searchParams.delete('tz'); }
      else { u.searchParams.delete('j'); u.searchParams.delete('tz'); }
      history.replaceState(null, '', u);
    } catch (e) { /* keep calculating */ }
  }
  root.addEventListener('input', run);
  root.addEventListener('change', run);
  run();
})();
