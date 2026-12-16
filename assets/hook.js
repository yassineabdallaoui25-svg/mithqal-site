/* MITHQAL website — live teaser in the hero of /salary/ and /budget/ (built by _tools/app_pages.py).
   Salary: net pay from engine/payroll.js (the app's own engine), single, no dependants, 2026 and 2027.
   Budget: one everyday spend × 365 days. Sends 'hook_used' once, on the first real change. */
(function () {
  'use strict';
  document.querySelectorAll('[data-hook]').forEach(function (box) {
    const app = box.dataset.hook, cfg = JSON.parse(box.dataset.cfg || '{}');
    const input = box.querySelector('input'), out = box.querySelector('output'), sub = box.querySelector('.ap-hook-sub');
    const f2 = new Intl.NumberFormat(cfg.num, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    const f0 = new Intl.NumberFormat(cfg.num, { maximumFractionDigits: 0 });
    let shown = parseFloat(out.dataset.v) || 0;
    let used = false, raf = 0;

    const read = function () {
      const v = parseFloat(String(input.value).replace(/[\s ]/g, '').replace(',', '.'));
      return isFinite(v) && v > 0 ? Math.min(v, app === 'salary' ? 1e6 : 1e5) : 0;
    };
    const animate = function (to, fmt) { // short count-up: the number visibly reacts to the visitor
      cancelAnimationFrame(raf);
      const from = shown, t0 = performance.now(), dur = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 420;
      const step = function (now) {
        const k = dur ? Math.min(1, (now - t0) / dur) : 1, e = 1 - Math.pow(1 - k, 3);
        out.textContent = fmt.format(from + (to - from) * e);
        if (k < 1) raf = requestAnimationFrame(step); else shown = to;
      };
      raf = requestAnimationFrame(step);
    };
    const run = function () {
      const v = read();
      box.classList.toggle('empty', !v);
      if (!v) { out.textContent = '—'; sub.textContent = ''; shown = 0; return; }
      if (app === 'salary') {
        const S = window.MQSalary;
        if (!S) return;
        const a = S.calculate({ grossMonthly: v, year: 2026, dependants: 0 }), b = S.calculate({ grossMonthly: v, year: 2027, dependants: 0 });
        if (!a.ok || !b.ok) return;
        animate(a.net.monthly, f2);
        const d = S.round2(b.net.monthly - a.net.monthly);
        sub.textContent = d > 0 ? cfg.sub.replace('{v}', f2.format(b.net.monthly)).replace('{d}', f2.format(d)) : cfg.same;
      } else {
        animate(Math.round(v * 365), f0);
        sub.textContent = cfg.sub.replace('{m}', f0.format(Math.round(v * 365 / 12)));
      }
    };
    const used1 = function () {
      if (used) return;
      used = true;
      if (window.mqTrack) window.mqTrack('hook_used', { app: app });
    };
    input.addEventListener('input', function (e) {
      box.querySelectorAll('.ap-chip').forEach(function (c) { c.classList.toggle('on', c.dataset.v === input.value); });
      run(); if (e.isTrusted) used1();
    });
    input.addEventListener('focus', function () { input.select(); });
    box.querySelectorAll('.ap-chip').forEach(function (c) {
      c.addEventListener('click', function () {
        input.value = c.dataset.v;
        box.querySelectorAll('.ap-chip').forEach(function (x) { x.classList.toggle('on', x === c); });
        run(); used1();
      });
    });
  });
})();
