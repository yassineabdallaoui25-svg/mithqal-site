// Numbers for the "net salary by amount" pages and the year-end bonus page, computed with the site's own engine.
//   node _tools/lot1_numbers.js > /tmp/mq_lot1.json
const S = require('../assets/engine/payroll.js');
const r2 = x => Math.round(x * 100) / 100;
const calc = (g, d = 0, y = 2026) => S.calculate({ grossMonthly: g, dependants: d, year: y });
const EMP = { social: 0.0898, family: 0.064, amo: 0.0411, tfp: 0.016, cap: 6000 };
const empTotal = g => r2(r2(Math.min(g, EMP.cap) * EMP.social) + r2(g * EMP.family) + r2(g * EMP.amo) + r2(g * EMP.tfp));
const ded = (r, k) => (r.deductions.find(x => x.key === k) || { monthly: 0 }).monthly;

const AMOUNTS = [4000, 5000, 6000, 7000, 8000, 9000, 10000, 12000, 15000, 20000, 25000, 30000];
const out = { amounts: [], bonus: [] };
for (const g of AMOUNTS) {
  const r = calc(g), r27 = calc(g, 0, 2027), up = calc(g + 100);
  out.amounts.push({
    gross: g,
    cnss: ded(r, 'cnss'), amo: ded(r, 'amo'), ir: ded(r, 'incomeTax'),
    proRate: r.tax.professionalExpensesRate, proMonthly: r2(r.tax.professionalExpensesAnnual / 12), proCapped: r.tax.professionalExpensesCapped,
    taxable: r.tax.netTaxableIncomeMonthly, marginal: r.tax.marginalRate,
    net: r.net.monthly, net27: r27.net.monthly, ir27: ded(r27, 'incomeTax'),
    proMonthly27: r2(r27.tax.professionalExpensesAnnual / 12), proCapped27: r27.tax.professionalExpensesCapped, taxable27: r27.tax.netTaxableIncomeMonthly,
    effRate27: r2(r27.totals.effectiveDeductionRate * 100),
    gain27: r2(r27.net.monthly - r.net.monthly),
    effRate: r2(r.totals.effectiveDeductionRate * 100),
    keepPer100: r2(up.net.monthly - r.net.monthly),
    employer: empTotal(g), cost: r2(g + empTotal(g)),
    deps: [0, 1, 2, 3].map(d => ({ d, net: calc(g, d).net.monthly, net27: calc(g, d, 2027).net.monthly }))
  });
}
// year-end bonus: one month of salary paid with the December payslip (monthly scale, no annual regularisation)
for (const g of [5000, 6000, 8000, 10000, 15000, 20000, 30000]) {
  const a = calc(g), b = calc(g + g), a27 = calc(g, 0, 2027), b27 = calc(g + g, 0, 2027);
  const nb = r2(b.net.monthly - a.net.monthly), nb27 = r2(b27.net.monthly - a27.net.monthly);
  out.bonus.push({ gross: g, bonus: g, netBonus: nb, kept: r2(nb / g * 100),
    cnss: r2(ded(b, 'cnss') - ded(a, 'cnss')), amo: r2(ded(b, 'amo') - ded(a, 'amo')), ir: r2(ded(b, 'incomeTax') - ded(a, 'incomeTax')),
    netBonus27: nb27, kept27: r2(nb27 / g * 100) });
}
console.log(JSON.stringify(out, null, 1));
