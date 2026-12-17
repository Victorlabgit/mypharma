/* Outil « Bons usages » : affiche des extraits de notices officielles, sans rien calculer. */
(function () {
  var racine = document.querySelector('.bu');
  if (!racine) return;
  document.documentElement.classList.add('bu-js');
  var data = JSON.parse(document.getElementById('bu-data').textContent);
  var sits = racine.querySelectorAll('#bu-sits .bu-choix');
  var prods = racine.querySelectorAll('.bu-prod');
  var fiches = racine.querySelectorAll('.bu-fiche');
  var alertes = racine.querySelectorAll('.bu-alerte');
  var etape2 = document.getElementById('bu-etape2');
  var inter = document.getElementById('bu-inter');
  var autre = document.getElementById('bu-autre');
  var res = document.getElementById('bu-inter-res');
  var sitActive = null, cisActif = null;

  function presse(liste, el) {
    liste.forEach(function (b) { b.setAttribute('aria-pressed', b === el ? 'true' : 'false'); });
  }
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  function suivi(nom, val) { try { if (window.umami) umami.track(nom, { v: val }); } catch (e) {} }

  function choisirSituation(b) {
    sitActive = b;
    presse(sits, b);
    var liste = b.getAttribute('data-produits').split(' ');
    var conteneur = document.getElementById('bu-prods');
    prods.forEach(function (p) { p.hidden = true; p.setAttribute('aria-pressed', 'false'); });
    liste.forEach(function (cis) {
      var p = conteneur.querySelector('[data-cis="' + cis + '"]');
      p.hidden = false; conteneur.appendChild(p);
    });
    etape2.hidden = false;
    fiches.forEach(function (f) { f.classList.remove('actif'); });
    alertes.forEach(function (a) { a.hidden = true; });
    inter.hidden = true; res.innerHTML = ''; autre.value = ''; cisActif = null;
    suivi('bons-usages-situation', b.getAttribute('data-sit'));
    etape2.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  function choisirProduit(b) {
    cisActif = b.getAttribute('data-cis');
    presse(prods, b);
    var grossesse = sitActive && sitActive.hasAttribute('data-grossesse');
    fiches.forEach(function (f) {
      var on = f.getAttribute('data-cis') === cisActif;
      f.classList.toggle('actif', on);
      f.classList.toggle('bu-g', on && grossesse);
      if (on && grossesse) {
        var g = f.querySelector('[data-type="grossesse"]');
        if (g) g.open = true;
      }
    });
    var sid = sitActive.getAttribute('data-sit');
    alertes.forEach(function (a) { a.hidden = a.getAttribute('data-sit') !== sid; });
    inter.hidden = false; res.innerHTML = ''; autre.value = '';
    [].forEach.call(autre.options, function (o) { o.disabled = o.value === cisActif; });
    suivi('bons-usages-medicament', cisActif);
    document.getElementById('m-' + cisActif).scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function comparer() {
    var b = autre.value;
    if (!b || !cisActif) { res.innerHTML = ''; return; }
    var a = cisActif;
    var cle = a < b ? a + '-' + b : b + '-' + a;
    var trouves = data.inter[cle] || [];
    var h = '';
    if (!trouves.length) {
      h = '<p class="bu-nd"><strong>Information non disponible</strong> dans les notices de ces deux médicaments : demandez à votre pharmacien.</p>';
    } else {
      trouves.forEach(function (n) {
        h += '<div class="bu-ex"><p class="bu-source">D\'après la notice de <strong>' + esc(data.noms[n.cis]) +
          '</strong> (mise à jour le ' + esc(data.maj[n.cis]) + ') · <a href="' + esc(data.notices[n.cis]) + '" target="_blank" rel="noopener">voir la notice</a></p>';
        n.extraits.forEach(function (e) {
          h += '<blockquote class="bu-cite"><span class="bu-rub">' + esc(e.rubrique) + '</span>' + esc(e.t) + '</blockquote>';
        });
        h += '</div>';
      });
      h += '<p class="bu-nd">Seuls les passages des notices qui citent l\'autre médicament (ou sa famille) sont repris ici ; ce n\'est pas une analyse.</p>';
    }
    h += '<p class="bu-poso"><strong>Demandez conseil à votre pharmacien.</strong></p>';
    res.innerHTML = h;
    suivi('bons-usages-interaction', cle);
  }

  sits.forEach(function (b) { b.addEventListener('click', function () { choisirSituation(b); }); });
  prods.forEach(function (b) { b.addEventListener('click', function () { choisirProduit(b); }); });
  autre.addEventListener('change', comparer);
})();
