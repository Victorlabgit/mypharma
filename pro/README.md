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
vert / orange / rouge / urgence (15-112).

### Médicaments (règle appliquée automatiquement)
- `"ordonnance": true` sur un produit : **jamais affiché**, nulle part (vente en ligne interdite).
- `"medicament": true` (sans ordonnance) : affiché avec le badge « Médicament ».
  - **Borne** : s'ajoute à la liste, délivré au comptoir après conseil du pharmacien.
  - **Site** : réservable seulement si `"vente_medicaments_en_ligne": true` dans la configuration, c'est-à-dire si le site
    de l'officine est autorisé par l'ARS (art. L.5125-33 et suivants du CSP). Sinon : « À demander au comptoir ».
- `"type": "parapharmacie"` : **aucun médicament** affiché (monopole officinal, même sans ordonnance).
- Publicité labos pour un médicament : seulement s'il est non remboursé et avec un visa GP de l'ANSM.
- Exemple de configuration parapharmacie : `pharmacies/demo-para.json`.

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
- Site : 69 €/mois (59 € avec engagement d'un an).
- Borne : 99 €/mois de logiciel.
- Pack site + borne : 149 €/mois.
- Borne totem 22" vendue 3 000 € HT, livrée et installée (coût ≈ 2 330 €), payée à la commande.
- Publicité des laboratoires sur les bornes et mises en avant sur les sites : 30 % reversés à l'officine.
- Groupements : tarif réseau pour tous les adhérents.
- Labos : mise en avant de gammes dans le catalogue des pharmacies (clairement signalée ; pour un médicament sans ordonnance non remboursé, uniquement avec le visa GP de l’ANSM).
