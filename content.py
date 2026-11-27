"""Guides comparatifs d'Officinelle (parapharmacie et santé du quotidien).

Chaque guide : slug, title (<60 car.), h1, description (140-160 car.), date (ISO),
updated (ISO, optionnel), read (minutes), image (optionnel, /img/og/<slug>.jpg),
intro (HTML), verdict (HTML), options (liste : id, name, best_for, watch, body, pros, cons),
how_to_choose (HTML), faq [(question, réponse HTML)], sources [(titre, url)].

Liens sortants : {{lien:Clé}} ou {{lien:Clé|texte}} avec Clé dans LINKS (build.py).
RÈGLES SANTÉ (YMYL) :
- Sources officielles uniquement : ameli.fr, ansm.sante.fr, santepubliquefrance.fr,
  service-public.gouv.fr, has-sante.fr, sante.gouv.fr, vidal.fr (fiches grand public), fabricants.
- Jamais de prix, chiffres, avis, « tests » inventés ; aucun nom de personne.
- Aucun lien affilié vers un MÉDICAMENT (publicité soumise à visa ANSM). Liens affiliés
  seulement pour soins, hygiène, accessoires, dispositifs médicaux simples.
- Toujours rappeler quand consulter un médecin / appeler le 15.
Insérer les nouveaux guides EN HAUT de la liste.
"""

GUIDES = []
