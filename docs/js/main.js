// Bannière de confirmation newsletter (?subscribed=1) + suivi Umami
(function () {
  const p = new URLSearchParams(location.search);
  if (p.get('subscribed') === '1') {
    const b = document.querySelector('.bandeau-ok');
    if (b) { b.hidden = false; setTimeout(() => { b.hidden = true; }, 8000); }
    try { window.umami && umami.track('newsletter-confirmed'); } catch (_) {}
  }
})();

// Formulaire newsletter Brevo (double opt-in) : envoi sans quitter la page.
(function () {
  document.querySelectorAll('form[data-nl-form]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      const ok = form.querySelector('.newsletter__ok');
      const err = form.querySelector('.newsletter__err');
      const btn = form.querySelector('button[type=submit]');
      ok.hidden = true; err.hidden = true; btn.disabled = true;
      fetch(form.action + (form.action.indexOf('?') < 0 ? '?' : '&') + 'isAjax=1', { method: 'POST', body: new FormData(form) })
        .then(function (r) { return r.json().catch(function () { return { success: r.ok }; }); })
        .then(function (d) {
          if (d && d.success) {
            ok.hidden = false; form.querySelector('.newsletter__champ').hidden = true;
            try { window.umami && umami.track('newsletter-signup', { place: form.dataset.umamiEventPlace || '' }); } catch (_) {}
          } else { err.hidden = false; }
        })
        .catch(function () { err.hidden = false; })
        .finally(function () { btn.disabled = false; });
    });
  });
})();
