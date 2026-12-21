/* MITHQAL — tax on the sale of a property (profit foncier / TPI, Morocco) and VAT (TVA) helpers.
   Used by the pages (assets/property.js, assets/vat.js) and by _tools/lot7_numbers.js. No UI here.

   Rules checked on 15/12/2026:
   - Net profit = sale price - selling costs - (purchase price + purchase costs) x revaluation coefficient
     - improvement works - interest paid on the loan used to buy (CGI art. 65). Purchase costs: actual costs, or a
     flat 15% of the purchase price if not justified. Coefficients are published each year by the tax office (DGI).
   - Tax: 20% of the net profit (art. 73-II-F), never less than 3% of the sale price (minimum, art. 144-II).
   - Main residence occupied for at least 5 years (art. 63-II-B): exempt up to a 4,000,000 MAD sale price;
     above, the 3% minimum applies to the part of the price over 4,000,000 MAD.
   - Total property sales of the year up to 140,000 MAD (2026) / 200,000 MAD (2027 Finance Law): exempt.
   - VAT: two rates since the 2024-2026 reform, 20% (standard) and 10% (reduced); rate of each category: _tools/vat_categories.py. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.MQProperty = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const RULES = Object.freeze({
    verifiedOn: '2026-12-15',
    rate: 0.20, minimum: 0.03, flatCosts: 0.15,
    mainResidence: Object.freeze({ years: 5, priceCap: 4000000 }),
    smallSales: Object.freeze({ 2026: 140000, 2027: 200000 }),
    vatRates: Object.freeze([20, 10])
  });
  const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;

  /* p: { year, sale, sellCosts, buy, buyCosts (null = flat 15%), coef, works, interest, mainResidence, smallSale } */
  function profit(p) {
    const sale = +p.sale || 0, buy = +p.buy || 0;
    if (!(sale > 0)) return { ok: false };
    const coef = +p.coef > 0 ? +p.coef : 1;
    const buyCosts = p.buyCosts == null || p.buyCosts === '' ? buy * RULES.flatCosts : +p.buyCosts || 0;
    const cost = (buy + buyCosts) * coef + (+p.works || 0) + (+p.interest || 0);
    const net = Math.max(0, sale - (+p.sellCosts || 0) - cost);
    const tax20 = net * RULES.rate, min3 = sale * RULES.minimum;
    let tax = Math.max(tax20, min3), basis = tax20 >= min3 ? 'rate' : 'minimum', exempt = null;
    if (p.smallSale && sale <= (RULES.smallSales[p.year] || RULES.smallSales[2026])) { tax = 0; basis = 'exempt'; exempt = 'small'; }
    else if (p.mainResidence) {
      exempt = 'main';
      const over = Math.max(0, sale - RULES.mainResidence.priceCap);
      tax = over * RULES.minimum; basis = over ? 'mainOver' : 'exempt';
    }
    return { ok: true, sale, buyCosts: r2(buyCosts), cost: r2(cost), net: r2(net), tax20: r2(tax20), min3: r2(min3), tax: r2(tax), basis, exempt,
      afterTax: r2(sale - (+p.sellCosts || 0) - tax) };
  }

  /* VAT: amount 'ht' (before tax) or 'ttc' (tax included) */
  function vat(amount, rate, from) {
    const a = +amount || 0, r = (+rate || 0) / 100;
    const ht = from === 'ttc' ? a / (1 + r) : a;
    const ttc = from === 'ttc' ? a : ht * (1 + r);
    return { ht: r2(ht), vat: r2(r2(ttc) - r2(ht)), ttc: r2(ttc) };
  }

  return { RULES, profit, vat };
});
