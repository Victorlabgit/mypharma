# My Pharma IA (nom provisoire)

Site statique : officine virtuelle (pharmacienne virtuelle IA, sans prénom), rayon conseil parapharmacie (liens affiliés), guides, Journal.
Hébergement : GitHub Pages (branche main, dossier `docs/`).

```bash
python3 build.py   # régénère docs/
rm -rf __pycache__
```

- `build.py` : configuration (BRAND, SITE, API_URL, UMAMI_ID, NEWSLETTER_BREVO_URL (formulaire Brevo), SOCIAL, AMAZON_TAG, AWIN_ID, LINKS), gabarits, pages fixes, sitemap.
- `boutique.py` : bannières publicitaires (PROMOS) et produits en plus pour la boutique /rayon/ (EXTRA).
- `catalogue.py` : rayon conseil (parapharmacie uniquement, JAMAIS de médicament).
- `content.py` : guides (`GUIDES`) → /guides/. `blog.py` : Journal (`POSTS`) → /journal/.
- `docs/css/officine.css`, `docs/js/officine.js` : l'officine interactive.

Règles : aucun nom de personne ; jamais de prix / chiffres / avis / tests inventés ; sources officielles santé ;
aucun lien affilié vers un médicament ; la pharmacienne virtuelle est une IA sans prénom, jamais présentée comme pharmacienne diplômée ;
liens affiliés en rel="sponsored nofollow noopener" + mention « Contient des liens affiliés ».
Ne pas supprimer docs/google*.html ni docs/CNAME.
