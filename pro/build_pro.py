#!/usr/bin/env python3
"""Génère l'officine Pro (pro/officine/) à partir de l'officine du site grand public, SANS la modifier.

Usage (depuis la racine du dépôt) : python3 pro/build_pro.py

- Lit (lecture seule) : build.py (LEA_SVG, CROSS), docs/css/officine.css, docs/js/officine.js.
- Écrit : pro/officine/officine.css, pro/officine/officine.js (copies adaptées), pro/officine/index.html,
  pro/officine/avatar.svg (visage de la pharmacienne pour le bouton du widget).
- Adaptations Pro : produits = catalogue de la pharmacie (pas d'Amazon, pas d'Open Beauty Facts, pas de lien
  affilié), « Réserver » / « Ajouter à ma liste » au lieu de « Voir sur Amazon », réservation ou code comptoir
  au lieu de « Pharmacies proches », mode borne (veille + remise à zéro), mode démo hors ligne.
Après une évolution de la pharmacienne côté grand public : relancer ce script, c'est tout.
"""
import os, re, shutil, sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
OUT = os.path.join(ICI, "officine")
sys.path.insert(0, RACINE)
import build  # noqa: E402  (lecture des constantes ; main() n'est pas exécuté)

os.makedirs(OUT, exist_ok=True)


def remplace(txt, avant, apres, nom):
    if avant not in txt:
        sys.exit(f"[build_pro] adaptation impossible ({nom}) : officine.js a changé, mettre à jour build_pro.py")
    return txt.replace(avant, apres, 1)


# ---------------------------------------------------------------- JS
js = open(os.path.join(RACINE, "docs/js/officine.js"), encoding="utf-8").read()
js = remplace(js, 'const ACCUEIL = "', 'const ACCUEIL = CFG.accueil || "', "accueil")
js = remplace(js,
    "`<a class=\"prod\" ${lienProduit(p, 'rayon')}>${objet3d(p)}<span class=\"prod__nom\">${esc(p.nom)}</span><span class=\"prod__pour\">${esc(p.pour)}</span><span class=\"prod__cta\">Voir sur ${esc(p.marchand)} ›</span></a>`",
    "`<a class=\"prod\" href=\"#\" data-ajout=\"${esc(p.nom)}\">${objet3d(p)}<span class=\"prod__nom\">${esc(p.nom)}</span><span class=\"prod__pour\">${esc(CFG.borne && p.emplacement ? '📍 ' + p.emplacement : p.pour)}</span><span class=\"prod__cta\">${esc(CFG.cta)} ›</span></a>`",
    "produit du rayon")
js = remplace(js, "$('tiroir-produits').innerHTML = `", "if (window.__proRayon) window.__proRayon(r); else $('tiroir-produits').innerHTML = `", "rayon complet")
js = remplace(js, "function generique(nom, i) {", "function generique(nom, i) {\n    if (CFG.pro) return null; // Pro : uniquement les produits de la pharmacie", "generique")
js = remplace(js, "async function vraisProduits(termes) {", "async function vraisProduits(termes) {\n    if (CFG.pro) return []; // Pro : pas de produits externes", "vraisProduits")
js = remplace(js,
    "const res = await fetch(CFG.api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ messages: HIST.slice(-14) }) });\n      if (!res.ok) throw new Error(res.status);\n      const d = await res.json();",
    "const d = CFG.demo ? await CFG.demo(x, HIST) : await (async () => {\n        const res = await fetch(CFG.api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ messages: window.__proMessages(HIST.slice(-14)), pharmacie: CFG.id || '' }) });\n        if (!res.ok) throw new Error(res.status); return res.json(); })();",
    "appel API")
js = remplace(js, "const direBonjour = () => { if (bonjourDit", "const direBonjour = () => { if (CFG.pro) return; // Pro : bonjour géré par pro.js (borne : après « Commencer » ; site : par le widget)\n    if (bonjourDit", "bonjour oral")
js = remplace(js, "HIST.push({ role: 'assistant', content: r.message || '' }); rendu(r, x);",
    "if (window.__proFiltre) r = window.__proFiltre(r, CFG);\n      HIST.push({ role: 'assistant', content: r.message || '' }); rendu(r, x);", "filtre marques et médicaments")
i = js.find("  // ---------- pharmacies proches")
if i < 0:
    sys.exit("[build_pro] repère « pharmacies proches » introuvable")
js = js[:i] + "  // ---------- Pro : réservation / liste, borne (voir pro.js)\n  if (window.__proInit) window.__proInit({ $, esc, taire, fermerRayon, accueil, ouvrirRayon, dire, boucheOn, boucheOff });\n})();\n"
entete = "/* GÉNÉRÉ par pro/build_pro.py à partir de docs/js/officine.js : ne pas modifier à la main. */\n"
open(os.path.join(OUT, "officine.js"), "w", encoding="utf-8").write(entete + js)

# ---------------------------------------------------------------- CSS
css = open(os.path.join(RACINE, "docs/css/officine.css"), encoding="utf-8").read()
css += "\n\n" + open(os.path.join(ICI, "src/pro.css"), encoding="utf-8").read()
open(os.path.join(OUT, "officine.css"), "w", encoding="utf-8").write("/* GÉNÉRÉ par pro/build_pro.py (docs/css/officine.css + pro/src/pro.css) */\n" + css)
shutil.copy(os.path.join(ICI, "src/pro.js"), os.path.join(OUT, "pro.js"))

# ---------------------------------------------------------------- avatar (visage seul, pour le bouton du widget)
avatar = build.LEA_SVG.replace('viewBox="0 0 400 520"', 'viewBox="28 56 344 464"').replace(' id="lea"', '', 1)
avatar = avatar.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
open(os.path.join(OUT, "avatar.svg"), "w", encoding="utf-8").write(avatar)

# ---------------------------------------------------------------- page de l'officine
page = open(os.path.join(ICI, "src/officine.html"), encoding="utf-8").read()
page = page.replace("{{LEA_SVG}}", build.LEA_SVG).replace("{{CROSS}}", build.CROSS)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
print("OK : pro/officine/ régénéré depuis l'officine grand public")
