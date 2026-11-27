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

GUIDES = [
{
    "slug": "quel-thermometre-choisir",
    "title": "Quel thermomètre choisir ? Rectal, auriculaire, frontal",
    "h1": "Quel thermomètre choisir pour toute la famille ?",
    "description": "Quel thermomètre choisir : électronique, auriculaire, infrarouge frontal ou temporal, gallium. Fiabilité selon l'âge, d'après l'Assurance Maladie et la HAS.",
    "date": "2026-11-27",
    "read": 7,
    "image": "/img/og/quel-thermometre-choisir.jpg",
    "intro": """<p>Fièvre de bébé, rhume de l'hiver, doute au réveil : <strong>quel thermomètre choisir</strong> pour mesurer la température de façon fiable ? Il n'existe pas un modèle idéal pour tous, mais une <strong>voie de mesure adaptée à l'âge</strong> : rectale, buccale, sous l'aisselle (axillaire), dans l'oreille (tympanique) ou sur la tempe et le front. Ce comparatif s'appuie sur les recommandations de l'Assurance Maladie et de la Haute Autorité de santé (HAS) pour vous aider à équiper la maison.</p>
<p>Rappel : on parle de fièvre quand la température du corps dépasse <strong>38 °C</strong>, au repos et dans une pièce tempérée. Les thermomètres à mercure sont interdits depuis 1999 : s'il vous en reste un, ne l'utilisez plus et demandez à votre pharmacien ou à votre mairie comment l'éliminer.</p>""",
    "verdict": """<ul>
  <li><strong>Pour toute la famille</strong>, et surtout avant 2 ans : un <strong>thermomètre électronique</strong>, idéalement à embout souple. La prise rectale est la méthode de référence chez l'enfant selon la HAS.</li>
  <li><strong>Pour un enfant de plus de 2 ans qui ne tient pas en place</strong> : un thermomètre <strong>auriculaire</strong> (infrarouge, dans l'oreille), en complément.</li>
  <li><strong>Pour un contrôle rapide sans contact</strong> : un thermomètre <strong>infrarouge temporal ou frontal</strong>, en sachant qu'il sert au dépistage et que la mesure est à confirmer en cas de doute.</li>
  <li>Les bandelettes frontales à cristaux liquides sont <strong>déconseillées</strong> par l'Assurance Maladie, faute de précision.</li>
</ul>""",
    "options": [
        {"id": "electronique", "name": "Thermomètre électronique (digital)",
         "best_for": "Toute la famille, dès la naissance (voie rectale), puis voie buccale après 5 ans",
         "watch": "Prise rectale à faire en douceur ; un thermomètre par voie de mesure",
         "body": """<p>C'est le thermomètre de base de l'armoire à pharmacie. Il affiche la température sur un petit écran en quelques secondes et s'utilise par voie <strong>rectale</strong>, <strong>buccale</strong> ou <strong>axillaire</strong> (sous le bras). Selon la HAS, chez l'enfant, la mesure de référence est celle d'un <strong>thermomètre électronique souple par voie rectale</strong> ; l'Assurance Maladie la place en premier choix jusqu'à 5 ans et la décrit comme la plus fiable avant 2 ans.</p>
<p>À partir de 5 ans et chez l'adulte, la voie buccale (sous la langue) devient le premier choix, à distance d'un repas ou d'une boisson. La voie axillaire est la moins fiable (l'aisselle n'est pas un endroit fermé) : elle sert de dépistage et se confirme en cas de doute. Un modèle à <strong>embout flexible</strong> est plus confortable pour les petits. {{lien:Amazon thermometre digital|voir des modèles}}</p>""",
         "pros": ["Méthode de référence chez l'enfant (voie rectale)", "Utilisable à tout âge, par plusieurs voies", "Simple, résultat affiché en quelques secondes"],
         "cons": ["Prise rectale parfois mal vécue ; à faire sans brusquer", "Ne pas réutiliser en bouche un thermomètre utilisé en rectal", "Voie axillaire peu précise, à confirmer en cas de doute"]},
        {"id": "auriculaire", "name": "Thermomètre auriculaire (tympanique)",
         "best_for": "Enfants de plus de 2 ans et adultes, quand il faut aller vite",
         "watch": "Déconseillé avant 2 ans ; bonne position dans l'oreille indispensable",
         "body": """<p>Ce thermomètre à <strong>infrarouge</strong> se place à l'entrée du conduit de l'oreille et mesure le rayonnement de chaleur du tympan en une seconde environ. L'Assurance Maladie le place en deuxième choix de 2 à 5 ans, puis après la voie buccale chez le grand enfant et l'adulte. La HAS le cite parmi les méthodes de dépistage possibles chez l'enfant de plus de 2 ans.</p>
<p>Sa fiabilité dépend du geste : la sonde doit « voir » le tympan. Un bouchon de cérumen, un embout sale ou une mauvaise position faussent le résultat ; c'est pour cela qu'il est déconseillé chez le nourrisson, dont le conduit est petit. Utilisez un embout propre à chaque mesure (embouts jetables ou nettoyage selon la notice du fabricant). {{lien:Amazon thermometre auriculaire|voir des modèles}}</p>""",
         "pros": ["Très rapide, pratique avec un enfant agité", "Pas de contact avec les muqueuses", "Pratique pour mesurer pendant le sommeil d'un grand enfant"],
         "cons": ["Déconseillé avant 2 ans", "Résultat faussé par le cérumen ou une mauvaise position", "Embouts à changer ou nettoyer à chaque prise"]},
        {"id": "infrarouge-frontal", "name": "Thermomètre infrarouge frontal ou temporal (avec ou sans contact)",
         "best_for": "Contrôle rapide chez l'enfant de plus de 2 ans ou l'adulte, sans le réveiller",
         "watch": "Méthode de dépistage : à confirmer par une autre voie en cas de doute",
         "body": """<p>Ces appareils à <strong>infrarouge</strong> mesurent la température sur la tempe (artère temporale) ou le front, avec ou sans contact. Ils évitent le stress de la prise rectale et donnent un résultat quasi immédiat. L'Assurance Maladie indique que la mesure <strong>temporale</strong>, bien réalisée, donne un résultat proche de la voie rectale, légèrement inférieur ; la HAS la cite comme méthode de dépistage chez l'enfant de plus de 2 ans.</p>
<p>En revanche, l'Assurance Maladie juge la prise <strong>frontale</strong> très imprécise (elle repère surtout les fièvres élevées) et ne la recommande pas chez l'enfant. Les thermomètres infrarouges ne conviennent pas quand une mesure précise est nécessaire : en cas de doute, notamment chez un bébé, vérifiez avec un thermomètre électronique. Suivez attentivement la notice (distance, zone visée, front sec et non couvert). {{lien:Amazon thermometre frontal infrarouge|voir des modèles}}</p>""",
         "pros": ["Aucun contact ou contact très bref, hygiénique", "Mesure en une seconde, pratique la nuit", "Bien accepté par les enfants"],
         "cons": ["Prise frontale jugée très imprécise par l'Assurance Maladie", "Pas adapté quand il faut une mesure précise (nourrisson)", "Sensible à la technique et aux conditions (sueur, cheveux, pièce froide)"]},
        {"id": "gallium", "name": "Thermomètre en verre sans mercure (gallium)",
         "best_for": "Ceux qui préfèrent un thermomètre sans pile, en usage buccal",
         "watch": "Verre fragile : à ne pas mordre ; lecture plus lente",
         "body": """<p>C'est l'héritier du thermomètre à mercure : un tube de verre contenant un mélange de métaux liquides (gallium, étain, indium) qui a remplacé le mercure. Selon l'Assurance Maladie, il s'utilise surtout par voie buccale (et rectale pour les modèles à gros réservoir), mais il est de moins en moins employé au profit des thermomètres électroniques.</p>
<p>Il ne nécessite ni pile ni écran, mais il est plus lent à lire et le verre peut se briser, notamment s'il est mordu : il n'est donc pas adapté aux jeunes enfants. Pensez à bien le secouer avant usage pour faire redescendre la colonne, comme l'indique la notice du fabricant. {{lien:Amazon thermometre gallium|voir des modèles}}</p>""",
         "pros": ["Sans pile ni électronique", "Sans mercure", "Robuste dans le temps s'il ne casse pas"],
         "cons": ["Verre fragile, risque de bris (à ne pas mordre)", "Lecture moins rapide et moins lisible", "Peu adapté aux jeunes enfants"]},
    ],
    "how_to_choose": """<h3>1. Partez de l'âge de la personne</h3>
<p>D'après l'Assurance Maladie :</p>
<ul>
  <li><strong>De la naissance à 2 ans</strong> : voie rectale en premier choix ; axillaire en second, avec contrôle rectal en cas de doute.</li>
  <li><strong>De 2 à 5 ans</strong> : rectale, puis tympanique (oreille), puis axillaire.</li>
  <li><strong>Après 5 ans et chez l'adulte</strong> : buccale, puis tympanique, puis axillaire.</li>
</ul>
<p>Un foyer avec un bébé a donc d'abord besoin d'un <strong>thermomètre électronique</strong>. Un modèle infrarouge peut venir en complément, pas en remplacement.</p>
<h3>2. Vérifiez qu'il s'agit d'un dispositif médical</h3>
<p>Un thermomètre médical est un dispositif médical : il doit porter le <strong>marquage CE</strong> et une notice en français. Méfiez-vous des appareils vendus comme « thermomètres » sans ces mentions, et des bandelettes frontales à cristaux liquides, déconseillées par l'Assurance Maladie.</p>
<h3>3. Les bons gestes pour une mesure fiable</h3>
<ul>
  <li>Lavez-vous les mains avant et après ; nettoyez le thermomètre à l'eau fraîche savonneuse puis rincez-le, avant et après chaque usage.</li>
  <li>Prenez la température au repos (une vingtaine de minutes) et à distance des repas.</li>
  <li>Réservez un thermomètre à la voie rectale et un autre à la voie buccale.</li>
  <li>Inutile de mesurer la température d'un enfant systématiquement s'il va bien : selon la HAS, l'objectif est son confort, pas de « normaliser » le chiffre.</li>
</ul>
<h3>4. Quand consulter ?</h3>
<p>Appelez le <strong>15</strong> (ou le 112) en cas de fièvre chez un bébé de <strong>moins de 3 mois</strong>, de difficulté à respirer, de somnolence ou de réaction anormale, de teint très pâle ou bleuté, de cris faibles, de raideur de la nuque ou de taches sur la peau. Consultez un médecin si la fièvre dure plus de deux à trois jours, est mal supportée ou si l'état de votre enfant vous inquiète : votre ressenti de parent compte. Pour les gestes du quotidien, voir notre rayon <a href="/rayon/fievre-thermometre/">fièvre : bien la mesurer et réagir</a> et, pour un rhume chez le tout-petit, <a href="/journal/laver-le-nez-de-bebe.html">comment laver le nez de bébé</a>.</p>""",
    "faq": [
        ("Quel est le thermomètre le plus fiable pour un bébé ?", "<p>Le thermomètre électronique par voie rectale. L'Assurance Maladie la considère comme la méthode la plus fiable avant 2 ans, et la HAS comme la méthode de référence chez l'enfant. Un embout souple rend la prise plus confortable.</p>"),
        ("Les thermomètres frontaux sont-ils fiables ?", "<p>L'Assurance Maladie juge la prise frontale très imprécise et ne la recommande pas chez l'enfant ; la mesure temporale (sur la tempe), bien réalisée, est plus proche de la mesure rectale. Ces appareils servent au dépistage : en cas de doute, confirmez avec un thermomètre électronique.</p>"),
        ("À partir de quel âge utiliser un thermomètre auriculaire ?", "<p>À partir de 2 ans. Avant, le conduit de l'oreille est petit et la sonde se positionne mal, ce qui fausse la mesure.</p>"),
        ("Que faire de mon vieux thermomètre à mercure ?", "<p>Ne l'utilisez plus : le mercure est interdit dans les thermomètres médicaux depuis 1999 et il est toxique s'il se casse. Demandez à votre pharmacien ou à votre mairie comment l'éliminer.</p>"),
        ("À partir de combien de degrés parle-t-on de fièvre ?", "<p>Au-delà de 38 °C, mesurés au repos et dans une pièce tempérée. Chez un bébé de moins de 3 mois, toute fièvre doit faire consulter rapidement ; en cas de signe inquiétant, appelez le 15.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : comment bien prendre la température ?", "https://www.ameli.fr/assure/sante/bons-gestes/soins/prendre-temperature"),
        ("Assurance Maladie : comprendre et gérer la fièvre chez l'enfant", "https://www.ameli.fr/assure/sante/themes/fievre-enfant/comprendre-gerer-fievre-enfant"),
        ("HAS : prise en charge de la fièvre chez l'enfant (fiche mémo)", "https://www.has-sante.fr/upload/docs/application/pdf/2016-10/fiche_memo_-_prise_en_charge_de_la_fievre_chez_lenfant.pdf"),
        ("Santé publique France : les risques liés aux thermomètres médicaux à mercure", "https://www.santepubliquefrance.fr/docs/les-risques-lies-a-l-utilisation-des-thermometres-medicaux-a-mercure"),
    ],
},
]
