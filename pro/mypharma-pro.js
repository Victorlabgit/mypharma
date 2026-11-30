/*! My Pharma IA — Pro. La pharmacienne virtuelle du site grand public, aux couleurs de la pharmacie.
 *
 *   Site de la pharmacie : son visage attend en bas à droite ; un clic ouvre l'officine.
 *     <script src="https://pro.mypharmaia.com/mypharma-pro.js" data-config="votre-officine" defer></script>
 *   Borne (totem tactile en mode kiosque) : ouvrir https://pro.mypharmaia.com/officine/?p=votre-officine&mode=borne
 *
 * Attributs : data-config (identifiant de la pharmacie), data-api="demo" (démonstration hors ligne),
 *             data-bulle (phrase de la bulle d'invitation, facultatif).
 */
(function () {
  'use strict';
  var s = document.currentScript || document.querySelector('script[src*="mypharma-pro"]');
  if (!s) return;
  var base = new URL('.', s.src).href;
  var id = (s.getAttribute('data-config') || 'demo').replace(/[^a-z0-9\-]/gi, '');
  var api = s.getAttribute('data-api');
  var invite = s.getAttribute('data-bulle') || 'Une question ? Je vous écoute.';
  var url = base + 'officine/?p=' + encodeURIComponent(id) + '&mode=site' + (api ? '&api=' + encodeURIComponent(api) : '');

  var hote = document.createElement('div');
  hote.setAttribute('data-mypharma-pro', '');
  document.body.appendChild(hote);
  var R = hote.attachShadow({ mode: 'open' });
  R.innerHTML = '<style>' +
    ':host{all:initial}*{box-sizing:border-box;font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif}' +
    '.lanceur{position:fixed;right:22px;bottom:22px;z-index:2147483000;display:flex;align-items:flex-end;gap:10px;border:0;background:none;padding:0;cursor:pointer}' +
    '.visage{width:84px;height:84px;border-radius:50%;background:radial-gradient(circle at 50% 30%,#fbf8f2,#e6dccb);box-shadow:0 12px 30px rgba(31,60,45,.28),0 0 0 4px #fff,0 0 0 6px #2fd47c;overflow:hidden;position:relative;animation:souffle 4.5s ease-in-out infinite}' +
    '.visage img{position:absolute;inset:0;width:100%;height:100%}' +
    '.point{position:absolute;right:4px;top:4px;width:16px;height:16px;border-radius:50%;background:#2fd47c;border:3px solid #fff}' +
    '.invite{max-width:200px;margin-bottom:16px;padding:10px 14px;border-radius:16px 16px 4px 16px;background:#fff;color:#22332c;font-size:14px;line-height:1.35;font-weight:500;text-align:left;box-shadow:0 10px 26px rgba(31,60,45,.18);transition:opacity .3s,transform .3s}' +
    '.invite.cache{opacity:0;transform:translateY(6px);pointer-events:none}' +
    '.panneau{position:fixed;right:122px;bottom:22px;z-index:2147483001;width:440px;height:min(860px,calc(100vh - 44px));border-radius:22px;overflow:hidden;background:#efe8dc;box-shadow:0 24px 60px rgba(20,35,28,.32);opacity:0;transform:translateY(14px) scale(.98);transform-origin:bottom right;pointer-events:none;transition:opacity .25s,transform .25s}' +
    '.panneau.ouvert{opacity:1;transform:none;pointer-events:auto}' +
    '.panneau iframe{width:100%;height:100%;border:0;display:block}' +
    '.fermer{position:absolute;right:10px;top:10px;z-index:2;width:34px;height:34px;border-radius:50%;border:0;background:rgba(255,255,255,.9);color:#1f5c44;font-size:18px;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.12)}' +
    '.lanceur:focus-visible .visage,.fermer:focus-visible{outline:3px solid #2fd47c;outline-offset:3px}' +
    '@keyframes souffle{50%{transform:translateY(-3px)}}' +
    '@media(max-width:620px){.panneau{right:0;bottom:0;width:100vw;height:100%;border-radius:0}.panneau.ouvert~.lanceur{display:none}.invite{max-width:150px;font-size:13px}.visage{width:70px;height:70px}}' +
    '@media(prefers-reduced-motion:reduce){.visage{animation:none}}' +
    '</style>' +
    '<div class="panneau" role="dialog" aria-label="Pharmacienne virtuelle (IA)"><button class="fermer" type="button" aria-label="Fermer">✕</button></div>' +
    '<button class="lanceur" type="button" aria-expanded="false" aria-label="Parler à la pharmacienne virtuelle (IA)">' +
      '<span class="invite cache">' + invite.replace(/[&<>"']/g, '') + '</span>' +
      '<span class="visage"><img src="' + base + 'officine/avatar.svg" alt=""><span class="point"></span></span></button>';

  var panneau = R.querySelector('.panneau'), lanceur = R.querySelector('.lanceur'), bulle = R.querySelector('.invite'), charge = false;
  setTimeout(function () { if (!panneau.classList.contains('ouvert')) bulle.classList.remove('cache'); }, 1500);
  function ouvrir(o) {
    if (o && !charge) { var f = document.createElement('iframe'); f.src = url; f.title = 'Pharmacienne virtuelle (IA)'; f.allow = 'microphone; autoplay'; panneau.appendChild(f); charge = true; }
    panneau.classList.toggle('ouvert', o); lanceur.setAttribute('aria-expanded', String(o));
    bulle.classList.add('cache');
  }
  lanceur.addEventListener('click', function () { ouvrir(!panneau.classList.contains('ouvert')); });
  R.querySelector('.fermer').addEventListener('click', function () { ouvrir(false); });
})();
