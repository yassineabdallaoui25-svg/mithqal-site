// Numbers for content lot 6 (vehicle tax « vignette » 2027 + tax on rental income), computed with the site's own engines.
//   node _tools/lot6_numbers.js > /tmp/mq_lot6.json
const V = require('../assets/engine/vehicle.js');
const Rt = require('../assets/engine/rent.js');
const out = { vehicle: {}, rent: {} };
out.vehicle.bands = V.RULES.bands.map(b => ({ key: b.key, petrol: b.petrol, diesel: b.diesel }));
out.vehicle.late = [[700, 10], [700, 45], [1500, 45], [6000, 95]].map(([t, d]) => Object.assign({ tax: t, days: d }, V.late(t, d)));
out.vehicle.prorata = { cv: 6, fuel: 'diesel', month: 7, amount: V.prorata(6, 'diesel', 7) };
const rentRow = (y, m, g) => { const r = Rt.simulate({ year: y, rentAnnual: m * 12, grossMonthly: g }); return { monthly: m, scale: r.scaleTax, flat: r.flatTax, w: r.withholding.rate }; };
out.rent.alone = [2000, 3000, 4000, 5000, 7000, 10000, 15000].map(m => ({ m, y26: rentRow(2026, m, 0), y27: rentRow(2027, m, 0) }));
out.rent.salary = [2000, 3000, 5000, 8000].map(m => ({ m, y26: rentRow(2026, m, 10000), y27: rentRow(2027, m, 10000) }));
out.rent.example = Rt.simulate({ year: 2027, rentAnnual: 4000 * 12, grossMonthly: 10000 });
console.log(JSON.stringify(out, null, 1));
