// Numbers for the blog article "how much can you borrow on your salary in 2027" (15/12/2026).
//   node _tools/lot5_numbers.js > /tmp/mq_lot5.json
const S = require('../assets/engine/payroll.js');
const R = require('../assets/engine/rules.js');
const L = require('../assets/engine/loan.js');
const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;
const k = x => Math.floor(x / 1000) * 1000;
const rate = L.RULES.defaultRate, ratio = L.RULES.maxDebtRatio;
const net = (g, y) => S.calculate({ grossMonthly: g, dependants: 0, year: y }).net.monthly;
const row = g => {
  const n26 = net(g, 2026), n27 = net(g, 2027), b = n27 * ratio;
  return { gross: g, net26: r2(n26), net27: r2(n27), budget: r2(b), m20: k(L.maxLoan(b, rate, 20, 0)), m25: k(L.maxLoan(b, rate, 25, 0)),
    extra25: k(L.maxLoan(b, rate, 25, 0)) - k(L.maxLoan(n26 * ratio, rate, 25, 0)) };
};
const out = { rate, rateTtc: r2(rate * 1.1), status2027: R.RULES[2027].status };
out.rows = [4000, 5000, 6000, 7000, 8000, 9000, 10000, 12000, 15000, 20000, 25000, 30000].map(row);
out.smigGross = 3422.72; out.smig = row(3422.72);
out.couple = row(8000); out.couple.both = k(L.maxLoan(2 * out.couple.budget, rate, 25, 0));
const g10 = row(10000);
out.rates = [4, 5, 6].map(r => ({ rate: r, m25: k(L.maxLoan(g10.budget, r, 25, 0)) }));
out.terms = [15, 20, 25, 30].map(y => ({ y, m: k(L.maxLoan(g10.budget, rate, y, 0)), cost: r2(g10.budget * y * 12 - k(L.maxLoan(g10.budget, rate, y, 0))) }));
out.maxExtra = Math.max(...out.rows.map(x => x.extra25));
console.log(JSON.stringify(out, null, 1));
