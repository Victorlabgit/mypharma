// Bannière de confirmation newsletter (?subscribed=1) + suivi Umami
(function () {
  const p = new URLSearchParams(location.search);
  if (p.get('subscribed') === '1') {
    const b = document.querySelector('.bandeau-ok');
    if (b) { b.hidden = false; setTimeout(() => { b.hidden = true; }, 8000); }
    try { window.umami && umami.track('newsletter-confirmed'); } catch (_) {}
  }
})();
