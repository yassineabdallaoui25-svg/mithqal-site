// Numbers for content lot 2 (seniority bonus, income tax scale, auto-entrepreneur), computed with the site's own engine and rules.
//   node _tools/lot2_numbers.js > /tmp/mq_lot2.json
const R = require('../assets/engine/rules.js');
const S = require('../assets/engine/payroll.js');
const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;
const calc = (g, d = 0, y = 2026) => S.calculate({ grossMonthly: g, dependants: d, year: y });
const ded = (r, k) => (r.deductions.find(x => x.key === k) || { monthly: 0 }).monthly;
const out = {};

// ---------------------------------------------------------------- seniority bonus
const seniorityRate = years => R.SENIORITY.steps.reduce((a, s) => (years >= s.fromYears ? s.rate : a), 0);
out.seniority = {
  steps: R.SENIORITY.steps,
  // prime by base salary and step
  grid: [3422.72, 5000, 8000, 10000, 15000].map(base => ({ base, primes: R.SENIORITY.steps.map(s => r2(base * s.rate)) })),
  // what each step leaves net on an 8,000 base
  net8000: R.SENIORITY.steps.map(s => {
    const prime = r2(8000 * s.rate), a = calc(8000, 0, 2027), b = calc(8000 + prime, 0, 2027);
    return { years: s.fromYears, rate: s.rate, prime, gross: r2(8000 + prime), net: b.net.monthly, netGain: r2(b.net.monthly - a.net.monthly), kept: r2((b.net.monthly - a.net.monthly) / prime * 100) };
  }),
  example: (() => { const prime = r2(6000 * seniorityRate(7)), a = calc(6000, 0, 2027), b = calc(6000 + prime, 0, 2027);
    return { base: 6000, years: 7, rate: seniorityRate(7), prime, netGain: r2(b.net.monthly - a.net.monthly) }; })()
};

// ---------------------------------------------------------------- income tax scale
const scale = y => {
  const t = R.RULES[y].tax; let lower = 0;
  return t.brackets.map((b, i) => { const row = { from: lower, to: b.upTo, rate: b.rate, ded: t.publishedDeductions[i],
    mFrom: r2(lower / 12), mTo: b.upTo == null ? null : r2(b.upTo / 12), mDed: r2(t.publishedDeductions[i] / 12) }; lower = b.upTo; return row; });
};
out.ir = {
  scale2026: scale(2026), scale2027: scale(2027),
  pro2026: R.RULES[2026].tax.professionalExpenses, pro2027: R.RULES[2027].tax.professionalExpenses,
  fam2026: R.RULES[2026].tax.familyReduction, fam2027: R.RULES[2027].tax.familyReduction,
  examples: [4000, 6000, 8000, 10000, 15000, 20000, 30000, 50000].map(g => {
    const a = calc(g), b = calc(g, 0, 2027);
    return { gross: g, taxable: a.tax.netTaxableIncomeMonthly, ir: ded(a, 'incomeTax'), ir27: ded(b, 'incomeTax'),
      eff: r2(ded(a, 'incomeTax') / g * 100), eff27: r2(ded(b, 'incomeTax') / g * 100), marg: a.tax.marginalRate, marg27: b.tax.marginalRate };
  })
};
// worked example: 10,000 gross, 2 dependants, 2027 (in force since 01/01/2027), step by step (annual)
const w = calc(10000, 2, 2027);
out.ir.worked = { gross: 10000, dep: 2, annualGross: w.gross.annual, cnss: ded(w, 'cnss') * 12, amo: ded(w, 'amo') * 12,
  proRate: w.tax.professionalExpensesRate, pro: w.tax.professionalExpensesAnnual, rni: w.tax.netTaxableIncomeAnnual, rniM: w.tax.netTaxableIncomeMonthly,
  before: w.tax.beforeFamilyAnnual, fam: w.tax.familyReductionAnnual, irA: w.tax.incomeTaxAnnual, irM: ded(w, 'incomeTax'),
  slices: w.tax.slices.map(s => ({ from: s.from, to: s.to, rate: s.rate, amount: r2(s.taxedAmount), tax: r2(s.tax) })), net: w.net.monthly };

// ---------------------------------------------------------------- auto-entrepreneur
const ae = (y, kind, ca, oneClient = 0) => {
  const A = R.AUTO_ENTREPRENEUR[y], act = A.activities[kind];
  const excess = kind === 'services' ? Math.max(0, oneClient - A.oneClient.threshold) : 0;
  const ras = r2(excess * A.oneClient.rate), ir = r2((ca - excess) * act.rate);
  return { ca, oneClient, excess, ras, ir, total: r2(ras + ir), eff: r2((ras + ir) / ca * 100), overCap: ca > act.cap };
};
out.ae = {
  rules: R.AUTO_ENTREPRENEUR,
  services: [60000, 100000, 150000, 200000].map(ca => ae(2027, 'services', ca)),
  trade: [100000, 250000, 500000].map(ca => ae(2027, 'trade', ca)),
  // one client: all turnover from a single client (typical "disguised employee" case)
  oneClient: [80000, 100000, 120000, 150000, 200000].map(ca => ({ ca, y26: ae(2026, 'services', ca, ca), y27: ae(2027, 'services', ca, ca) })),
  // the same 120,000 compared with salary: net employee with gross 10,000 / month
  vsSalary: { ae: ae(2027, 'services', 120000, 120000), salaryNet: calc(10000, 0, 2027).net.annual }
};
console.log(JSON.stringify(out, null, 1));
