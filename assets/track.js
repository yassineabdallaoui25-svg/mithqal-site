/* Calculators keep their inputs in the address (?b=8000&...). Google tags must never see those amounts:
   give them the address with campaign parameters only. */
window.mqCleanUrl = function (href) {
  try {
    const u = new URL(href);
    if (u.origin !== location.origin) return href;
    Array.from(u.searchParams.keys()).forEach(function (k) {
      if (!/^(utm_\w+|gclid|gbraid|wbraid|dclid|gclsrc|gad_\w+|srsltid|_gl)$/.test(k)) u.searchParams.delete(k);
    });
    u.hash = '';
    return u.toString();
  } catch (e) { return location.origin + location.pathname; }
};
window.dataLayer = window.dataLayer || [];
window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
window.gtag('set', { page_location: window.mqCleanUrl(location.href), page_referrer: document.referrer ? window.mqCleanUrl(document.referrer) : '' });

/* Google tag (GTM-M8V8CDPJ): loaded on every page that includes this file. */
(function (w, d, id) {
  w.dataLayer = w.dataLayer || [];
  w.gtag = w.gtag || function () { w.dataLayer.push(arguments); };
  w.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
  var s = d.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtm.js?id=' + id;
  d.head.appendChild(s);
})(window, document, 'GTM-M8V8CDPJ');

/* Google Ads tag (AW-987140871), added 20/12/2026 for the Google Ads account. */
(function (w, d, id) {
  var s = d.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
  d.head.appendChild(s);
  w.gtag('js', new Date());
  w.gtag('config', id, { page_location: w.mqCleanUrl(w.location.href) });
})(window, document, 'AW-987140871');

/* MITHQAL website — event hook. Cookieless; sends nothing unless an analytics provider is configured.
   Usage: <a data-track="play_click" data-app="salary">… or window.mqTrack('calc_used', {...}).
   Debug: add ?mqdebug=1 to any URL to log events to the console. */
(function () {
  'use strict';
  const debug = /[?&]mqdebug=1/.test(location.search);
  // keep the campaign that brought the visitor (first touch, this tab only) so outbound links can carry it on
  try {
    const q = new URLSearchParams(location.search);
    if (q.get('utm_source') && !sessionStorage.getItem('mq-utm')) {
      sessionStorage.setItem('mq-utm', JSON.stringify({ s: q.get('utm_source'), m: q.get('utm_medium') || '', c: q.get('utm_campaign') || '', t: q.get('utm_content') || '' }));
    }
  } catch (e) { /* storage blocked: tracking simply degrades */ }

  // Calculators run once on load with their default amount, which used to send 'calc_used' on every page view.
  // Hold that event until the visitor actually changes a value or presses a button in the page content.
  let interacted = false, pending = null, adsSent = false;
  const onUse = function (e) {
    if (interacted || !e.isTrusted) return;
    const t = e.target;
    if (!t || !t.closest || t.closest('header, nav, footer, #srch-q, [type=search]')) return;
    if (e.type === 'click' && !t.closest('main button, main [role=button]')) return;
    interacted = true;
    if (pending) { const p = pending; pending = null; window.mqTrack(p[0], p[1]); }
  };
  ['input', 'change', 'click'].forEach(function (ev) { document.addEventListener(ev, onUse, true); });

  window.mqTrack = function (name, props) {
    if (name === 'calc_used' && !interacted) { pending = [name, props]; return; }
    props = Object.assign({ page: location.pathname, lang: document.documentElement.lang }, props || {});
    try { const u = JSON.parse(sessionStorage.getItem('mq-utm') || 'null'); if (u) props.utm = u.s + '/' + u.c; } catch (e) {}
    if (debug) console.log('[mqTrack]', name, props);
    if (window.umami && typeof window.umami.track === 'function') window.umami.track(name, props);
    if (window.dataLayer) window.dataLayer.push(Object.assign({ event: name }, props));
    // Google Ads conversion: a visitor really used a calculator. At most once per tab session; no amounts are sent.
    if (name === 'calc_used' && typeof window.gtag === 'function' && !adsSent) {
      adsSent = true;
      try {
        if (sessionStorage.getItem('mq-ads-conv')) return;
        sessionStorage.setItem('mq-ads-conv', '1');
      } catch (e) { /* storage blocked: once per page instead */ }
      window.gtag('event', 'conversion', { send_to: 'AW-987140871/RbFXCMSq-dAdEIem2tYD', value: 1.0, currency: 'MAD', page_location: window.mqCleanUrl(location.href) });
    }
  };

  document.addEventListener('click', function (e) {
    const a = e.target.closest('[data-track]');
    if (!a) return;
    // carry the visitor's campaign into the Play install referrer
    if (a.dataset.track === 'play_click' && a.href.includes('play.google.com/store')) {
      try {
        const u = JSON.parse(sessionStorage.getItem('mq-utm') || 'null');
        if (u) {
          const url = new URL(a.href);
          const ref = new URLSearchParams({ utm_source: u.s, utm_medium: u.m || 'social', utm_campaign: u.c || 'site', utm_content: u.t || a.dataset.where || '' });
          url.searchParams.set('referrer', ref.toString());
          a.href = url.toString();
        }
      } catch (err) {}
    }
    window.mqTrack(a.dataset.track, { app: a.dataset.app || '', where: a.dataset.where || '' });
  });
})();
