// Numbers for content lot 7 (tax on the sale of a property + VAT calculator), computed with the site's own engine.
//   node _tools/lot7_numbers.js > /tmp/mq_lot7.json
const P = require('../assets/engine/property.js');
const out = {};
out.example = P.profit({ year: 2027, sale: 1200000, buy: 800000, coef: 1, sellCosts: 0 });
out.cases = [[600000, 500000], [900000, 600000], [1200000, 800000], [1500000, 900000], [2000000, 1000000]].map(([s, b]) => Object.assign({ s, b }, P.profit({ year: 2027, sale: s, buy: b, coef: 1 })));
out.main = [3000000, 4500000, 6000000].map(s => ({ s, tax: P.profit({ year: 2027, sale: s, buy: s * 0.6, mainResidence: true }).tax }));
out.vat = [100, 1000, 5000, 10000].map(a => ({ a, ht20: P.vat(a, 20, 'ht'), ttc20: P.vat(a, 20, 'ttc'), ht10: P.vat(a, 10, 'ht'), ttc10: P.vat(a, 10, 'ttc') }));
console.log(JSON.stringify(out, null, 1));
