/*! My Pharma IA — Pro (offre pharmacies). Un seul fichier, deux modes :
 *
 *   1) Widget pour le site d'une pharmacie (bulle en bas à droite) :
 *      <script src="https://pro.mypharmaia.com/mypharma-pro.js"
 *              data-config="https://pro.mypharmaia.com/pharmacies/demo.json" defer></script>
 *
 *   2) Borne en officine (plein écran tactile, remise à zéro automatique) :
 *      <script src="…/mypharma-pro.js" data-mode="borne" data-config="…/demo.json" defer></script>
 *
 * Attributs : data-config (URL du JSON de la pharmacie) · data-mode = widget | borne
 *             data-api (URL de l'API IA, "demo" = réponses de démonstration hors ligne, sans réseau)
 * Ou bien : window.MYPHARMA_PRO = { …même contenu que le JSON… } avant le script.
 *
 * Règles (identiques au site grand public) : la pharmacienne virtuelle est une IA, jamais présentée
 * comme pharmacienne diplômée ; jamais de médicament dans le catalogue (parapharmacie uniquement) ;
 * urgence → 15 / 112 ; aucune question de santé n'est stockée ni transmise avec une réservation.
 */
(function () {
  'use strict';
  var script = document.currentScript || document.querySelector('script[src*="mypharma-pro"]');
  var A = function (k) { return script ? script.getAttribute(k) : null; };
  var MODE = (A('data-mode') || 'widget').toLowerCase() === 'borne' ? 'borne' : 'widget';
  var API_DEFAUT = 'https://mypharma.victor-andre-wagner.workers.dev';

  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var norm = function (s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/œ/g, 'oe'); };
  var NIV = { vert: ['vert', 'Situation courante'], orange: ['orange', 'Demandez conseil au comptoir'], rouge: ['rouge', 'Consultez un médecin'], urgence: ['rouge', 'Urgence'] };
  var DISC = "Je suis une intelligence artificielle : ceci n'est pas un avis médical. Demandez conseil à l'équipe de la pharmacie et lisez la notice. Si les symptômes persistent ou s'aggravent, consultez un médecin.";

  function charger() {
    if (window.MYPHARMA_PRO) return Promise.resolve(window.MYPHARMA_PRO);
    var url = A('data-config');
    if (!url) return Promise.reject(new Error('data-config manquant'));
    // data-config="votre-officine" → pharmacies/votre-officine.json à côté du script
    if (!/[\/.]/.test(url) && script && script.src) url = new URL('pharmacies/' + encodeURIComponent(url) + '.json', script.src).href;
    return fetch(url, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
  }

  charger().then(demarrer).catch(function (e) { try { console.warn('[My Pharma IA Pro] configuration introuvable :', e); } catch (_) {} });

  function demarrer(C) {
    var api = A('data-api') || C.api || API_DEFAUT;
    var DEMO = api === 'demo';
    var couleur = C.couleur || '#1f7a5a';
    var catalogue = (C.catalogue || []).filter(function (p) { return p && p.nom && !p.medicament; });
    var HIST = [], occupe = false, panier = [], minuteur = null;

    // ------------------------------------------------------------ DOM (Shadow DOM : aucun conflit avec le site hôte)
    var hote = document.createElement('div');
    hote.setAttribute('data-mypharma-pro', MODE);
    document.body.appendChild(hote);
    var R = hote.attachShadow ? hote.attachShadow({ mode: 'open' }) : hote;
    R.innerHTML = '<style>' + css(couleur) + '</style>' + gabarit(C);
    var $ = function (s) { return R.querySelector(s); };
    var panneau = $('.mp-panneau'), fil = $('.mp-fil'), champ = $('.mp-champ'), form = $('.mp-form');

    // ------------------------------------------------------------ ouverture / fermeture (widget)
    if (MODE === 'widget') {
      $('.mp-bouton').addEventListener('click', function () { ouvrir(!panneau.classList.contains('ouvert')); });
      $('.mp-fermer').addEventListener('click', function () { ouvrir(false); });
    } else {
      $('.mp-veille').addEventListener('click', function () { reveiller(); });
      R.addEventListener('pointerdown', relancerMinuteur, true);
      R.addEventListener('keydown', relancerMinuteur, true);
    }
    function ouvrir(o) {
      panneau.classList.toggle('ouvert', o);
      $('.mp-bouton').setAttribute('aria-expanded', String(o));
      if (o) { if (!fil.children.length) accueil(); setTimeout(function () { champ.focus(); }, 200); }
    }

    // ------------------------------------------------------------ borne : veille + remise à zéro (confidentialité)
    var DELAI = (C.borne && C.borne.inactivite_s ? C.borne.inactivite_s : 90) * 1000;
    function reveiller() { R.querySelector('.mp-racine').classList.remove('veille'); if (!fil.children.length) accueil(); setTimeout(function () { champ.focus(); }, 300); relancerMinuteur(); }
    function relancerMinuteur() {
      if (MODE !== 'borne') return;
      clearTimeout(minuteur);
      minuteur = setTimeout(remiseAZero, DELAI);
    }
    function remiseAZero() {
      HIST = []; panier = []; fil.innerHTML = ''; champ.value = ''; majPanier();
      $('.mp-produits').innerHTML = ''; $('.mp-rayon').hidden = true;
      R.querySelector('.mp-racine').classList.add('veille');
      try { speechSynthesis.cancel(); } catch (_) {}
    }

    // ------------------------------------------------------------ messages
    function bulle(qui, h) {
      var d = document.createElement('div');
      d.className = 'mp-msg mp-msg--' + qui; d.innerHTML = h;
      fil.appendChild(d); defiler(); return d;
    }
    function defiler() { var c = $('.mp-corps'); requestAnimationFrame(function () { c.scrollTop = c.scrollHeight; }); }
    function accueil() {
      bulle('ia', esc(C.accueil || ('Bonjour, je suis l’assistante virtuelle de la ' + (C.nom || 'pharmacie') + '. Dites-moi ce qui vous amène : depuis quand, où, ce qui vous gêne.')) +
        '<div class="mp-disc">Je suis une intelligence artificielle : je ne pose pas de diagnostic et ne remplace pas l’équipe de la pharmacie.</div>');
    }

    function repondre(x) {
      x = String(x || '').trim().slice(0, 500);
      if (!x || occupe) return;
      occupe = true; relancerMinuteur();
      bulle('vous', esc(x)); HIST.push({ role: 'user', content: x });
      var att = bulle('ia', '<span class="mp-points"><i></i><i></i><i></i></span>');
      var p = DEMO ? demo(x) : fetch(api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ messages: HIST.slice(-14), pharmacie: C.id || '' }) })
        .then(function (res) { if (!res.ok) throw new Error(res.status); return res.json(); })
        .then(function (d) { try { return lire(d.text); } catch (_) { return { niveau: 'question', message: String(d.text || '').slice(0, 600) }; } });
      p.then(function (r) {
        att.remove(); HIST.push({ role: 'assistant', content: r.message || '' }); rendu(r, x);
      }).catch(function () {
        att.remove(); HIST.pop();
        bulle('ia', 'Désolée, je n’arrive pas à répondre pour le moment. ' + (MODE === 'borne' ? 'L’équipe au comptoir peut vous aider.' : 'Vous pouvez appeler la pharmacie' + (C.telephone ? ' au <a href="tel:' + esc(C.telephone.replace(/\s/g, '')) + '">' + esc(C.telephone) + '</a>' : '') + '.') + '<div class="mp-disc">En cas d’urgence : 15 ou 112.</div>');
      }).then(function () { occupe = false; relancerMinuteur(); });
    }
    function lire(t) { var m = String(t || '').match(/\{[\s\S]*\}/); if (!m) throw 0; return JSON.parse(m[0]); }

    function rendu(r, question) {
      var n = r.niveau || 'question', l = NIV[n], h = '';
      if (l) h += '<span class="mp-niv mp-niv--' + l[0] + '">' + l[1] + '</span>';
      h += '<p>' + esc(r.message) + '</p>';
      if (n === 'urgence') h += '<a class="mp-urg" href="tel:15">📞 Appelez le 15 (ou le 112)</a>';
      var pistes = (r.produits || []).filter(Boolean);
      if (pistes.length && n !== 'urgence') h += '<p class="mp-pistes">À demander au comptoir :</p><div class="mp-tags">' + pistes.map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</div>';
      if (r.conseil) h += '<div class="mp-conseil">💡 ' + esc(r.conseil) + '</div>';
      if (n !== 'question') h += '<div class="mp-disc">' + DISC + '</div>';
      bulle('ia', h);
      var sel = (n === 'rouge' || n === 'urgence') ? [] : choisirProduits(HIST.filter(function (m) { return m.role === 'user'; }).slice(-3).map(function (m) { return m.content; }).join(' ') + ' ' + question + ' ' + (r.message || '') + ' ' + (r.conseil || '') + ' ' + (r.parapharmacie || []).join(' '));
      montrerProduits(sel);
      if (MODE === 'borne' && C.borne && C.borne.voix) dire(r.message || '');
    }

    // ------------------------------------------------------------ catalogue de LA pharmacie (pas d'affiliation)
    function choisirProduits(texte) {
      // mots-clés cherchés en début de mot (« uv » ne doit pas matcher « buvez »)
      var t = ' ' + norm(texte).replace(/[^a-z0-9]+/g, ' ') + ' ';
      return catalogue.map(function (p) {
        var score = 0; (p.mots || []).forEach(function (m) { if (t.indexOf(' ' + norm(m).replace(/[^a-z0-9]+/g, ' ').trim()) >= 0) score += 1; });
        return { p: p, s: score };
      }).filter(function (x) { return x.s > 0; }).sort(function (a, b) { return b.s - a.s; }).slice(0, MODE === 'borne' ? 4 : 3).map(function (x) { return x.p; });
    }
    function montrerProduits(liste) {
      var zone = $('.mp-produits'), ray = $('.mp-rayon');
      if (!liste.length) { ray.hidden = true; zone.innerHTML = ''; return; }
      ray.hidden = false;
      zone.innerHTML = liste.map(function (p, i) {
        var dedans = panier.some(function (q) { return q.nom === p.nom; });
        return '<div class="mp-prod">' +
          (p.photo ? '<img src="' + esc(p.photo) + '" alt="" loading="lazy">' : '<div class="mp-boite" style="--c:' + esc(p.couleur || couleur) + '"></div>') +
          '<div class="mp-prod__txt"><b>' + esc(p.nom) + '</b>' + (p.marque ? '<small>' + esc(p.marque) + '</small>' : '') + '<span>' + esc(p.pour || '') + '</span>' +
          (MODE === 'borne' && p.emplacement ? '<em>📍 ' + esc(p.emplacement) + '</em>' : '') +
          (C.afficher_prix && p.prix ? '<strong>' + esc(p.prix) + '</strong>' : '') + '</div>' +
          '<button type="button" class="mp-ajout' + (dedans ? ' ok' : '') + '" data-i="' + i + '">' + (dedans ? '✓ Ajouté' : (MODE === 'borne' ? 'Ajouter à ma liste' : 'Réserver')) + '</button></div>';
      }).join('');
      defiler();
      zone.querySelectorAll('.mp-ajout').forEach(function (b) {
        b.addEventListener('click', function () {
          var p = liste[+b.dataset.i];
          if (!panier.some(function (q) { return q.nom === p.nom; })) panier.push(p);
          b.classList.add('ok'); b.textContent = '✓ Ajouté'; majPanier();
        });
      });
    }

    // ------------------------------------------------------------ liste / réservation
    function majPanier() {
      var b = $('.mp-panier');
      b.hidden = !panier.length;
      $('.mp-panier__n').textContent = panier.length;
    }
    $('.mp-panier').addEventListener('click', function () {
      var d = $('.mp-resa');
      var liste = '<ul>' + panier.map(function (p) { return '<li>' + esc(p.nom) + (p.marque ? ' — ' + esc(p.marque) : '') + (MODE === 'borne' && p.emplacement ? ' <em>(' + esc(p.emplacement) + ')</em>' : '') + '</li>'; }).join('') + '</ul>';
      if (MODE === 'borne') {
        var code = codeComptoir();
        d.innerHTML = '<h3>Ma liste</h3>' + liste + '<p class="mp-code">Code à donner au comptoir : <b>' + code + '</b></p>' +
          '<p class="mp-petit">Vous pouvez aussi prendre la liste en photo. Rien n’est enregistré : l’écran s’efface tout seul.</p>' +
          '<button type="button" class="mp-btn mp-vider">Effacer et terminer</button> <button type="button" class="mp-btn mp-btn--clair mp-retour">Retour</button>';
        d.querySelector('.mp-vider').addEventListener('click', remiseAZero);
      } else {
        d.innerHTML = '<h3>Réserver en pharmacie</h3>' + liste +
          '<form class="mp-resa__f"><label>Prénom<input name="prenom" required maxlength="60" autocomplete="given-name"></label>' +
          '<label>Téléphone<input name="tel" required type="tel" maxlength="20" autocomplete="tel"></label>' +
          '<p class="mp-petit">La pharmacie vous rappelle quand c’est prêt. Seuls votre prénom, votre téléphone et la liste des produits lui sont transmis, jamais votre question.' + (C.confidentialite ? ' <a href="' + esc(C.confidentialite) + '" target="_blank" rel="noopener">Confidentialité</a>' : '') + '</p>' +
          '<button class="mp-btn">Envoyer la réservation</button> <button type="button" class="mp-btn mp-btn--clair mp-retour">Retour</button></form>';
        d.querySelector('form').addEventListener('submit', function (e) { e.preventDefault(); envoyerResa(new FormData(e.target)); });
      }
      d.querySelector('.mp-retour').addEventListener('click', function () { d.hidden = true; });
      d.hidden = false;
    });
    function codeComptoir() {
      var s = panier.map(function (p) { return p.nom; }).join('|'), h = 0;
      for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0;
      return 'MP-' + String(h % 10000).padStart(4, '0');
    }
    function envoyerResa(fd) {
      var d = $('.mp-resa');
      var corps = { pharmacie: C.id || '', prenom: fd.get('prenom'), telephone: fd.get('tel'), produits: panier.map(function (p) { return { nom: p.nom, marque: p.marque || '', ref: p.ref || '' }; }) };
      var fini = function (ok) {
        d.innerHTML = ok ? '<h3>C’est envoyé ✓</h3><p>La ' + esc(C.nom || 'pharmacie') + ' vous rappelle dès que votre commande est prête.</p><button type="button" class="mp-btn mp-retour">Fermer</button>'
          : '<h3>Envoi impossible</h3><p>Appelez la pharmacie' + (C.telephone ? ' au <a href="tel:' + esc(C.telephone.replace(/\s/g, '')) + '">' + esc(C.telephone) + '</a>' : '') + ' pour réserver.</p><button type="button" class="mp-btn mp-retour">Fermer</button>';
        d.querySelector('.mp-retour').addEventListener('click', function () { d.hidden = true; });
        if (ok) { panier = []; majPanier(); }
      };
      if (DEMO || !C.reservation || !C.reservation.webhook) {
        if (!DEMO && C.reservation && C.reservation.email) {
          location.href = 'mailto:' + C.reservation.email + '?subject=' + encodeURIComponent('Réservation ' + corps.prenom) + '&body=' + encodeURIComponent(corps.prenom + ' — ' + corps.telephone + '\n\n' + corps.produits.map(function (p) { return '- ' + p.nom + (p.marque ? ' (' + p.marque + ')' : ''); }).join('\n'));
        }
        return fini(true);
      }
      fetch(C.reservation.webhook, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corps) })
        .then(function (r) { fini(r.ok); }).catch(function () { fini(false); });
    }

    // ------------------------------------------------------------ saisie
    form.addEventListener('submit', function (e) { e.preventDefault(); var v = champ.value; champ.value = ''; repondre(v); });
    $('.mp-puces').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) repondre(b.dataset.q); });

    // voix (borne, facultatif)
    function dire(t) {
      try { var u = new SpeechSynthesisUtterance(t); u.lang = 'fr-FR'; speechSynthesis.cancel(); speechSynthesis.speak(u); } catch (_) {}
    }

    if (MODE === 'widget' && C.ouvert_par_defaut) ouvrir(true);
    if (MODE === 'borne') relancerMinuteur();
  }

  // ------------------------------------------------------------ mode démonstration (hors ligne, pour les rendez-vous commerciaux)
  function demo(q) {
    var t = norm(q), r;
    var a = function (mots) { return mots.some(function (m) { return t.indexOf(m) >= 0; }); };
    if (a(['poitrine', 'respire mal', 'etouffe', 'inconscient', 'malaise', 'paralys'])) {
      r = { niveau: 'urgence', message: 'Ce que vous décrivez peut être grave. N’attendez pas : appelez le 15 (ou le 112) maintenant.' };
    } else if (a(['peau seche', 'tiraille', 'mains seches', 'gerc', 'crevasse'])) {
      r = { niveau: 'vert', message: 'La peau sèche est très fréquente en hiver. Les bons réflexes : une douche courte et tiède, un produit lavant doux, puis une crème émolliente appliquée chaque jour sur peau encore légèrement humide.', conseil: 'Si la peau devient rouge, suintante ou démange beaucoup, montrez-la au pharmacien ou au médecin.', parapharmacie: ['crème émolliente', 'huile lavante', 'crème mains'] };
    } else if (a(['nez', 'rhume', 'enrhum', 'mouch'])) {
      r = { niveau: 'vert', message: 'Un rhume guérit en général seul en une semaine environ. Lavez-vous le nez plusieurs fois par jour, buvez régulièrement et aérez la pièce.', conseil: 'Consultez si la fièvre dure plus de 3 jours, si vous avez mal aux oreilles ou si cela ne s’améliore pas.', parapharmacie: ['spray eau de mer', 'mouchoirs'] };
    } else if (a(['soleil', 'solaire', 'coup de soleil', 'bronz'])) {
      r = { niveau: 'vert', message: 'Évitez le soleil entre 12 h et 16 h, couvrez-vous et appliquez une protection solaire adaptée toutes les 2 heures et après chaque baignade.', conseil: 'Un coup de soleil avec cloques, fièvre ou chez un jeune enfant doit être montré à un professionnel de santé.', parapharmacie: ['crème solaire', 'après-soleil'] };
    } else if (a(['bebe', 'fesses rouges', 'change', 'nourrisson'])) {
      r = { niveau: 'orange', message: 'Pour les fesses rouges de bébé : changez souvent la couche, nettoyez en douceur, séchez bien sans frotter et laissez à l’air quand c’est possible.', conseil: 'Pour un nourrisson, demandez toujours conseil à l’équipe de la pharmacie. Consultez si les rougeurs s’étendent, suintent ou s’accompagnent de fièvre.', parapharmacie: ['liniment', 'crème change'] };
    } else if (a(['gorge', 'toux', 'tousse', 'voix'])) {
      r = { niveau: 'vert', message: 'Buvez souvent, de préférence chaud, reposez votre voix et humidifiez l’air de la chambre. Ne fumez pas et évitez la fumée.', conseil: 'Consultez si vous avez du mal à avaler, de la fièvre élevée ou si cela dure plus d’une semaine.', produits: ['pastilles adaptées'], parapharmacie: ['miel', 'tisane'] };
    } else {
      r = { niveau: 'question', message: 'Pouvez-vous m’en dire un peu plus : depuis quand, où exactement, et qu’est-ce qui vous gêne le plus ?' };
    }
    return new Promise(function (ok) { setTimeout(function () { ok(r); }, 700); });
  }

  // ------------------------------------------------------------ gabarit
  function gabarit(C) {
    var puces = (C.suggestions || ['J’ai la peau sèche', 'Mon nez est bouché', 'Bébé a les fesses rouges']).map(function (s) { return '<button type="button" data-q="' + esc(s) + '">' + esc(s) + '</button>'; }).join('');
    var logo = C.logo ? '<img class="mp-logo" src="' + esc(C.logo) + '" alt="">' : '<span class="mp-croix" aria-hidden="true">✚</span>';
    var corps =
      '<div class="mp-panneau" role="dialog" aria-label="Assistante de la ' + esc(C.nom || 'pharmacie') + '">' +
        '<header class="mp-tete">' + logo + '<div><b>' + esc(C.nom || 'Votre pharmacie') + '</b><small>Assistante virtuelle (IA)</small></div>' +
          (MODE === 'widget' ? '<button type="button" class="mp-fermer" aria-label="Fermer">×</button>' : '') + '</header>' +
        '<div class="mp-corps"><div class="mp-fil" aria-live="polite"></div>' +
          '<div class="mp-rayon" hidden><p class="mp-rayon__t">' + (MODE === 'borne' ? 'En rayon dans votre pharmacie' : 'Disponible dans votre pharmacie') + '</p><div class="mp-produits"></div></div></div>' +
        '<div class="mp-puces">' + puces + '</div>' +
        '<form class="mp-form"><input class="mp-champ" maxlength="500" placeholder="Décrivez ce qui vous gêne…" aria-label="Votre question" autocomplete="off"><button class="mp-envoyer" aria-label="Envoyer">➤</button></form>' +
        '<button type="button" class="mp-panier" hidden>' + (MODE === 'borne' ? '🧾 Ma liste' : '🛍 Ma réservation') + ' (<span class="mp-panier__n">0</span>)</button>' +
        '<div class="mp-resa" hidden></div>' +
        '<p class="mp-pied">' + (MODE === 'borne' ? 'Urgence : 15 ou 112 · ' : '') + 'IA · ne remplace pas un professionnel de santé · <span>My Pharma IA</span></p>' +
      '</div>';
    if (MODE === 'borne') {
      return '<div class="mp-racine mp-borne veille"><div class="mp-veille" role="button" tabindex="0"><div class="mp-veille__in">' + logo +
        '<h1>Une question sur un petit souci du quotidien ?</h1><p>Touchez l’écran pour parler à l’assistante de la ' + esc(C.nom || 'pharmacie') + '</p><span class="mp-veille__btn">Commencer</span></div></div>' + corps + '</div>';
    }
    return '<div class="mp-racine mp-widget"><button type="button" class="mp-bouton" aria-expanded="false" aria-label="Poser une question à la pharmacie">' +
      '<span class="mp-croix">✚</span><span class="mp-bouton__t">' + esc(C.texte_bouton || 'Une question ?') + '</span></button>' + corps + '</div>';
  }

  // ------------------------------------------------------------ styles
  function css(c) {
    return ':host{all:initial}*{box-sizing:border-box;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}' +
    '.mp-racine{--c:' + c + ';color:#1d2a24;font-size:15px;line-height:1.45}' +
    'button{font:inherit;cursor:pointer}a{color:var(--c)}' +
    '.mp-bouton{position:fixed;right:20px;bottom:20px;z-index:2147483000;display:flex;align-items:center;gap:8px;border:0;border-radius:999px;padding:12px 18px;background:var(--c);color:#fff;box-shadow:0 8px 24px rgba(0,0,0,.18);font-weight:600}' +
    '.mp-croix{display:inline-grid;place-items:center;width:26px;height:26px;border-radius:7px;background:#fff;color:var(--c);font-size:17px;line-height:1}' +
    '.mp-panneau{display:flex;flex-direction:column;background:#fff}' +
    '.mp-widget .mp-panneau{position:fixed;right:20px;bottom:84px;z-index:2147483001;width:min(390px,calc(100vw - 24px));height:min(620px,calc(100vh - 110px));border-radius:18px;box-shadow:0 18px 48px rgba(0,0,0,.22);overflow:hidden;opacity:0;transform:translateY(12px) scale(.98);pointer-events:none;transition:.22s}' +
    '.mp-widget .mp-panneau.ouvert{opacity:1;transform:none;pointer-events:auto}' +
    '@media(max-width:520px){.mp-widget .mp-panneau{right:0;bottom:0;width:100vw;height:100%;border-radius:0}.mp-widget .mp-panneau.ouvert~.mp-bouton{display:none}}' +
    '.mp-tete{display:flex;align-items:center;gap:10px;padding:12px 14px;background:var(--c);color:#fff}.mp-tete div{flex:1}.mp-tete b{display:block}.mp-tete small{opacity:.85}' +
    '.mp-logo{height:32px;width:auto;border-radius:6px;background:#fff;padding:2px}.mp-fermer{border:0;background:none;color:#fff;font-size:26px;line-height:1}' +
    '.mp-corps{flex:1;overflow:auto;padding:12px;background:#f5f8f6;position:relative}.mp-fil{display:flex;flex-direction:column;gap:8px}' +
    '.mp-msg{max-width:88%;padding:10px 12px;border-radius:14px;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.06)}.mp-msg p{margin:0 0 6px}' +
    '.mp-msg--vous{align-self:flex-end;background:var(--c);color:#fff}.mp-msg--ia{align-self:flex-start}' +
    '.mp-niv{display:inline-block;font-size:12px;font-weight:700;border-radius:999px;padding:2px 9px;margin-bottom:6px}.mp-niv--vert{background:#dff3e8;color:#1b6b45}.mp-niv--orange{background:#fdebd3;color:#9a5a0b}.mp-niv--rouge{background:#fbdcdc;color:#a32020}' +
    '.mp-urg{display:block;margin:8px 0;padding:10px;border-radius:10px;background:#c62828;color:#fff;text-align:center;font-weight:700;text-decoration:none}' +
    '.mp-pistes{font-size:13px;color:#56655d;margin:6px 0 4px}.mp-tags span{display:inline-block;margin:0 4px 4px 0;padding:3px 9px;border-radius:999px;background:#eef3f0;font-size:13px}' +
    '.mp-conseil{margin-top:6px;padding:8px 10px;border-radius:10px;background:#fff8e6;font-size:14px}.mp-disc{margin-top:8px;font-size:12px;color:#6d7a72}' +
    '.mp-points i{display:inline-block;width:7px;height:7px;margin:0 2px;border-radius:50%;background:#9db0a6;animation:mpp 1s infinite}.mp-points i:nth-child(2){animation-delay:.15s}.mp-points i:nth-child(3){animation-delay:.3s}@keyframes mpp{50%{opacity:.25;transform:translateY(-3px)}}' +
    '.mp-rayon{margin-top:12px}.mp-rayon__t{font-weight:700;font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--c);margin:0 0 6px}' +
    '.mp-produits{display:grid;gap:8px}.mp-prod{display:flex;align-items:center;gap:10px;padding:8px;border-radius:12px;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.06)}' +
    '.mp-prod img,.mp-boite{width:54px;height:54px;border-radius:10px;object-fit:cover;flex:none}.mp-boite{background:linear-gradient(135deg,var(--c),#fff)}' +
    '.mp-prod__txt{flex:1;display:flex;flex-direction:column;font-size:13px}.mp-prod__txt b{font-size:14px}.mp-prod__txt small{color:#6d7a72}.mp-prod__txt em{font-style:normal;color:var(--c);font-weight:600}' +
    '.mp-ajout{border:1.5px solid var(--c);background:#fff;color:var(--c);border-radius:999px;padding:6px 10px;font-size:13px;font-weight:600;white-space:nowrap}.mp-ajout.ok{background:var(--c);color:#fff}' +
    '.mp-puces{display:flex;gap:6px;overflow-x:auto;padding:8px 12px 0;background:#fff}.mp-puces button{flex:none;border:1px solid #d6e0db;background:#fff;border-radius:999px;padding:5px 11px;font-size:13px}' +
    '.mp-form{display:flex;gap:8px;padding:10px 12px;background:#fff}.mp-champ{flex:1;border:1.5px solid #d6e0db;border-radius:999px;padding:10px 14px;font:inherit;outline:none}.mp-champ:focus{border-color:var(--c)}' +
    '.mp-envoyer{border:0;border-radius:50%;width:42px;height:42px;background:var(--c);color:#fff;font-size:16px}' +
    '.mp-panier{margin:0 12px 8px;border:0;border-radius:12px;padding:10px;background:#1d2a24;color:#fff;font-weight:600}' +
    '.mp-resa{position:absolute;inset:0;z-index:5;background:#fff;padding:20px;overflow:auto}.mp-resa h3{margin:0 0 10px;color:var(--c)}.mp-resa ul{padding-left:18px}.mp-resa label{display:block;margin:10px 0;font-weight:600;font-size:14px}' +
    '.mp-resa input{display:block;width:100%;margin-top:4px;border:1.5px solid #d6e0db;border-radius:10px;padding:10px;font:inherit}' +
    '.mp-btn{border:0;border-radius:999px;padding:10px 16px;background:var(--c);color:#fff;font-weight:600;margin-top:6px}.mp-btn--clair{background:#eef3f0;color:#1d2a24}' +
    '.mp-petit{font-size:12px;color:#6d7a72}.mp-code{font-size:18px}.mp-code b{font-size:26px;letter-spacing:.06em;color:var(--c)}' +
    '.mp-pied{margin:0;padding:6px 12px 10px;background:#fff;font-size:11px;color:#8a978f;text-align:center}' +
    '.mp-widget .mp-panneau{position:fixed}.mp-panneau{position:relative}' +
    /* borne */
    '.mp-borne{position:fixed;inset:0;z-index:2147483000;font-size:20px;background:#fff}.mp-borne .mp-panneau{height:100%}' +
    '.mp-borne .mp-tete{padding:20px 28px}.mp-borne .mp-tete b{font-size:24px}.mp-borne .mp-corps{padding:24px 28px}.mp-borne .mp-msg{font-size:21px;padding:16px 20px;max-width:80%}' +
    '.mp-borne .mp-produits{grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}.mp-borne .mp-prod{flex-wrap:wrap;align-items:flex-start;padding:14px}.mp-borne .mp-ajout{width:100%}.mp-borne .mp-prod img,.mp-borne .mp-boite{width:84px;height:84px}.mp-borne .mp-prod__txt{font-size:17px}.mp-borne .mp-prod__txt b{font-size:19px}' +
    '.mp-borne .mp-ajout{font-size:17px;padding:12px 16px}.mp-borne .mp-puces{padding:14px 28px 0}.mp-borne .mp-puces button{font-size:18px;padding:12px 18px}' +
    '.mp-borne .mp-form{padding:14px 28px}.mp-borne .mp-champ{padding:18px 22px;font-size:20px}.mp-borne .mp-envoyer{width:64px;height:64px;font-size:24px}' +
    '.mp-borne .mp-panier{margin:0 28px 12px;padding:16px;font-size:20px}.mp-borne .mp-pied{font-size:14px}.mp-borne .mp-resa{padding:40px;font-size:21px}.mp-borne .mp-btn{padding:16px 24px;font-size:19px}' +
    '.mp-veille{display:none}.mp-borne.veille .mp-veille{display:grid;place-items:center;position:absolute;inset:0;z-index:10;background:linear-gradient(160deg,var(--c),#0f3d2d);color:#fff;text-align:center;cursor:pointer}' +
    '.mp-borne.veille .mp-panneau{visibility:hidden}.mp-veille__in{max-width:780px;padding:40px}.mp-veille .mp-croix{width:84px;height:84px;font-size:56px;border-radius:20px}.mp-veille .mp-logo{height:84px}' +
    '.mp-veille h1{font-size:46px;margin:28px 0 12px}.mp-veille p{font-size:24px;opacity:.9}.mp-veille__btn{display:inline-block;margin-top:28px;padding:20px 44px;border-radius:999px;background:#fff;color:var(--c);font-weight:700;font-size:24px;animation:mpv 2s infinite}' +
    '@keyframes mpv{50%{transform:scale(1.05)}}';
  }
})();
