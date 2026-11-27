"""Journal d'Officinelle : réponses claires aux questions santé du quotidien.

Chaque article : slug, title (<60 car.), h1, description (140-160 car.), date (ISO, Europe/Paris),
category (Rhume & ORL, Peau, Bébé & enfant, Soleil & été, Trousse & premiers soins,
Sommeil & bien-être, Bon usage), read (minutes), guide (slug de content.py ou None), image (optionnel),
answer (HTML : réponse directe en 2-3 phrases), body (HTML : 4-6 <h2>, dont un « Quand consulter »),
faq [(q, réponse HTML)], sources [(titre, url)] — sources officielles uniquement.

Liens sortants : {{lien:Clé}} ou {{lien:Clé|texte}} (Clé dans LINKS de build.py).
Liens internes : <a href="/guides/<slug>.html"> et <a href="/journal/<slug>.html">.
Règles : 600 à 1 100 mots, aucun nom de personne, jamais de prix / chiffres / avis inventés,
aucun lien affilié vers un médicament, pas de posologie : renvoyer à la notice et au pharmacien.
Insérer les nouveaux articles EN HAUT de la liste.
"""

POSTS = []
