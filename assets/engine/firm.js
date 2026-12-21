/* MITHQAL — tools for accounting firms (Morocco): tax calendar, late-payment penalties, withholding taxes, corporate tax.
   Used by the pages (assets/firm.js) and by _tools/lot8_numbers.js. No UI here. Dates are 'YYYY-MM-DD' strings.

   Rules checked on 21/12/2026 (CGI = tax code, 2026 edition; LF 2027 = Finance Law no. 60-26, BO no. 7568 bis of 11/12/2026):
   - VAT return and payment online: before the end of the following month, or of the first month of the following quarter (CGI art. 110, 111, 176).
   - Withheld taxes: paid within the month after the payment (art. 117, 171, 174). Salaries return: before 1 March (art. 79).
     Withheld rents return: before 1 March (art. 154 bis). VAT pro rata: before 1 March (art. 113).
   - Corporate tax return: 3 months after the year end (art. 20), with the third-party payments return (art. 151). Four instalments of 25%
     before the end of months 3, 6, 9 and 12 (art. 170). Minimum tax of 3,000 MAD paid once, before the end of month 3.
   - CNSS: 10th of the following month. Late payment since 1 April 2025 (cnss.ma): 3% for the first month then 0.5% a month; AMO 1% a month.
   - Late payment (art. 208-I): 10% penalty, 5% if 30 days late at most, 20% for VAT and withheld taxes; plus 5% for the first month and 0.5% for
     each further month or part of a month. The text does not say clearly whether the 5% also covers VAT and withheld taxes: both are returned.
   - Late return (art. 184): 5% up to 30 days, 15% after, at least 500 MAD.
   - Withholding: VAT art. 117-IV and V; fees art. 15 bis, 19-IV-A, 73-II-B-8; occasional pay art. 73-II-G (30% in 2026, 28% in 2027);
     rents art. 15 ter, 73-II-A, 73-II-B-5, 73-II-C-4, 160 bis (exempt up to 40,000 MAD a year in 2026, 60,000 in 2027); auto-entrepreneurs
     art. 45 bis (80,000 MAD per client then 30% in 2026; 100,000 then 20% in 2027). Large private payers: turnover of 500 M MAD from
     1 July 2026, 350 M from 1 January 2027, 200 M from 1 January 2028 (art. 247).
   - Corporate tax (art. 19): 20%, 35% from 100 M MAD of net profit, 40% for banks and insurers. Minimum tax (art. 144): 0.25% or 0.15%, at least
     3,000 MAD, exempt for the first 36 months. Bases rounded up to 10 MAD, payments rounded up to 1 MAD (art. 167).
     Solidarity contribution 2026-2028 (art. 267 to 273): 1.5% from 1 M, 2.5% from 5 M, 3.5% from 10 M, 5% from 40 M, on the whole profit. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.MQFirm = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const DAY = 86400000;
  const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;
  const up1 = x => Math.ceil(r2(x) - 1e-9) || 0, up10 = x => (Math.ceil(r2(x) / 10 - 1e-9) || 0) * 10;
  const utc = s => { const p = String(s).split('-').map(Number); return Date.UTC(p[0], p[1] - 1, p[2]); };
  const iso = t => new Date(t).toISOString().slice(0, 10);
  /* month may be < 1 or > 12 */
  const mk = (y, m, d) => iso(Date.UTC(y, m - 1, d));
  const eom = (y, m) => iso(Date.UTC(y, m, 0));
  const valid = s => /^\d{4}-\d{2}-\d{2}$/.test(s || '') && iso(utc(s)) === s;
  const addDays = (s, n) => iso(utc(s) + n * DAY);
  /* a due date on the last day of a month stays on the last day of the following months */
  function addMonths(s, n) {
    const [y, m, d] = s.split('-').map(Number), last = eom(y, m + n), ld = +last.slice(8);
    return s === eom(y, m) || d > ld ? last : last.slice(0, 8) + String(d).padStart(2, '0');
  }

  const RULES = Object.freeze({
    verifiedOn: '2026-12-21',
    rent: Object.freeze({ highFrom: 120000, exemptUpTo: Object.freeze({ 2026: 40000, 2027: 60000 }) }),
    occasional: Object.freeze({ 2026: 0.30, 2027: 0.28 }),
    ae: Object.freeze({ 2026: Object.freeze({ cap: 80000, rate: 0.30 }), 2027: Object.freeze({ cap: 100000, rate: 0.20 }) }),
    bigPayer: Object.freeze({ 2026: 500e6, 2027: 350e6, 2028: 200e6 }),
    smallService: 5000,
    cm: Object.freeze({ rate: 0.0025, reduced: 0.0015, min: 3000 }),
    css: Object.freeze([[40e6, 0.05], [10e6, 0.035], [5e6, 0.025], [1e6, 0.015]])
  });

  /* ---------------------------------------------------------------- tax calendar
     c: { name, close: 1-12 (month of the year end), vat: 'm' | 'q' | 'n', staff, wht, delay, prorata, cars }
     returns [{ id, date, from, to, n }] : from/to = first and last month covered ('YYYY-MM'), n = instalment number */
  function schedule(c, year) {
    const out = [], add = (id, date, x) => { if (+date.slice(0, 4) === year) out.push(Object.assign({ id, date }, x || {})); };
    const ym = (y, m) => mk(y, m, 1).slice(0, 7);
    for (let m = 1; m <= 12; m++) {
      const per = { from: ym(year, m - 1), to: ym(year, m - 1) };
      if (c.vat === 'm') add('vat', eom(year, m), per);
      if (c.staff) { add('cnss', mk(year, m, 10), per); add('irs', eom(year, m), per); }
      if (c.wht) add('wht', eom(year, m), per);
      if ((m - 1) % 3 === 0) {
        const q = { from: ym(year, m - 3), to: ym(year, m - 1) };
        if (c.vat === 'q') add('vat', eom(year, m), q);
        if (c.delay) add('delay', eom(year, m), q);
      }
    }
    add('tp', mk(year, 1, 31));
    if (c.cars) add('cars', mk(year, 1, 31));
    const feb = eom(year, 2);
    if (c.staff) add('salaries', feb, { from: ym(year - 1, 1), to: ym(year - 1, 12) });
    if (c.wht) add('rents', feb, { from: ym(year - 1, 1), to: ym(year - 1, 12) });
    if (c.prorata) add('prorata', feb);
    const cl = Math.min(12, Math.max(1, +c.close || 12));
    for (let y = year - 2; y <= year; y++) {              // y = year in which a financial year closes
      const per = { from: ym(y, cl - 11), to: ym(y, cl) };
      add('result', eom(y, cl + 3), per);
      add('agm', eom(y, cl + 6), per);
      add('filing', addDays(eom(y, cl + 6), 30), per);
      for (let n = 1; n <= 4; n++) add('inst', eom(y, cl + 3 * n), { n, from: ym(y, cl + 1), to: ym(y, cl + 12) });
    }
    const order = ['cnss', 'vat', 'irs', 'wht', 'inst', 'result'];
    const rk = i => { const k = order.indexOf(i); return k < 0 ? 99 : k; };
    return out.sort((a, b) => a.date < b.date ? -1 : a.date > b.date ? 1 : rk(a.id) - rk(b.id));
  }
  const weekend = s => { const d = new Date(utc(s)).getUTCDay(); return d === 0 || d === 6; };

  /* RFC 5545 file, one all-day event per item: [{ date, title, note, uid }] ; a reminder `alarm` days before */
  function ics(items, alarm, stamp) {
    const t = s => String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n');
    const size = ch => { const n = ch.codePointAt(0); return n < 128 ? 1 : n < 2048 ? 2 : n < 65536 ? 3 : 4; };
    const fold = l => { let o = '', w = 0; for (const ch of l) { const b = size(ch); if (w + b > 73) { o += '\r\n '; w = 1; } o += ch; w += b; } return o; };
    const L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//MITHQAL//Tax calendar//FR', 'CALSCALE:GREGORIAN'];
    items.forEach(e => {
      L.push('BEGIN:VEVENT', 'UID:' + e.uid + '@mithqal.ma', 'DTSTAMP:' + stamp, 'DTSTART;VALUE=DATE:' + e.date.replace(/-/g, ''),
        'DTEND;VALUE=DATE:' + addDays(e.date, 1).replace(/-/g, ''), 'SUMMARY:' + t(e.title), 'DESCRIPTION:' + t(e.note || ''), 'TRANSP:TRANSPARENT');
      if (alarm > 0) L.push('BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + t(e.title), 'TRIGGER:-P' + alarm + 'D', 'END:VALARM');
      L.push('END:VEVENT');
    });
    L.push('END:VCALENDAR');
    return L.map(fold).join('\r\n') + '\r\n';
  }

  /* ---------------------------------------------------------------- late payment
     p: { type: 'vat' | 'wht' | 'is' | 'inst' | 'cnss', amount, amo (cnss only), due, paid, filed ('' = return filed on time) } */
  function late(due, d) {
    const days = Math.round((utc(d) - utc(due)) / DAY);
    let months = 0;
    if (days > 0) { months = 1; while (addMonths(due, months) < d && months < 1200) months++; }
    return { days: Math.max(0, days), months };
  }
  function penalties(p) {
    const amount = +p.amount || 0, amo = +p.amo || 0;
    if (!(amount + (p.type === 'cnss' ? amo : 0) > 0) || !valid(p.due) || !valid(p.paid)) return { ok: false };
    const L = late(p.due, p.paid), more = Math.max(0, L.months - 1);
    if (p.type === 'cnss') {
      const rate = L.days ? 0.03 + 0.005 * more : 0, amoRate = 0.01 * L.months;
      const a = r2(amount * rate), b = r2(amo * amoRate);
      return { ok: true, cnss: true, days: L.days, months: L.months, rate, amoRate, general: a, amo: b, total: r2(a + b), toPay: r2(amount + amo + a + b) };
    }
    const heavy = p.type === 'vat' || p.type === 'wht';
    const penRate = !L.days ? 0 : L.days <= 30 ? 0.05 : heavy ? 0.20 : 0.10;
    const surRate = L.days ? 0.05 + 0.005 * more : 0;
    const F = p.type !== 'inst' && valid(p.filed) ? late(p.due, p.filed) : { days: 0 };
    const fileRate = !F.days ? 0 : F.days <= 30 ? 0.05 : 0.15;
    const penalty = r2(amount * penRate), surcharge = r2(amount * surRate), filing = F.days ? Math.max(500, r2(amount * fileRate)) : 0;
    const total = r2(penalty + surcharge + filing);
    const strict = heavy && L.days > 0 && L.days <= 30 ? r2(total - penalty + amount * 0.20) : null;
    return { ok: true, days: L.days, months: L.months, penRate, surRate, penalty, surcharge, fileDays: F.days, fileRate, filing, total, strict, toPay: r2(amount + total) };
  }

  /* ---------------------------------------------------------------- withholding
     w: { year, kind: 'service' | 'works' | 'rent', who: 'company' | 'pro' | 'occasional' | 'ae' | 'landlord' | 'foreign',
          payer: 'big' (private group above the threshold, bank, insurer) | 'public' | 'other', ht, vatRate (20), cert, cum (ae: already paid this year), annual (landlord: gross rent of the year), flat }
     tax = income/corporate tax withheld, vat = VAT withheld ; why = keys of the rules used */
  function withholding(w) {
    const ht = +w.ht || 0, y = RULES.ae[w.year] ? w.year : 2027;
    if (!(ht > 0)) return { ok: false };
    const large = w.payer === 'big' || w.payer === 'public';
    const kind = w.kind, who = w.who, business = who === 'company' || who === 'pro';
    const vatAmount = business ? r2(ht * (+w.vatRate || 0) / 100) : 0;
    let taxRate = 0, base = ht, whyTax = 'none', vatShare = 0, whyVat = 'noVat', self = 0;
    if (kind === 'works') { whyTax = 'worksNoTax'; }
    else if (who === 'company') { taxRate = large ? 0.05 : 0; whyTax = large ? 'company' : 'companySmall'; }
    else if (who === 'pro') { taxRate = kind === 'rent' ? 0.05 : 0.10; whyTax = kind === 'rent' ? 'proRent' : 'pro'; }
    else if (who === 'occasional') { taxRate = RULES.occasional[y]; whyTax = 'occasional'; }
    else if (who === 'foreign') { taxRate = 0.10; whyTax = 'foreign'; self = r2(ht * (+w.vatRate || 0) / 100); whyVat = 'reverse'; }
    else if (who === 'ae') {
      const a = RULES.ae[y], cum = +w.cum || 0;
      base = r2(Math.max(0, cum + ht - a.cap) - Math.max(0, cum - a.cap)); taxRate = a.rate; whyTax = base > 0 ? 'ae' : 'aeBelow'; whyVat = 'aeVat';
    } else if (who === 'landlord') {
      const annual = Math.max(+w.annual || 0, ht);
      if (annual <= RULES.rent.exemptUpTo[y]) whyTax = 'landlordExempt';
      else if (w.flat) { taxRate = 0.20; whyTax = 'landlordFlat'; }
      else { taxRate = annual < RULES.rent.highFrom ? 0.10 : 0.15; whyTax = annual < RULES.rent.highFrom ? 'landlordLow' : 'landlordHigh'; }
    }
    if (business && vatAmount > 0) {
      if (kind === 'works') {
        if (w.payer === 'public') whyVat = 'worksPublic';
        else { vatShare = w.cert ? 0 : 1; whyVat = w.cert ? 'worksCert' : 'worksNoCert'; }
      } else if (who === 'company' && !large) whyVat = 'vatSmallPayer';
      else if (ht <= RULES.smallService) whyVat = 'vatSmallAmount';
      else { vatShare = w.cert ? 0.75 : 1; whyVat = w.cert ? 'vat75' : 'vat100'; }
    }
    const tax = r2(base * taxRate), vat = r2(vatAmount * vatShare), ttc = r2(ht + vatAmount);
    return { ok: true, ht, vatAmount, ttc, base, taxRate, tax, vatShare, vat, self, withheld: r2(tax + vat), net: r2(ttc - tax - vat), whyTax, whyVat };
  }

  /* ---------------------------------------------------------------- corporate tax
     i: { base (turnover and other income of art. 144), result (taxable result after losses brought forward), sector: 'g' | 'f', reduced, exempt, paid (instalments), closeYear, closeMonth } */
  function corporate(i) {
    const base = Math.max(0, +i.base || 0), result = +i.result || 0;
    if (!(base > 0) && !(result > 0)) return { ok: false };
    const profit = result > 0 ? up10(result) : 0;
    const rate = i.sector === 'f' ? 0.40 : profit >= 100e6 ? 0.35 : 0.20;
    const tax = up1(profit * rate);
    const cmRate = i.reduced ? RULES.cm.reduced : RULES.cm.rate;
    const cm = i.exempt ? 0 : Math.max(RULES.cm.min, up1(up10(base) * cmRate));
    const due = Math.max(tax, cm), min = cm > tax;
    const cssRow = RULES.css.find(r => profit >= r[0]), cssRate = cssRow ? cssRow[1] : 0, css = up1(profit * cssRate);
    const paid = Math.max(0, +i.paid || 0), diff = r2(due - paid);
    const single = min && cm === RULES.cm.min;
    let credit = Math.max(0, -diff);
    const y = +i.closeYear, m = +i.closeMonth;
    const inst = (due > 0 ? (single ? [1] : [1, 2, 3, 4]) : []).map(n => {
      const gross = single ? due : up1(due / 4), used = Math.min(credit, gross);
      credit = r2(credit - used);
      return { n, date: eom(y, m + 3 * n), gross, used, net: r2(gross - used) };
    });
    const balance = Math.max(0, diff), first = inst.length ? inst[0].net : 0;
    return { ok: true, profit, rate, tax, cmRate, cm, due, min, single, cssRate, css, paid, balance, excess: Math.max(0, -diff), creditLeft: credit, inst,
      deadline: eom(y, m + 3), cash: r2(balance + css + first), effective: profit ? due / profit : 0 };
  }

  return { RULES, schedule, weekend, ics, penalties, withholding, corporate, eom, addDays, addMonths, valid };
});
