// Worked examples for content lot 8 (tools for accounting firms), computed with the site's own engine.
//   node _tools/lot8_numbers.js > /tmp/mq_lot8.json
const F = require('../assets/engine/firm.js'), K = require('../assets/engine/closing.js'), V = require('../assets/engine/review.js');
const pen = (type, paid) => F.penalties({ type, amount: 100000, due: '2026-06-30', paid });
const out = {};
out.pen = ['2026-07-15', '2026-09-30', '2026-12-31', '2027-06-30'].map((d, i) => ({ m: [0, 3, 6, 12][i], vat: pen('vat', d).total, is: pen('is', d).total }));
const W = o => F.withholding(Object.assign({ year: 2027, kind: 'service', who: 'company', payer: 'other', ht: 100000, vatRate: 20, cert: true }, o));
out.wht = [{ payer: 'big' }, { payer: 'big', cert: false }, { payer: 'other' }, { who: 'pro' }, { who: 'pro', cert: false }, { kind: 'works', cert: false }].map(W);
out.cit = [[2000000, 60000], [5000000, 400000], [10000000, 1500000], [8000000, -200000]].map(([b, r]) => Object.assign({ b, r }, F.corporate({ base: b, result: r, sector: 'g', closeYear: 2026, closeMonth: 12 })));
out.res = [{ result: 320000, cit: 85000, fines: 4000, carPrice: 520000, carMonths: 12, deficits: 60000 }, { result: 900000, cit: 230000, donations: 60000, turnover: 12000000, dividends: 150000 }, { result: -180000, cit: 21000, noInvoice: 35000, depreciation: 90000 }]
  .map(p => { const r = K.taxable(p); return { result: r.result, addTotal: r.addTotal, lessTotal: r.lessTotal, used: r.usedDeficits + r.usedDeferred, net: r.net }; });
const dep = m => K.depreciation({ cost: 100000, date: '2026-01-01', years: 5, method: m, close: 12 }).rows, dl = dep('linear'), dd = dep('declining');
out.dep = dl.map((r, i) => [+r.end.slice(0, 4), r.annuity, dd[i].annuity, dd[i].left]);
out.pro = [[2000000, 500000, 600000], [1000000, 0, 1000000], [5000000, 2000000, 100000]].map(([taxable, credit, exempt]) => ({ taxable, credit, exempt, pc: Math.round(K.prorata({ taxable, vat: taxable * 0.2, credit, rate: 20, exempt }).ratio * 1e4) / 100 }));
out.bands = ['s', 'm', 'l', 'xl', 'xxl'].map(b => V.RULES.bands[b][1]);
out.mus = [2, 3, 5, 10].map(p => [p, [95, 90, 80].map(c => V.sample({ book: 100, tolerable: p, confidence: c }).size)]);
console.log(JSON.stringify(out, null, 1));
