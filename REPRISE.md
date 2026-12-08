# My Pharma IA — fichier de reprise (état au 30/11/2026 ; tâches et TikTok mis à jour le 08/12 — l'état à jour est dans mon-qg/ops)

> À la racine du dépôt (pas dans `docs/`, qui est publié tel quel sur mypharmaia.com).

## Objectif
Site français de santé du quotidien https://mypharmaia.com : une « pharmacienne virtuelle » (IA) répond aux petits maux et dit quand consulter, + Journal, guides comparatifs et « rayon conseil » de parapharmacie avec liens affiliés. Revenus : affiliation (Amazon, Awin). Tout est automatisé ; Victor ne fait que ce qui exige une personne.

## Règles (Victor)
- Réponses courtes, en français. Un seul message par jour : le récap de 22 h 31.
- Anonymat : aucun nom de personne, tout au nom de la marque.
- Victor fait lui-même : mots de passe, codes, CAPTCHA, acceptation de conditions (y compris la case des candidatures Awin), coordonnées bancaires, 2FA, créations de comptes avec vérification.
- Croissance propre : pas de follow/like/DM en masse, pas d'achat d'engagement, pas d'e-mails à des non-inscrits.
- Contenu : sources officielles uniquement, jamais de prix, chiffres, avis ou tests inventés ; pas de faux clients ni faux témoignages.
- Santé : JAMAIS de lien affilié vers un médicament (visa ANSM) ; pas de posologie ; pharmacienne sans prénom, jamais « Dr » (« Léa » est abandonné) ; 15 / 112 en cas d'urgence. Pseudoéphédrine sur ordonnance depuis le 11/12/2024. Compléments : aucune allégation santé.
- Affiliation : mention « Contient des liens affiliés · Disclosure » + /liens-affilies.html ; liens rel="sponsored nofollow noopener".
- Navigateur intégré (outils mcp__remote-devices__Claude_Browser__, ouvrir avec preview_start ; max ~9 onglets ; preview_start réutilise l'onglet actif → utiliser tabs_create + navigate pour un nouvel onglet). Il contient aussi Ateliers W, The Tool Sommelier, jefaismesheures : n'agir qu'au nom de My Pharma IA. Une seule session Brevo et une seule session Awin à la fois.

## Technique
- Repo Victorlabgit/mypharma, GitHub Pages (main, /docs). `python3 build.py` → docs/, puis supprimer __pycache__. Ne jamais supprimer docs/google*.html, docs/CNAME, docs/.nojekyll.
- build.py : AMAZON_TAG "mypharmaia-21" ; AWIN_ID "3169293" ; EMAIL contact@mypharmaia.com (Forward Email → boîte perso de Victor, souvent en spam) ; UMAMI_ID vide ; NEWSLETTER_BREVO_URL (formulaire Brevo, double opt-in, redirection /?subscribed=1) ; NEWSLETTER_NAME « La Lettre de My Pharma IA ».
- Liens : LINKS (build.py), {{lien:Clé}} ; entrées Awin {"awin": id, "url": ..., "marchand": ...}.
- Worker IA Cloudflare « mypharma » (Mistral Small 3.1).
- Domaine chez IONOS ; DNS : GitHub Pages, Forward Email, Brevo (brevo-code, DKIM brevo1/brevo2, _dmarc p=none).
- Adresse postale (pied d'e-mails) : 257 Rue du Faubourg Saint-Honoré, 75008 Paris.
- Dossier social/ : visuels réseaux (profil, couvertures, posts programmés).
- boutique.py (30/11) : bannières pub affiliées (PROMOS, avec dates de début/fin ; bandeau du haut sur toutes les pages, affiche dans l'officine, carrousels accueil/rayon/guides/journal/articles) et boutique /rayon/ (141 produits = catalogue.py + EXTRA, filtres par univers + recherche ; docs/js/boutique.js). Jamais de médicament, ni de prix/remise inventés ; une opération commerciale (Black Friday, soldes) seulement si vérifiée chez le marchand, avec dates.

## Comptes (aucun secret ici)
- Brevo dédié : contact@mypharmaia.com (gratuit 300 e-mails/j) ; liste « My Pharma IA — La Lettre » (#3), 1 contact de test seulement ; modèles « La Lettre — confirmation » et « La Lettre — bienvenue ».
- Amazon Partenaires : approuvé, tag mypharmaia-21, profil fiscal validé.
- Awin éditeur My Pharma IA 3169293 (connexion avec l'adresse Gmail perso de Victor, utilisateur distinct d'Ateliers W). Reconnecté le 29/11.
- Meta : page Facebook + Instagram @mypharmaia liés (Business Suite, portefeuille « My Pharma IA ») ; lien mypharmaia.com sur le profil Instagram.
- TikTok : ancien compte @roasting_chicken (vide, 20 abonnés) à transformer en @mypharmaia (nom libre au 29/11). Connecté par QR code le 29/11 dans le navigateur intégré (@irlheat.clips déconnecté à la demande de Victor).
- Drive : comptes rendus dans « My Pharma IA — journal des tâches » (id 1J3O9mYf-Ob1PjQTEylfuTk1FeAzoJve5), titres « <date heure> — <tâche> ».

## Affiliation Awin — 24 candidatures « En attente »
- 28/11 : Cocooncenter 18526, Redcare 13276, DocMorris 16148, Flaconi 87361.
- 29/11 : Filorga 76312, Paula's Choice 114814, The Ordinary 75718, Medik8 125440, Niod 75700, Typology 20156, IOMA 26447, Ecco Verde 44477, Nocibé 122702, Sephora 6964, Lookfantastic 7496, Biolane 27764, Momcozy 82543, Peau Douce 37962, Nature & Découvertes 20473, Emma 19336, Vision Direct 15468, Optical Center 13327, iHerb 76734, Myvitamins 21040.
- Exclus volontairement : DoktorABC, CBD, minceur, NMN, lentilles de couleur. Easyparapharmacie 13174 fermé.
- TradeTracker (Newpharma) : inscription bloquée à l'étape 4 (SMS jamais reçu) → Victor appelle le bureau de Lille (03 66 72 23 96).

## Tâches programmées
Depuis le 02/12/2026, tout est piloté par le QG : dépôt Victorlabgit/mon-qg, dossier ops/ (regles.md, planning.md, marques/my-pharma-ia.md, a-faire-pc.md). Les anciennes tâches My Pharma IA sont désactivées (pas supprimées). Contenu du jour → tâche « Matin » ; commentaires → « Suivi » ; affiliations, prospection Pro, LinkedIn Pro, rapport hebdo, indexations → « Séance PC » (lun et jeu).

## Reste à faire
- Bannières : dès qu'un programme Awin est validé, ajouter sa bannière dans PROMOS (lien = clé Awin de LINKS) — consigne ajoutée à la tâche Affiliations.
- TikTok : ABANDONNÉ pour My Pharma IA (l'ancien compte est devenu « Face à Face », voir mon-qg ops/marques/autres.md). Ancienne note : Victor doit résoudre le puzzle CAPTCHA et cliquer « J'ai compris » (nouvelles conditions) sur tiktok.com. Ensuite Claude : renommer @roasting_chicken → @mypharmaia, nom « My Pharma IA », photo = logo, bio « Votre pharmacienne virtuelle (IA) », créer et programmer 3 vidéos/semaine (15–25 s, 9:16 : situation type → 3 bons réflexes sourcés → quand consulter → « Posez votre question sur mypharmaia.com » ; label « contenu généré par IA » activé ; pas de faux clients), puis ajouter TikTok My Pharma IA à la tâche « Réseaux sociaux — production hebdo » (+ PLAYBOOK de mon-qg).
- Victor : appeler TradeTracker ; être connecté au Brevo My Pharma IA avant chaque mercredi matin ; créer le compte Umami gratuit ; saisir ses coordonnées bancaires sur Awin à la 1re validation.
- Claude : Umami (après création du compte, mettre UMAMI_ID) ; optionnel : bannière LinkedIn, Bing Webmaster Tools, sources officielles des 7 rayons beauté, marques de pharmacie dans le rayon Open Beauty Facts.

## Problèmes connus
- Awin se déconnecte du navigateur intégré (constaté le 28/11) → la tâche Affiliations le signale.
- Business Suite peut s'ouvrir sur un autre portefeuille (« J'aime Magazine ») : toujours vérifier qu'on est sur My Pharma IA.
- TikTok web n'accepte qu'un compte à la fois ; @irlheat.clips n'est plus connecté dans le navigateur intégré.
- Newsletter : 0 abonné réel pour l'instant (la campagne du mercredi ne part pas).
- E-mails de contact@ souvent en spam chez Victor.
