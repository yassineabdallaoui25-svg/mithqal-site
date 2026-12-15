/* MITHQAL — home loan engine (Morocco). Rules and maths in one place, used by the page (assets/loan.js)
   and by the build script (_tools/lot4_numbers.js). No UI here.

   Rates checked on 15/12/2026:
   - Average housing-loan rate: 4.99% before VAT (Bank Al-Maghrib lending-rate survey, Q3 2026). Default 5%.
   - VAT on bank interest: 10% (CGI art. 99). The monthly payment is computed on rate × 1.10.
   - Debt ratio: banks cap all loan payments at 40% of net monthly income.
   - Registration duty on a home: 4% (CGI art. 133).
   - Land registry (ANCFCC, decree 2-16-375): sale 1.5% + 100 MAD (min 500 MAD), certificate 100 MAD;
     mortgage registration 0.5% up to 250,000, 1.5% from 250,001 to 5,000,000, 0.5% above, + 100 MAD.
   - Bank file fee: at most 0.1% of the loan before VAT (10%).
   - Notary fees: no single public scale; estimate 1% of the price + 20% VAT.
   - Direct housing aid (2024-2028, daamsakane.ma): 100,000 MAD up to a 300,000 MAD price, 70,000 MAD up to 700,000 MAD. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.MQLoan = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const RULES = Object.freeze({
    verifiedOn: '2026-12-15',
    defaultRate: 5,          // % a year, before VAT
    vatOnInterest: 0.10,
    insuranceRate: 0.30,     // % of the amount borrowed, a year (estimate; depends on age and bank)
    maxDebtRatio: 0.40,
    registration: 0.04,
    landRegistry: { rate: 0.015, fixed: 100, min: 500, certificate: 100 },
    mortgage: { tranches: [[250000, 0.005], [5000000, 0.015], [Infinity, 0.005]], fixed: 100 },
    bankFile: { rate: 0.001, vat: 0.10 },
    notary: { rate: 0.01, vat: 0.20 },
    aid: [{ maxPrice: 300000, amount: 100000 }, { maxPrice: 700000, amount: 70000 }]
  });

  const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;
  const monthlyRate = rate => (rate / 100) * (1 + RULES.vatOnInterest) / 12;

  /* Monthly payment (principal + interest incl. VAT), insurance excluded. */
  function payment(loan, rate, years) {
    const n = Math.round(years * 12), i = monthlyRate(rate);
    if (!(loan > 0) || !(n > 0)) return 0;
    return i === 0 ? loan / n : loan * i / (1 - Math.pow(1 + i, -n));
  }

  /* Largest loan whose payment + insurance fits in a monthly budget. */
  function maxLoan(budget, rate, years, insRate) {
    const per = payment(1, rate, years) + (insRate || 0) / 100 / 12;
    return budget > 0 && per > 0 ? budget / per : 0;
  }

  function mortgageDuty(loan) {
    let left = loan, from = 0, duty = 0;
    for (const [to, rate] of RULES.mortgage.tranches) {
      const part = Math.max(0, Math.min(left, to - from));
      duty += part * rate; left -= part; from = to;
      if (left <= 0) break;
    }
    return duty + RULES.mortgage.fixed;
  }

  /* Buying costs on top of the price. */
  function fees(price, loan) {
    const L = RULES.landRegistry, n = RULES.notary, b = RULES.bankFile;
    const lines = [
      { key: 'registration', amount: price * RULES.registration },
      { key: 'landRegistry', amount: Math.max(L.min, price * L.rate + L.fixed) + L.certificate },
      { key: 'notary', amount: price * n.rate * (1 + n.vat) }
    ];
    if (loan > 0) {
      lines.push({ key: 'mortgage', amount: mortgageDuty(loan) });
      lines.push({ key: 'bankFile', amount: loan * b.rate * (1 + b.vat) });
    }
    lines.forEach(x => { x.amount = r2(x.amount); });
    const total = r2(lines.reduce((a, x) => a + x.amount, 0));
    return { lines, total, share: price > 0 ? total / price : 0 };
  }

  function aid(price) {
    const step = RULES.aid.find(a => price > 0 && price <= a.maxPrice);
    return step ? step.amount : 0;
  }

  /* Full simulation. Inputs in MAD, rate and insRate in % a year, years in years. */
  function simulate(o) {
    const price = Math.max(0, +o.price || 0), down = Math.min(price, Math.max(0, +o.down || 0));
    const years = +o.years || 25, rate = o.rate == null ? RULES.defaultRate : Math.max(0, +o.rate);
    const insRate = o.insRate == null ? RULES.insuranceRate : Math.max(0, +o.insRate);
    const income = Math.max(0, +o.income || 0), other = Math.max(0, +o.otherLoans || 0);
    const loan = price - down, n = Math.round(years * 12);
    if (!(loan > 0) || !(n > 0)) return { ok: false };
    const pay = payment(loan, rate, years), ins = loan * insRate / 100 / 12, monthly = pay + ins;
    const interest = pay * n - loan, vat = interest - interest / (1 + RULES.vatOnInterest);
    let bal = loan, firstYear = 0;
    const i = monthlyRate(rate);
    for (let k = 0; k < Math.min(12, n); k++) { const it = bal * i; firstYear += it; bal -= pay - it; }
    const f = fees(price, loan);
    const out = {
      ok: true, price, down, loan, years, rate, insRate,
      payment: r2(pay), insurance: r2(ins), monthly: r2(monthly),
      interest: r2(interest), vat: r2(vat), insuranceTotal: r2(ins * n), cost: r2(interest + ins * n),
      firstYearInterest: r2(firstYear), fees: f, cashNeeded: r2(down + f.total), aid: aid(price)
    };
    if (income > 0) {
      const budget = Math.max(0, income * RULES.maxDebtRatio - other);
      out.debt = { ratio: (monthly + other) / income, budget: r2(budget), maxLoan: Math.floor(maxLoan(budget, rate, years, insRate) / 1000) * 1000 };
    }
    return out;
  }

  return { RULES, payment, maxLoan, fees, aid, simulate, mortgageDuty };
});
