# My Pharma IA — Pro (offre pharmacies)

Version B2B de la pharmacienne virtuelle, **séparée du site grand public** : rien dans `docs/`,
`build.py`, `catalogue.py`, etc. n'a été modifié. Ce dossier n'est pas publié par GitHub Pages
(qui ne sert que `docs/`).

## Ce que la pharmacie obtient
| | Widget site web | Borne en officine |
|---|---|---|
| Installation | 1 ligne `<script>` sur le site de la pharmacie | Tablette / écran tactile en mode kiosque, ouvre une URL |
| Produits proposés | **Le catalogue de la pharmacie** (pas Amazon, pas d'affiliation) | Idem + **emplacement en rayon** (« Rayon B · Dermo ») |
| Action client | « Réserver » → prénom + téléphone → la pharmacie rappelle | « Ajouter à ma liste » → code comptoir `MP-1234` |
| Confidentialité | La question de santé n'est jamais transmise avec la réservation | Rien n'est enregistré, remise à zéro après 90 s d'inactivité |

Même IA et mêmes règles que le site : IA sans prénom, jamais présentée comme pharmacienne, niveaux
vert / orange / rouge / urgence (15-112), parapharmacie uniquement (`"medicament": true` dans le
catalogue = produit ignoré).

## Fichiers
- `mypharma-pro.js` : tout le produit, un seul fichier, Shadow DOM (aucun conflit avec le CSS du site hôte).
- `pharmacies/<id>.json` : une pharmacie = un fichier (nom, couleur, logo, téléphone, suggestions, catalogue, réservation, réglages borne).
- `demo/site-pharmacie.html` : faux site de pharmacie avec le widget (pour les rendez-vous commerciaux).
- `demo/borne.html` : la borne plein écran.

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
   `<script src="https://pro.mypharmaia.com/mypharma-pro.js" data-config="https://pro.mypharmaia.com/pharmacies/<id>.json" defer></script>`
3. Borne : ouvrir `…/borne.html?…` (ou une page identique à `demo/borne.html` avec `data-config` de la pharmacie) en mode kiosque.
4. Réservations : `reservation.webhook` (URL qui reçoit `{pharmacie, prenom, telephone, produits[]}` en JSON) ou, à défaut, `reservation.email` (ouvre un e-mail pré-rempli).

## À faire avant la mise en production (hors de ce dossier)
- **Hébergement** : publier ce dossier sur un sous-domaine (ex. `pro.mypharmaia.com`, Cloudflare Pages ou un 2e dépôt GitHub Pages). Le site grand public reste intact.
- **Worker IA** : autoriser (CORS) les domaines des pharmacies clientes, ajouter une clé par pharmacie et une limite d'appels, et lire le champ `pharmacie` envoyé par le widget (facturation, statistiques). Le Worker n'est pas dans ce dépôt.
- **Webhook réservations** : petit endpoint (Worker) qui transmet à la pharmacie par e-mail/SMS (Brevo).
- **Juridique** : contrat de sous-traitance RGPD avec chaque pharmacie (prénom + téléphone), mentions sur le site de la pharmacie, vérifier la conformité au code de déontologie des pharmaciens (communication) avec l'Ordre.
- **Borne matérielle** : proposer « borne à la demande » (tablette + support fournis, ou la pharmacie utilise son propre écran) pour éviter de gérer du stock au début.

## Pistes de prix (à valider sur le terrain)
- Widget : abonnement mensuel par pharmacie.
- Borne : abonnement plus élevé + matériel en location ou fourni par la pharmacie.
- Groupements : tarif réseau pour tous les adhérents.
- Labos : mise en avant de gammes dans le catalogue des pharmacies (clairement signalée, jamais de médicament).
