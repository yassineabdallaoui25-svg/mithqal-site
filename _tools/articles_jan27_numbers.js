// Numbers for the two January 2027 articles (minimum wage, January payslip). Site engine only, nothing typed by hand.
//   node _tools/articles_jan27_numbers.js > /tmp/mq_jan27.json
const S = require('../assets/engine/payroll.js');
const R = require('../assets/engine/rules.js');
const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;
const calc = (g, d = 0, y = 2027) => S.calculate({ grossMonthly: g, dependants: d, year: y });
const line = (r, k) => r.deductions.find(x => x.key === k).monthly;
const emp = g => { const c = Math.min(g, 6000); return r2(r2(c * .0898) + r2(g * .064) + r2(g * .0411) + r2(g * .016)); };  // same rates as grow_numbers.js
const H = R.RULES[2027].allowances.smigHourly, gross = h => r2(h * 191);
const out = { hourly: H, smig: {}, rises: [], hours: [], history: {} };
const base = gross(H), bn = calc(base);
out.smig = { gross: base, net: bn.net.monthly, net26: calc(base, 0, 2026).net.monthly, ir26: line(calc(base, 0, 2026), 'incomeTax'), ir27: line(bn, 'incomeTax'), cost: r2(base + emp(base)) };
for (const p of [3, 5, 10]) {
  const h = r2(H * (1 + p / 100)), g = gross(h), n = calc(g).net.monthly;
  out.rises.push({ p, h, gross: g, net: n, gain: r2(n - out.smig.net), cost: r2(g + emp(g) - out.smig.cost) });
}
for (const w of [20, 30, 40, 44]) {   // weekly hours; 44 h = 191 h a month on payslips, the others pro rata
  const m = w === 44 ? 191 : r2(191 * w / 44), g = r2(H * m);
  out.hours.push({ w, m, gross: g, net: calc(g).net.monthly });
}
const sg = r2(base * 1.05); out.senior = { gross: sg, net: calc(sg).net.monthly };
out.history = { from: 14.81, to: H, pct: r2((H / 14.81 - 1) * 100) };
// January payslip: full example, December 2026 against January 2027
const ex = (y) => { const r = calc(10000, 2, y); return { gross: 10000, cnss: line(r, 'cnss'), amo: line(r, 'amo'), pro: r2(r.tax.professionalExpensesAnnual / 12), base: r.tax.netTaxableIncomeMonthly,
  before: r2(r.tax.beforeFamilyAnnual / 12), fam: r2(r.tax.familyReductionAnnual / 12), ir: line(r, 'incomeTax'), net: r.net.monthly }; };
out.ex = { 2026: ex(2026), 2027: ex(2027) };
out.ir = [5000, 6000, 7000, 8000, 9000, 10000, 12000, 15000, 20000].map(g => ({ g, a0: line(calc(g, 0, 2026), 'incomeTax'), b0: line(calc(g, 0, 2027), 'incomeTax'), a2: line(calc(g, 2, 2026), 'incomeTax'), b2: line(calc(g, 2, 2027), 'incomeTax') }));
out.day = [base, 6000, 10000].map(g => ({ g, d: r2(g / 26) }));
out.panier = { day: r2(2 * H), month: r2(2 * H * 26) };
console.log(JSON.stringify(out, null, 1));
