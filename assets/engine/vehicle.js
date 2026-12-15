/* MITHQAL — annual vehicle tax engine (TSAV, « vignette », Morocco). Rules and maths in one place, used by the page
   (assets/vignette.js) and by the build script (_tools/lot6_numbers.js). No UI here.

   Rules checked on 15/12/2026:
   - Tariff, vehicles up to 3,000 kg (CGI art. 262): < 8 CV 350 / 700 MAD (petrol / diesel), 8-10 CV 650 / 1,500,
     11-14 CV 3,000 / 6,000, 15 CV and more 8,000 / 20,000. Unchanged since 2018; the 2027 Finance Law (no. 60-26)
     does not change art. 262.
   - Exempt: electric and hybrid vehicles (art. 260), registered taxis, collection vehicles, disabled drivers on certificate.
   - Payment from 1 to 31 January (art. 261). A vehicle put on the road during the year pays within 60 days of the
     registration receipt, pro rata of the months left in the year (any part of a month counts as a month).
   - Late payment (art. 208, applied to the TSAV): penalty 5% if 30 days late or less, 10% beyond;
     surcharge 5% for the first month and 0.5% for each further month or part of a month; minimum 100 MAD.
   - 2027 Finance Law (art. 247-XXXIX): an owner of a vehicle more than 10 years old who pays, between 1 January and
     31 December 2027, the TSAV of the last year due is released from the TSAV of earlier years and their penalties. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.MQVehicle = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const RULES = Object.freeze({
    verifiedOn: '2026-12-15',
    bands: Object.freeze([
      Object.freeze({ key: 'lt8', from: 1, to: 7, petrol: 350, diesel: 700 }),
      Object.freeze({ key: '8to10', from: 8, to: 10, petrol: 650, diesel: 1500 }),
      Object.freeze({ key: '11to14', from: 11, to: 14, petrol: 3000, diesel: 6000 }),
      Object.freeze({ key: 'ge15', from: 15, to: null, petrol: 8000, diesel: 20000 })
    ]),
    exemptFuels: Object.freeze(['electric', 'hybrid']),
    late: Object.freeze({ penaltyUpTo30Days: 0.05, penaltyAfter: 0.10, surchargeFirstMonth: 0.05, surchargePerMonth: 0.005, minimum: 100 }),
    deadline: '01-31'
  });

  const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;

  function band(cv) {
    const n = Math.max(1, Math.floor(cv || 0));
    return RULES.bands.find(b => n >= b.from && (b.to == null || n <= b.to));
  }

  /* annual tax for a fiscal horsepower and a fuel ('petrol' | 'diesel' | 'electric' | 'hybrid') */
  function annual(cv, fuel) {
    if (RULES.exemptFuels.includes(fuel)) return 0;
    const b = band(cv);
    return fuel === 'diesel' ? b.diesel : b.petrol;
  }

  /* new vehicle: months from the month it goes on the road to December, inclusive (1 = December only) */
  function prorata(cv, fuel, startMonth) {
    const m = Math.min(12, Math.max(1, Math.floor(startMonth || 1)));
    const months = 13 - m;
    return r2(annual(cv, fuel) * months / 12);
  }

  /* late payment: daysLate after the deadline. Months started count as full months. */
  function late(tax, daysLate) {
    const d = Math.max(0, Math.floor(daysLate || 0));
    if (!tax || !d) return { penalty: 0, surcharge: 0, extra: 0, total: tax || 0, months: 0 };
    const L = RULES.late, months = Math.ceil(d / 30);
    const penalty = tax * (d <= 30 ? L.penaltyUpTo30Days : L.penaltyAfter);
    const surcharge = tax * (L.surchargeFirstMonth + L.surchargePerMonth * (months - 1));
    const extra = Math.max(L.minimum, penalty + surcharge);
    return { penalty: r2(penalty), surcharge: r2(surcharge), extra: r2(extra), total: r2(tax + extra), months };
  }

  function simulate({ cv, fuel, daysLate = 0 }) {
    const tax = annual(cv, fuel);
    const b = band(cv);
    return { ok: cv > 0, tax, band: b.key, exempt: tax === 0, late: late(tax, daysLate) };
  }

  return { RULES, band, annual, prorata, late, simulate };
});
