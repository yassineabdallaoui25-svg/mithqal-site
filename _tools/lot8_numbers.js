// Worked examples for content lot 8 (tools for accounting firms), computed with the site's own engine.
//   node _tools/lot8_numbers.js > /tmp/mq_lot8.json
const F = require('../assets/engine/firm.js');
const pen = (type, paid) => F.penalties({ type, amount: 100000, due: '2026-06-30', paid });
const out = {};
out.pen = ['2026-07-15', '2026-09-30', '2026-12-31', '2027-06-30'].map((d, i) => ({ m: [0, 3, 6, 12][i], vat: pen('vat', d).total, is: pen('is', d).total }));
const W = o => F.withholding(Object.assign({ year: 2027, kind: 'service', who: 'company', payer: 'other', ht: 100000, vatRate: 20, cert: true }, o));
out.wht = [{ payer: 'big' }, { payer: 'big', cert: false }, { payer: 'other' }, { who: 'pro' }, { who: 'pro', cert: false }, { kind: 'works', cert: false }].map(W);
out.cit = [[2000000, 60000], [5000000, 400000], [10000000, 1500000], [8000000, -200000]].map(([b, r]) => Object.assign({ b, r }, F.corporate({ base: b, result: r, sector: 'g', closeYear: 2026, closeMonth: 12 })));
console.log(JSON.stringify(out, null, 1));
