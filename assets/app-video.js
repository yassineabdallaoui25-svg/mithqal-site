/* MITHQAL website — short app video in a dialog (buttons added by _tools/app_video.py). Loaded on demand only. */
(function () {
  'use strict';
  const track = function (n, p) { if (window.mqTrack) window.mqTrack(n, p); };
  document.querySelectorAll('[data-video]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const app = btn.dataset.app, dlg = document.createElement('dialog');
      dlg.className = 'av-dlg';
      dlg.setAttribute('aria-label', btn.getAttribute('aria-label') || btn.textContent.trim());
      const x = document.createElement('button');
      x.type = 'button'; x.className = 'av-x'; x.textContent = '×'; x.setAttribute('aria-label', btn.dataset.close);
      const v = document.createElement('video');
      v.src = btn.dataset.video; v.controls = true; v.playsInline = true; v.autoplay = true;
      dlg.append(x, v);
      const beta = document.querySelector('.ap-hero a[data-track="beta_mail"]:not(.ap-nudge a)');
      if (beta) { const c = beta.cloneNode(true); c.className = 'btn'; c.dataset.where = app + '_video'; dlg.append(c); }
      x.addEventListener('click', function () { dlg.close(); });
      dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
      dlg.addEventListener('close', function () { v.pause(); dlg.remove(); btn.focus(); });
      v.addEventListener('ended', function () { track('app_video_end', { app: app }); });
      document.body.append(dlg);
      dlg.showModal();
      v.play().catch(function () {}); // the controls stay available if the browser refuses
      track('app_video_open', { app: app, where: btn.dataset.where });
    });
  });
})();
