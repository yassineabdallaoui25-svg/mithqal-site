/* MITHQAL website — live teaser in the hero of /salary/ and /budget/ (built by _tools/app_pages.py).
   Salary: net pay from engine/payroll.js (the app's own engine), single, no dependants, 2027 (main) and 2026 (comparison).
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
        animate(b.net.monthly, f2);
        const d = S.round2(b.net.monthly - a.net.monthly);
        sub.textContent = d > 0 ? cfg.sub.replace('{v}', f2.format(a.net.monthly)).replace('{d}', f2.format(d)) : cfg.same;
      } else {
        animate(Math.round(v * 365), f0);
        sub.textContent = cfg.sub.replace('{m}', f0.format(Math.round(v * 365 / 12)));
      }
    };
    const used1 = function () {
      if (used) return;
      used = true;
      if (window.mqTrack) window.mqTrack('hook_used', { app: app });
      const n = box.querySelector('.ap-nudge'); // the visitor just saw his own number: offer the app right there
      if (n) setTimeout(function () { n.hidden = false; requestAnimationFrame(function () { n.classList.add('in'); }); }, 900);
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
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // hero: the front phone plays through real screens of the app
  document.querySelectorAll('[data-cycle]').forEach(function (front) {
    const list = front.dataset.cycle.split(','), base = front.dataset.base, img = front.querySelector('img'), src = front.querySelector('source');
    if (!img || list.length < 2 || still) return;
    const ws = [270, 405, 540];
    const set = function (n, ext) { return ws.map(function (w) { return base + '/' + n + '-' + w + '.' + ext + ' ' + w + 'w'; }).join(', '); };
    list.forEach(function (n) { const p = new Image(); p.srcset = set(n, 'webp'); p.sizes = img.sizes; }); // preload
    let i = 0, timer = 0;
    const next = function () {
      i = (i + 1) % list.length;
      img.classList.add('fade');
      setTimeout(function () {
        if (src) src.srcset = set(list[i], 'avif');
        img.srcset = set(list[i], 'webp'); img.src = base + '/' + list[i] + '-540.webp';
        img.onload = function () { img.classList.remove('fade'); };
      }, 260);
    };
    const start = function () { if (!timer) timer = setInterval(next, 3200); };
    const stop = function () { clearInterval(timer); timer = 0; };
    new IntersectionObserver(function (e) { e[0].isIntersecting && !document.hidden ? start() : stop(); }).observe(front);
    front.addEventListener('mouseenter', stop); front.addEventListener('mouseleave', start);
  });

  // hero: the phones follow the pointer a little (desktop)
  document.querySelectorAll('.ap-phones').forEach(function (ph) {
    if (still || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
    const hero = ph.closest('.ap-hero');
    hero.addEventListener('pointermove', function (e) {
      const r = ph.getBoundingClientRect(), x = (e.clientX - r.left - r.width / 2) / r.width, y = (e.clientY - r.top - r.height / 2) / r.height;
      ph.style.transform = 'perspective(1100px) rotateY(' + (x * 10).toFixed(2) + 'deg) rotateX(' + (-y * 7).toFixed(2) + 'deg)';
    });
    hero.addEventListener('pointerleave', function () { ph.style.transform = ''; });
  });

  // benefits and steps slide in as they come into view
  if (!still && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -12% 0px' });
    document.querySelectorAll('.ap-ben, .ap-steps li, .ap-trust li').forEach(function (el) { el.classList.add('rv'); io.observe(el); });
  }

  // sticky "join the beta" bar once the hero buttons are out of sight, hidden again over the final call to action
  const bar = document.querySelector('.ap-sticky'), heroCta = document.querySelector('.ap-hero .ap-ctas'), fin = document.querySelector('.ap-final');
  if (bar && heroCta && 'IntersectionObserver' in window) {
    let pastHero = false, atEnd = false;
    const upd = function () { const on = pastHero && !atEnd; bar.hidden = false; bar.classList.toggle('on', on); bar.setAttribute('aria-hidden', on ? 'false' : 'true'); };
    new IntersectionObserver(function (e) { pastHero = !e[0].isIntersecting && e[0].boundingClientRect.top < 0; upd(); }).observe(heroCta);
    if (fin) new IntersectionObserver(function (e) { atEnd = e[0].isIntersecting; upd(); }).observe(fin);
  }
})();
