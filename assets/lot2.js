/* MITHQAL website — content lot 2 calculators: seniority bonus (#senior), income tax scale (#irc), auto-entrepreneur (#aec).
   Rates come from engine/rules.js (window.MQSalaryRules), payroll maths from engine/payroll.js (window.MQSalary). */
(function () {
  'use strict';
  const S = window.MQSalary, RU = window.MQSalaryRules, G = window.MQ_GROW || {};
  if (!S || !RU) return;
  const loc = G.numLocale || 'fr-MA', cur = G.currency || 'DH', T = G.t || {};
  const f2 = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const f1 = new Intl.NumberFormat(loc, { maximumFractionDigits: 1 });
  const f0 = new Intl.NumberFormat(loc, { maximumFractionDigits: 0 });
  const dh = x => `${f2.format(x)} ${cur}`;
  const pc = x => loc.startsWith('en') ? `${f1.format(x)}%` : loc.startsWith('ar') ? `${f1.format(x)}٪` : `${f1.format(x)} %`;
  const MINUS = loc.startsWith('ar') ? '‎−' : '−';
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const num = el => { const v = parseFloat(String(el.value).replace(',', '.')); return v > 0 ? v : 0; };
  const r2 = x => Math.round((x + Number.EPSILON) * 100) / 100;
  const row = (l, v, cls) => `<tr${cls ? ` class="${cls}"` : ''}><td>${esc(l)}</td><td class="num">${v}</td></tr>`;
  const track = tool => { try { window.mqTrack && window.mqTrack('calc_used', { tool }); } catch (e) {} };
  const wire = (box, run, tool) => { let used = false; const go = () => { if (run() && !used) { used = true; track(tool); } };
    box.addEventListener('input', go); box.addEventListener('change', go); run(); };

  /* ---------- seniority bonus ---------- */
  const sen = document.getElementById('senior');
  if (sen) {
    const R = T.senior || {}, out = sen.querySelector('#result'), steps = RU.SENIORITY.steps;
    const b = sen.querySelector('#s-b'), y = sen.querySelector('#s-y'), d = sen.querySelector('#s-d');
    wire(sen, () => {
      const base = num(b), years = num(y), dep = +d.value || 0;
      if (!(base > 0)) { out.innerHTML = ''; return false; }
      const step = steps.filter(s => years >= s.fromYears).pop(), rate = step ? step.rate : 0;
      const nxt = steps.find(s => years < s.fromYears);
      const nextTxt = nxt ? R.next.replace('{r}', pc(nxt.rate * 100)).replace('{y}', f0.format(Math.ceil(nxt.fromYears - years))) : R.top;
      if (!rate) { out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(0)}</div><p class="muted">${esc(R.none)}</p><p class="fine">${esc(nextTxt)}</p>`; return true; }
      const prime = r2(base * rate), a = S.calculate({ grossMonthly: base, dependants: dep, year: 2027 }), c = S.calculate({ grossMonthly: base + prime, dependants: dep, year: 2027 });
      if (!a.ok || !c.ok) { out.innerHTML = ''; return false; }
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(prime)}</div><div class="muted num">${esc(R.rate)} ${pc(rate * 100)}</div>
        <table><tbody>${row(R.gross, dh(base + prime))}${row(R.net0, dh(a.net.monthly))}${row(R.net1, dh(c.net.monthly))}${row(R.gain, dh(r2(c.net.monthly - a.net.monthly)), 'tot')}</tbody></table>
        <p class="fine">${esc(nextTxt)}</p>`;
      return true;
    }, 'seniority');
  }

  /* ---------- income tax from net taxable income ---------- */
  const irc = document.getElementById('irc');
  if (irc) {
    const R = T.irc || {}, out = irc.querySelector('#result'), t = irc.querySelector('#i-t'), d = irc.querySelector('#i-d');
    const tax = (year, monthly, dep) => {
      const x = RU.RULES[year].tax, p = S.progressiveTax(monthly * 12, x.brackets);
      const fam = Math.min(dep, x.familyReduction.maxDependants) * x.familyReduction.perDependantAnnual;
      return { m: r2(Math.max(0, p.tax - fam) / 12), marg: p.marginalRate, fam: r2(Math.min(fam, p.tax) / 12) };
    };
    wire(irc, () => {
      const v = num(t), dep = +d.value || 0;
      if (!(v > 0)) { out.innerHTML = ''; return false; }
      // since 01/01/2027: the 2027 scale first, 2026 for comparison
      const a = tax(2027, v, dep), b = tax(2026, v, dep);
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(a.m)}</div>
        <table><tbody>${row(R.marg, pc(a.marg * 100))}${row(R.avg, pc(a.m / v * 100))}${dep ? row(R.fam, `${MINUS} ${dh(a.fam)}`) : ''}${row(R.kOld, dh(b.m))}</tbody></table><p class="fine">${esc(R.note)}</p>`;
      return true;
    }, 'irscale');
  }

  /* ---------- auto-entrepreneur ---------- */
  const aec = document.getElementById('aec');
  if (aec) {
    const R = T.ae || {}, out = aec.querySelector('#result');
    const k = aec.querySelector('#a-k'), ca = aec.querySelector('#a-ca'), one = aec.querySelector('#a-c'), y = aec.querySelector('#a-y');
    let oneTouched = false;
    one.addEventListener('input', () => { oneTouched = true; });
    ca.addEventListener('input', () => { if (!oneTouched) one.value = ca.value; });
    wire(aec, () => {
      const A = RU.AUTO_ENTREPRENEUR[y.value] || RU.AUTO_ENTREPRENEUR[2027], kind = k.value === 'trade' ? 'trade' : 'services', act = A.activities[kind];
      const total = num(ca), big = Math.min(num(one), total);
      one.closest('.fld').hidden = kind !== 'services';
      if (!(total > 0)) { out.innerHTML = ''; return false; }
      const excess = kind === 'services' ? Math.max(0, big - A.oneClient.threshold) : 0;
      const ras = r2(excess * A.oneClient.rate), ir = r2((total - excess) * act.rate), sum = r2(ras + ir);
      out.innerHTML = `<div class="k">${esc(R.k)}</div><div class="big num">${dh(sum)}</div><div class="muted num">${esc(R.eff)} ${pc(sum / total * 100)}</div>
        <table><tbody>${row(R.ir, dh(ir))}${excess ? row(R.ras, dh(ras)) : ''}${row(R.keep, dh(r2(total - sum)), 'tot')}</tbody></table>
        <p class="fine">${esc(R.perq.replace('{q}', dh(r2(ir / 4))))}</p>
        ${total > act.cap ? `<p class="fine"><b>${esc(R.cap.replace('{c}', dh(act.cap)))}</b></p>` : ''}${A.status === 'draft' ? `<p class="fine">${esc(R.draft)}</p>` : ''}`;
      return true;
    }, 'autoentrepreneur');
  }
})();
