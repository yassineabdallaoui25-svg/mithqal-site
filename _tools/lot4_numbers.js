// Numbers for content lot 4 (home loan simulator), computed with the site's own loan engine.
//   node _tools/lot4_numbers.js > /tmp/mq_lot4.json
const L = require('../assets/engine/loan.js');
const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;
const rate = L.RULES.defaultRate;
const out = { rate, rateTtc: r2(rate * (1 + L.RULES.vatOnInterest)), insRate: L.RULES.insuranceRate, verifiedOn: L.RULES.verifiedOn };
out.payments = [300000, 500000, 700000, 1000000, 1500000, 2000000].map(a => ({ loan: a, p: [15, 20, 25].map(y => r2(L.payment(a, rate, y))) }));
out.capacity = [6000, 8000, 10000, 12000, 15000, 20000, 30000].map(n => {
  const b = n * L.RULES.maxDebtRatio;
  return { net: n, budget: r2(b), m20: Math.floor(L.maxLoan(b, rate, 20, 0) / 1000) * 1000, m25: Math.floor(L.maxLoan(b, rate, 25, 0) / 1000) * 1000 };
});
out.example = L.simulate({ price: 600000, down: 120000, years: 25, rate, insRate: L.RULES.insuranceRate, income: 12000 });
out.rateEffect = [4, 5, 6].map(r => ({ rate: r, p: r2(L.payment(500000, r, 25)), cost: r2(L.payment(500000, r, 25) * 300 - 500000) }));
console.log(JSON.stringify(out, null, 1));
