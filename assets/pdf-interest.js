/* MITHQAL website — demand test for a paid PDF export. The button does not sell anything: it says the feature is not
   available yet and records the click ('premium_interest'), so we only build it if people actually want it. */
(function () {
  'use strict';
  document.querySelectorAll('[data-pdf-interest]').forEach(function (box) {
    const btn = box.querySelector('button'), msg = box.querySelector('[data-msg]');
    if (!btn || !msg) return;
    btn.addEventListener('click', function () {
      msg.hidden = false;
      btn.disabled = true;
      try { window.mqTrack && window.mqTrack('premium_interest', { tool: box.getAttribute('data-pdf-interest'), feature: 'pdf_export' }); } catch (e) {}
    });
  });
})();
