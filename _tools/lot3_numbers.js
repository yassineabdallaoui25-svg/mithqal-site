// Numbers for content lot 3 (family allowances, paid leave, CNSS retirement, end of contract, direct social aid),
// computed with the site's own engines and rules.   node _tools/lot3_numbers.js > /tmp/mq_lot3.json
const R = require('../assets/engine/rules.js');
const W = require('../assets/engine/work.js');
const P = require('../assets/engine/retire.js');
const J = require('../assets/engine/jobloss.js');
const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;
const out = {};

// ---------------------------------------------------------------- family allowances
const af = n => { let t = 0; for (let k = 1; k <= Math.min(n, R.FAMILY_ALLOWANCES.maxChildren); k++) t += R.FAMILY_ALLOWANCES.ranks.find(x => k <= x.upTo).monthly; return t; };
out.af = { rules: R.FAMILY_ALLOWANCES, byChildren: [1, 2, 3, 4, 5, 6].map(n => ({ n, monthly: af(n), yearly: af(n) * 12 })),
  minSalary: r2(R.JOB_LOSS.smig.hourly * R.JOB_LOSS.smig.hoursPerMonth * R.FAMILY_ALLOWANCES.minSalaryShareOfSmig) };

// ---------------------------------------------------------------- paid leave
out.leave = {
  bySeniority: [0, 5, 10, 15, 20, 25, 30].map(y => ({ years: y, days: W.leaveAccrued({ months: 12, seniorityYears: y }).yearly })),
  // value of untaken days, 8,000 gross: daily = gross / 26, rounded to the centime first, like the engine
  // (work.js settlement) and the paid-leave calculator (lot3.js), so the table and the calculator agree
  value8000: [5, 10, 18].map(d => ({ days: d, amount: r2(r2(8000 / R.WORK.workDaysPerMonth) * d) })),
  daily8000: r2(8000 / R.WORK.workDaysPerMonth),
  partYear: W.leaveAccrued({ months: 7, seniorityYears: 0 })
};

// ---------------------------------------------------------------- CNSS retirement
out.pension = {
  rules: R.PENSION_CNSS,
  examples: [[4000, 15], [6000, 20], [6000, 30], [8000, 25], [10000, 35]].map(([g, y]) => {
    const days = P.daysFromYears(y), r = P.calculate({ avgMonthlyGross: g, days });
    return { gross: g, years: y, days, rate: r.rate, ref: r.referenceSalary, pension: r.pension };
  }),
  maxPension: P.calculate({ avgMonthlyGross: 6000, days: 8000 }).pension,
  smallCareer: [1320, 2000, 2800].map(d => { const r = P.calculate({ avgMonthlyGross: 3500, days: d }); return { days: d, formula: r.formula, pension: r.pension }; })
};

// ---------------------------------------------------------------- end of contract: 8,000 gross, 6 years, employee, 10 leave days, 12 days worked
const base = { grossMonthly: 8000, seniorityYears: 6, category: 'employee', daysWorked: 12, leaveDays: 10 };
const job = reason => J.calculate({ reason, avgMonthlyGross36: 8000, lastMonthlyGross: 8000, days36: 936, days12: 312, seniorityYears: 6 });
out.end = { base, cases: ['dismissal', 'resignation', 'misconduct', 'cddEnd'].map(reason => {
  const s = W.settlement({ ...base, reason: reason === 'cddEnd' ? 'resignation' : reason, noticeWorked: reason !== 'dismissal' });
  const line = k => s.lines.find(l => l.key === k);
  const j = job(reason);
  return { reason, salary: line('salary').amount, leave: line('leave').amount, notice: reason === 'dismissal' ? line('notice').amount : 0,
    severance: reason === 'dismissal' ? line('severance').amount : 0, ipeMonthly: j.ipe.monthly, ipeTotal: j.ipe.total,
    total: r2(line('salary').amount + line('leave').amount + (reason === 'dismissal' ? line('notice').amount + line('severance').amount : 0)) };
}), noticeDays: { employee: [8, 30, 60], cadre: [30, 60, 90] } };

// ---------------------------------------------------------------- direct social aid
const asd = (y, kids, orphans = 0) => { // kids: list of 'young' | 'schooled' | 'notSchooled'; ranks by list order
  const A = R.DIRECT_AID[y]; let t = 0;
  kids.slice(0, A.maxChildren).forEach((k, i) => { t += A.child[k][i < 3 ? 0 : 1]; });
  t += Math.min(orphans, A.orphanMax, kids.length) * A.orphanSupplement;
  return Math.max(A.minimum, t);
};
const fam = [
  { key: 'none', kids: [] }, { key: 'one', kids: ['schooled'] }, { key: 'two', kids: ['young', 'schooled'] },
  { key: 'three', kids: ['young', 'schooled', 'schooled'] }, { key: 'threeMixed', kids: ['schooled', 'schooled', 'notSchooled'] },
  { key: 'four', kids: ['young', 'schooled', 'schooled', 'schooled'] }];
out.asd = { rules: R.DIRECT_AID, families: fam.map(f => ({ key: f.key, n: f.kids.length, y26: asd(2026, f.kids), y27: asd(2027, f.kids) })),
  widow2: { y26: asd(2026, ['schooled', 'schooled'], 2), y27: asd(2027, ['schooled', 'schooled'], 2) } };

// ---------------------------------------------------------------- figures for the guide cards
out.cards = {
  af3: af(3), afMax: af(6), leaveBase: R.WORK.leave.daysPerMonth * 12, pensionMax: out.pension.maxPension,
  sev6: out.end.cases[0].severance, asdMin27: R.DIRECT_AID[2027].minimum
};
console.log(JSON.stringify(out, null, 1));
