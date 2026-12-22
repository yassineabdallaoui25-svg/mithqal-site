/* MITHQAL — year-end tools for accounting firms (Morocco): taxable result, depreciation schedules, VAT pro rata.
   Used by the pages (assets/firm-closing.js) and by _tools/lot9_numbers.js. No UI here. Dates are 'YYYY-MM-DD' strings.

   Rules checked on 22/12/2026 (CGI = tax code, 2026 edition; the 2027 Finance Law summary read that day changes none of them):
   - Taxable result = accounting result + add-backs - deductions (art. 8). Not deductible: corporate tax, solidarity contribution (art. 11-IV),
     fines (art. 11-I), cash payments above 5,000 MAD a day and 50,000 a month per supplier (art. 11-II), expenses without an invoice (art. 11-III).
   - Donations limited to 2 per thousand of turnover for some bodies (art. 10-I-B-2). The code does not say whether turnover includes VAT.
   - Shareholder current accounts (art. 10-II-A-2): capital fully paid up, principal up to the share capital, rate set each year
     (2.74% for 2025, 2.15% for 2026: order no. 231-26 of 6/02/2026).
   - Passenger cars (art. 10-I-F-1-b): deductible value spread over 5 years in equal parts, VAT included, up to 400,000 MAD per car bought
     since 1 January 2025 (Finance Law 60-24), 300,000 before.
   - Unrealised exchange gains are taxable, unrealised losses deductible, in the year they are recorded (art. 9-I-B-2, 10-II-B).
   - Losses: carried forward 4 years; the part made of depreciation has no time limit (art. 12).
   - Depreciation runs from the first day of the month of acquisition (art. 10-I-F-1-b). Declining balance (art. 10-III-C-1): equipment only,
     no buildings and no passenger cars, linear rate x 1.5 (3-4 years), 2 (5-6 years), 3 (over 6 years).
     Usual practice, not written in the code: first year counted in months, and switch to equal parts once they are higher.
   - VAT pro rata (art. 104): amounts include the VAT due, and for exempt sales with credit (art. 92, 94) the VAT not charged.
     Capital goods: for 5 years, a gap of more than 5 points with the first pro rata moves one fifth of the difference. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.MQClosing = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const r2 = x => (Math.round((x + Number.EPSILON) * 100) / 100) || 0;
  const pos = x => { x = +x; return x > 0 && isFinite(x) ? x : 0; };
  const eom = (y, m) => new Date(Date.UTC(y, m, 0)).toISOString().slice(0, 10);
  const valid = s => /^\d{4}-\d{2}-\d{2}$/.test(s || '') && new Date(s + 'T00:00:00Z').getTime() > 0 && new Date(s + 'T00:00:00Z').toISOString().slice(0, 10) === s;

  const RULES = Object.freeze({
    verifiedOn: '2026-12-22',
    car: Object.freeze({ years: 5, cap: 400000, oldCap: 300000, since: '2025-01-01' }),
    donations: 0.002,
    account: Object.freeze({ 2025: 0.0274, 2026: 0.0215 })
  });
  const carCap = date => date >= RULES.car.since ? RULES.car.cap : RULES.car.oldCap;

  /* ---------------------------------------------------------------- taxable result
     p: { result (net accounting result, may be negative), cit, fines, cash, noInvoice, gifts, provisions, gains (unrealised), otherAdd,
          carPrice (VAT incl.), carSince2025, carMonths, donations, turnover, interest, balance, capital, rate, paidUp,
          dividends, reversals, losses (unrealised exchange), gainsBefore, lossesBefore, otherLess, deficits, deferred, depreciation } */
  function taxable(p) {
    const add = [], less = [], A = (id, v) => { v = r2(v); if (v > 0) add.push({ id, v }); }, L = (id, v) => { v = r2(v); if (v > 0) less.push({ id, v }); };
    A('cit', pos(p.cit)); A('fines', pos(p.fines)); A('cash', pos(p.cash)); A('noInvoice', pos(p.noInvoice)); A('gifts', pos(p.gifts));
    const cap = p.carSince2025 === false ? RULES.car.oldCap : RULES.car.cap, months = Math.min(12, pos(p.carMonths));
    A('car', Math.max(0, pos(p.carPrice) - cap) / RULES.car.years * months / 12);
    A('donations', Math.max(0, pos(p.donations) - pos(p.turnover) * RULES.donations));
    const allowed = p.paidUp === false ? 0 : Math.min(pos(p.balance), pos(p.capital)) * pos(p.rate) / 100;
    A('interest', Math.max(0, pos(p.interest) - allowed));
    A('provisions', pos(p.provisions)); A('gains', pos(p.gains)); A('lossesBefore', pos(p.lossesBefore)); A('otherAdd', pos(p.otherAdd));
    L('dividends', pos(p.dividends)); L('reversals', pos(p.reversals)); L('losses', pos(p.losses)); L('gainsBefore', pos(p.gainsBefore)); L('otherLess', pos(p.otherLess));
    const sum = a => r2(a.reduce((s, x) => s + x.v, 0)), result = r2(+p.result || 0), addTotal = sum(add), lessTotal = sum(less);
    const gross = r2(result + addTotal - lessTotal);
    const usedDeficits = r2(Math.min(Math.max(0, gross), pos(p.deficits))), usedDeferred = r2(Math.min(Math.max(0, gross - usedDeficits), pos(p.deferred)));
    const net = r2(gross - usedDeficits - usedDeferred), loss = Math.max(0, -gross), lossDep = r2(Math.min(loss, pos(p.depreciation)));
    return { ok: true, result, add, less, addTotal, lessTotal, gross, usedDeficits, usedDeferred, net,
      leftDeficits: r2(pos(p.deficits) - usedDeficits), leftDeferred: r2(pos(p.deferred) - usedDeferred + lossDep), lossDep, lossOther: r2(loss - lossDep) };
  }

  /* ---------------------------------------------------------------- depreciation
     p: { cost, date, years (whole number), method: 'linear' | 'declining', close: 1-12, car }
     rows: [{ end (last day of the financial year), months, base, rate, annuity, total, left, blocked (part not deductible, cars), equal (switched to equal parts) }] */
  const coef = years => years >= 3 && years <= 4 ? 1.5 : years >= 5 && years <= 6 ? 2 : years > 6 ? 3 : 0;
  function depreciation(p) {
    const cost = r2(pos(p.cost)), years = p.car ? RULES.car.years : Math.round(pos(p.years));
    if (!cost || !valid(p.date) || years < 1 || years > 50) return { ok: false, why: 'input' };
    const declining = p.method === 'declining' && !p.car, k = coef(years);
    if (declining && !k) return { ok: false, why: 'short' };
    const y0 = +p.date.slice(0, 4), m0 = +p.date.slice(5, 7), close = Math.min(12, Math.max(1, +p.close || 12));
    const first = (close - m0 + 12) % 12 + 1, endYear = m0 <= close ? y0 : y0 + 1;
    const cap = p.car ? carCap(p.date) : 0, share = p.car && cost > cap ? 1 - cap / cost : 0;
    const rows = [], total = years * 12, rate = (declining ? k : 1) / years;
    let done = 0, equal = false;
    if (declining) {
      for (let i = 0; i < years; i++) {
        const base = r2(cost - done), left = years - i, months = i ? 12 : first, deg = base * rate * months / 12;
        if (i && !equal && base / left >= base * rate - 1e-9) equal = true;
        const a = i === years - 1 ? base : r2(equal ? base / left : deg);
        done = r2(done + a);
        rows.push({ end: eom(endYear + i, close), months, base, rate: equal ? 1 / left : rate, annuity: a, total: done, left: r2(cost - done), blocked: 0, equal });
      }
    } else {
      let elapsed = 0, blockedDone = 0;
      for (let i = 0; elapsed < total; i++) {
        const months = Math.min(i ? 12 : first, total - elapsed);
        elapsed += months;
        const cum = elapsed >= total ? cost : r2(cost * elapsed / total), a = r2(cum - done), cumB = r2(cum * share);
        rows.push({ end: eom(endYear + i, close), months, base: cost, rate, annuity: a, total: cum, left: r2(cost - cum), blocked: r2(cumB - blockedDone), equal: false });
        done = cum; blockedDone = cumB;
      }
    }
    return { ok: true, cost, years, rate, coef: declining ? k : 1, declining, cap, blocked: r2(rows.reduce((s, r) => s + r.blocked, 0)), rows };
  }
  /* position of an asset at a year end: annuity of that financial year, total and value left */
  function at(plan, end) {
    let a = 0, t = 0;
    plan.rows.forEach(r => { if (r.end <= end) t = r.total; if (r.end === end) a = r.annuity; });
    return { annuity: a, total: t, left: r2(plan.cost - t) };
  }

  /* ---------------------------------------------------------------- VAT pro rata
     p: { taxable (before VAT), vat (on it), credit (exempt with credit or suspended, before VAT), rate (%), exempt, outside } */
  function prorata(p) {
    const top = r2(pos(p.taxable) + pos(p.vat) + pos(p.credit) * (1 + pos(p.rate) / 100)), out = r2(pos(p.exempt) + pos(p.outside)), all = r2(top + out);
    return all > 0 ? { ok: true, top, out, all, notional: r2(pos(p.credit) * pos(p.rate) / 100), ratio: top / all } : { ok: false };
  }
  /* yearly adjustment of a capital good: first and now are ratios (0 to 1); amount > 0 = extra deduction, < 0 = repayment */
  function adjust(vat, first, now) {
    const gap = now - first, v = pos(vat);
    return { gap, moves: Math.abs(gap) > 0.05 + 1e-9, amount: Math.abs(gap) > 0.05 + 1e-9 ? r2(v * gap / 5) : 0, taken: r2(v * first), full: r2(v * now) };
  }

  return { RULES, taxable, depreciation, at, coef, prorata, adjust, carCap, valid, eom };
});
