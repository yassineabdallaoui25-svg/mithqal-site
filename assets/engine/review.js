/* MITHQAL — review tools for accounting firms (Morocco): payment terms (law 69-21), audit materiality, monetary unit sampling.
   Used by the pages (assets/firm-review.js) and by _tools/lot8_numbers.js. No UI here. Dates are 'YYYY-MM-DD' strings.

   Rules checked on 22/12/2026:
   - Payment terms: commercial code art. 78-1 to 78-10 (law 69-21) and DGI circular no. 734 of 18/10/2023, read in full in its original text.
     60 days without agreement, 120 at most with one, from the invoice date; if the invoice is issued after the month of delivery, from the end of
     that month. The first day counts: 17/07/2023 + 60 days = 14/09/2023 (example of the circular). A due date on a day off moves to the next working day.
   - Fine on the amount incl. VAT: central bank policy rate of the end of the first late month, then 0.85% for each further month. Every calendar month
     touched counts in full (circular: due 25 August, paid 5 September = 2 months). Shared out by quarter; quarterly total rounded up to 1 MAD.
   - Policy rate: 3% until June 2024, 2.75% from 25/06/2024, 2.5% from 17/12/2024, 2.25% since 18/03/2025 (kept on 15/12/2026).
   - Invoices covered from 1/07/2023 (turnover above 50 M MAD), 1/01/2024 (10 to 50 M), 1/01/2025 (2 to 10 M). Up to 10,000 MAD incl. VAT: only from 2025.
   - Return missing, late or unpaid: 5,000 / 12,500 / 50,000 / 125,000 / 250,000 MAD by turnover (art. 78-6); 5,000 MAD per missing or wrong invoice.
   - Materiality: IFAC guide to using ISAs (ISA 320): 3-7% of profit, 1-3% of revenue or expenses, 1-3% of assets, 3-5% of equity; performance
     materiality 60 to 85%. Clearly trivial: 5% is common practice, no standard sets it.
   - Sample size: Poisson model behind the AICPA monetary unit sampling tables (factor 3.00 at 95%, 2.31 at 90% without expected misstatement). */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.MQReview = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const DAY = 86400000, r2 = x => (Math.round((x + Number.EPSILON) * 100) / 100) || 0;
  const utc = s => { const p = s.split('-').map(Number); return Date.UTC(p[0], p[1] - 1, p[2]); };
  const iso = t => new Date(t).toISOString().slice(0, 10);
  const valid = s => /^\d{4}-\d{2}-\d{2}$/.test(s || '') && +s.slice(5, 7) >= 1 && +s.slice(5, 7) <= 12 && iso(utc(s)) === s;
  const eom = s => iso(Date.UTC(+s.slice(0, 4), +s.slice(5, 7), 0));
  const quarter = ym => ym.slice(0, 4) + '-' + Math.ceil(+ym.slice(5, 7) / 3);
  const quarterEnd = q => iso(Date.UTC(+q.slice(0, 4), +q.slice(5) * 3, 0));

  const RULES = Object.freeze({
    verifiedOn: '2026-12-22', legal: 60, max: 120, more: 0.0085,
    rates: Object.freeze([['2025-03', 0.0225], ['2024-12', 0.025], ['2024-06', 0.0275], ['0000-00', 0.03]]),
    /* turnover band: first invoices covered, fixed fine for a missing or late return */
    bands: Object.freeze({ s: ['2025-01-01', 5000], m: ['2024-01-01', 12500], l: ['2023-07-01', 50000], xl: ['2023-07-01', 125000], xxl: ['2023-07-01', 250000] }),
    small: 10000, smallFrom: '2025-01-01', perInvoice: 5000
  });
  const HOLIDAYS = ['01-01', '01-11', '01-14', '05-01', '07-30', '08-14', '08-20', '08-21', '10-31', '11-06', '11-18'];
  /* religious holidays at the dates announced in Morocco; later years are not known in advance */
  const RELIGIOUS = ['2025-03-31', '2025-04-01', '2025-06-07', '2025-06-08', '2025-06-27', '2025-09-05', '2025-09-06', '2026-03-20', '2026-03-21', '2026-05-27', '2026-05-28', '2026-06-17', '2026-08-25', '2026-08-26'];
  const off = s => { const d = new Date(utc(s)).getUTCDay(), k = s.slice(5); return d === 0 || d === 6 || RELIGIOUS.includes(s) || HOLIDAYS.includes(k) && !(k === '10-31' && s < '2026') && !(k === '01-14' && s < '2024'); };
  const rate = ym => RULES.rates.find(r => ym >= r[0])[1];

  /* inv: { issued, delivered ('' = same month), amount (incl. VAT), days (agreed, 0 = none), paid ('' = unpaid) } ; until: count an unpaid invoice up to this date */
  function payment(inv, band, until) {
    const amount = +inv.amount || 0;
    if (!valid(inv.issued) || !(amount > 0) || inv.paid && !valid(inv.paid) || inv.delivered && !valid(inv.delivered)) return { ok: false };
    const d = Math.round(+inv.days || 0), days = d > 0 ? Math.min(d, RULES.max) : RULES.legal;
    const start = inv.delivered && eom(inv.delivered) < inv.issued ? eom(inv.delivered) : inv.issued;
    let due = iso(utc(start) + (days - 1) * DAY);
    const legal = due;
    while (off(due)) due = iso(utc(due) + DAY);
    const from = (RULES.bands[band] || RULES.bands.s)[0];
    const out = { ok: true, start, days, cut: d > RULES.max, legal, due, late: 0, months: [], quarters: {}, total: 0, excluded: '' };
    if (inv.issued < from) out.excluded = 'before'; else if (amount <= RULES.small && inv.issued < RULES.smallFrom) out.excluded = 'small';
    const end = inv.paid || until;
    if (!valid(end) || end <= due) return out;
    out.late = Math.round((utc(end) - utc(due)) / DAY);
    let ym = iso(utc(due) + DAY).slice(0, 7);
    for (; ym <= end.slice(0, 7) && out.months.length < 600;) {
      const x = out.months.length ? RULES.more : rate(ym);
      out.months.push({ ym, rate: x });
      if (!out.excluded) { const q = quarter(ym); out.quarters[q] = (out.quarters[q] || 0) + amount * x; }
      ym = iso(Date.UTC(+ym.slice(0, 4), +ym.slice(5, 7), 1)).slice(0, 7);
    }
    Object.keys(out.quarters).forEach(q => { out.quarters[q] = r2(out.quarters[q]); });
    out.total = r2(Object.values(out.quarters).reduce((a, b) => a + b, 0));
    return out;
  }
  const roundUp = x => Math.ceil(r2(x) - 1e-9) || 0;

  /* ---------------------------------------------------------------- materiality */
  const BASES = Object.freeze({ profit: [0.03, 0.07, 0.05], revenue: [0.01, 0.03, 0.01], expenses: [0.01, 0.03, 0.01], assets: [0.01, 0.03, 0.01], equity: [0.03, 0.05, 0.03] });
  function materiality(base, pct, work, trivial) {
    const b = Math.abs(+base || 0), m = r2(b * pct / 100);
    return { ok: m > 0, overall: m, work: r2(m * work / 100), trivial: r2(m * trivial / 100) };
  }

  /* ---------------------------------------------------------------- monetary unit sampling */
  function lnGamma(x) {
    const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
    let y = x, t = x + 5.5, s = 1.000000000190015; t -= (x + 0.5) * Math.log(t);
    for (let j = 0; j < 6; j++) s += c[j] / ++y;
    return -t + Math.log(2.5066282746310005 * s / x);
  }
  /* upper regularised incomplete gamma Q(a, x) */
  function Q(a, x) {
    if (x <= 0) return 1;
    const g = lnGamma(a);
    if (x < a + 1) { let ap = a, d = 1 / a, s = d; for (let n = 0; n < 500; n++) { d *= x / ++ap; s += d; if (Math.abs(d) < Math.abs(s) * 1e-13) break; } return 1 - s * Math.exp(-x + a * Math.log(x) - g); }
    let b = x + 1 - a, c = 1e300, d = 1 / b, h = d;
    for (let i = 1; i < 500; i++) { const an = -i * (i - a); b += 2; d = an * d + b; if (Math.abs(d) < 1e-300) d = 1e-300; c = b + an / c; if (Math.abs(c) < 1e-300) c = 1e-300; d = 1 / d; const e = d * c; h *= e; if (Math.abs(e - 1) < 1e-13) break; }
    return Math.exp(-x + a * Math.log(x) - g) * h;
  }
  /* confidence factor: risk = 1 - confidence, r = expected / tolerable misstatement */
  function factor(risk, r) {
    let lo = 0, hi = 400;
    for (let i = 0; i < 80; i++) { const m = (lo + hi) / 2; if (Q(1 + r * m, m) > risk) lo = m; else hi = m; }
    return (lo + hi) / 2;
  }
  function sample(p) {
    const book = +p.book || 0, tol = +p.tolerable || 0, exp = Math.max(0, +p.expected || 0), risk = 1 - (+p.confidence || 95) / 100;
    if (!(book > 0) || !(tol > 0)) return { ok: false, why: 'input' };
    if (exp / tol > 0.6) return { ok: false, why: 'expected' };
    const f = factor(risk, exp / tol), size = Math.max(1, Math.ceil(f * book / tol - 1e-9));
    return { ok: true, factor: f, size, interval: Math.max(0.01, Math.floor(book / size * 100) / 100) };
  }
  /* items: [{ ref, amount }] ; every interval-th dirham from `start` (0 < start <= interval) picks the line that holds it */
  function select(items, interval, start) {
    const out = []; let cum = 0, next = start;
    items.forEach((x, i) => {
      if (!(x.amount > 0)) return;
      cum = r2(cum + x.amount);
      if (next > cum + 1e-9) return;
      let hits = 0; while (next <= cum + 1e-9) { hits++; next = start + Math.round((next - start) / interval + 1) * interval; }
      out.push({ line: i + 1, ref: x.ref, amount: x.amount, cum, hits, full: x.amount >= interval });
    });
    return out;
  }

  return { RULES, payment, rate, quarter, quarterEnd, roundUp, off, valid, BASES, materiality, factor, sample, select };
});
