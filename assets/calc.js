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
    let cmp = '';
    if (year === 2026 && S.SUPPORTED_YEARS.includes(2027)) {
      const o = S.calculate(Object.assign({}, common, { grossMonthly: base, year: 2027 }));
      if (o.ok) {
        const diff = S.round2(o.net.monthly - r.net.monthly);
        const word = diff > 0 ? `+${dh(diff)} ${L.diffMore}` : diff < 0 ? `${dh(diff)} ${L.diffLess}` : L.diffSame;
        cmp = `<p class="cmp">${esc(L.vs2027)} <b class="num">${dh(o.net.monthly)}</b> (${esc(word)}).</p>`;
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
          .replace('{d}', `<b class="num">${dh(dm)}</b>`).replace('{a}', dh(S.round2(dm * 12)))}</p>` + cmp;
      }
    }
    // net mode: the base needed today, then what the raise does to it
    if (mode === 'net' && raiseVal > 0 && L2.nRaise) {
      const b2 = S.round2(raiseDh ? base + raiseVal : base * (1 + raisePct / 100));
      const o = S.calculate(Object.assign({}, common, { grossMonthly: b2 }));
      if (o.ok) {
        const dm = S.round2(o.net.monthly - r.net.monthly);
        cmp = `<p class="cmp">${esc(L2.nRaise).replace('{p}', esc(raiseDh ? dh(raiseVal) : pct.format(raisePct / 100))).replace('{s}', `<b class="num">${dh(b2)}</b>`)
          .replace('{n}', `<b class="num">${dh(o.net.monthly)}</b>`).replace('{d}', `<b class="num">${dh(dm)}</b>`).replace('{a}', dh(S.round2(dm * 12)))}</p>` + cmp;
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
    const headline = mode === 'net'
      ? `<div class="k">${esc(anyExtra ? (L.baseNeeded || L.gross) : L.gross)}</div><div class="big num">${dh(base)}</div><div class="muted num">${esc(netLabel)} : ${dh(r.net.monthly)}</div>`
      : `<div class="k">${esc(netLabel)}</div><div class="big num">${dh(r.net.monthly)}</div><div class="muted num">${dh(r.net.annual)} ${esc(L.perYear)}</div>`;

    // payslip-style lines
    const row = (label, value, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(label)}</td><td class="num">${value}</td></tr>`;
    let top = '';
    if (anyExtra) {
      top += row(L2.base, dh(base - raiseAmt));
      if (raiseAmt > 0 && L2.lRaise) top += row(L2.lRaise.replace('{p}', raiseDh ? dh(raiseVal) : pct.format(raisePct / 100)), dh(raiseAmt));
      if (r.components.seniorityMonthly) top += row((L2.seniority || '').replace('{p}', pct.format(r.components.seniorityRate)), dh(r.components.seniorityMonthly));
      if (r.components.taxableBonusesMonthly) top += row(L2.bonuses, dh(r.components.taxableBonusesMonthly));
      if (r.components.allowanceExcessMonthly) top += row(L2.excess, dh(r.components.allowanceExcessMonthly));
      top += row(L2.taxableGross, dh(g), 'sub');
    } else top += row(L.gross, dh(g));
    const bottom = (exempt ? row(L2.exempt, `+ ${dh(exempt)}`) : '') + row(netLabel, dh(r.net.monthly), 'tot');

    let allow = '';
    if (r.allowances && r.allowances.items.length) {
      const capText = it => it.key === 'panier' ? `${LA.cap} ${dh(it.cap)}, ${r.allowances.workedDays} ${LA.days}`
                         : it.key === 'representation' ? `${LA.cap} ${dh(it.cap)}, 10 % ${LA.base}` : `${LA.cap} ${dh(it.cap)}`;
      allow = `<h3 class="rh">${esc(L.allowTitle)}</h3><ul class="checks">` + r.allowances.items.map(it =>
        `<li class="${it.excess > 0 ? 'no' : 'ok'}">${esc(LA[it.key] || it.key)} : <span class="num">${dh(it.amount)}</span>, ${esc(LA.of)} <span class="num">${dh(it.exempt)}</span> ${esc(LA.exempt)} <small>(${esc(capText(it))})</small></li>`).join('') + '</ul>';
    }

    // the result as a payslip: one line per item, tap a line to read how it is computed
    const F = L2.fiche;
    let fiche = '';
    if (F) {
      const p2 = new Intl.NumberFormat(L.numLocale, { style: 'percent', maximumFractionDigits: 2 });
      const fill = (t, o) => esc(t).replace(/\{(\w+)\}/g, (m, k) => (k in o ? o[k] : m));
      const dd = Object.fromEntries(r.deductions.map(x => [x.key, x]));
      const line = (label, amount, sign, expl, sub, cls) => `<details class="ps-row${cls ? ' ' + cls : ''}"><summary><span class="ps-l">${esc(label)}${sub ? `<small>${sub}</small>` : ''}</span>`
        + `<span class="num ps-a">${sign}${dh(amount)}</span></summary><p>${expl}</p></details>`;
      const c = r.components, rows = [];
      const raiseTxt = raiseDh ? dh(raiseVal) : pct.format(raisePct / 100);
      rows.push(line(L2.base || L.gross, base - raiseAmt, '', fill(F.base, {})));
      if (raiseAmt > 0 && L2.lRaise) rows.push(line(L2.lRaise.replace('{p}', raiseTxt), raiseAmt, '+ ', fill(L2.eRaise, { b: dh(amount), r: dh(raiseAmt), s: dh(base) })));
      if (c.seniorityMonthly) rows.push(line((L2.seniority || '').replace('{p}', pct.format(c.seniorityRate)), c.seniorityMonthly, '+ ', fill(F.sen, { p: pct.format(c.seniorityRate), b: dh(base) }), fill(F.baseL, { b: dh(base), r: pct.format(c.seniorityRate) })));
      if (c.taxableBonusesMonthly) rows.push(line(L2.bonuses, c.taxableBonusesMonthly, '+ ', fill(F.bonus, {})));
      if (c.allowanceExcessMonthly) rows.push(line(L2.excess, c.allowanceExcessMonthly, '+ ', fill(F.excess, {})));
      rows.push(line(L2.taxableGross || L.gross, g, '', fill(F.gross, {}), '', 'ps-sub'));
      rows.push(line(L.lines.cnss, d.cnss, '− ', fill(F.cnss, { r: p2.format(dd.cnss.rate), b: dh(dd.cnss.base) }), fill(F.baseL, { b: dh(dd.cnss.base), r: p2.format(dd.cnss.rate) })));
      rows.push(line(L.lines.amo, d.amo, '− ', fill(F.amo, { r: p2.format(dd.amo.rate), b: dh(dd.amo.base) }), fill(F.baseL, { b: dh(dd.amo.base), r: p2.format(dd.amo.rate) })));
      const I = L2.ins || {};
      if (dd.insurance) rows.push(line(I.lIns, dd.insurance.monthly, '− ', fill(I.eIns, {}), fill(F.baseL, { b: dh(dd.insurance.base), r: p2.format(dd.insurance.rate) })));
      if (dd.retirement) rows.push(line(I.lCimr, dd.retirement.monthly, '− ', fill(I.eCimr, {})));
      const T = r.tax;
      rows.push(line(L.lines.incomeTax, d.incomeTax, '− ', fill(F.ir, { g: dh(g), fp: dh(S.round2(T.professionalExpensesAnnual / 12)), fr: pct.format(T.professionalExpensesRate), ni: dh(T.netTaxableIncomeMonthly),
        y: year, m: pct.format(T.marginalRate), fam: dh(T.familyReductionAnnual) }).replace(' − AMO =', ' − AMO' + ((dd.insurance || dd.retirement) && (L2.ins || {}).comp ? esc(L2.ins.comp) : '') + ' ='), esc(L.lines.marginal) + ' ' + pct.format(T.marginalRate)));
      if (exempt) rows.push(line(L2.exempt, exempt, '+ ', fill(F.exempt, {})));
      const compTxt = (dd.insurance || dd.retirement) && I.comp ? esc(I.comp) : '';
      rows.push(line(netLabel, r.net.monthly, '', fill(F.net, { x: compTxt + (exempt ? esc(F.netx) : '') }), '', 'ps-tot'));
      fiche = `<div class="ps"><div class="ps-h"><b>${fill(F.title, { y: year })}</b><span>${esc(F.hint)}</span></div>`
        + `<div class="ps-cols"><span>${esc(F.cols[0])}</span><span>${esc(F.cols[1])}</span></div>${rows.join('')}</div>`;
    }
    out.innerHTML = `
      ${r.isEstimate ? `<p class="warn">${esc(L.draftBanner)}</p>` : ''}
      ${headline}
      ${note}
      ${where}
      ${fiche}
      ${allow}
      ${cmp}
      ${emp}
      <details><summary>${esc(L.breakdown)}</summary><table><tbody>
        <tr><td>${esc(L.lines.fp)}</td><td class="num">${dh(r.tax.professionalExpensesAnnual)} (${pct.format(r.tax.professionalExpensesRate)})</td></tr>
        <tr><td>${esc(L.lines.taxable)}</td><td class="num">${dh(r.tax.netTaxableIncomeAnnual)}</td></tr>
        <tr><td>${esc(L.lines.family)}</td><td class="num">${dh(r.tax.familyReductionAnnual)}</td></tr>
        <tr><td>${esc(L.lines.marginal)}</td><td class="num">${pct.format(r.tax.marginalRate)}</td></tr>
        <tr><td>${esc(L.lines.effective)}</td><td class="num">${pct.format(r.totals.effectiveMandatoryRate)}</td></tr>
      </tbody></table>
      <p class="src">${esc(L.verified)} ${esc(day(r.rules.verifiedOn))}.</p></details>`;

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
