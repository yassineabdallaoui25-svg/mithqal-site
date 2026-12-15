/* MITHQAL — income tax on rental income (revenus fonciers, Morocco). Uses the salary engine (rules.js + payroll.js)
   for the progressive scale and the salary part. Used by the page (assets/rent.js) and by _tools/lot6_numbers.js. No UI here.

   Rules checked on 15/12/2026:
   - Net rental income = gross rent - 40% flat allowance (CGI art. 64-II); it is added to the other income
     (salary) and taxed with the progressive scale of the year (art. 73-I).
   - Option: 20% flat final rate on the gross rent subject to withholding (art. 73-II-F, since 2025): then the rent
     is not added to the global income.
   - Withholding by a tenant who is a company or a business under the real or simplified regime (art. 160 bis):
     10% if the annual gross rent is below 120,000 MAD, 15% from 120,000 MAD; not final, credited against the tax.
     No withholding when the annual gross rent is 40,000 MAD or less (2026), 60,000 MAD or less from 1 January 2027
     (2027 Finance Law no. 60-26).
   - Annual return before 1 March of the following year (unless the 20% flat option applies). */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./rules.js'), require('./payroll.js'));
  else root.MQRent = factory(root.MQSalaryRules, root.MQSalary);
})(typeof self !== 'undefined' ? self : this, function (R, P) {
  'use strict';

  const RULES = Object.freeze({
    verifiedOn: '2026-12-15',
    allowance: 0.40,
    flatRate: 0.20,
    withholding: Object.freeze({ low: 0.10, high: 0.15, highFrom: 120000, exemptUpTo: Object.freeze({ 2026: 40000, 2027: 60000 }) })
  });

  const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;

  /* rentAnnual: gross rent of the year. grossMonthly: monthly gross salary (0 if none). */
  function simulate({ year = 2026, rentAnnual = 0, grossMonthly = 0, dependants = 0 }) {
    const rules = R.RULES[year];
    if (!rules || !(rentAnnual > 0)) return { ok: false };
    const brackets = rules.tax.brackets, fam = rules.tax.familyReduction;
    const netRent = rentAnnual * (1 - RULES.allowance);
    let rniSalary = 0;
    if (grossMonthly > 0) {
      const s = P.calculate({ year, grossMonthly, dependants });
      if (s.ok) rniSalary = s.tax.netTaxableIncomeAnnual;
    }
    const famRed = Math.min(dependants, fam.maxDependants) * fam.perDependantAnnual;
    const taxOf = rni => Math.max(0, P.progressiveTax(rni, brackets).tax - famRed);
    const without = taxOf(rniSalary), withRent = taxOf(rniSalary + netRent);
    const scaleTax = Math.max(0, withRent - without);
    const flatTax = rentAnnual * RULES.flatRate;
    const W = RULES.withholding, exemptUpTo = W.exemptUpTo[year] || W.exemptUpTo[2026];
    const wRate = rentAnnual <= exemptUpTo ? 0 : rentAnnual < W.highFrom ? W.low : W.high;
    return {
      ok: true, year, rentAnnual, netRent: r2(netRent), rniSalary: r2(rniSalary),
      scaleTax: r2(scaleTax), scaleRate: scaleTax / rentAnnual,
      marginalRate: P.progressiveTax(rniSalary + netRent, brackets).marginalRate,
      flatTax: r2(flatTax), best: flatTax < scaleTax ? 'flat' : 'scale',
      withholding: { rate: wRate, amount: r2(rentAnnual * wRate), exemptUpTo }
    };
  }

  return { RULES, simulate };
});
