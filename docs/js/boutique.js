/* Bannières (rotation) et filtres du rayon boutique. Sans dépendance. */
(function () {
  'use strict';

  // ---------- rotation : bandeau du haut et carrousels
  document.querySelectorAll('[data-rotation]').forEach(function (box) {
    var items = box.querySelectorAll('.promo-barre__item, .banniere__slide');
    var dots = box.querySelectorAll('.banniere__dot');
    if (items.length < 2) return;
    var i = 0, minuteur = null, pause = false;
    function montre(n) {
      items[i].classList.remove('actif'); if (dots[i]) dots[i].classList.remove('actif');
      i = (n + items.length) % items.length;
      items[i].classList.add('actif'); if (dots[i]) dots[i].classList.add('actif');
    }
    function lance() { minuteur = setInterval(function () { if (!pause && !document.hidden) montre(i + 1); }, box.classList.contains('promo-barre') ? 4000 : 5000); }
    var prec = box.querySelector('.banniere__fleche--prec'), suiv = box.querySelector('.banniere__fleche--suiv');
    function relance() { clearInterval(minuteur); lance(); }
    if (prec) prec.addEventListener('click', function (e) { e.preventDefault(); montre(i - 1); relance(); });
    if (suiv) suiv.addEventListener('click', function (e) { e.preventDefault(); montre(i + 1); relance(); });
    dots.forEach(function (d, n) { d.addEventListener('click', function (e) { e.preventDefault(); montre(n); relance(); }); });
    box.addEventListener('mouseenter', function () { pause = true; });
    box.addEventListener('mouseleave', function () { pause = false; });
    box.addEventListener('focusin', function () { pause = true; });
    box.addEventListener('focusout', function () { pause = false; });
    // balayage sur mobile
    var x0 = null;
    box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    box.addEventListener('touchend', function (e) {
      if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 40) { montre(i + (dx < 0 ? 1 : -1)); relance(); }
    });
    lance();
  });

  // ---------- boutique : univers + recherche
  var grille = document.querySelector('.boutique .grille-prod');
  if (!grille) return;
  var cartes = Array.prototype.slice.call(grille.querySelectorAll('.fiche'));
  var champ = document.getElementById('cherche');
  var nb = document.getElementById('nb');
  var vide = document.querySelector('.boutique__vide');
  var filtres = document.querySelectorAll('.filtre');
  var univ = '';
  function sansAccents(s) { return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function applique() {
    var mots = sansAccents(champ.value.trim()).split(/\s+/).filter(Boolean);
    var n = 0;
    cartes.forEach(function (c) {
      var ok = (!univ || c.dataset.u === univ) && mots.every(function (m) { return c.dataset.s.indexOf(m) !== -1; });
      c.hidden = !ok; if (ok) n++;
    });
    nb.textContent = n; vide.hidden = n > 0;
  }
  filtres.forEach(function (b) {
    b.addEventListener('click', function () {
      filtres.forEach(function (x) { x.classList.remove('actif'); });
      b.classList.add('actif'); univ = b.dataset.u;
      if (history.replaceState) history.replaceState(null, '', univ ? '#' + univ : location.pathname);
      applique();
    });
  });
  champ.addEventListener('input', applique);
  var h = location.hash.slice(1);
  if (h) filtres.forEach(function (b) { if (b.dataset.u === h) b.click(); });
})();
