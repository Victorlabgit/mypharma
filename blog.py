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

POSTS = [
{
    "slug": "laver-le-nez-de-bebe",
    "title": "Laver le nez de bébé : les bons gestes, pas à pas",
    "h1": "Comment laver le nez de bébé sans risque ?",
    "description": "Laver le nez de bébé : position sur le côté, dosettes de sérum physiologique, quand le faire, mouche-bébé et signes qui doivent faire consulter vite.",
    "date": "2026-11-27",
    "category": "Bébé & enfant",
    "read": 5,
    "guide": None,
    "image": "/img/og/laver-le-nez-de-bebe.jpg",
    "answer": """<p>Pour laver le nez de bébé, allongez-le <strong>sur le côté, la tête bien tournée sur le côté</strong>, puis videz doucement une dosette de sérum physiologique dans la narine du haut : le liquide ressort par l'autre narine avec les sécrétions. Faites-le de préférence avant les repas et avant le coucher. Fièvre avant 3 mois, gêne pour respirer ou refus de boire : consultez sans attendre.</p>""",
    "body": """
<p>Un nourrisson ne sait pas se moucher et respire surtout par le nez : quand il est enrhumé, il dort et boit moins bien. Savoir <strong>laver le nez de bébé</strong> correctement est donc le premier geste utile en hiver, saison des rhumes et de la bronchiolite. Selon l'Assurance Maladie, le lavage de nez et le mouchage sont « indispensables et suffisants » dans la rhinopharyngite de l'enfant.</p>

<h2>Pourquoi laver le nez d'un nourrisson ?</h2>
<p>Le lavage dégage les sécrétions qui encombrent le nez. Indolore mais souvent désagréable, il accompagne le rhume, l'otite ou la bronchiolite : un nez dégagé aide bébé à téter et à dormir. Un écoulement qui devient épais, jaune ou vert fait partie de l'évolution naturelle d'un rhume et ne signifie pas forcément une surinfection.</p>

<h2>Le matériel : dosettes de sérum physiologique</h2>
<ul>
  <li>Lavez-vous les mains avant et après le soin.</li>
  <li>Utilisez des {{lien:Amazon serum physiologique|dosettes de sérum physiologique à usage unique}} : une dosette par lavage, puis on la jette.</li>
  <li>N'utilisez pas d'eau du robinet ni d'eau minérale : elles ne sont pas assez salées et peuvent contenir des germes.</li>
  <li>Gardez des {{lien:Amazon mouchoirs doux|mouchoirs jetables}} à portée de main pour essuyer.</li>
</ul>
<p>Après 6 mois, un spray à base de solution saline, par exemple un {{lien:Amazon spray eau de mer|spray d'eau de mer}}, peut aussi convenir : sans pression trop forte, en nettoyant l'embout à l'eau chaude, avec un flacon réservé à l'enfant. Lisez toujours la notice du produit (âge minimal, mode d'emploi) et demandez conseil à votre pharmacien en cas de doute.</p>

<h2>Laver le nez de bébé pas à pas (moins de 6 mois)</h2>
<ol>
  <li><strong>Allongez bébé sur le côté</strong> (ou éventuellement sur le ventre) et maintenez sa tête tournée sur le côté. C'est le point le plus important pour éviter une fausse route. Faites-vous aider si besoin, ou enveloppez-le dans une serviette s'il s'agite.</li>
  <li>Placez doucement l'embout de la dosette à l'entrée de la <strong>narine du haut</strong>.</li>
  <li>Appuyez sur la dosette : le sérum entre dans la narine et ressort souvent par l'autre, avec les sécrétions.</li>
  <li>Attendez que bébé ait bien avalé et que les sécrétions se soient écoulées.</li>
  <li>Essuyez son nez avec un mouchoir jetable.</li>
</ol>
<p>Si le nez reste encombré, recommencez de l'autre côté avec une nouvelle dosette : bébé couché sur l'autre côté, tête tournée dans l'autre sens. Si une narine est déjà bien dégagée, inutile d'insister ; changez simplement de côté au lavage suivant. Procédez sans précipitation et avec douceur.</p>
<p><strong>Quand ?</strong> De préférence avant les repas (pour limiter les vomissements) et juste avant le coucher. Pour savoir combien de fois par jour, demandez à votre médecin, pédiatre ou pharmacien.</p>

<h2>Après 6 mois, et chez l'enfant qui sait se moucher</h2>
<p>Après 6 mois, les gestes sont les mêmes, mais l'enfant peut être couché ou tenu assis, dos contre vous, la tête toujours tournée sur le côté. Astuce de l'Assurance Maladie s'il bouge beaucoup : asseyez-vous sur un lit, jambes allongées, placez l'enfant entre vos jambes, tête au niveau de vos cuisses et bras glissés sous vos cuisses.</p>
<p>Un enfant qui sait se moucher se lave le nez assis, la tête penchée sur le côté : on introduit le produit dans la narine du haut, puis il souffle fort. On recommence de l'autre côté.</p>

<h2>Et le mouche-bébé ?</h2>
<p>L'Assurance Maladie indique que le lavage de nez est <strong>préférable</strong> au mouche-bébé, qui débouche moins bien le nez et peut irriter s'il est utilisé trop souvent. Un {{lien:Amazon mouche bebe|mouche-bébé}} peut servir ponctuellement à retirer des sécrétions à l'entrée des narines, mais il ne remplace pas le lavage.</p>
<p>Ce qu'il ne faut pas faire : donner de soi-même des décongestionnants « vasoconstricteurs » (contre-indiqués chez l'enfant de moins de 15 ans selon l'Assurance Maladie) ou des sirops contre la toux avant 2 ans. Pour tout médicament, demandez l'avis d'un médecin ou d'un pharmacien.</p>

<h2>Quand consulter ?</h2>
<p>Le rhume de l'enfant guérit en général seul en moins de dix jours. Consultez <strong>en urgence</strong> (appelez le 15, ou le 112) si votre enfant :</p>
<ul>
  <li>a moins de 3 mois et de la fièvre, ou 40 °C et plus quel que soit son âge ;</li>
  <li>a du mal à respirer : respiration rapide, ailes du nez qui battent, creux entre les côtes ou sous le thorax, pauses respiratoires, lèvres bleues ;</li>
  <li>refuse totalement de boire ou de téter, ou boit moins de la moitié de ses biberons ;</li>
  <li>est somnolent, mou, réagit peu, pleure faiblement, est très pâle ou a des taches violacées sur la peau ;</li>
  <li>vomit beaucoup ou a des diarrhées importantes (risque de déshydratation).</li>
</ul>
<p>Prenez rendez-vous avec le médecin si la fièvre dure plus de trois jours ou apparaît après quelques jours, si le nez reste bouché ou la toux persiste au-delà de dix jours, en cas de douleur ou d'écoulement d'oreille, d'yeux qui collent, ou si son comportement vous inquiète. Un bébé de moins de 3 mois, né prématuré ou fragile doit être vu rapidement dès qu'il tousse ou respire moins bien. Pour la fièvre, voir aussi <a href="/rayon/fievre-thermometre/">bien mesurer la fièvre</a>.</p>
<p>Une question sur le rhume de votre enfant ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, ou parcourez le rayon <a href="/rayon/nez-bouche-rhume/">nez bouché et rhume</a>.</p>
""",
    "faq": [
        ("Combien de fois par jour laver le nez de bébé ?", "<p>L'Assurance Maladie conseille de le faire avant les repas et avant le coucher, sans fixer de nombre précis : demandez à votre médecin, pédiatre ou pharmacien selon l'âge et l'encombrement de votre enfant.</p>"),
        ("Peut-on laver le nez de bébé allongé sur le dos ?", "<p>Non : pour le lavage, bébé doit être couché sur le côté (ou sur le ventre), la tête tournée sur le côté, afin d'éviter une fausse route. Pour dormir, en revanche, un bébé se couche toujours sur le dos.</p>"),
        ("Sérum physiologique ou eau de mer ?", "<p>Avant 6 mois, l'Assurance Maladie décrit le lavage avec des dosettes de sérum physiologique à usage unique. Après 6 mois, un spray de solution saline (eau de mer par exemple) adapté à l'âge peut aussi convenir. Vérifiez l'âge indiqué sur la notice.</p>"),
        ("Le mouche-bébé est-il dangereux ?", "<p>Il n'est pas dangereux, mais il débouche moins bien le nez que le lavage et peut irriter s'il est utilisé trop souvent. Le lavage reste le geste de référence.</p>"),
        ("Le lavage de nez soigne-t-il la bronchiolite ?", "<p>Il ne la guérit pas, mais il fait partie des soins conseillés pour soulager bébé, avec l'hydratation, des repas fractionnés et une chambre aérée. Toute gêne respiratoire doit faire consulter.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : comment pratiquer un lavage de nez chez un enfant ?", "https://www.ameli.fr/assure/sante/bons-gestes/soins/pratiquer-lavage-nez-enfant"),
        ("Assurance Maladie : rhinopharyngite de l'enfant, que faire et quand consulter ?", "https://www.ameli.fr/assure/sante/themes/rhinopharyngite-enfant/que-faire-cas-faut-consulter"),
        ("Santé.fr : bronchiolite du bébé, symptômes et traitement", "https://www.sante.fr/bronchiolite-du-bebe-symptomes-et-traitement"),
    ],
},
]
