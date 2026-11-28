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
    "slug": "mains-seches-crevassees",
    "title": "Mains sèches et crevassées : que faire en hiver ?",
    "h1": "Mains sèches et crevassées : comment les soulager ?",
    "description": "Mains sèches et crevassées en hiver : savon surgras, eau tiède, gants doublés, crème pour les mains à remettre souvent, et quand consulter un médecin.",
    "date": "2026-11-28",
    "category": "Peau",
    "read": 5,
    "guide": None,
    "image": "/img/og/mains-seches-crevassees.jpg",
    "answer": """<p>Pour soulager des mains sèches et crevassées, lavez-les à l'<strong>eau tiède</strong> avec un savon doux ou surgras, séchez-les bien, puis appliquez une <strong>crème pour les mains</strong> après chaque lavage et le soir. Protégez-les avec des gants contre le froid et les produits ménagers. Rougeurs qui démangent, petites cloques, crevasses qui saignent ou s'infectent, ou absence d'amélioration malgré les soins : consultez un médecin.</p>""",
    "body": """
<p>Froid, vent, chauffage, lavages répétés pendant la saison des virus : en hiver, beaucoup de personnes ont les <strong>mains sèches et crevassées</strong>. La peau tiraille, rougit, se fendille sur les doigts et les articulations, parfois jusqu'à saigner. Santé.fr rappelle que la sécheresse de la peau (xérose) se prévient et se soulage le plus souvent par des gestes d'hygiène et des soins adaptés. Voici lesquels, et les signes qui doivent faire consulter.</p>

<h2>Pourquoi les mains se dessèchent-elles en hiver ?</h2>
<p>La peau est protégée par un film gras naturel. Selon Santé.fr, plusieurs facteurs l'abîment : l'<strong>air sec et froid</strong> (dehors comme dans une pièce chauffée), une eau très calcaire, une hygiène trop intensive avec de l'eau chaude et des savons qui décapent, et la manipulation fréquente de <strong>produits ménagers</strong>. L'âge joue aussi : la peau produit moins de sébum avec les années. Certaines maladies (eczéma, psoriasis, troubles de la thyroïde, diabète) ou certains médicaments peuvent également dessécher la peau.</p>
<p>Quand la peau sèche n'est pas soignée, elle se craquelle : on parle de gerçures, puis de crevasses quand les fissures deviennent profondes et douloureuses.</p>

<h2>Se laver les mains sans les abîmer</h2>
<p>Pas question d'arrêter de se laver les mains, geste essentiel contre les rhumes et la gastro. Il s'agit de le faire en douceur :</p>
<ul>
  <li><strong>Eau tiède</strong> plutôt que chaude, qui agresse davantage la peau.</li>
  <li><strong>Savon doux ou surgras</strong>, ou une {{lien:Amazon huile lavante surgras|huile lavante surgras}} : Santé.fr conseille les produits contenant des substances graissantes. Votre pharmacien peut vous orienter.</li>
  <li><strong>Rincez bien</strong> puis séchez soigneusement, sans frotter, en insistant entre les doigts.</li>
  <li>Évitez les cosmétiques contenant de l'alcool sur une peau déjà sèche.</li>
</ul>

<h2>Hydrater : le geste qui change tout</h2>
<p>Le soin de base de la peau sèche, c'est l'hydratation. Appliquez une {{lien:Amazon creme mains reparatrice|crème réparatrice pour les mains}} <strong>après chaque lavage</strong>, en massant bien les doigts, le dos des mains et le pourtour des ongles. Santé.fr précise que les produits pénètrent plus facilement sur une peau encore légèrement humide.</p>
<p>Le soir, une couche plus généreuse laissée toute la nuit aide la peau à se réparer. Pour les zones très sèches du corps, une {{lien:Amazon creme emolliente peau seche|crème émolliente}} adaptée à toute la famille peut aussi servir. Lisez la notice du produit et demandez conseil à votre pharmacien si votre peau est très réactive : un produit parfumé peut irriter une peau abîmée.</p>

<h2>Protéger ses mains du froid et des produits ménagers</h2>
<ul>
  <li><strong>Dehors</strong> : des gants chauds dès que les températures baissent.</li>
  <li><strong>Vaisselle et ménage</strong> : Santé.fr recommande des {{lien:Amazon gants menage doublure coton|gants plastique doublés de coton}} à l'intérieur. Le plastique arrête les produits, le coton absorbe la transpiration.</li>
  <li><strong>À la maison</strong> : un air moins sec limite le dessèchement ; un {{lien:Amazon humidificateur air chambre|humidificateur}} ou des récipients d'eau près des radiateurs peuvent aider.</li>
  <li><strong>Au quotidien</strong> : buvez suffisamment, privilégiez une alimentation riche en acides gras essentiels (poissons gras, huiles de colza ou de noix) et, si vous fumez, l'arrêt du tabac est aussi bénéfique pour la peau.</li>
</ul>
<p>Vos pieds souffrent aussi ? Consultez le rayon <a href="/rayon/pieds-secs-crevasses-mains/">pieds secs, crevasses et mains abîmées</a> ou le rayon <a href="/rayon/peau-seche-demangeaisons/">peau sèche et démangeaisons</a>.</p>

<h2>Peau sèche ou eczéma des mains ?</h2>
<p>Des mains qui rougissent, démangent beaucoup ou se couvrent de petites cloques ne sont pas forcément « juste sèches ». L'Assurance Maladie décrit l'<strong>eczéma de contact</strong> comme une réaction allergique : des plaques rouges et sèches très démangeantes, des petites vésicules qui suintent puis forment des croûtes, apparaissant un à deux jours après le contact avec une substance (nickel, parfum, teinture, antiseptique, caoutchouc…). Sur les paumes, les démangeaisons sont souvent intenses.</p>
<p>Il existe aussi une simple <strong>irritation</strong>, qui survient peu après le contact avec un produit (détergent, solvant) et donne plutôt une sensation de brûlure. Lorsque le contact se répète, notamment au travail (ménage, coiffure, soins, bâtiment, restauration), la peau des mains peut devenir épaisse, craquelée et très fissurée. Seul un médecin peut faire la différence et, si besoin, rechercher la cause.</p>

<h2>Quand consulter ?</h2>
<p>Consultez votre médecin si :</p>
<ul>
  <li>la sécheresse s'accompagne de <strong>rougeurs</strong>, d'une éruption ou de <strong>petites cloques</strong> ;</li>
  <li>les crèmes hydratantes <strong>ne soulagent pas</strong> après quelques jours de soins réguliers ;</li>
  <li>les démangeaisons vous <strong>réveillent la nuit</strong> ;</li>
  <li>les crevasses sont profondes, saignent, ou montrent des signes d'<strong>infection</strong> (rougeur qui s'étend, chaleur, pus, croûtes jaunâtres, fièvre) ;</li>
  <li>les lésions apparaissent au travail et s'améliorent pendant les congés : parlez-en aussi au médecin du travail.</li>
</ul>
<p>Le médecin peut rechercher un eczéma, une infection ou une autre maladie, conseiller des soins adaptés et, si nécessaire, prescrire un traitement local. N'utilisez pas de crème médicamenteuse de vous-même sans avis médical ou pharmaceutique. En cas d'urgence (forte fièvre, malaise, gonflement important), appelez le <strong>15</strong> ou le <strong>112</strong>.</p>
<p>Une autre question sur votre peau en hiver ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>. Et si les rhumes s'enchaînent à la maison, voyez aussi <a href="/journal/laver-le-nez-de-bebe.html">comment laver le nez de bébé</a>.</p>
""",
    "faq": [
        ("Quelle crème choisir pour des mains sèches et crevassées ?", "<p>Une crème pour les mains réparatrice ou émolliente, de préférence sans parfum si votre peau est sensible. L'essentiel est d'en appliquer souvent, après chaque lavage et le soir. Votre pharmacien peut vous aider à choisir selon l'état de votre peau.</p>"),
        ("Faut-il moins se laver les mains quand elles sont sèches ?", "<p>Non : le lavage des mains reste important, surtout en hiver. Utilisez de l'eau tiède et un savon doux ou surgras, séchez bien, puis hydratez aussitôt.</p>"),
        ("Pourquoi mes mains saignent-elles au niveau des doigts ?", "<p>Une peau très sèche finit par se fissurer, surtout sur les articulations et le bout des doigts : ce sont des crevasses. Si elles sont profondes, douloureuses ou s'infectent, ou si elles ne s'améliorent pas malgré les soins, consultez un médecin.</p>"),
        ("Comment savoir si c'est de l'eczéma ?", "<p>Des plaques rouges qui démangent fortement, de petites cloques qui suintent ou des lésions qui reviennent après le contact avec un produit doivent faire penser à un eczéma. Seul un médecin peut le confirmer et en rechercher la cause.</p>"),
    ],
    "sources": [
        ("Santé.fr : sécheresse de la peau et des ongles", "https://www.sante.fr/secheresse-de-la-peau-et-des-ongles-0"),
        ("Assurance Maladie : comprendre l'eczéma de contact", "https://www.ameli.fr/assure/sante/themes/eczema-contact/reconnaitre-eczema-contact"),
        ("Assurance Maladie : consultation et traitement en cas d'eczéma de contact", "https://www.ameli.fr/assure/sante/themes/eczema-contact/consultation-traitement"),
    ],
},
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
