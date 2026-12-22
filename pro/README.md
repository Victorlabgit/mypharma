# My Pharma IA — Pro (offre pharmacies)

Version B2B de la pharmacienne virtuelle, **séparée du site grand public** : rien dans `docs/`,
`build.py`, `catalogue.py`, etc. n'a été modifié. Ce dossier n'est pas publié par GitHub Pages
(qui ne sert que `docs/`).

## Ce que la pharmacie obtient
| | Widget site web | Borne en officine |
|---|---|---|
| Installation | 1 ligne `<script>` sur le site de la pharmacie | Borne totem tactile 22" verticale achetée par l'officine (ou tout écran tactile) en mode kiosque, ouvre une URL |
| Produits proposés | **Le catalogue de la pharmacie** (pas Amazon, pas d'affiliation) | Idem + **emplacement en rayon** (« Rayon B · Dermo ») |
| Action client | « Réserver » → prénom + téléphone → la pharmacie rappelle | « Ajouter à ma liste » → code comptoir `MP-1234` |
| Confidentialité | La question de santé n'est jamais transmise avec la réservation | Rien n'est enregistré, remise à zéro après 90 s d'inactivité |

Même IA et mêmes règles que le site : IA sans prénom, jamais présentée comme pharmacienne, niveaux
vert / orange / rouge / urgence (15-112), parapharmacie uniquement (`"medicament": true` dans le
catalogue = produit ignoré).

## La même pharmacienne que le site grand public
`pro/officine/` est **généré** depuis l'officine du site (`docs/js/officine.js`, `docs/css/officine.css`, le personnage `LEA_SVG` de `build.py`), qui n'est jamais modifiée :
```bash
python3 pro/build_pro.py   # à relancer après chaque évolution de la pharmacienne côté grand public
```
Adaptations Pro (dans `pro/src/`) : produits du catalogue de la pharmacie au lieu d'Amazon et d'Open Beauty Facts, « Réserver » / « Ajouter à ma liste », réservation ou code comptoir au lieu de « Pharmacies proches », écran de veille et remise à zéro de la borne, micro coupé par défaut sur la borne (lieu public), mode démo hors ligne.

## Fichiers
- `mypharma-pro.js` : le lanceur du site de la pharmacie (le visage de la pharmacienne en bas à droite ; un clic ouvre l'officine dans un panneau).
- `officine/` : l'officine générée (`?p=<id>&mode=site|borne&api=demo`). Borne = `officine/?p=<id>&mode=borne` en plein écran.
- `src/` : les sources des adaptations Pro (`officine.html`, `pro.js`, `pro.css`).
- `pharmacies/<id>.json` : une pharmacie = un fichier (nom, couleur, logo, téléphone, suggestions, catalogue, réservation, réglages borne).
- `demo/site-pharmacie.html` : faux site de pharmacie avec le widget (pour les rendez-vous commerciaux).
- `demo/borne.html` : la borne plein écran (redirige vers `officine/?mode=borne`).
- `essayer/index.html` : la démo à essayer seul (pro.mypharmaia.com/essayer/, depuis le 17/12/2026). Le pharmacien tape le nom de sa pharmacie et sa ville ; l'aperçu charge `demo/site-pharmacie.html#nom=…&ville=…` qui transmet le nom à l'officine (`?p=demo`, toujours après le `#`, donc jamais envoyé à un serveur ni enregistré). Seule la pharmacie `demo` accepte ce nom. Produits : `pharmacies/demo.json`. Lien en tête des e-mails de prospection (`docs/prospection.md`).
- `style.css` : styles communs à l'accueil et à /essayer (refonte du 22/12/2026, « l'heure bleue » : devanture au nom de la pharmacie). `partage.jpg` : image LinkedIn. `merci.html` : retour de Zoho Forms.
- Formulaire de contact (`index.html`, objet `ZOHO`) : tant que `url` est vide, il ouvre la messagerie ; une fois l'adresse et les noms de champs Zoho Forms remplis, il envoie sans quitter la page.
- `src/pro.js` commence par le garde-fou marques et médicaments : consigne ajoutée à la question + filtre des réponses (les alertes et phrases de prudence ne sont jamais coupées).
- `index.html` : la page vitrine (pro.mypharmaia.com), avec la démo du site et la borne totem 22" verticale.

`data-api="demo"` = réponses de démonstration hors ligne (aucun appel réseau) : pratique pour une démo
en rendez-vous ou sur une borne sans connexion. Sans cet attribut, le script appelle le Worker IA.

## Tester en local
```bash
cd pro && python3 -m http.server 8000
# http://localhost:8000/demo/site-pharmacie.html   et   http://localhost:8000/demo/borne.html
```

## Installer chez une pharmacie
1. Copier `pharmacies/demo.json` → `pharmacies/<id>.json`, remplir nom, couleur, logo, téléphone, catalogue (produits réellement en rayon, mots-clés sans accents).
2. Site web : coller sur toutes les pages
   `<script src="https://pro.mypharmaia.com/mypharma-pro.js" data-config="<id>" defer></script>`
3. Borne : ouvrir `https://pro.mypharmaia.com/officine/?p=<id>&mode=borne` en mode kiosque.
4. Réservations : `reservation.webhook` (URL qui reçoit `{pharmacie, prenom, telephone, produits[]}` en JSON) ou, à défaut, `reservation.email` (ouvre un e-mail pré-rempli).

## À faire avant la mise en production (hors de ce dossier)
- **Hébergement** : publier ce dossier sur un sous-domaine (ex. `pro.mypharmaia.com`, Cloudflare Pages ou un 2e dépôt GitHub Pages). Le site grand public reste intact.
- **Worker IA** : autoriser (CORS) les domaines des pharmacies clientes, ajouter une clé par pharmacie et une limite d'appels, et lire le champ `pharmacie` envoyé par le widget (facturation, statistiques). Le Worker n'est pas dans ce dépôt.
- **Webhook réservations** : petit endpoint (Worker) qui transmet à la pharmacie par e-mail/SMS (Brevo).
- **Juridique** : contrat de sous-traitance RGPD avec chaque pharmacie (prénom + téléphone), mentions sur le site de la pharmacie, vérifier la conformité au code de déontologie des pharmaciens (communication) avec l'Ordre.
- **Borne matérielle** : revendue à l'officine 3 000 € HT, livrée et installée, payée à la commande (ou son propre écran). My Pharma IA n'avance ni ne loue aucun matériel.

## Pistes de prix (à valider sur le terrain)
- Offre de lancement : site 69 €/mois, borne 99 €/mois, pack site + borne 149 €/mois (affichée dans le simulateur).
- Tarif cible après lancement (non affiché) : 99 / 179 / 249 €.
- Borne totem 22" vendue 3 000 € HT, livrée et installée (coût ≈ 2 330 €), payée à la commande.
- Publicité des laboratoires sur les bornes et mises en avant sur les sites : 30 % reversés à l'officine.
- Groupements : tarif réseau pour tous les adhérents.
- Labos : mise en avant de gammes dans le catalogue des pharmacies (clairement signalée, jamais de médicament).
