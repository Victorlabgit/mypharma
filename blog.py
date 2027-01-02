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
    "slug": "bronchiolite-nourrisson-que-faire",
    "title": "Bronchiolite du nourrisson : que faire et quand consulter ?",
    "h1": "Bronchiolite du nourrisson : que faire, et quand consulter ?",
    "description": "Bronchiolite du nourrisson : les signes, les bons gestes à la maison, les médicaments à éviter, la prévention et quand consulter ou appeler le 15 ou le 112.",
    "date": "2027-01-02",
    "category": "Bébé & enfant",
    "read": 6,
    "guide": "eau-de-mer-serum-physiologique-lavage-nasal",
    "image": "/img/og/bronchiolite-nourrisson-que-faire.jpg",
    "answer": """<p>La bronchiolite est une infection virale très fréquente avant 2 ans, qui guérit le plus souvent seule en quelques jours. À la maison, lavez le nez de votre bébé avant les repas, proposez-lui souvent à boire en petites quantités, couchez-le sur le dos et ne lui donnez ni sirop contre la toux ni fluidifiant bronchique. Appelez le 15 ou le 112 s'il a moins de 2 mois, s'il respire avec difficulté, s'il boit moins de la moitié de ses biberons ou s'il paraît mou.</p>""",
    "body": """
<p>Votre bébé est enrhumé, tousse et respire plus vite que d'habitude ? En hiver, il peut s'agir d'une <strong>bronchiolite du nourrisson</strong>, une infection des plus petites bronches due le plus souvent au virus respiratoire syncytial (VRS). Selon l'Agence régionale de santé (ARS) d'Île-de-France, elle touche chaque année près de 30 % des enfants de moins de 2 ans. Voici les bons gestes et quand consulter, d'après l'Assurance Maladie, Santé.fr, le service public d'information en santé, et le ministère de la Santé (pages lues le 2 janvier 2027).</p>

<h2>Bronchiolite : comment la reconnaître ?</h2>
<p>Selon Santé.fr, elle commence comme un <strong>simple rhume</strong> : légère fièvre, nez qui coule, toux sèche. Le nourrisson présente ensuite une <strong>gêne respiratoire</strong> : respiration rapide, parfois entrecoupée de pauses, surtout pendant les repas. Il est agité, repousse ses biberons, et l'on entend parfois des sifflements. Elle touche les enfants de moins de 2 ans, surtout avant 6 mois.</p>
<p>Le virus est <strong>très contagieux</strong> : il passe par la toux, les éternuements, les mains et les objets (jouets, linge de toilette). Un adulte ou un enfant plus âgé peut le porter avec un simple rhume et le transmettre au bébé, rappelle le ministère de la Santé. Dans la grande majorité des cas, la bronchiolite guérit seule ; elle peut toutefois être plus sévère chez les plus jeunes nourrissons et nécessiter une hospitalisation.</p>

<h2>Les bons gestes à la maison</h2>
<p>L'Assurance Maladie conseille de :</p>
<ul>
  <li><strong>désencombrer son nez</strong> avant les repas et régulièrement, par des lavages de nez (voir <a href="/journal/laver-le-nez-de-bebe.html">laver le nez de bébé</a> et notre guide <a href="/guides/eau-de-mer-serum-physiologique-lavage-nasal.html">eau de mer, sérum physiologique ou lavage nasal</a>) ;</li>
  <li><strong>lui proposer souvent à boire</strong> et fractionner ses repas en petites quantités, en gardant son lait habituel ; si vous allaitez et qu'il est trop fatigué pour téter, tirez votre lait ;</li>
  <li>le garder <strong>en position droite</strong> quand il est éveillé, et continuer à le <strong>coucher sur le dos</strong> pour dormir ;</li>
  <li><strong>aérer souvent</strong> sa chambre, sans dépasser 19 °C, et ne jamais l'exposer à la fumée de tabac ;</li>
  <li>le <strong>surveiller</strong> de près les deux à trois premiers jours, et le garder à la maison pendant la phase aiguë.</li>
</ul>
<p>S'il a de la fièvre, retirez-lui une couche de vêtements et reportez-vous à notre article sur la <a href="/journal/fievre-enfant-que-faire.html">fièvre de l'enfant</a> ; avant tout médicament, lisez la notice et demandez conseil à votre pharmacien.</p>

<h2>Sirops, kiné, antibiotiques : ce qu'il faut savoir</h2>
<p>Santé.fr est clair : il ne peut pas y avoir d'automédication en cas de bronchiolite chez un nourrisson, sauf pour soulager la fièvre. Les <strong>médicaments contre la toux</strong> sont à éviter, car ils empêchent l'expulsion des sécrétions, et les <strong>fluidifiants bronchiques</strong> sont contre-indiqués avant 2 ans. Les médicaments bronchodilatateurs, comme ceux de la crise d'asthme, sont contre-indiqués, voire dangereux pour le jeune enfant. Les antibiotiques ne servent qu'en cas de surinfection par une bactérie, ce que seul le médecin peut juger.</p>
<p>La <strong>kinésithérapie respiratoire</strong> n'est pas systématique : à ce jour, précise Santé.fr, aucune donnée scientifique ne permet de conclure sur son efficacité, et le médecin peut en prescrire quelques séances si les bronches sont très encombrées.</p>

<h2>Prévenir la bronchiolite</h2>
<p>En période d'épidémie, le ministère de la Santé recommande de :</p>
<ul>
  <li>se laver les mains avant et après chaque contact avec le bébé ;</li>
  <li>limiter les visites et éviter les contacts avec les personnes malades ;</li>
  <li>éviter autant que possible les lieux clos et très fréquentés avec un nourrisson, surtout avant 3 mois ;</li>
  <li>porter un masque quand on a un rhume, une toux ou d'autres symptômes respiratoires ;</li>
  <li>aérer régulièrement le logement et ne pas fumer près de l'enfant ni dans son lieu de vie.</li>
</ul>
<p>L'ARS d'Île-de-France ajoute de ne pas partager biberons, tétines ou couverts non lavés. Pour les mains, voyez notre guide <a href="/guides/savon-ou-gel-hydroalcoolique.html">savon ou gel hydroalcoolique</a>.</p>
<p>Deux stratégies protègent en plus le nourrisson des formes graves, selon le ministère de la Santé : un <strong>vaccin proposé à la femme enceinte</strong>, qui transmet ainsi ses anticorps au bébé avant la naissance, ou des <strong>anticorps injectés directement au bébé</strong>. Elles sont en principe alternatives. Pour la saison 2026-2027, l'ARS d'Île-de-France indique que la campagne court jusqu'au 28 février 2027 : les bébés nés depuis le 14 septembre 2026 peuvent recevoir ces anticorps à la maternité ou en ville, et ceux nés entre le 21 février et le 13 septembre 2026 bénéficier d'un rattrapage en ville. Votre bébé n'a été protégé ni par la vaccination de sa mère ni par une injection ? Parlez-en vite à votre médecin ou à votre sage-femme.</p>

<h2>Quand consulter ?</h2>
<p>Selon l'Assurance Maladie, <strong>consultez un médecin dans la journée</strong> si votre bébé de plus de 2 mois a des symptômes tout en gardant un bon état général et en continuant de s'alimenter, si ses symptômes s'aggravent, ou si sa fièvre augmente après quelques jours avec des sécrétions épaisses, jaunes ou verdâtres.</p>
<p><strong>Appelez le 15 ou le 112</strong> (Samu) :</p>
<ul>
  <li>si votre bébé a <strong>moins de 2 mois</strong>, est né avant 36 semaines, a une maladie du cœur ou des poumons, un déficit immunitaire, ou un handicap qui l'empêche de tousser ;</li>
  <li>s'il boit <strong>moins de la moitié de ses biberons</strong> sur trois repas de suite, n'arrive pas à téter ou vomit à chaque fois ;</li>
  <li>s'il dort tout le temps et paraît <strong>mou</strong>, ou pleure de façon inhabituelle sans parvenir à s'endormir ;</li>
  <li>s'il est pâle, gémit, ou si ses lèvres et ses doigts bleuissent ;</li>
  <li>s'il a <strong>de plus en plus de mal à respirer</strong> : respiration rapide, irrégulière ou lente, pauses, battements des narines, creux entre les côtes ou au-dessus des clavicules.</li>
</ul>
<p>En cas de doute sur la gravité, appelez le 15. La nuit ou un jour férié, la <a href="/journal/pharmacie-de-garde-comment-la-trouver.html">pharmacie de garde</a> peut aussi vous conseiller. Pour une question simple, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a> : c'est une IA, qui ne remplace ni votre médecin ni votre pharmacien.</p>
""",
    "faq": [
        ("La bronchiolite est-elle contagieuse ?", "<p>Oui, très. Le virus passe par la toux, les éternuements, les mains et les objets. Un adulte ou un enfant plus âgé peut le porter avec un simple rhume et le transmettre au bébé : d'où l'intérêt de se laver les mains et de porter un masque quand on est enrhumé, rappelle le ministère de la Santé.</p>"),
        ("Faut-il donner un sirop contre la toux à un bébé qui a une bronchiolite ?", "<p>Non. L'Assurance Maladie rappelle que les antitussifs et les fluidifiants bronchiques sont contre-indiqués chez le petit enfant, et Santé.fr explique que les médicaments contre la toux empêchent l'expulsion des sécrétions. Lavez-lui plutôt le nez avant les repas, et demandez conseil à votre pharmacien ou à votre médecin.</p>"),
        ("La kinésithérapie respiratoire est-elle utile ?", "<p>Elle n'est pas systématique. Selon Santé.fr, aucune donnée scientifique ne permet à ce jour de conclure sur son efficacité ; le médecin peut en prescrire quelques séances si les bronches sont très encombrées.</p>"),
        ("Combien de temps dure une bronchiolite ?", "<p>Le plus souvent, les difficultés respiratoires disparaissent d'elles-mêmes en quelques jours, selon Santé.fr. L'Assurance Maladie demande de surveiller particulièrement les deux à trois premiers jours. Si les symptômes s'aggravent ou si la fièvre remonte, consultez.</p>"),
        ("Mon bébé peut-il aller à la crèche ?", "<p>L'Assurance Maladie conseille de le garder à la maison pendant la phase aiguë de la maladie. Pour le retour à la crèche, demandez l'avis de votre médecin.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : bronchiolite, que faire ? (03/07/2026)", "https://www.ameli.fr/assure/sante/themes/bronchiolite/bons-reflexes"),
        ("Santé.fr : bronchiolite du nourrisson (Service public d'information en santé, 12/08/2026)", "https://www.sante.fr/bronchiolite-du-nourrisson"),
        ("Ministère de la Santé, sur Santé.fr : la bronchiolite, questions-réponses pour les parents (15/09/2026)", "https://www.sante.fr/la-bronchiolite-questionsreponses-en-direction-des-parents-1"),
        ("ARS Île-de-France : bronchiolite des nourrissons, la campagne de prévention 2026-2027 (26/08/2026)", "https://www.iledefrance.ars.sante.fr/bronchiolite-des-nourrissons-la-campagne-de-prevention-2026-2027"),
    ],
},
{
    "slug": "automedication-quelles-precautions",
    "title": "Automédication : quelles précautions prendre ?",
    "h1": "Automédication : bons réflexes, et quand s'en abstenir ?",
    "description": "Automédication : les bons réflexes avant de prendre un médicament sans ordonnance, le piège du surdosage, quand s'en abstenir et quand consulter.",
    "date": "2027-01-01",
    "category": "Bon usage",
    "read": 6,
    "guide": None,
    "image": "/img/og/automedication-quelles-precautions.jpg",
    "answer": """<p>L'automédication, c'est prendre un médicament de sa propre initiative, sans en avoir parlé à un médecin ou à un pharmacien : l'ANSM la réserve aux symptômes bénins et bien connus, pour une courte durée. Lisez toujours la notice, respectez la dose et la durée indiquées, vérifiez la substance active pour ne pas prendre deux fois la même, ne mélangez pas les médicaments et faites valider votre choix par le pharmacien. Enceinte, allaitante, avec une maladie (des reins, du foie…), un traitement en cours ou pour un enfant, demandez toujours conseil avant ; consultez si les symptômes persistent, reviennent ou s'aggravent, et appelez le 15 ou le 112 en cas d'urgence.</p>""",
    "body": """
<p>Un nez qui coule, un mal de tête, une digestion difficile après les fêtes : le réflexe, souvent, est d'ouvrir l'armoire à pharmacie ou de passer à la pharmacie sans ordonnance. C'est l'<strong>automédication</strong>. Elle peut dépanner pour de petits maux, à condition de respecter quelques règles, car « aucun médicament n'est anodin », rappelle l'ANSM (Agence nationale de sécurité du médicament et des produits de santé). Voici les bons réflexes, les situations où mieux vaut s'en abstenir et quand consulter, d'après l'ANSM et Santé.fr, le service public d'information en santé.</p>

<h2>Qu'est-ce que l'automédication ?</h2>
<p>Pour l'ANSM, l'automédication consiste à utiliser un médicament <strong>sans en avoir parlé au préalable avec un professionnel de santé</strong> : un médicament de l'armoire à pharmacie familiale, par exemple, ou un médicament conseillé par un proche.</p>
<p>Certains médicaments sont prévus pour cet usage. Dits « de médication officinale », ils traitent des <strong>symptômes courants et bénins, pour une durée limitée</strong>, sans l'intervention du médecin mais avec l'aide du pharmacien : douleurs légères ou modérées, fièvre, rhume, maux de gorge, bouton de fièvre, reflux occasionnel… Certaines pharmacies les présentent en accès direct, dans un espace réservé ; la décision revient au pharmacien. Ils répondent aux mêmes exigences que les autres médicaments : leur qualité, leurs bénéfices et leurs risques ont été évalués par les autorités de santé (ANSM).</p>
<p>À noter : depuis le <strong>15 janvier 2020</strong>, les médicaments contenant du <strong>paracétamol</strong>, de l'<strong>ibuprofène</strong> ou de l'<strong>aspirine</strong> ne sont plus présentés en libre accès. Ils restent disponibles sans ordonnance, mais derrière le comptoir, pour renforcer le rôle de conseil du pharmacien (ANSM).</p>

<h2>Aucun médicament n'est anodin</h2>
<p>En règle générale, les risques des médicaments d'automédication sont faibles, mais <strong>jamais nuls</strong>, souligne l'ANSM : comme tout médicament, ils peuvent entraîner des effets indésirables ou interagir avec d'autres médicaments, avec certains aliments ou avec l'alcool (voir notre article <a href="/journal/alcool-et-medicaments-quels-risques.html">alcool et médicaments</a>). Santé.fr rappelle que chez la personne âgée, les intoxications médicamenteuses viennent notamment d'erreurs de dosage, de confusions entre deux médicaments, de l'automédication ou d'interactions, et que chez l'enfant, l'intoxication par un médicament est une cause importante d'accidents de la vie courante : rangez vos médicaments hors de portée (voir <a href="/journal/comment-conserver-ses-medicaments.html">comment conserver ses médicaments</a>).</p>
<p>Le <strong>surdosage</strong> est l'un des principaux pièges. Le paracétamol, par exemple, est sûr et efficace lorsqu'il est bien utilisé, mais un dépassement de la dose maximale peut causer des dommages graves et irréversibles au foie (Santé.fr).</p>

<h2>Les bons réflexes avant de prendre un médicament sans ordonnance</h2>
<ul>
  <li><strong>Réservez l'automédication aux symptômes bénins que vous connaissez bien</strong>, comme le recommande l'ANSM.</li>
  <li><strong>Lisez la notice avant de commencer</strong> et respectez les conditions d'utilisation : dose, durée et modalités de prise. Regardez aussi les contre-indications et les précautions d'emploi (ANSM).</li>
  <li><strong>Vérifiez la substance active</strong>, indiquée sur la face principale de la boîte : sous des noms de marque différents, deux médicaments peuvent contenir la même, et les prendre ensemble expose au surdosage (ANSM). Le paracétamol, par exemple, peut aussi entrer dans la composition de médicaments contre le rhume, l'état grippal ou les allergies (Santé.fr).</li>
  <li><strong>N'augmentez pas les doses</strong> en pensant que cela agira plus vite, ne multipliez pas les prises et ne mélangez pas les médicaments : leurs effets peuvent se cumuler ou s'opposer (ANSM).</li>
  <li><strong>Faites valider votre choix par le pharmacien</strong> et signalez-lui toujours vos autres traitements : il vous conseillera pour bien utiliser le médicament, ou vous proposera une autre solution s'il n'est pas adapté à votre situation (ANSM).</li>
  <li><strong>Ne reprenez pas un médicament prescrit autrefois sans avis médical</strong> : un même symptôme peut avoir des causes différentes. Vérifiez aussi qu'il n'est pas périmé (Santé.fr). Et ne donnez pas vos médicaments à un proche : un médicament qui vous fait du bien peut se révéler inutile, voire dangereux, pour une autre personne (ANSM).</li>
</ul>
<p>Pour quelques médicaments courants sans ordonnance, notre page <a href="/bons-usages/">Bons usages</a> affiche leurs contre-indications et précautions telles qu'elles sont écrites dans la notice officielle, avec le lien vers la source. Et pour préparer vos questions avant de passer à la pharmacie, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace ni votre pharmacien ni votre médecin.</p>

<h2>Quand ne pas faire d'automédication ?</h2>
<p>L'ANSM demande de <strong>ne pas faire d'automédication</strong> dans les situations suivantes, où seul un professionnel de santé peut dire si vous pouvez prendre un médicament, et à quelle dose :</p>
<ul>
  <li>vous avez une <strong>maladie</strong>, par exemple une insuffisance rénale ou hépatique ;</li>
  <li>vous êtes <strong>enceinte</strong> ou vous <strong>allaitez</strong> : certains médicaments peuvent être dangereux pendant la grossesse, et tous les anti-inflammatoires non stéroïdiens (AINS), comme l'ibuprofène, sont contre-indiqués à partir du début du 6<sup>e</sup> mois ;</li>
  <li>vous <strong>prenez déjà un médicament</strong>.</li>
</ul>
<p>Pour un <strong>enfant</strong>, demandez toujours conseil à votre pharmacien : certains médicaments en accès direct ne conviennent qu'à partir d'un certain âge, et il pourra vous orienter vers une consultation si nécessaire (ANSM). L'ANSM recommande aussi d'éviter les AINS en cas de varicelle.</p>

<h2>Acheter ses médicaments en ligne : seulement sur un site autorisé</h2>
<p>Depuis le 2 janvier 2013, les médicaments délivrés sans ordonnance peuvent être vendus sur Internet, mais uniquement par des sites autorisés par les pouvoirs publics et adossés à une pharmacie physique (ANSM). Seuls les médicaments sans ordonnance y sont disponibles. La liste des pharmacies en ligne autorisées est publiée par l'Ordre des pharmaciens, et l'ANSM invite à se repérer grâce au logo commun qu'affichent ces sites. Sur un site non autorisé, le risque est d'acheter un <strong>médicament falsifié</strong>, à la composition incertaine : sous-dosé, surdosé ou contenant une autre substance, avec un risque d'inefficacité ou d'effet toxique (ANSM).</p>

<h2>Quand consulter ?</h2>
<ul>
  <li>Si vos symptômes <strong>persistent plusieurs jours</strong> ou <strong>reviennent régulièrement</strong>, consultez un médecin : l'ANSM le juge indispensable, et Santé.fr conseille de consulter en l'absence d'amélioration après quelques jours de traitement.</li>
  <li>Si vos symptômes <strong>s'aggravent</strong> : demandez l'avis de votre pharmacien ou de votre médecin, en leur indiquant les médicaments que vous avez pris de vous-même (ANSM).</li>
  <li>Si un <strong>effet indésirable</strong> apparaît, même mineur : signalez-le à votre médecin ou à votre pharmacien (ANSM). Vous pouvez aussi le déclarer vous-même sur le portail officiel de signalement des événements sanitaires indésirables (signalement.social-sante.gouv.fr).</li>
</ul>
<p>En cas de <strong>surdosage</strong> supposé, de paracétamol par exemple, n'attendez pas les symptômes : appelez immédiatement un centre antipoison ou les urgences, au <strong>15</strong>, au <strong>18</strong> ou au <strong>112</strong> (Santé.fr). En cas d'urgence, appelez le <strong>15</strong> ou le <strong>112</strong>. La nuit, un dimanche ou un jour férié, trouvez la <a href="/journal/pharmacie-de-garde-comment-la-trouver.html">pharmacie de garde</a> la plus proche.</p>
""",
    "faq": [
        ("Qu'est-ce que l'automédication ?", "<p>C'est utiliser un médicament sans en avoir parlé au préalable avec un professionnel de santé, par exemple un médicament de l'armoire à pharmacie familiale ou conseillé par un proche (ANSM). Elle ne se justifie que pour des symptômes bénins et bien connus, pendant une courte durée, en suivant la notice.</p>"),
        ("Les médicaments sans ordonnance sont-ils sans danger ?", "<p>Non. Leurs risques sont en général faibles, mais jamais nuls : ils peuvent provoquer des effets indésirables et interagir avec d'autres médicaments, des aliments ou l'alcool (ANSM). Suivez les mêmes règles que pour un médicament prescrit : lisez la notice et demandez conseil à votre pharmacien.</p>"),
        ("Peut-on prendre deux médicaments sans ordonnance en même temps ?", "<p>Pas de votre propre initiative : leurs effets peuvent se cumuler ou s'opposer, et deux médicaments de marques différentes peuvent contenir la même substance active, ce qui expose au surdosage (ANSM). Regardez la composition sur la face principale de la boîte et demandez l'avis de votre pharmacien.</p>"),
        ("Enceinte ou allaitante, peut-on faire de l'automédication ?", "<p>Non, selon l'ANSM : pendant la grossesse ou l'allaitement, seul un professionnel de santé peut dire si un médicament peut être pris, et à quelle dose. Demandez systématiquement l'avis de votre pharmacien ou de votre médecin avant tout médicament, même vendu sans ordonnance.</p>"),
        ("Peut-on acheter des médicaments sur Internet ?", "<p>Oui, mais uniquement des médicaments sans ordonnance, et seulement sur le site d'une pharmacie autorisée, dont la liste est publiée par l'Ordre des pharmaciens (ANSM). Sur un site non autorisé, le risque est de recevoir un médicament falsifié, à la composition incertaine.</p>"),
    ],
    "sources": [
        ("ANSM : bon usage des médicaments en automédication (publié le 06/06/2023)", "https://ansm.sante.fr/dossiers-thematiques/bon-usage-du-medicament/bon-usage-des-medicaments-en-automedication"),
        ("ANSM : médicaments en accès direct, informations pour les patients (mis à jour le 25/05/2021)", "https://ansm.sante.fr/documents/reference/medicaments-en-acces-direct-informations-pour-les-patients"),
        ("ANSM : paracétamol et AINS, ces médicaments ne pourront plus être présentés en libre accès (publié le 17/12/2019, mis à jour le 16/03/2021)", "https://ansm.sante.fr/actualites/bon-usage-du-paracetamol-et-des-anti-inflammatoires-non-steroidiens-ains-ces-medicaments-ne-pourront-plus-etre-presentes-en-libre-acces"),
        ("ANSM : médicaments, les bons réflexes (dépliant, juin 2023)", "https://ansm.sante.fr/uploads/2023/06/06/depliant-bon-usage.pdf"),
        ("ANSM : où peut-on acheter des médicaments en ligne en toute sécurité ? (mis à jour le 29/05/2026)", "https://ansm.sante.fr/page/ou-peut-on-acheter-des-medicaments-en-ligne-en-toute-securite"),
        ("ANSM : vente de médicaments sur Internet hors du circuit légal, attention aux falsifications (mis à jour le 19/09/2025)", "https://ansm.sante.fr/actualites/vente-de-medicament-sur-internet-hors-du-circuit-legal-attention-aux-falsifications"),
        ("Santé.fr : bon usage du médicament (dossier publié le 15/02/2019)", "https://www.sante.fr/bon-usage-du-medicament"),
        ("Santé.fr : oui, le paracétamol présente de vrais risques en cas de surdosage (publié le 04/06/2025)", "https://www.sante.fr/enbref-oui-le-paracetamol-presente-de-vrais-risques-en-cas-de-surdosage"),
    ],
},
{
    "slug": "fatigue-que-faire",
    "title": "Fatigue : que faire et quand consulter ?",
    "h1": "Fatigue : que faire pour retrouver de l'énergie, et quand consulter ?",
    "description": "Fatigue qui dure : ce qui peut l'expliquer, les habitudes qui aident (sommeil, sieste courte, activité, repas), vitamines ou pas, et quand consulter un médecin.",
    "date": "2026-12-31",
    "category": "Sommeil & bien-être",
    "read": 6,
    "guide": None,
    "image": "/img/og/fatigue-que-faire.jpg",
    "answer": """<p>Une fatigue passagère vient souvent d'un manque de sommeil, du surmenage ou d'une infection récente : dormez à heures régulières, bougez chaque jour, faites au besoin une sieste courte (5 à 20 minutes, idéalement entre 12 h et 15 h) et limitez alcool, caféine et repas lourds le soir. Vitamines et magnésium ne sont utiles qu'en cas de carence avérée, selon ameli. Consultez votre médecin traitant si la fatigue dure sans cause précise, résiste à ces changements, vous empêche de mener vos activités ou s'accompagne d'autres symptômes (fièvre, perte de poids, essoufflement, sueurs la nuit, idées noires) ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Fin des fêtes, journées courtes, rythme qui reprend : la <strong>fatigue</strong> fait partie des plaintes les plus courantes de l'hiver. Le plus souvent, elle s'explique par le manque de sommeil ou le surmenage et cède avec quelques changements d'habitudes ; parfois, elle signale un problème de santé qu'il ne faut pas laisser traîner. Voici comment faire le point, ce qui aide et quand consulter, d'après l'Assurance Maladie (ameli.fr) et Santé.fr, le service public d'information en santé.</p>

<h2>Fatigue passagère ou asthénie : de quoi parle-t-on ?</h2>
<p>Les médecins parlent d'<strong>asthénie</strong> pour une fatigue générale. Ses signes sont parfois discrets, explique Santé.fr : on se sent fatigué au réveil même après avoir bien dormi, on a du mal à sortir du lit, et une activité habituellement facile devient une corvée. Une fatigue qui dure plus de six mois est dite chronique. Le <strong>syndrome de fatigue chronique</strong> en est une forme particulière : il associe une fatigue importante et durable à des douleurs des articulations et des muscles, et survient parfois après une maladie virale (mononucléose, grippe, Covid-19) ou un choc psychologique.</p>
<p>Chez la femme enceinte, la fatigue est fréquente au tout début de la grossesse et au troisième trimestre, rappelle aussi Santé.fr.</p>

<h2>D'où vient la fatigue ?</h2>
<p>Les causes sont nombreuses. Santé.fr cite :</p>
<ul>
  <li>le <strong>manque de sommeil</strong>, dû à des insomnies ou à un syndrome d'apnées du sommeil ;</li>
  <li>le <strong>stress</strong>, le surmenage au travail ou des loisirs trop intenses ;</li>
  <li>une alimentation déséquilibrée ou insuffisante, ou une mauvaise hydratation ;</li>
  <li>une maladie épuisante, comme une forte grippe, ou une maladie silencieuse, comme une anémie ou un problème de thyroïde ;</li>
  <li>un état dépressif ;</li>
  <li>certains médicaments, par exemple ceux des maladies psychiques, les somnifères, les traitements de l'hypertension artérielle, les diurétiques ou les antihistaminiques ;</li>
  <li>une intoxication au plomb ou au <strong>monoxyde de carbone</strong>.</li>
</ul>
<p>Si vous pensez qu'un traitement vous fatigue, parlez-en à votre médecin ou à votre pharmacien. Et en hiver, pensez au monoxyde de carbone : mal de tête, nausées, fatigue intense ou malaise, surtout s'ils touchent plusieurs personnes du logement, peuvent signaler une intoxication. Santé.fr demande alors d'aérer aussitôt en ouvrant portes et fenêtres, d'arrêter si possible les appareils à combustion, d'évacuer les lieux et d'appeler les secours au <strong>15</strong>, au <strong>18</strong> ou au <strong>112</strong> (114 pour les personnes malentendantes).</p>

<h2>Faire le point sur sa fatigue</h2>
<p>Avant de chercher un remède, ameli conseille d'observer sa fatigue : à quel moment de la journée elle est la plus forte, si elle est continue ou revient par épisodes, depuis quand elle dure, si elle s'accompagne d'autres symptômes, si vous avez été malade récemment, si elle pèse sur le moral et si vous somnolez dans la journée. Cherchez aussi une cause évidente : surmenage, difficultés personnelles, médicament ou autre substance, infection ou opération récente.</p>
<p>Deux outils peuvent aider, selon ameli : l'<strong>échelle de fatigue de Pichot</strong>, un court questionnaire dont un total supérieur à 22 indique une fatigue excessive, et un <strong>agenda</strong> de vos activités et de votre sommeil, à compléter par le questionnaire du réseau Morphée. Ces notes seront utiles si vous consultez.</p>

<h2>Les habitudes qui aident à retrouver de l'énergie</h2>
<ul>
  <li><strong>Dormir suffisamment, à heures régulières.</strong> Couchez-vous dès les premiers signaux (bâillements, baisse d'attention) et gardez le lit pour dormir : ameli déconseille d'y travailler ou d'y regarder la télévision. Nos conseils pour <a href="/journal/comment-mieux-dormir.html">mieux dormir</a> vont plus loin.</li>
  <li><strong>Bouger chaque jour.</strong> Une activité physique régulière fait partie des premiers conseils d'ameli et de Santé.fr.</li>
  <li><strong>Faire une sieste courte</strong>, de 5 à 20 minutes, idéalement entre 12 h et 15 h.</li>
  <li><strong>Ralentir le rythme</strong> : faites des pauses au travail et pratiquez vos loisirs sans excès.</li>
  <li><strong>Manger régulièrement et équilibré</strong>, avec des fruits, des légumes et des céréales, et bien vous hydrater ; Santé.fr conseille de boire au moins un litre et demi d'eau par jour.</li>
  <li><strong>Limiter l'alcool, la caféine et les repas lourds le soir</strong>, et essayer d'arrêter de fumer.</li>
</ul>

<h2>Vitamines, magnésium, compléments : utiles ou pas ?</h2>
<p>Pas en première intention. ameli indique que les vitamines, les oligo-éléments et le magnésium ne sont utiles qu'en cas de <strong>carence avérée</strong>. Santé.fr ajoute que les compléments en fer doivent être réservés aux personnes dont la carence a été identifiée par un médecin, et que les médicaments vendus contre la fatigue ne remplacent en aucun cas une bonne hygiène de vie : leur intérêt par rapport à celle-ci n'est pas bien défini, et ils ne doivent pas être pris de façon prolongée. Les compléments alimentaires peuvent aussi présenter des risques selon votre état de santé et vos traitements : demandez conseil à votre pharmacien avant d'en prendre. Pour une première question, vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace ni votre pharmacien ni votre médecin.</p>

<h2>Quand consulter ?</h2>
<p>Prenez rendez-vous avec votre <strong>médecin traitant</strong>, conseillent ameli et Santé.fr :</p>
<ul>
  <li>si la fatigue dure plus de quelques jours sans cause précise, ou persiste plusieurs jours ou semaines malgré vos nouvelles habitudes ;</li>
  <li>si l'épuisement vous empêche de mener vos activités quotidiennes ;</li>
  <li>si elle s'accompagne d'autres symptômes : fièvre, perte ou prise de poids non voulue, douleurs (articulaires notamment), manque d'appétit, nausées, essoufflement à l'effort, sueurs la nuit, pâleur inhabituelle, malaises à répétition, règles très abondantes, soif marquée ;</li>
  <li>si elle vient d'un mauvais sommeil, ou s'accompagne d'angoisse, de déprime ou d'idées noires.</li>
</ul>
<p>Si des idées suicidaires apparaissent, n'attendez pas : le <strong>3114</strong>, numéro national de prévention du suicide, répond gratuitement et de façon confidentielle, 24 heures sur 24 et 7 jours sur 7. En cas d'urgence, appelez le <strong>15</strong> ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Quand faut-il s'inquiéter d'une fatigue ?", "<p>Quand elle dure plus de quelques jours sans cause précise, résiste à plusieurs semaines de meilleures habitudes, empêche de mener ses activités ou s'accompagne d'autres symptômes (fièvre, perte de poids, essoufflement, sueurs la nuit, idées noires). Consultez alors votre médecin traitant ; en cas d'urgence, appelez le 15 ou le 112.</p>"),
        ("La sieste aide-t-elle contre la fatigue ?", "<p>Une sieste courte peut aider : ameli et Santé.fr conseillent 5 à 20 minutes, idéalement entre 12 h et 15 h. Elle ne remplace pas des nuits suffisantes et des horaires de sommeil réguliers.</p>"),
        ("Faut-il prendre du magnésium ou des vitamines quand on est fatigué ?", "<p>Pas sans raison : selon ameli, vitamines, oligo-éléments et magnésium ne sont utiles qu'en cas de carence avérée, et Santé.fr réserve les compléments en fer aux carences identifiées par un médecin. Demandez conseil à votre pharmacien ou à votre médecin.</p>"),
        ("Pourquoi suis-je fatigué au réveil alors que j'ai dormi ?", "<p>Se sentir fatigué au réveil malgré une nuit complète fait partie des signes d'une fatigue générale, selon Santé.fr. Elle peut venir d'un sommeil perturbé (insomnies, apnées du sommeil), du stress, d'un médicament ou d'une maladie : si elle dure, parlez-en à votre médecin.</p>"),
        ("Qu'est-ce que le syndrome de fatigue chronique ?", "<p>Selon Santé.fr, il associe une fatigue importante et durable à des douleurs des articulations et des muscles. Il touche surtout les femmes de moins de 40 ans et survient parfois après une maladie virale ou un choc psychologique. Il se discute avec un médecin.</p>"),
    ],
    "sources": [
        ("Ameli : asthénie (fatigue), que faire et quand consulter ? (mis à jour le 07/08/2026)", "https://www.ameli.fr/assure/sante/themes/asthenie-fatigue/bons-reflexes-cas-faut-consulter"),
        ("Santé.fr : fatigue (publié le 12/08/2026)", "https://www.sante.fr/fatigue"),
        ("Santé.fr (RecoSanté) : comment éviter une intoxication au monoxyde de carbone ? (publié le 02/11/2026)", "https://www.sante.fr/comment-eviter-une-intoxication-au-monoxyde-de-carbone"),
        ("ARS Île-de-France : besoin d'aide face au suicide ? Le 3114 et les lignes d'écoute", "https://www.iledefrance.ars.sante.fr/besoin-daide-face-au-suicide-decouvrez-les-dispositifs-de-prevention-les-lignes-decoute-et-les"),
    ],
},
{
    "slug": "ampoule-au-pied-que-faire",
    "title": "Ampoule au pied : que faire et quand consulter ?",
    "h1": "Ampoule au pied : que faire, et faut-il la percer ?",
    "description": "Ampoule au pied : faut-il la percer, comment la soigner qu'elle soit fermée, percée ou à vif, comment l'éviter, et quand consulter un médecin ou appeler le 15.",
    "date": "2026-12-30",
    "category": "Trousse & premiers soins",
    "read": 5,
    "guide": "quel-pansement-choisir",
    "image": "/img/og/ampoule-au-pied-que-faire.jpg",
    "answer": """<p>Une ampoule au pied se soigne sans la percer : nettoyez-la avec un antiseptique, protégez-la d'un pansement stérile ou d'un pansement hydrocolloïde et supprimez ce qui frotte. Si elle s'est ouverte, n'enlevez pas la peau qui la recouvre : elle sert de pansement pendant la cicatrisation. Consultez un médecin dans la journée si l'ampoule est étendue, montre des signes d'infection (douleur, rougeur, gonflement) ou ne semble pas due à un frottement, à un coup de soleil ou à une brûlure, et dans tous les cas si vous avez un diabète, une artérite des jambes ou des défenses immunitaires affaiblies ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Des chaussures neuves pour le réveillon, une longue marche en ville, une randonnée : l'<strong>ampoule au pied</strong> arrive vite, souvent au talon ou sur un orteil. La plupart du temps, elle est plus gênante que grave, mais elle doit être bien soignée pour ne pas s'infecter. Voici que faire, s'il faut la percer, comment l'éviter et quand consulter, d'après Santé.fr, le service public d'information en santé, et le Vidal.</p>

<h2>Comment se forme une ampoule ?</h2>
<p>Une ampoule, ou phlyctène, est une petite poche remplie de liquide (de la sérosité, parfois du sang) qui se forme sous l'épiderme après un <strong>échauffement excessif de la peau</strong>, expliquent Santé.fr et le Vidal. En cause, le plus souvent : un <strong>frottement répété</strong>, comme celui d'une chaussure sur le talon, qui décolle la couche superficielle de la peau. Une rougeur et une douleur localisées la précèdent en général. Le liquide forme un petit coussin qui protège les tissus plus profonds contre les frottements.</p>
<p>Toutes les cloques ne viennent pas d'un frottement : le Vidal cite aussi le coup de soleil, la brûlure, l'allergie de contact et certaines maladies (varicelle, zona, herpès, dyshidrose). Elles ne se soignent pas de la même façon. Pour une cloque après une brûlure, suivez les conseils de notre article <a href="/journal/brulure-legere-que-faire.html">brûlure légère : que faire</a>, qui précise quand appeler le 15 ; après un coup de soleil, ceux de notre article <a href="/journal/coup-de-soleil-que-faire.html">coup de soleil</a>.</p>

<h2>Faut-il percer une ampoule ?</h2>
<p><strong>Mieux vaut l'éviter</strong>, répondent Santé.fr et le Vidal : percer une ampoule risque de ralentir la guérison ou de favoriser une infection. Une ampoule fermée se protège : Santé.fr conseille de la nettoyer avec un antiseptique, puis de la recouvrir d'un pansement stérile.</p>
<p>Si elle est vraiment gênante, parlez-en à un <strong>médecin</strong> : il peut la percer, après avoir désinfecté la zone. Il nettoie ensuite la plaie, pose un pansement stérile, vérifie que vous êtes bien vacciné contre le tétanos et prescrit un traitement adapté s'il suspecte une infection (Santé.fr, Vidal).</p>

<h2>Fermée, percée ou à vif : les bons gestes</h2>
<ul>
  <li><strong>Ampoule fermée</strong> : ne la percez pas. Nettoyez-la avec un antiseptique et protégez-la avec un pansement stérile.</li>
  <li><strong>Ampoule percée</strong> : n'enlevez pas la peau qui la recouvre, elle fait office de pansement pendant la cicatrisation. Désinfectez, puis posez un pansement protecteur.</li>
  <li><strong>Chair à vif</strong> : nettoyez la plaie à l'eau savonneuse, puis avec un antiseptique incolore. Vous pouvez la laisser sécher à l'air libre, la couvrir d'un pansement stérile, ou poser un {{lien:Amazon pansement ampoule hydrocolloide|pansement hydrocolloïde pour ampoules}}, qui remplace la peau tombée et facilite la cicatrisation (Santé.fr, Vidal).</li>
</ul>
<p>Santé.fr conseille aussi d'<strong>enlever le pansement pour dormir</strong>, afin d'accélérer le dessèchement de l'ampoule. Plusieurs jours plus tard, la peau séchée peut être retirée avec une paire de petits ciseaux désinfectés. Une ampoule ouverte se désinfecte comme une plaie, rappelle Santé.fr. Et tant qu'elle n'a pas cicatrisé, évitez les chaussures qui frottent au même endroit.</p>
<p>Pour choisir entre les pansements, lisez notre guide <a href="/guides/quel-pansement-choisir.html">quel pansement choisir</a>. Votre pharmacien peut vous conseiller un antiseptique ou un soin pour la suite. Pour une question rapide, vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace ni votre pharmacien ni votre médecin.</p>

<h2>Comment éviter les ampoules ?</h2>
<p>Les conseils de prévention de Santé.fr et du Vidal :</p>
<ul>
  <li>portez des <strong>chaussures à votre pointure</strong>, bien ajustées ;</li>
  <li>évitez de porter <strong>trop longtemps des chaussures neuves</strong> ;</li>
  <li>mettez des <strong>chaussettes épaisses en coton</strong>, et limitez l'humidité et la chaleur, par exemple en changeant de chaussettes plusieurs fois par jour ;</li>
  <li>sur les zones qui frottent, protégez la peau avec une pommade grasse lubrifiante ou anti-échauffement, du sparadrap ou un pansement hydrocolloïde spécial ampoules ;</li>
  <li>pour les mains, lors du jardinage, du bricolage ou d'un sport, le port de <strong>gants</strong> peut aider.</li>
</ul>
<p>Pansements, compresses et sparadrap sont présentés dans notre rayon <a href="/rayon/petites-plaies-coupures/">petites plaies, coupures et écorchures</a>.</p>

<h2>Diabète, artérite, défenses affaiblies : consultez</h2>
<p>Santé.fr et le Vidal sont clairs : les personnes qui ont un <strong>diabète</strong>, une <strong>artérite des jambes</strong> ou des <strong>défenses immunitaires affaiblies</strong> doivent consulter leur médecin en cas d'ampoule. Le risque d'infection est plus important, et un traitement spécifique peut être nécessaire pour accélérer la cicatrisation et prévenir les complications.</p>
<p>Avec un diabète, la sensibilité du pied peut diminuer, parfois totalement : on peut se blesser sans avoir mal et ne découvrir la plaie qu'en regardant son pied, explique la Fédération française des diabétiques sur Santé.fr. Elle conseille de surveiller ses pieds chaque jour, d'éviter de marcher pieds nus, de porter des chaussures confortables et de consulter rapidement dès qu'une plaie apparaît.</p>

<h2>Quand consulter ?</h2>
<p>Le Vidal conseille de <strong>consulter un médecin dans la journée</strong> :</p>
<ul>
  <li>si l'ampoule est <strong>étendue</strong>, plus grande que la moitié de la paume de la main ;</li>
  <li>si elle présente des <strong>signes d'infection</strong> : douleur, rougeur, gonflement ;</li>
  <li>si elle ne semble pas due à un frottement, à un coup de soleil ou à une brûlure ;</li>
  <li>en cas de diabète, d'artérite des jambes ou d'immunodépression.</li>
</ul>
<p>Une petite ampoule de frottement, en revanche, peut se soigner à la maison avec les gestes décrits plus haut, selon le Vidal. En cas de doute, demandez conseil à votre pharmacien. En cas d'urgence, appelez le <strong>15</strong> ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Peut-on percer une ampoule soi-même ?", "<p>Mieux vaut éviter : selon Santé.fr et le Vidal, percer une ampoule risque de ralentir la guérison ou de favoriser une infection. Nettoyez-la avec un antiseptique et protégez-la d'un pansement. Si elle est très gênante, le médecin peut la percer après avoir désinfecté la zone.</p>"),
        ("Faut-il enlever la peau d'une ampoule percée ?", "<p>Non. La peau qui recouvre l'ampoule fait office de pansement pendant la cicatrisation, expliquent Santé.fr et le Vidal : désinfectez et protégez la zone. Selon Santé.fr, la peau séchée peut être retirée plusieurs jours plus tard avec de petits ciseaux désinfectés.</p>"),
        ("Pansement ou air libre pour une ampoule à vif ?", "<p>Les deux sont possibles une fois la plaie nettoyée à l'eau savonneuse puis avec un antiseptique incolore : séchage à l'air libre, pansement stérile ou pansement hydrocolloïde, qui remplace la peau tombée (Santé.fr, Vidal). Santé.fr conseille d'enlever le pansement pour dormir.</p>"),
        ("Pourquoi consulter pour une ampoule quand on est diabétique ?", "<p>Parce que le risque d'infection est plus important et qu'un traitement spécifique peut être nécessaire pour accélérer la cicatrisation et prévenir les complications (Santé.fr, Vidal). Le diabète peut aussi diminuer la sensibilité du pied : une plaie peut passer inaperçue.</p>"),
        ("Comment éviter les ampoules avec des chaussures neuves ?", "<p>Évitez de les porter trop longtemps, choisissez-les à votre pointure et bien ajustées, mettez des chaussettes épaisses en coton et protégez les zones qui frottent avec un pansement hydrocolloïde spécial ampoules ou du sparadrap (Santé.fr, Vidal).</p>"),
    ],
    "sources": [
        ("Santé.fr : ampoule (publié le 13/08/2026)", "https://www.sante.fr/ampoule"),
        ("Vidal : comment réagir en cas d'ampoule ? (mis à jour le 27/04/2020)", "https://www.vidal.fr/maladies/peau-cheveux-ongles/ampoule/que-faire.html"),
        ("Vidal : causes et prévention des ampoules (mis à jour le 27/04/2020)", "https://www.vidal.fr/maladies/peau-cheveux-ongles/ampoule/causes.html"),
        ("Santé.fr (Fédération française des diabétiques) : prendre soin de ses pieds un peu chaque jour (publié le 12/06/2024)", "https://www.sante.fr/prendre-soin-de-ses-pieds-un-peu-chaque-jour"),
    ],
},
{
    "slug": "toux-que-faire",
    "title": "Toux : que faire et quand consulter ?",
    "h1": "Toux sèche ou grasse : comment la calmer, et quand consulter ?",
    "description": "Toux sèche ou grasse : les bons gestes pour la calmer, la prudence avec les sirops, les précautions chez l'enfant, et quand consulter ou appeler le 15.",
    "date": "2026-12-29",
    "category": "Rhume & ORL",
    "read": 5,
    "guide": "humidificateur-deshumidificateur-purificateur-air",
    "image": "/img/og/toux-que-faire.jpg",
    "answer": """<p>La toux est un réflexe de défense, le plus souvent dû à un virus : une toux récente passe en général en 10 à 15 jours, sans antibiotique. Pour la calmer, évitez le tabac, aérez, buvez davantage, humidifiez l'air, surélevez la tête la nuit et prenez si besoin un peu de miel avant le coucher (jamais avant 1 an) ; demandez conseil à votre pharmacien avant tout sirop. Consultez si elle dure plus de trois semaines ou s'aggrave, et appelez le 15 ou le 112 en cas de difficulté à respirer, de douleur dans la poitrine ou de crachats sanglants.</p>""",
    "body": """
<p>Elle arrive avec le rhume et réveille la nuit : la <strong>toux</strong> est l'un des petits maux les plus courants de l'hiver. Toux sèche ou toux grasse, voici que faire pour la calmer, les précautions à prendre avec les sirops et quand consulter, d'après l'Assurance Maladie, Santé.fr (le service public d'information en santé) et le Vidal.</p>

<h2>Toux sèche ou toux grasse : de quoi parle-t-on ?</h2>
<p>La toux est un réflexe naturel de défense : elle dégage la gorge, la trachée et les bronches des mucosités et de ce qui les irrite (Assurance Maladie). On distingue :</p>
<ul>
  <li>la <strong>toux sèche</strong>, irritative, sans crachat ;</li>
  <li>la <strong>toux grasse</strong>, avec des crachats (glaires). C'est une toux utile, rappelle Santé.fr : elle dégage les voies respiratoires et aide à guérir.</li>
</ul>
<p>L'Assurance Maladie parle de toux <strong>aiguë</strong> quand elle dure moins de trois semaines, et de toux <strong>chronique</strong> à partir de huit semaines. Une toux aiguë vient le plus souvent d'une infection virale : rhume, laryngite, bronchite aiguë, grippe, Covid-19… Elle disparaît en général en 10 à 15 jours, sans médicament contre la toux ni antibiotique. Le froid, la fumée, la poussière ou un reflux peuvent aussi faire tousser (Santé.fr).</p>

<h2>Comment calmer la toux ?</h2>
<p>Les conseils de l'Assurance Maladie, de Santé.fr et du Vidal :</p>
<ul>
  <li><strong>Évitez le tabac</strong> et les pièces enfumées, et n'exposez pas les enfants à la fumée : arrêter de fumer est bénéfique pour toute toux.</li>
  <li><strong>Aérez souvent</strong> et écartez les irritants, comme les parfums et les aérosols.</li>
  <li><strong>Buvez davantage d'eau</strong> et humidifiez l'air de la chambre, avec un humidificateur ou un linge mouillé posé sur un radiateur. Pour choisir un appareil, voyez notre guide <a href="/guides/humidificateur-deshumidificateur-purificateur-air.html">humidificateur, déshumidificateur ou purificateur</a>.</li>
  <li><strong>La nuit, surélevez la tête</strong> avec des oreillers, et reposez-vous dans la journée si besoin.</li>
  <li><strong>Le miel</strong>, pris avant le coucher, peut apaiser la toux (Assurance Maladie). Pour une toux légère d'irritation, Santé.fr et le Vidal proposent une boisson faite à parts égales de jus de citron et d'eau chaude, sucrée au miel. Vous pouvez {{lien:Amazon miel de thym|voir des miels de thym}}. Attention : <strong>jamais de miel avant 1 an</strong>, même sur la tétine, à cause du risque de botulisme infantile (Anses).</li>
</ul>
<p>Voir aussi le rayon <a href="/rayon/mal-de-gorge-toux/">mal de gorge et toux</a>.</p>

<h2>Sirops contre la toux : la prudence d'abord</h2>
<ul>
  <li><strong>Toux grasse : pas de sirop antitussif</strong>, qui empêcherait d'évacuer les glaires (Assurance Maladie, Santé.fr). Expectorants et fluidifiants : aucune recommandation scientifique ne les préconise (Assurance Maladie).</li>
  <li><strong>Toux sèche</strong> : l'Assurance Maladie juge les antitussifs souvent peu efficaces, voire nocifs. Si elle vous gêne, demandez conseil à votre pharmacien et lisez la notice : certains sont contre-indiqués chez l'enfant, l'adolescent ou la femme enceinte. Aucun médicament contre la toux ne doit être pris plus de quelques jours sans avis médical (Santé.fr).</li>
  <li><strong>Pas de médicament si la cause de la toux est inconnue</strong>, et jamais pendant la grossesse sans l'avis de votre médecin (Santé.fr, Vidal).</li>
  <li><strong>Prudence au volant</strong> : les antitussifs peuvent provoquer une somnolence dangereuse (Assurance Maladie). Vérifiez si la boîte porte le <a href="/journal/pictogramme-voiture-medicament-conduite.html">pictogramme voiture</a>.</li>
  <li><strong>Un vieux sirop dans l'armoire ?</strong> Les sirops à base de pholcodine ne sont plus disponibles depuis le 8 septembre 2022 : l'ANSM a demandé d'arrêter de les prendre et de les rapporter en pharmacie. Voir aussi <a href="/journal/comment-conserver-ses-medicaments.html">comment conserver ses médicaments</a>.</li>
</ul>
<p>Une question sur un produit ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à préparer l'échange avec votre pharmacien.</p>

<h2>Chez l'enfant</h2>
<p>Chez le bébé et le jeune enfant, l'Assurance Maladie et Santé.fr conseillent de <strong>laver le nez</strong> au sérum physiologique plusieurs fois par jour (voir <a href="/journal/laver-le-nez-de-bebe.html">laver le nez de bébé</a>), de le faire <strong>boire souvent</strong>, de l'installer en position assise ou semi-assise, de garder sa chambre entre 19 et 20 °C avec un air humidifié, et de ne jamais fumer à la maison.</p>
<p><strong>Pas de sirop contre la toux, sèche ou grasse, avant 2 ans</strong> : antitussifs et fluidifiants sont contre-indiqués à cet âge (Assurance Maladie, Santé.fr). Chez l'enfant plus grand, un avis médical est toujours préférable (Santé.fr), et les antitussifs contenant de la codéine sont contre-indiqués avant 12 ans (Assurance Maladie, Santé.fr). En cas de fièvre, voir notre article <a href="/journal/fievre-enfant-que-faire.html">fièvre de l'enfant</a>.</p>

<h2>Protéger son entourage</h2>
<p>Toussez et éternuez dans un mouchoir jetable ou dans le pli du coude, lavez-vous les mains au savon pendant 30 secondes après vous être mouché ou avoir toussé, aérez au moins une fois par jour et limitez les contacts avec les personnes fragiles. Un masque jetable se change toutes les 4 heures ou dès qu'il est mouillé (Assurance Maladie).</p>

<h2>Quand consulter ?</h2>
<p><strong>Appelez le 15 ou le 112</strong> (Assurance Maladie, Santé.fr) :</p>
<ul>
  <li>si la toux s'accompagne d'une difficulté à respirer ou à avaler ;</li>
  <li>en cas de douleur dans la poitrine, ou de crachats sanglants ou mousseux (Assurance Maladie) ;</li>
  <li>si une toux en quintes est apparue brutalement après un étouffement ou une fausse route : un aliment ou un petit objet a pu être inhalé ;</li>
  <li>chez l'enfant : efforts pour respirer, visibles au cou et aux ailes du nez, toux rauque comme un aboiement, voix éteinte, forte fièvre avec difficulté à avaler, ou état général qui se dégrade ;</li>
  <li>chez l'adulte : plus de 38 °C avec sensation d'étouffement, peau bleutée, difficulté à bouger, raideur de la nuque ou troubles du comportement.</li>
</ul>
<p><strong>Consultez dans la journée</strong> pour un bébé de moins de 3 mois qui tousse ; un enfant de 3 mois à 2 ans qui tousse avec d'autres signes (difficultés à manger ou à respirer, fièvre, diarrhée, éruption) ; un enfant de plus de 2 ans qui a un comportement inhabituel, une fièvre modérée depuis plus de 3 jours, une forte fièvre ou des sifflements ; un adulte qui a plus de 38 °C avec essoufflement, douleurs ou vomissements répétés ; une femme enceinte qui a plus de 38 °C ; une personne âgée ou atteinte d'une maladie chronique qui tousse avec plus de 38 °C et d'autres signes (Assurance Maladie, Santé.fr).</p>
<p><strong>Consultez dans les jours qui viennent</strong> si la toux est pénible ou vous empêche de dormir, si elle persiste après quelques jours d'automédication, s'aggrave ou dure encore au bout de trois semaines, si un enfant sans fièvre tousse depuis plus de 8 jours, ou si une personne âgée a une petite toux sèche qui se répète. Une toux sèche nocturne après un rhume justifie aussi une consultation, pour écarter un asthme. Certains traitements contre l'hypertension font aussi tousser : parlez-en à votre médecin, sans arrêter le vôtre de vous-même (Assurance Maladie, Santé.fr).</p>
<p>Voir aussi nos articles <a href="/journal/rhume-que-faire.html">rhume</a> et <a href="/journal/mal-de-gorge-que-faire.html">mal de gorge</a>.</p>
""",
    "faq": [
        ("Comment savoir si une toux est sèche ou grasse ?", """<p>Une toux sèche est irritative et ne fait pas cracher. Une toux grasse s'accompagne de crachats, translucides ou épais, jaunâtres ou verdâtres (Assurance Maladie). La toux grasse est utile : elle aide à dégager les bronches, c'est pourquoi on ne la calme pas avec un antitussif (Santé.fr).</p>"""),
        ("Combien de temps dure une toux ?", """<p>Une toux aiguë, le plus souvent d'origine virale, disparaît en général en 10 à 15 jours. Chez l'adulte, une toux sèche devient souvent grasse, puis régresse en deux à trois semaines. Si elle est toujours là au bout de trois semaines, consultez votre médecin traitant (Assurance Maladie).</p>"""),
        ("Faut-il des antibiotiques contre la toux ?", """<p>Le plus souvent, non : une toux récente est généralement due à un virus et passe sans antibiotique (Assurance Maladie). C'est le médecin qui décide d'un traitement s'il trouve une cause précise, comme une pneumonie, une coqueluche ou un asthme.</p>"""),
        ("Peut-on donner du miel à un enfant qui tousse ?", """<p>Jamais avant 1 an : l'Anses le déconseille absolument, même sur le doigt ou la tétine, car le miel peut contenir des spores de la bactérie responsable du botulisme infantile, une maladie rare qui touche le système nerveux. Au-delà, l'Assurance Maladie indique que le miel pris avant le coucher peut apaiser la toux ; en cas de doute, demandez conseil à votre pharmacien.</p>"""),
    ],
    "sources": [
        ("Assurance Maladie : quand consulter et comment calmer la toux ? (12/08/2024)", "https://www.ameli.fr/assure/sante/themes/toux/calmer-toux-cas-faut-consulter"),
        ("Assurance Maladie : toux, mécanisme de survenue et causes (28/01/2025)", "https://www.ameli.fr/assure/sante/themes/toux/comprendre-mecanisme-toux"),
        ("Assurance Maladie : le diagnostic et le traitement en cas de toux (12/08/2024)", "https://www.ameli.fr/assure/sante/themes/toux/diagnostic-traitement"),
        ("Santé.fr (ministère chargé de la santé) : toux de l'adulte (12/08/2026)", "https://www.sante.fr/toux-de-ladulte"),
        ("Santé.fr (ministère chargé de la santé) : toux de l'enfant (12/08/2026)", "https://www.sante.fr/toux-de-lenfant"),
        ("Vidal : comment réagir en cas de toux ? (mis à jour le 14/03/2023)", "https://www.vidal.fr/maladies/voies-respiratoires/toux-adulte/que-faire.html"),
        ("Anses : pas de miel pour les enfants de moins d'un an (31/10/2023)", "https://www.anses.fr/fr/article/pas-de-miel-les-enfants-de-moins-dun-an"),
        ("Santé.fr (information de l'ANSM) : suspension des AMM et retrait des sirops contenant de la pholcodine (13/09/2022)", "https://www.sante.fr/actualites/suspension-des-autorisations-de-mise-sur-le-marche-et-retrait-des-sirops-contenant-de-la-pholcodine"),
    ],
},
{
    "slug": "demangeaisons-peau-que-faire",
    "title": "Démangeaisons de la peau : que faire et quand consulter ?",
    "h1": "Peau qui gratte : que faire contre les démangeaisons ?",
    "description": "Démangeaisons de la peau : causes fréquentes, gestes pour ne plus se gratter, soins de la peau sèche, et quand consulter un médecin ou appeler le 15 ou le 112.",
    "date": "2026-12-28",
    "category": "Peau",
    "read": 5,
    "guide": "humidificateur-deshumidificateur-purificateur-air",
    "image": "/img/og/demangeaisons-peau-que-faire.jpg",
    "answer": """<p>Les démangeaisons de la peau ont souvent une cause bénigne, comme une peau sèche, une piqûre ou un produit irritant. Évitez de vous gratter, gardez les ongles courts, préférez une toilette tiède avec un produit lavant doux et hydratez votre peau chaque jour. Consultez si elles durent, s'étendent, vous empêchent de dormir ou s'accompagnent de lésions, de fièvre ou de fatigue ; si elles surviennent avec une gêne pour respirer, un gonflement du visage ou de la langue, ou un malaise, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Ça gratte sur les jambes, les bras, le dos ou un peu partout ? Les <strong>démangeaisons de la peau</strong>, que les médecins appellent prurit, peuvent avoir de nombreuses causes. Voici d'où elles viennent, comment les calmer et quand consulter, d'après l'Assurance Maladie, Santé.fr (le service public d'information en santé) et le Vidal.</p>

<h2>Démangeaisons : d'où viennent-elles ?</h2>
<p>Le prurit est une sensation non douloureuse mais gênante, qui pousse à se gratter. Légères et brèves, les démangeaisons sont courantes et ne posent généralement pas de problème. Elles deviennent anormales quand elles laissent des lésions de grattage, qu'elles gênent au point de consulter ou qu'elles durent : on parle de prurit chronique au-delà de <strong>6 semaines</strong> (Assurance Maladie).</p>
<p>Elles peuvent toucher tout le corps ou une seule zone. Leurs causes possibles, d'après l'Assurance Maladie et Santé.fr :</p>
<ul>
  <li><strong>une maladie de peau</strong>, la cause la plus fréquente : peau sèche (surtout chez les personnes âgées), eczéma, urticaire, psoriasis… ;</li>
  <li><strong>un produit allergisant ou irritant</strong> : parfums, conservateurs, produits capillaires, nickel des bijoux, latex ;</li>
  <li><strong>des piqûres ou des parasites</strong> : moustiques, puces, punaises de lit, orties, <a href="/journal/poux-comment-s-en-debarrasser.html">poux</a>, gale ;</li>
  <li><strong>une infection</strong> de la peau, comme une mycose ou la varicelle ;</li>
  <li><strong>certains médicaments</strong> ;</li>
  <li>la <strong>grossesse</strong> ou la <strong>ménopause</strong>, ou encore une maladie générale : foie, reins, thyroïde, sang, carence en fer.</li>
</ul>
<p>Dans certains cas, aucune cause précise n'est trouvée. Et la chaleur aggrave en général les démangeaisons, quand le froid les apaise (Assurance Maladie).</p>

<h2>Faites le point avant d'agir</h2>
<p>Pour aider à trouver la cause, et pour en parler à votre pharmacien ou à votre médecin, l'Assurance Maladie invite à noter :</p>
<ul>
  <li>où ça gratte (tout le corps ou une zone précise), depuis quand, et à quels moments c'est plus fort ;</li>
  <li>ce qui déclenche les démangeaisons : un repas, la transpiration, une douche ou un bain chaud ;</li>
  <li>les médicaments pris récemment, en comprimé comme en crème ou en pommade ;</li>
  <li>un contact avec un produit allergisant ou irritant, au travail comme à la maison (une teinture, par exemple), un voyage récent, des piqûres ou des morsures de punaises de lit ;</li>
  <li>une fièvre ou une fatigue, et des proches qui se grattent aussi.</li>
</ul>

<h2>Comment calmer les démangeaisons ?</h2>
<ul>
  <li><strong>Ne vous grattez pas</strong> : le grattage prolonge et aggrave la réaction, et peut laisser des cicatrices (Santé.fr, Vidal). Si l'envie est irrésistible, frottez la zone avec la paume de la main, qui n'abîme pas la peau, ou tapotez-la. Sur une petite zone, une compresse froide ou un pansement aide à casser le cercle démangeaison-grattage (Assurance Maladie).</li>
  <li><strong>Coupez vos ongles court et limez-les</strong>, pour limiter les lésions de grattage.</li>
  <li><strong>Écartez ce qui semble en cause</strong> : un aliment, un cosmétique, un produit d'entretien. Si un médicament pris récemment pourrait être en cause, vérifiez-le avec votre pharmacien ou votre médecin traitant (Assurance Maladie).</li>
  <li><strong>Évitez ce qui irrite la peau</strong> : antiseptiques alcooliques, savons et crèmes parfumés, chaleur, bains et douches chauds, air sec, vêtements serrés, synthétiques ou en laine. Préférez des vêtements amples et légers.</li>
  <li><strong>Faites l'essai sans excitants</strong> : l'alcool, le café, le thé et les épices pourraient aggraver les démangeaisons ; l'Assurance Maladie conseille de les supprimer pour voir si elles diminuent.</li>
</ul>

<h2>Peau sèche : une toilette douce et une crème chaque jour</h2>
<p>La peau sèche fait partie des causes fréquentes. Les bons gestes, d'après l'Assurance Maladie et Santé.fr :</p>
<ul>
  <li><strong>une toilette courte et tiède</strong> : évitez les bains prolongés et les douches trop fréquentes, et limitez le savon ;</li>
  <li><strong>un produit lavant doux</strong> : une huile lavante, un syndet (nettoyant sans savon) ou un savon surgras, plutôt qu'un savon parfumé ou acide ; évitez aussi les produits de bain et de douche parfumés ou très détergents ;</li>
  <li><strong>une crème hydratante ou émolliente chaque jour</strong>, sur tout le corps, en insistant sur les zones qui démangent : visage, jambes, mains, pieds, coudes, genoux, bas du dos. Les pharmacies proposent de nombreux laits, crèmes et pommades pour les peaux sèches ;</li>
  <li><strong>un air pas trop sec à la maison</strong> : l'Assurance Maladie conseille de maintenir une bonne hygrométrie.</li>
</ul>
<p>Vous pouvez {{lien:Amazon creme emolliente peau seche|voir des crèmes émollientes}} et {{lien:Amazon huile lavante surgras|des huiles lavantes surgras}}. Pour savoir si l'air de la maison est trop sec, voyez notre guide <a href="/guides/humidificateur-deshumidificateur-purificateur-air.html">humidificateur, déshumidificateur ou purificateur</a> ; si ce sont surtout vos mains qui souffrent, lisez notre article <a href="/journal/mains-seches-crevassees.html">mains sèches et crevassées</a>.</p>
<p>Avant d'utiliser une crème ou un comprimé contre les démangeaisons, demandez conseil à votre pharmacien et lisez la notice : le traitement dépend de la cause (Vidal), et les crèmes contenant un antihistaminique ont une efficacité variable et peuvent elles-mêmes provoquer une allergie (Santé.fr). Une question sur un produit ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à préparer l'échange avec votre pharmacien.</p>

<h2>Quand consulter ?</h2>
<p><strong>Appelez le 15 ou le 112</strong> si les démangeaisons s'accompagnent d'une difficulté à respirer, d'un gonflement de la langue ou du visage, ou d'un malaise, ou si elles surviennent juste après avoir mangé un aliment ou pris un médicament. En cas de doute, appelez sans attendre (Santé.fr, Vidal).</p>
<p><strong>Consultez un médecin dans les jours qui viennent</strong> :</p>
<ul>
  <li>si vous avez de la fièvre, de la fatigue ou perdez l'appétit ;</li>
  <li>si rien ne s'améliore après quelques jours d'automédication ;</li>
  <li>dès qu'apparaissent des lésions, dues ou non au grattage ;</li>
  <li>si les démangeaisons gênent fortement votre sommeil ou vos activités ;</li>
  <li>si elles sont sévères, durables ou reviennent souvent ;</li>
  <li>si elles touchent tout le corps sans cause évidente.</li>
</ul>
<p>Enceinte, parlez de vos démangeaisons à votre sage-femme ou à votre médecin (Assurance Maladie). Le médecin recherche la cause par un entretien et un examen, parfois avec une prise de sang, un prélèvement de peau ou un test d'allergie, puis adapte le traitement à cette cause (Vidal).</p>
""",
    "faq": [
        ("Pourquoi ma peau gratte-t-elle sans bouton ni rougeur ?", "<p>Plusieurs causes sont possibles, selon l'Assurance Maladie : une peau sèche, fréquente surtout chez les personnes âgées, un médicament, ou une maladie générale (foie, reins, thyroïde, sang, carence en fer). Des démangeaisons qui touchent tout le corps sans cause évidente doivent faire consulter votre médecin.</p>"),
        ("Démangeaisons la nuit : est-ce la gale ?", "<p>Pas forcément, mais pensez-y si les démangeaisons sont intenses, surtout la nuit, et si plusieurs personnes de votre entourage se grattent aussi. La gale épargne en général le visage et le dos ; elle touche notamment l'espace entre les doigts, l'avant des poignets, les plis des coudes, le nombril ou les fesses. Elle se transmet facilement lors de contacts rapprochés : consultez votre médecin, et ne traitez jamais vous-même, ni votre enfant, sans diagnostic médical (Assurance Maladie).</p>"),
        ("Un antihistaminique suffit-il à calmer les démangeaisons ?", "<p>Pas toujours. L'histamine n'intervient pas dans toutes les démangeaisons, ce qui explique que les antihistaminiques ne soient pas toujours efficaces (Assurance Maladie). Leur efficacité est surtout établie en cas d'urticaire chronique (Santé.fr). Ne prenez pas de médicament sans l'avis de votre pharmacien ou de votre médecin, et lisez toujours la notice.</p>"),
        ("Les démangeaisons pendant la grossesse sont-elles normales ?", "<p>Elles sont possibles et disparaissent en général après l'accouchement. Mais elles peuvent aussi signaler une cholestase gravidique, un trouble du foie qui survient souvent en fin de grossesse : parlez toujours de vos démangeaisons à votre sage-femme ou à votre médecin (Assurance Maladie).</p>"),
    ],
    "sources": [
        ("Assurance Maladie : que faire quand la peau gratte ? (16/04/2026)", "https://www.ameli.fr/assure/sante/themes/demangeaisons-peau/que-faire"),
        ("Assurance Maladie : démangeaisons de la peau ou prurit cutané, définition et causes (16/04/2026)", "https://www.ameli.fr/assure/sante/themes/demangeaisons-peau/definition-causes"),
        ("Santé.fr (ministère chargé de la santé) : démangeaisons de la peau (12/08/2026)", "https://www.sante.fr/demangeaisons-de-la-peau"),
        ("Vidal : que faire en cas de démangeaisons ? (mis à jour le 12/06/2023)", "https://www.vidal.fr/maladies/peau-cheveux-ongles/demangeaisons-prurit/que-faire.html"),
        ("Assurance Maladie : gale, symptômes, diagnostic et évolution (10/11/2025)", "https://www.ameli.fr/assure/sante/themes/gale/symptomes-diagnostic-evolution-gale"),
    ],
},
{
    "slug": "cabine-de-bronzage-quels-risques",
    "title": "Cabine de bronzage : quels risques pour la santé ?",
    "h1": "Cabine de bronzage : un risque pour la peau et les yeux ?",
    "description": "Cabine de bronzage : UV classés cancérogènes, mélanome, yeux, idées reçues sur la vitamine D, règles pour les mineurs et quand consulter un médecin.",
    "date": "2026-12-27",
    "category": "Soleil & été",
    "read": 5,
    "guide": "creme-solaire-creme-lait-spray-stick",
    "image": "/img/og/cabine-de-bronzage-quels-risques.jpg",
    "answer": """<p>La cabine de bronzage n'a aucun effet bénéfique pour la santé : ses UV artificiels sont classés cancérogènes certains pour l'homme depuis 2009, et le risque de mélanome est accru de 75 % chez ceux qui ont commencé avant 30 ans, selon l'Assurance Maladie. Les séances ne préparent pas la peau au soleil, n'apportent pas ou très peu de vitamine D, et elles sont interdites aux moins de 18 ans. Montrez à un médecin tout grain de beauté qui change ; en cas de malaise, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Teint pâle en plein hiver, vacances au soleil qui approchent : la <strong>cabine de bronzage</strong> peut sembler un moyen rapide de prendre des couleurs ou de « préparer » sa peau. Voici ses risques, d'après le ministère de la Santé, l'Assurance Maladie et l'Agence nationale de sécurité sanitaire (Anses).</p>

<h2>Cabine de bronzage : des UV classés cancérogènes</h2>
<p>Les cabines émettent des ultraviolets (UV) artificiels. En juillet 2009, le Centre international de recherche sur le cancer (CIRC) a classé l'ensemble des UV, ainsi que les appareils de bronzage, comme <strong>cancérogènes certains pour l'homme</strong>, rappelle l'Anses.</p>
<p>Pour le ministère de la Santé, les UV artificiels <strong>n'entraînent aucun effet bénéfique pour la santé</strong>, et leur usage induit un risque de cancer de la peau <strong>quel que soit l'âge</strong> d'exposition. L'Assurance Maladie chiffre ce risque pour le mélanome : il est <strong>accru de 75 %</strong> chez les personnes qui ont commencé à s'exposer aux UV artificiels avant 30 ans. Et les effets des UV artificiels et naturels <strong>se cumulent</strong> (ministère de la Santé).</p>

<h2>Peau et yeux : les autres effets</h2>
<ul>
  <li><strong>Une peau qui vieillit plus vite</strong> : le ministère de la Santé cite un vieillissement cutané prématuré (rides, taches), et l'Anses un amincissement de la peau.</li>
  <li><strong>Les yeux</strong> : l'Anses évoque des risques de cataracte précoce et de dégénérescence maculaire. C'est pourquoi le centre doit obligatoirement mettre à disposition des <strong>lunettes de protection</strong> spécifiques (ministère de la Santé).</li>
  <li><strong>Brûlures et allergies</strong> : avec certains médicaments dits photosensibilisants, les UV peuvent provoquer des allergies cutanées ou des brûlures plus rapides, prévient le ministère de la Santé.</li>
</ul>

<h2>Vitamine D, peau « préparée » : deux idées reçues</h2>
<ul>
  <li><strong>« Quelques séances avant les vacances préparent la peau »</strong> : c'est faux. Les séances d'UV ne préparent pas la peau au soleil, rappellent l'Assurance Maladie et le ministère de la Santé. Et un hâle ne protège pas : l'Assurance Maladie conseille de continuer à se protéger même bronzé, car le bronzage n'a pas d'effet protecteur.</li>
  <li><strong>« La cabine aide à faire le plein de vitamine D en hiver »</strong> : faux aussi. Selon le ministère de la Santé, le bronzage artificiel ne permet pas, ou très peu, la synthèse de vitamine D. Si vous vous interrogez sur la vitamine D, parlez-en à votre médecin.</li>
</ul>
<p>Pour un séjour au soleil cet hiver, la vraie protection reste l'ombre, les vêtements et une crème solaire anti-UVA et anti-UVB, appliquée en couche épaisse 30 minutes avant de s'exposer, même s'il y a des nuages (Assurance Maladie). Notre guide <a href="/guides/creme-solaire-creme-lait-spray-stick.html">crème, lait, spray ou stick</a> aide à choisir le format, et vous pouvez {{lien:Flaconi crème solaire|voir des crèmes solaires}}.</p>

<h2>Ce que dit la réglementation</h2>
<p>En France, la vente et la mise à disposition du public des appareils de bronzage sont encadrées par le décret n° 2013-1261 du 27 décembre 2013. D'après le ministère de la Santé, il prévoit notamment :</p>
<ul>
  <li>l'<strong>interdiction aux moins de 18 ans</strong> d'accéder aux appareils de bronzage ;</li>
  <li>l'interdiction de l'accès en <strong>libre-service</strong>, quel que soit l'âge ;</li>
  <li>la présence d'un <strong>personnel qualifié</strong> dans les établissements ;</li>
  <li>des <strong>avertissements</strong> sur les risques, affichés près des appareils et sur toute publicité ;</li>
  <li>un <strong>contrôle technique</strong> des appareils, initial puis tous les 2 ans, par un organisme accrédité.</li>
</ul>
<p>La loi du 26 janvier 2016 prévoit aussi d'interdire la vente de cabines de bronzage aux particuliers. Dans un avis du 16 juillet 2026 sur un projet de décret d'application, l'Anses soutient sans réserve cette mesure, qu'elle juge partielle : elle recommande de faire cesser l'exposition de la population aux UV artificiels à des fins esthétiques.</p>

<h2>Si vous y allez malgré tout : les précautions</h2>
<p>À ceux qui pratiquent malgré tout le bronzage en cabine, le ministère de la Santé recommande de :</p>
<ul>
  <li><strong>ne pas cumuler</strong> les UV de la cabine et ceux du soleil ;</li>
  <li>vérifier que la durée d'exposition est adaptée à votre <strong>type de peau</strong> (phototype), sans dépasser la durée et la fréquence des séances affichées par le centre ;</li>
  <li>vous assurer de ne pas avoir de <strong>facteur de risque</strong> de cancer de la peau : fortes expositions pendant l'enfance, nombreux grains de beauté, maladie de la peau, antécédents familiaux de mélanome ;</li>
  <li>porter les <strong>lunettes de protection</strong> mises à disposition par le centre ;</li>
  <li>vérifier que vous ne prenez pas un <strong>médicament qui renforce l'effet des UV</strong> : lisez la notice et demandez conseil à votre pharmacien ou à votre médecin (voir notre article <a href="/journal/medicaments-et-soleil-quelles-precautions.html">médicaments et soleil</a>) ;</li>
  <li>ne pas appliquer de produits cosmétiques, même bien avant la séance, et protéger les organes génitaux par un tissu ;</li>
  <li>consulter régulièrement votre médecin traitant ou votre dermatologue, en lui signalant cette pratique.</li>
</ul>
<p>Un doute sur un médicament que vous prenez ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à préparer l'échange avec votre pharmacien.</p>

<h2>Quand consulter ?</h2>
<p>L'Assurance Maladie recommande un <strong>auto-examen de la peau tous les trois mois</strong>, dans une pièce bien éclairée, avec un miroir pour les zones peu visibles. Montrez rapidement à votre médecin traitant ou à un dermatologue :</p>
<ul>
  <li>un grain de beauté qui répond à la règle <strong>ABCDE</strong> : asymétrique, aux bords irréguliers, de plusieurs couleurs, de plus de 6 mm de diamètre, ou qui <strong>évolue</strong> (taille, forme, couleur, épaisseur) ;</li>
  <li>un grain de beauté différent des autres ;</li>
  <li>une plaie qui ne cicatrise pas, une tache ou un bouton qui persiste, une lésion ancienne qui saigne, grossit ou se modifie.</li>
</ul>
<p>Si vous avez des facteurs de risque, l'Assurance Maladie indique qu'un suivi par un dermatologue est généralement conseillé au moins une fois par an.</p>
<p>Une brûlure après une séance se prend en charge comme un <a href="/journal/coup-de-soleil-que-faire.html">coup de soleil</a>. Selon l'Assurance Maladie, consultez si elle est étendue ou forme de grandes cloques, si elle touche le visage, les mains ou les organes génitaux, en cas de signes d'infection, de maux de tête ou de confusion, ou si vos yeux deviennent rouges et douloureux. En cas de malaise ou de doute sur la gravité, appelez le <strong>15</strong> ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Une cabine UV avant les vacances prépare-t-elle la peau au soleil ?", "<p>Non. L'Assurance Maladie et le ministère de la Santé sont clairs : les séances d'UV ne préparent pas la peau au soleil. Le bronzage n'a pas d'effet protecteur : même bronzé, continuez à vous protéger avec l'ombre, des vêtements et une crème solaire.</p>"),
        ("Les UV en cabine aident-ils à fabriquer de la vitamine D en hiver ?", "<p>Non. Selon le ministère de la Santé, le bronzage artificiel ne permet pas, ou très peu, la synthèse de vitamine D. Pour toute question sur vos besoins en vitamine D, parlez-en à votre médecin.</p>"),
        ("À partir de quel âge peut-on faire des UV en cabine ?", "<p>Jamais avant 18 ans : le décret n° 2013-1261 du 27 décembre 2013 interdit l'accès des moins de 18 ans aux appareils de bronzage, et le libre-service est interdit quel que soit l'âge (ministère de la Santé). L'Assurance Maladie rappelle que le risque de mélanome est accru de 75 % quand on commence avant 30 ans.</p>"),
        ("Les cabines de bronzage vont-elles être interdites en France ?", "<p>La loi du 26 janvier 2016 prévoit d'interdire leur vente aux particuliers. Dans un avis du 16 juillet 2026 sur le projet de décret correspondant, l'Anses soutient sans réserve cette interdiction et recommande d'aller plus loin : faire cesser l'exposition de la population aux UV artificiels à des fins esthétiques.</p>"),
        ("Peut-on faire une séance d'UV en prenant un médicament ?", "<p>Prudence : certains médicaments renforcent l'effet des UV et peuvent provoquer des allergies cutanées ou des brûlures plus rapides, selon le ministère de la Santé. Lisez la notice et demandez conseil à votre pharmacien ou à votre médecin avant toute séance.</p>"),
    ],
    "sources": [
        ("Ministère de la Santé : la pratique du bronzage en cabine par UV artificiels (mis à jour le 08/08/2024)", "https://sante.gouv.fr/prevention-en-sante/preserver-sa-sante/article/la-pratique-du-bronzage-en-cabine-par-uv-artificiels"),
        ("Ministère de la Santé : la réglementation des appareils de bronzage par UV artificiels (mis à jour le 09/08/2024)", "https://sante.gouv.fr/la-reglementation-des-appareils-de-bronzage-par-uv-artificiels"),
        ("Assurance Maladie : prévenir la survenue du mélanome cutané (10/02/2026)", "https://www.ameli.fr/assure/sante/themes/melanome/prevention"),
        ("Assurance Maladie : détection précoce du mélanome (10/02/2026)", "https://www.ameli.fr/assure/sante/themes/melanome/detection"),
        ("Assurance Maladie : coup de soleil, que faire et quand consulter ? (10/03/2026)", "https://www.ameli.fr/assure/sante/themes/coup-soleil/bons-reflexes-consultation-medicale"),
        ("Anses : les dangers du bronzage artificiel (08/10/2018)", "https://www.anses.fr/fr/content/les-dangers-du-bronzage-artificiel"),
        ("Anses : avis relatif à un projet de décret sur les appareils de bronzage, saisine 2026-SA-0074 (16/07/2026)", "https://www.anses.fr/system/files/AP-2026-SA-0074.pdf"),
    ],
},
{
    "slug": "fievre-enfant-que-faire",
    "title": "Fièvre de l'enfant : que faire et quand consulter ?",
    "h1": "Fièvre de l'enfant : que faire, et quand consulter ?",
    "description": "Fièvre de l'enfant : bien la mesurer, les bons gestes, les précautions avant un médicament et les signes qui doivent faire consulter ou appeler le 15 ou le 112.",
    "date": "2026-12-26",
    "category": "Bébé & enfant",
    "read": 5,
    "guide": "quel-thermometre-choisir",
    "image": "/img/og/fievre-enfant-que-faire.jpg",
    "answer": """<p>Chez l'enfant, on parle de fièvre au-delà de 38 °C : souvent due à une infection banale, elle se surveille, et le but est de soulager son inconfort. Faites-le boire souvent, ne le couvrez pas trop et, avant tout médicament, lisez la notice et demandez conseil à votre pharmacien. Un bébé de moins de 3 mois qui a de la fièvre doit être vu en urgence ; si votre enfant respire mal, paraît abattu ou a des taches qui ne s'effacent pas à la pression, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Votre enfant est chaud, grognon, et le thermomètre dépasse 38 °C ? La <strong>fièvre de l'enfant</strong> est une réaction de défense de l'organisme, le plus souvent face à une infection sans gravité. Voici les bons gestes et quand consulter, d'après l'Assurance Maladie, la Haute Autorité de santé (HAS) et l'agence du médicament (ANSM).</p>

<h2>Fièvre de l'enfant : à partir de quand, et pourquoi ?</h2>
<p>Selon la HAS, on parle de fièvre au-delà de <strong>38 °C</strong>, chez un enfant au repos, pas trop couvert, dans une pièce à température modérée.</p>
<p>La fièvre accompagne le plus souvent une <strong>infection banale</strong> : rhume, otite, angine, varicelle, roséole, syndrome pieds-mains-bouche. Elle peut aussi suivre un vaccin ou une poussée dentaire. Très rarement, elle révèle une maladie grave, comme une méningite ou une pneumonie (Assurance Maladie).</p>

<h2>Bien prendre sa température</h2>
<p>Mesurez-la à distance des repas, après 20 minutes de repos, avec un <strong>thermomètre électronique</strong> propre (ceux à mercure sont interdits). Selon l'Assurance Maladie, la mesure <strong>rectale</strong> est la plus précise ; dans l'oreille, elle est déconseillée avant 2 ans ; dans la bouche, elle se fait après 5 ans ; sous le bras, elle est peu précise. Pour choisir un modèle adapté à l'âge, voyez notre guide <a href="/guides/quel-thermometre-choisir.html">quel thermomètre choisir</a>.</p>

<h2>Les bons gestes à la maison</h2>
<p>Le but est de <strong>soulager l'inconfort</strong> de l'enfant, pas de ramener sa température à la normale, rappellent la HAS et l'Assurance Maladie : si la fièvre est modérée et qu'il sourit, mange et boit, il suffit de le surveiller. Les gestes simples, d'après l'Assurance Maladie :</p>
<ul>
  <li><strong>proposez-lui souvent à boire</strong>, même s'il ne le demande pas ;</li>
  <li><strong>ne le couvrez pas trop</strong> : retirez une couche de vêtements, sans le déshabiller complètement, car il pourrait grelotter ;</li>
  <li>gardez la pièce <strong>fraîche et aérée</strong>, entre 18 et 20 °C ;</li>
  <li>observez son comportement, qui compte autant que le thermomètre.</li>
</ul>
<p>La HAS ne recommande ni le bain frais ni les enveloppements frais : leur effet est faible et bref, et ils peuvent augmenter l'inconfort.</p>

<h2>Médicament contre la fièvre : les précautions</h2>
<p>Avant de donner un médicament contre la fièvre, <strong>lisez la notice</strong> et, en cas de doute, demandez conseil à votre pharmacien ou à votre médecin : la dose dépend du poids de l'enfant. Retenez aussi :</p>
<ul>
  <li>le <strong>paracétamol</strong> est le médicament à privilégier (Assurance Maladie, HAS) ;</li>
  <li><strong>un seul médicament à la fois</strong> : alterner ou associer deux médicaments contre la fièvre n'est pas plus efficace et peut additionner leurs effets indésirables ; à éviter sauf avis médical (Assurance Maladie) ;</li>
  <li><strong>pas d'aspirine</strong> sans avis médical, en raison d'un risque très rare mais grave, le syndrome de Reye (Assurance Maladie, HAS) ;</li>
  <li><strong>pas d'ibuprofène</strong> en cas de varicelle, même soupçonnée, ni si l'enfant est déshydraté (Assurance Maladie). En cas d'infection, l'ANSM rappelle que les anti-inflammatoires peuvent en masquer les signes et retarder un traitement adapté ;</li>
  <li><strong>vérifiez qu'il n'a pas déjà reçu</strong> un médicament contre la fièvre sous une autre forme : plus de 200 médicaments contiennent du paracétamol (ANSM).</li>
</ul>
<p>Depuis le 15 janvier 2020, les médicaments à base de paracétamol, d'ibuprofène ou d'aspirine ne sont plus en libre accès : toujours disponibles sans ordonnance, ils sont délivrés uniquement sur demande au pharmacien (ANSM). Rangez-les hors de portée des enfants. Si la fièvre persiste malgré le médicament, consultez votre médecin. Pour une question sur une boîte de votre armoire à pharmacie, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas votre pharmacien.</p>

<h2>Convulsions fébriles : les bons réflexes</h2>
<p>Entre 6 mois et 5 ans, la fièvre provoque parfois des <strong>convulsions</strong> : secousses de tout le corps, perte de conscience ou courte absence, le plus souvent pendant 1 à 5 minutes. Impressionnantes, elles s'arrêtent seules et ne sont pas une épilepsie, explique l'Assurance Maladie. Pendant la crise, <strong>notez l'heure</strong> de début, éloignez les objets dangereux, placez l'enfant <strong>sur le côté</strong> (position latérale de sécurité), desserrez ses vêtements et restez près de lui. Ne bloquez pas ses mouvements, <strong>ne mettez rien dans sa bouche</strong> et ne lui donnez rien à boire ni à manger tant qu'il est somnolent.</p>
<p>Appelez immédiatement le <strong>15</strong> ou le <strong>112</strong> s'il a moins de 1 an ou plus de 5 ans, si la crise dure 15 minutes ou plus, s'il en fait plusieurs en 24 heures, si les secousses ne touchent qu'un côté du corps, s'il a une maladie neurologique connue, si ses lèvres ou ses mains bleuissent et qu'il respire mal, ou s'il reste paralysé après la crise. Ensuite, faites-le examiner par son médecin ou son pédiatre.</p>

<h2>Quand consulter ?</h2>
<p>La HAS le souligne : votre ressenti de parent compte. Selon l'Assurance Maladie, <strong>consultez en urgence</strong> :</p>
<ul>
  <li>pour un <strong>bébé de moins de 3 mois</strong> qui a de la fièvre ;</li>
  <li>si la température dépasse <strong>40 °C</strong> ;</li>
  <li>si son état général se dégrade : il refuse de manger ou de boire, il est somnolent, réagit peu, pousse des cris faibles ou a la peau marbrée ;</li>
  <li>en cas de maux de tête importants, de raideur de la nuque, de vomissements, de déshydratation, de douleurs au ventre avec une diarrhée abondante ou de difficultés à respirer.</li>
</ul>
<p><strong>Consultez dans la journée</strong> si votre enfant est suivi pour une maladie chronique ou fait souvent de la fièvre, si la fièvre dure plus de 2 jours avant l'âge de 2 ans ou plus de 3 jours après 2 ans, si elle revient après plus de 24 heures sans fièvre, après des convulsions fébriles, ou pour tout autre symptôme qui vous inquiète.</p>
<p>Appelez le <strong>15</strong> ou le <strong>112</strong> sans attendre si des <strong>taches rouges ou violacées</strong> apparaissent sur la peau et ne s'effacent pas quand on appuie dessus (purpura), ou si un nourrisson a un comportement inhabituel, le teint gris ou marbré, ou paraît abattu et « mou » : l'Assurance Maladie y voit des signes possibles de méningite. En cas de doute sur la gravité, appelez le 15. La nuit ou un jour férié, la <a href="/journal/pharmacie-de-garde-comment-la-trouver.html">pharmacie de garde</a> peut aussi vous conseiller.</p>
""",
    "faq": [
        ("Mon bébé de moins de 3 mois a de la fièvre : que faire ?", "<p>Faites-le voir en urgence par un médecin : l'Assurance Maladie demande de consulter sans attendre pour tout nourrisson de moins de 3 mois qui a de la fièvre, et la HAS range cet âge parmi les signes d'alerte. Si vous ne pouvez pas joindre de médecin, ou s'il respire mal ou paraît abattu, appelez le 15 ou le 112.</p>"),
        ("Faut-il donner un bain frais à un enfant qui a de la fièvre ?", "<p>Non. La HAS ne recommande ni le bain frais ni les enveloppements frais : leur effet est faible et de courte durée, et ils peuvent rendre l'enfant plus inconfortable. Proposez-lui plutôt souvent à boire, ne le couvrez pas trop et gardez la pièce entre 18 et 20 °C (Assurance Maladie).</p>"),
        ("Peut-on alterner paracétamol et ibuprofène chez l'enfant ?", "<p>L'Assurance Maladie conseille de n'utiliser qu'un seul médicament contre la fièvre : alterner ou associer deux médicaments n'est pas plus efficace et risque d'additionner leurs effets indésirables. Ne le faites que sur avis médical et, en cas de doute, demandez conseil à votre pharmacien.</p>"),
        ("Peut-on donner de l'ibuprofène à un enfant qui a la varicelle ?", "<p>Non. En cas de varicelle, ou si vous la soupçonnez, l'Assurance Maladie demande de ne pas donner d'ibuprofène, et l'ANSM rappelle d'éviter les anti-inflammatoires. Demandez conseil à votre pharmacien ou à votre médecin avant tout médicament.</p>"),
        ("Mon enfant a de la fièvre depuis deux jours : faut-il consulter ?", "<p>Avant 2 ans, l'Assurance Maladie conseille de consulter dans la journée si la fièvre dure plus de 2 jours ; après 2 ans, si elle dure plus de 3 jours. Quelle que soit la durée, consultez en urgence en cas de signe inquiétant, et appelez le 15 ou le 112 s'il respire difficilement ou si des taches qui ne s'effacent pas à la pression apparaissent sur sa peau.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : votre enfant a de la fièvre, que faire et quand consulter ? (03/09/2024)", "https://www.ameli.fr/assure/sante/themes/fievre-enfant/bons-reflexes-cas-faut-consulter"),
        ("Assurance Maladie : comprendre et gérer la fièvre chez l'enfant (03/09/2024)", "https://www.ameli.fr/assure/sante/themes/fievre-enfant/comprendre-gerer-fievre-enfant"),
        ("Assurance Maladie : les médicaments en cas de fièvre chez l'enfant (03/09/2024)", "https://www.ameli.fr/assure/sante/themes/fievre-enfant/medicaments"),
        ("Assurance Maladie : convulsions fébriles de l'enfant (20/03/2025)", "https://www.ameli.fr/assure/sante/urgence/bebe-enfant/convulsions-febriles-enfant"),
        ("Assurance Maladie : méningite, symptômes, diagnostic et évolution (08/04/2024)", "https://www.ameli.fr/assure/sante/themes/meningite-aigue/symptomes-diagnostic-evolution"),
        ("HAS : prise en charge de la fièvre chez l'enfant, fiche mémo (octobre 2016)", "https://www.has-sante.fr/upload/docs/application/pdf/2016-10/fiche_memo_-_prise_en_charge_de_la_fievre_chez_lenfant.pdf"),
        ("ANSM : paracétamol, AINS et alpha-amylase accessibles uniquement sur demande aux pharmaciens (15/01/2020, mis à jour le 30/03/2021)", "https://ansm.sante.fr/actualites/paracetamol-anti-inflammatoires-non-steroidiens-ains-et-alpha-amylase-accessibles-uniquement-sur-demande-aux-pharmaciens-a-compter-du-15-janvier-2020"),
        ("ANSM : le paracétamol (dossier mis à jour le 25/06/2024)", "https://ansm.sante.fr/dossiers-thematiques/medicaments-de-la-douleur/le-paracetamol"),
        ("ANSM : les anti-inflammatoires non stéroïdiens (AINS) (dossier publié le 08/02/2024)", "https://ansm.sante.fr/dossiers-thematiques/les-anti-inflammatoires-non-steroidiens-ains-ibuprofene-ketoprofene-acide-acetylsalicylique"),
    ],
},
{
    "slug": "alcool-et-medicaments-quels-risques",
    "title": "Alcool et médicaments : quels sont les risques ?",
    "h1": "Alcool et médicaments : quels risques, et quand demander conseil ?",
    "description": "Alcool et médicaments : somnolence, estomac, foie, effet antabuse. Les mélanges à éviter, les bons réflexes pendant les fêtes et quand demander conseil.",
    "date": "2026-12-25",
    "category": "Bon usage",
    "read": 5,
    "guide": None,
    "image": "/img/og/alcool-et-medicaments-quels-risques.jpg",
    "answer": """<p>L'alcool peut renforcer les effets indésirables de nombreux médicaments : la somnolence avec les somnifères, certains antidouleurs, les antidépresseurs ou les antiallergiques, les brûlures d'estomac avec l'aspirine et les anti-inflammatoires, et parfois une réaction brutale, l'effet antabuse. Avant de boire un verre pendant un traitement, lisez la notice et demandez conseil à votre pharmacien ; dans le doute, abstenez-vous. En cas de malaise, de somnolence inquiétante ou de surdosage, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Apéritif, vin au repas de Noël, coupe de champagne au Nouvel An : pendant les fêtes, l'alcool s'invite souvent à table, parfois en même temps qu'un traitement contre le rhume, une douleur ou l'insomnie. Or <strong>alcool et médicaments</strong> font rarement bon ménage. Voici les mélanges à éviter, les bons réflexes et quand demander conseil, d'après l'Assurance Maladie (ameli.fr), Santé.fr et le Vidal.</p>

<h2>Pourquoi l'alcool et les médicaments ne font pas bon ménage</h2>
<p>Selon le Vidal, l'alcool peut interagir avec un médicament de plusieurs façons :</p>
<ul>
  <li>il peut modifier son <strong>absorption ou son élimination</strong>, ce qui expose à un surdosage ou, au contraire, à une perte partielle d'efficacité ;</li>
  <li>il peut <strong>ajouter ses effets indésirables</strong> à ceux du médicament, comme la somnolence ;</li>
  <li>à l'inverse, certains médicaments modifient les effets de l'alcool, en accélérant son passage dans le sang ou en retardant ses effets.</li>
</ul>
<p>Ces interactions peuvent concerner des médicaments courants de l'armoire à pharmacie, comme l'aspirine ou l'ibuprofène. Santé.fr range d'ailleurs la prise de certains médicaments parmi les situations où l'option la plus sûre est de <strong>ne pas boire d'alcool du tout</strong>, comme avant de conduire ou pendant la grossesse.</p>

<h2>Somnolence : les médicaments qui endorment</h2>
<p>L'alcool seul peut déjà provoquer de la somnolence, rappelle l'Assurance Maladie. Associé à un médicament qui réduit la vigilance, l'effet s'ajoute. L'Assurance Maladie conseille donc d'éviter l'alcool avec :</p>
<ul>
  <li>les <strong>somnifères</strong> ;</li>
  <li>certains <strong>antidouleurs</strong>, notamment les médicaments à base de <strong>codéine</strong> ;</li>
  <li>les <strong>antidépresseurs</strong> ;</li>
  <li>les <strong>antiallergiques</strong>.</li>
</ul>
<p>Le Vidal cite aussi les autres sédatifs, les antidouleurs opioïdes comme le tramadol ou la morphine, les antihistaminiques dits « de première génération », les neuroleptiques et les antiépileptiques. Avec eux, la somnolence et la baisse de vigilance se cumulent. Si vous devez prendre la route, ne buvez pas : Santé.fr le recommande avant de conduire, et un médicament qui endort peut porter un <a href="/journal/pictogramme-voiture-medicament-conduite.html">pictogramme voiture</a> sur sa boîte.</p>

<h2>Estomac, foie, sucre : d'autres mélanges à risque</h2>
<ul>
  <li><strong>Aspirine et anti-inflammatoires</strong> (AINS, comme l'ibuprofène ou le diclofénac) : l'Assurance Maladie conseille d'éviter l'alcool, car l'association peut provoquer des brûlures d'estomac et des remontées acides. Le Vidal évoque aussi un risque d'ulcère et d'hémorragie digestive.</li>
  <li><strong>Paracétamol</strong> : sa transformation par le foie produit des molécules toxiques, explique Santé.fr, qui demande de consulter un professionnel de santé avant d'en prendre en cas d'alcoolisme chronique. Selon le Vidal, chez les personnes dépendantes à l'alcool, le paracétamol devient plus vite toxique pour le foie.</li>
  <li><strong>Traitements du diabète</strong> : avec certains antidiabétiques (sulfamides hypoglycémiants, répaglinide, insuline), l'alcool expose à l'hypoglycémie, selon le Vidal.</li>
  <li><strong>Anticoagulants</strong> de type antivitamine K : une forte consommation ponctuelle d'alcool peut renforcer leur effet et augmenter le risque de saignement, indique le Vidal.</li>
</ul>
<p>Cette liste n'est pas complète : seule la notice de votre médicament, et votre pharmacien, peuvent vous dire ce qu'il en est pour votre traitement.</p>

<h2>L'effet antabuse : une réaction brutale</h2>
<p>Avec certains médicaments, l'alcool déclenche une réaction intense, l'<strong>effet antabuse</strong>, due à l'accumulation dans l'organisme d'un dérivé de l'alcool, l'acétaldéhyde. Le Vidal décrit des maux de tête, des rougeurs, des nausées et des vomissements, des palpitations et un malaise, avec une perte de connaissance possible.</p>
<p>Elle peut survenir notamment avec certains médicaments contre les infections et les parasites, comme le <strong>métronidazole</strong> ou le tinidazole, et avec quelques autres traitements, dont certains antidiabétiques. Si l'on vous prescrit l'un d'eux, lisez la notice et demandez à votre pharmacien combien de temps éviter l'alcool.</p>

<h2>Pendant les fêtes : les bons réflexes</h2>
<ul>
  <li><strong>Lisez la notice</strong> de chaque médicament, même pris sans ordonnance : elle indique les interactions connues, rappelle l'Assurance Maladie. Le Vidal conseille de regarder en particulier les rubriques sur les interactions, les mises en garde et les contre-indications.</li>
  <li><strong>Demandez conseil au pharmacien</strong> en achetant un médicament contre le rhume, la douleur ou les troubles du sommeil, et dites-lui si vous comptez boire de l'alcool pendant les fêtes.</li>
  <li><strong>Dans le doute, abstenez-vous</strong> : c'est la règle de prudence que donne le Vidal.</li>
  <li><strong>N'arrêtez pas un traitement</strong> pour pouvoir boire : parlez-en d'abord à votre médecin.</li>
  <li><strong>Ne prenez pas le volant</strong> après avoir bu, a fortiori avec un médicament qui endort.</li>
  <li>En dehors de tout traitement, Santé.fr rappelle les repères d'une consommation à moindre risque : pas plus de 10 verres standard par semaine, pas plus de 2 verres par jour, et pas tous les jours.</li>
</ul>
<p>Si vous prenez plusieurs médicaments chaque jour, un pilulier aide à s'y retrouver : voyez notre guide <a href="/guides/pilulier-journalier-semainier-electronique.html">pilulier journalier, semainier ou électronique</a>. Et pour une question sur une boîte que vous avez sous la main, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair sans remplacer votre pharmacien ni votre médecin.</p>

<h2>Quand consulter ?</h2>
<p>Demandez l'avis de votre pharmacien ou de votre médecin :</p>
<ul>
  <li>avant de boire de l'alcool si vous suivez un traitement au long cours (diabète, anticoagulant, épilepsie, dépression, douleurs, troubles du sommeil…) ou si vous prenez plusieurs médicaments ;</li>
  <li>si vous ressentez, après avoir bu, une somnolence inhabituelle, des palpitations, des rougeurs avec maux de tête, des nausées ou des brûlures d'estomac ;</li>
  <li>avant de prendre du paracétamol en cas de consommation importante et régulière d'alcool, comme le demande Santé.fr.</li>
</ul>
<p>Appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong> en cas de malaise, de perte de connaissance ou si une personne est très difficile à réveiller. En cas de surdosage de paracétamol, Santé.fr demande d'appeler immédiatement un centre antipoison ou les urgences (15, 18 ou 112), sans attendre l'apparition de symptômes. Un jour férié, trouvez la <a href="/journal/pharmacie-de-garde-comment-la-trouver.html">pharmacie de garde</a> la plus proche.</p>
""",
    "faq": [
        ("Peut-on boire de l'alcool avec du paracétamol ?", "<p>Santé.fr et le Vidal alertent surtout en cas de consommation importante et régulière d'alcool : le paracétamol devient alors plus vite toxique pour le foie, et il faut demander l'avis d'un professionnel de santé avant d'en prendre. Pour un verre occasionnel, lisez la notice et demandez conseil à votre pharmacien ; dans le doute, abstenez-vous.</p>"),
        ("Peut-on boire de l'alcool avec des antibiotiques ?", "<p>Cela dépend du médicament. Avec certains anti-infectieux, comme le métronidazole, l'alcool peut provoquer un effet antabuse : maux de tête, rougeurs, nausées, palpitations, malaise (Vidal). Pour tout traitement, lisez la notice et posez la question à votre pharmacien.</p>"),
        ("Un seul verre, est-ce vraiment risqué ?", "<p>L'alcool seul peut déjà provoquer de la somnolence, et cet effet s'ajoute à celui des médicaments qui réduisent la vigilance (Assurance Maladie). Le risque dépend du médicament et de la personne : dans le doute, le Vidal conseille de s'abstenir et de demander conseil au pharmacien ou au médecin.</p>"),
        ("Que faire si j'ai bu alors que je prends un médicament ?", "<p>Ne conduisez pas et restez attentif à votre état. En cas de somnolence inhabituelle, de palpitations, de nausées ou de rougeurs avec maux de tête, demandez conseil à un pharmacien ou à un médecin ; en cas de malaise grave ou de perte de connaissance, appelez le 15 ou le 112. Si vous craignez un surdosage de paracétamol, appelez tout de suite un centre antipoison ou les urgences.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : aliments, boissons, tabac, santé et médicaments (21/10/2025)", "https://www.ameli.fr/assure/sante/medicaments/effets-indesirables-et-interactions-lies-aux-medicaments/interactions-aliments-boissons-tabac-avec-medicaments"),
        ("Vidal : médicaments et alcool (mis à jour le 01/12/2022)", "https://www.vidal.fr/sante/nutrition/alimentation-problemes-sante/medicaments-alimentation/alcool.html"),
        ("Santé.fr : oui, le paracétamol présente de vrais risques en cas de surdosage (publié le 04/06/2025)", "https://www.sante.fr/enbref-oui-le-paracetamol-presente-de-vrais-risques-en-cas-de-surdosage"),
        ("Santé.fr : pour une consommation d'alcool à moindre risque (publié le 29/01/2018)", "https://www.sante.fr/pour-une-consommation-dalcool-moindre-risque"),
    ],
},
{
    "slug": "jambes-sans-repos-que-faire",
    "title": "Jambes sans repos : que faire et quand consulter ?",
    "h1": "Jambes sans repos : que faire, et quand consulter ?",
    "description": "Jambes sans repos le soir ou la nuit : les gestes qui calment les impatiences, ce qui les favorise, l'hygiène de vie utile et quand consulter. Conseils ameli.",
    "date": "2026-12-24",
    "category": "Sommeil & bien-être",
    "read": 5,
    "guide": "bouillotte-coussin-chauffant-poche-chaud-froid",
    "image": "/img/og/jambes-sans-repos-que-faire.jpg",
    "answer": """<p>Quand les impatiences arrivent, levez-vous et marchez quelques minutes, étirez et massez vos jambes, ou appliquez du chaud ou du froid : le mouvement les calme. Le soir, limitez café, thé, alcool et repas copieux, et couchez-vous à heures régulières. Consultez votre médecin traitant si elles reviennent de plus en plus souvent ou gênent votre sommeil, votre concentration ou votre humeur ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Le soir, dans le canapé ou au lit, vos jambes fourmillent, tiraillent et vous obligent à les bouger encore et encore : vous avez peut-être des <strong>jambes sans repos</strong>, aussi appelées impatiences. Ce trouble gâche surtout l'endormissement et les nuits. Voici que faire en cas de jambes sans repos, ce qui peut les favoriser (les repas de fête copieux et arrosés en font partie) et quand consulter, d'après l'Assurance Maladie (ameli.fr) et le Vidal.</p>

<h2>Jambes sans repos : comment les reconnaître ?</h2>
<p>Le syndrome des jambes sans repos, aussi appelé maladie de Willis-Ekbom, est un <strong>trouble chronique du sommeil</strong>, explique l'Assurance Maladie. Il associe un besoin impérieux de bouger les jambes à des sensations désagréables : picotements, fourmillements, tiraillements, impression de décharge électrique ou de brûlure, parfois de vraies douleurs. Elles touchent souvent les deux jambes, parfois davantage un côté, et aussi les bras dans 20 % des cas.</p>
<p>Trois signes le caractérisent, selon l'Assurance Maladie :</p>
<ul>
  <li>un <strong>besoin de bouger</strong> les jambes, accompagné ou causé par ces sensations ;</li>
  <li>des signes qui apparaissent ou s'accentuent <strong>au repos</strong>, le soir ou la nuit, le plus souvent allongé, mais aussi assis après une longue immobilité (réunion, spectacle, long trajet) ;</li>
  <li>un <strong>soulagement par le mouvement</strong>, total ou partiel, qui pousse à se lever et à marcher.</li>
</ul>
<p>À ne pas confondre avec les <strong>jambes lourdes</strong> de la maladie veineuse chronique, qui, elles, sont calmées par le repos allongé. Et si le mollet se contracte d'un coup, dur et douloureux, il s'agit plutôt d'une crampe : voyez nos conseils contre les <a href="/journal/crampes-nocturnes-que-faire.html">crampes la nuit</a>.</p>
<p>Selon l'Assurance Maladie, 6 à 7 % des Français auraient des symptômes de temps en temps et 2 % un syndrome chronique, plus souvent des femmes. Chez 80 % des personnes atteintes, des secousses involontaires des jambes surviennent aussi pendant le sommeil : ces mouvements périodiques peuvent provoquer des microréveils et gêner le conjoint.</p>

<h2>Pourquoi les jambes s'impatientent-elles ?</h2>
<p>L'Assurance Maladie évoque deux mécanismes : un <strong>manque de fer</strong>, avec ou sans anémie, et un manque de dopamine dans certaines zones du cerveau et de la moelle épinière. Il existe des formes familiales, d'origine génétique, qui commencent souvent tôt, et des formes sans cause identifiée. Les impatiences peuvent aussi être favorisées par :</p>
<ul>
  <li>la <strong>grossesse</strong> : 20 à 30 % des femmes enceintes sont concernées, et les impatiences disparaissent après l'accouchement ;</li>
  <li>certaines maladies : anémie par carence en fer, insuffisance rénale chronique, diabète, hypothyroïdie, maladie de Parkinson, entre autres ;</li>
  <li>certains <strong>médicaments</strong>, comme des neuroleptiques, des antidépresseurs, des antihistaminiques ou le lithium. <strong>N'arrêtez jamais un traitement</strong> de vous-même : parlez-en à votre médecin ou à votre pharmacien ;</li>
  <li>l'<strong>alcool, le tabac, le café, le thé ou le chocolat</strong>, le surpoids, le stress et la fatigue.</li>
</ul>

<h2>Pendant la crise : les gestes qui soulagent</h2>
<p>Dès que les impatiences arrivent, le réflexe est de <strong>bouger</strong> :</p>
<ul>
  <li>levez-vous et <strong>marchez quelques minutes</strong> ; pliez les genoux ou, si vous êtes assis, faites de petits mouvements de piétinement, conseille le Vidal ;</li>
  <li><strong>étirez et massez</strong> vos jambes ;</li>
  <li>appliquez du <strong>chaud ou du froid</strong> : compresses, bain chaud, ou douche chaude des jambes alternée avec du froid, selon l'Assurance Maladie et le Vidal. Une {{lien:Amazon poche chaud froid|poche chaud-froid réutilisable}} fait les deux ; vérifiez sa température avant de la poser sur la peau ;</li>
  <li><strong>occupez votre esprit</strong> avec une activité qui demande de l'attention : manuelle, intellectuelle ou un jeu.</li>
</ul>
<p>Le Vidal prévient que ce soulagement est immédiat mais de courte durée. Notre guide <a href="/guides/bouillotte-coussin-chauffant-poche-chaud-froid.html">bouillotte, coussin chauffant ou poche chaud-froid</a> vous aide à choisir l'accessoire adapté.</p>

<h2>Le soir et au quotidien : l'hygiène de vie qui aide</h2>
<p>Dans les formes légères, des gestes simples et une bonne hygiène de vie suffisent en général, indique l'Assurance Maladie ; ils restent indispensables même quand un traitement est nécessaire.</p>
<ul>
  <li><strong>Sommeil</strong> : couchez-vous à heures régulières, dans une chambre sombre et calme, sans écran juste avant de dormir, et évitez la sieste (voir aussi nos conseils pour <a href="/journal/comment-mieux-dormir.html">mieux dormir</a>).</li>
  <li><strong>Activité physique</strong> : bougez régulièrement, étirez-vous le soir, essayez une activité relaxante comme le yoga, mais évitez l'effort intense en fin de journée.</li>
  <li><strong>Alimentation</strong> : mangez équilibré, réduisez thé, café, boissons énergisantes et alcool, et évitez les repas copieux le soir.</li>
  <li><strong>Tabac</strong> : l'Assurance Maladie conseille d'arrêter de fumer.</li>
</ul>
<p>Lors d'un long trajet en voiture, en train ou en avion, prévoyez de vous lever et de marcher quelques minutes dès que possible.</p>

<h2>Quand consulter ?</h2>
<p>Des sensations désagréables dans les jambes, de temps en temps, sont courantes et ne nécessitent pas de consultation, précise l'Assurance Maladie. <strong>Parlez-en à votre médecin traitant</strong> si les impatiences :</p>
<ul>
  <li><strong>reviennent de plus en plus souvent</strong> ;</li>
  <li><strong>perturbent votre sommeil</strong> ou votre concentration dans la journée ;</li>
  <li><strong>retentissent sur votre humeur</strong>.</li>
</ul>
<p>N'attendez pas trop : selon l'Assurance Maladie, le diagnostic est posé en moyenne dix ans après les premiers symptômes. Le médecin fait le point sur vos impatiences, vos antécédents familiaux, vos maladies et tous vos médicaments, y compris sans ordonnance, et peut demander une prise de sang pour contrôler le fer. Il traite une cause éventuelle et, dans les formes sévères, peut prescrire un médicament qui soulage les symptômes sans guérir la maladie. Ne vous traitez pas seul, signalez vos impatiences à tout professionnel qui vous prescrit un médicament et, sous traitement, consultez rapidement en cas d'effet inhabituel, y compris un changement de comportement (jeu, achats, boulimie). Enceinte, demandez l'avis de la sage-femme ou du médecin qui vous suit avant de prendre quoi que ce soit.</p>
<p><strong>Ce ne sont pas des impatiences</strong> si un seul mollet devient douloureux, gonflé, dur, chaud ou bleuté : cela peut être une phlébite, à faire examiner rapidement par un médecin. Si s'y ajoutent un essoufflement, une douleur brutale dans la poitrine, un cœur qui s'accélère, un malaise ou des crachats de sang, appelez immédiatement le <strong>15</strong> ou le <strong>112</strong>.</p>
<p>Pour une question rapide sur vos nuits, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace ni votre médecin, ni votre pharmacien.</p>
""",
    "faq": [
        ("Comment calmer des jambes sans repos la nuit ?", "<p>Levez-vous et marchez quelques minutes, étirez et massez vos jambes, appliquez du chaud ou du froid (bain chaud, compresses) ou occupez votre esprit avec une activité prenante. Le soulagement est immédiat mais de courte durée (Assurance Maladie, Vidal).</p>"),
        ("Quelle différence entre jambes sans repos et jambes lourdes ?", "<p>Les jambes sans repos donnent un besoin impérieux de bouger, au repos, le soir ou la nuit, et le mouvement les soulage. Les jambes lourdes de la maladie veineuse chronique sont au contraire calmées par le repos allongé, selon l'Assurance Maladie.</p>"),
        ("Le café ou l'alcool aggravent-ils les impatiences ?", "<p>Ils font partie des facteurs favorisants cités par l'Assurance Maladie, avec le tabac, le thé et le chocolat. Elle conseille de réduire thé, café, boissons énergisantes et alcool, et d'éviter les repas copieux le soir.</p>"),
        ("Les jambes sans repos sont-elles fréquentes pendant la grossesse ?", "<p>Oui : selon l'Assurance Maladie, 20 à 30 % des femmes enceintes en ont, et elles disparaissent après l'accouchement. Parlez-en à la sage-femme ou au médecin qui vous suit avant de prendre quoi que ce soit.</p>"),
        ("Faut-il prendre du fer contre les jambes sans repos ?", "<p>Pas de vous-même. Un manque de fer peut favoriser les impatiences, mais seul le médecin peut le vérifier, par une prise de sang, et décider d'un traitement. L'Assurance Maladie déconseille l'automédication.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : impatiences, que faire et quand consulter ? (17/04/2026)", "https://www.ameli.fr/assure/sante/themes/syndrome-jambes-sans-repos-impatiences/bons-reflexes-cas-faut-consulter"),
        ("Assurance Maladie : jambes sans repos et mouvements périodiques nocturnes, définition et causes (17/04/2026)", "https://www.ameli.fr/assure/sante/themes/syndrome-jambes-sans-repos-impatiences/definition-causes"),
        ("Assurance Maladie : diagnostic et traitement du syndrome des jambes sans repos (17/04/2026)", "https://www.ameli.fr/assure/sante/themes/syndrome-jambes-sans-repos-impatiences/diagnostic-traitement"),
        ("Assurance Maladie : phlébite, symptômes et diagnostic (18/03/2026)", "https://www.ameli.fr/assure/sante/themes/phlebite/symptomes-diagnostic-evolution"),
        ("Vidal : comment réagir en cas de jambes sans repos ? (mis à jour le 15/10/2021)", "https://www.vidal.fr/maladies/psychisme/syndrome-jambes-sans-repos-impatiences/que-faire.html"),
    ],
},
{
    "slug": "petite-coupure-que-faire",
    "title": "Petite coupure : que faire et quand consulter ?",
    "h1": "Petite coupure : que faire, et quand consulter ?",
    "description": "Petite coupure au doigt ou à la main : arrêter le saignement, nettoyer, protéger, poser des sutures adhésives, et savoir quand consulter ou appeler le 15.",
    "date": "2026-12-23",
    "category": "Trousse & premiers soins",
    "read": 5,
    "guide": "quel-pansement-choisir",
    "image": "/img/og/petite-coupure-que-faire.jpg",
    "answer": """<p>En cas de petite coupure, lavez-vous les mains, comprimez si ça saigne, puis nettoyez la plaie à l'eau tiède et au savon, rincez bien et désinfectez seulement après, avec un antiseptique incolore conseillé par votre pharmacien. Laissez la plaie à l'air si possible, ou protégez-la d'un pansement propre. Consultez en urgence si le saignement est abondant, si la plaie est profonde, béante, touche la main ou l'œil, ou vient d'une morsure ; au moindre doute, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Un couteau qui dérape en préparant le repas de fête, une feuille de papier, un éclat de verre : la <strong>petite coupure</strong> est l'un des accidents les plus fréquents à la maison. La plupart guérissent seules avec quelques gestes simples. Voici que faire en cas de petite coupure, ce qu'il vaut mieux éviter et quand consulter, d'après Santé.fr, le service public d'information en santé, et le Vidal.</p>

<h2>Petite coupure ou plaie à faire voir ?</h2>
<p>Une plaie est une atteinte plus ou moins profonde de la peau. Selon Santé.fr, une simple égratignure n'atteint que les couches superficielles, saigne peu et brièvement, et des soins locaux suffisent en général. Une coupure nette et peu profonde, qui s'arrête de saigner rapidement, peut aussi se soigner à la maison.</p>
<p>D'autres plaies doivent être montrées à un médecin, même si elles paraissent petites : celles causées par un <strong>objet pointu</strong>, les <strong>morsures</strong>, les plaies de la <strong>main</strong> ou de l'<strong>œil</strong> quelle que soit leur profondeur, et les plaies dont les bords sont écartés. Elles sont détaillées plus bas.</p>

<h2>Arrêter le saignement</h2>
<p>Lavez-vous d'abord les mains. Si la coupure saigne, appuyez dessus avec une {{lien:Amazon compresses steriles|compresse stérile}} ou, à défaut, un linge propre. Santé.fr et le Vidal conseillent de maintenir la compression <strong>pendant dix minutes</strong>, puis de relâcher doucement.</p>
<p>Si le saignement reprend, comprimez à nouveau et <strong>appelez le 15</strong>. Si la compression ne suffit pas à arrêter un saignement abondant, un garrot peut être nécessaire : il doit de préférence être posé par une personne formée aux premiers secours.</p>

<h2>Nettoyer et désinfecter la plaie</h2>
<p>Une fois le saignement arrêté, le nettoyage est le geste le plus important :</p>
<ul>
  <li><strong>Lavez</strong> la plaie à l'eau courante tiède avec du savon ;</li>
  <li><strong>retirez les saletés</strong> visibles avec une pince à épiler propre ;</li>
  <li><strong>rincez</strong> soigneusement ;</li>
  <li><strong>désinfectez ensuite seulement</strong> : Santé.fr explique que le savon peut rendre certains antiseptiques inactifs, d'où l'intérêt de bien rincer avant.</li>
</ul>
<p>Pour l'antiseptique, le Vidal parle d'un antiseptique <strong>incolore</strong>. Santé.fr conseille de ne pas en associer plusieurs, de préférer les unidoses ou les petits flacons et de respecter le mode d'emploi indiqué sur la notice. Votre pharmacien peut vous aider à choisir.</p>

<h2>Protéger la coupure : pansement ou air libre ?</h2>
<p>Selon Santé.fr et le Vidal, l'idéal est de <strong>laisser la plaie à l'air libre</strong>, sans sparadrap ni pansement, quand c'est possible. Si elle risque de se salir ou de frotter, par exemple sur un doigt quand on cuisine, posez un pansement protecteur : Santé.fr conseille de le changer chaque jour pendant deux à trois jours, puis tous les deux jours, en nettoyant doucement la plaie à l'eau ou au sérum physiologique à chaque changement. Notre guide <a href="/guides/quel-pansement-choisir.html">quel pansement choisir</a> présente les différents types.</p>
<p>Pour une <strong>coupure nette et peu profonde</strong> dont les bords s'écartent un peu, des {{lien:Amazon sutures cutanees adhesives|bandelettes adhésives (sutures cutanées adhésives)}} peuvent rapprocher les bords. Santé.fr et le Vidal précisent qu'elles se posent <strong>dans les six heures</strong> qui suivent la blessure, sur une plaie nettoyée, désinfectée et bien séchée, et se retirent au bout d'une semaine en les humidifiant. Si les bords restent écartés, ne mettez rien d'autre que de l'eau ou un antiseptique incolore et consultez : la plaie a peut-être besoin de points ou d'une colle chirurgicale.</p>

<h2>Et le tétanos ?</h2>
<p>Toute plaie, même petite, peut se compliquer d'un <strong>tétanos</strong> chez une personne qui n'est pas à jour de ses vaccins, rappelle Santé.fr. Chez l'adulte, les rappels sont espacés de vingt ans selon Santé.fr et le Vidal. Si votre dernier rappel date de plus de vingt ans, ou si vous ne savez plus, consultez un médecin dans la journée : il vérifiera votre vaccination. Votre carnet de santé ou votre pharmacien peuvent vous aider à retrouver la date.</p>

<h2>Quand consulter ?</h2>
<p><strong>Appelez le 15 ou le 112, ou consultez en urgence</strong>, selon Santé.fr et le Vidal, en cas de :</p>
<ul>
  <li>saignement <strong>abondant</strong> ou qui coule par saccades ;</li>
  <li>plaie <strong>profonde et béante</strong>, ou petite plaie causée par un <strong>objet pointu</strong> ;</li>
  <li>plaie de l'<strong>œil</strong> ou de la <strong>main</strong>, quelle que soit sa profondeur ;</li>
  <li><strong>morsure</strong> ;</li>
  <li>pâleur, sueurs, vertiges, soif importante ou malaise chez la personne blessée.</li>
</ul>
<p><strong>Consultez un médecin dans la journée</strong> si la plaie est très sale, si elle se situe sur le visage, le cou ou la tête, si elle gêne le mouvement d'une articulation, si un petit saignement ne s'arrête pas, si votre rappel antitétanique date de plus de vingt ans ou en cas de doute, si vous êtes diabétique ou avez des défenses immunitaires affaiblies, si des signes d'infection apparaissent (rougeur, chaleur, douleur) ou si la plaie n'a pas cicatrisé au bout de deux semaines.</p>
<p>Pour une question rapide sur votre trousse de secours, vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace ni un médecin, ni votre pharmacien.</p>
""",
    "faq": [
        ("Faut-il mettre un pansement sur une petite coupure ?", "<p>Pas forcément. Santé.fr et le Vidal conseillent de laisser la plaie à l'air libre quand c'est possible. Si elle risque de se salir ou de frotter, protégez-la avec un pansement propre, changé chaque jour les premiers jours.</p>"),
        ("Avec quoi nettoyer une coupure ?", "<p>À l'eau courante tiède et au savon, puis en rinçant bien. Désinfectez ensuite seulement, avec un antiseptique incolore, sans en associer plusieurs, en suivant la notice. Demandez conseil à votre pharmacien pour le choisir.</p>"),
        ("Combien de temps faut-il appuyer sur une coupure qui saigne ?", "<p>Dix minutes, avec une compresse stérile ou un linge propre, selon Santé.fr et le Vidal. Si le saignement reprend quand vous relâchez, comprimez à nouveau et appelez le 15.</p>"),
        ("Quand une coupure nécessite-t-elle des points de suture ?", "<p>Quand elle est profonde, béante ou que ses bords restent écartés. Dans ce cas, ne mettez rien d'autre que de l'eau ou un antiseptique incolore et consultez rapidement : le médecin choisira entre colle chirurgicale, agrafes ou fils.</p>"),
        ("Faut-il un rappel de vaccin contre le tétanos après une coupure ?", "<p>Si votre dernier rappel date de plus de vingt ans, ou si vous avez un doute, consultez un médecin dans la journée : il vérifiera votre vaccination. Toute plaie peut se compliquer de tétanos chez une personne qui n'est pas à jour, rappelle Santé.fr.</p>"),
    ],
    "sources": [
        ("Santé.fr : plaies, les bons gestes et quand consulter (publié le 12/08/2026)", "https://www.sante.fr/plaies"),
        ("Vidal : que faire en cas de plaie ? (mis à jour le 05/09/2023)", "https://www.vidal.fr/maladies/peau-cheveux-ongles/plaies/que-faire.html"),
    ],
},
{
    "slug": "sinusite-que-faire",
    "title": "Sinusite : que faire et quand consulter ?",
    "h1": "Sinusite : que faire, et quand consulter ?",
    "description": "Sinusite après un rhume : les bons gestes pour soulager le nez bouché et la douleur du visage, ce qu'il faut éviter et quand consulter ou appeler le 15.",
    "date": "2026-12-22",
    "category": "Rhume & ORL",
    "read": 5,
    "guide": "eau-de-mer-serum-physiologique-lavage-nasal",
    "image": "/img/og/sinusite-que-faire.jpg",
    "answer": """<p>Une sinusite aiguë suit le plus souvent un rhume : elle est en général virale et guérit seule en quelques jours, sans antibiotique. En cas de sinusite, lavez-vous le nez au sérum physiologique ou à l'eau de mer, buvez régulièrement, dormez la tête surélevée, évitez le tabac et l'air sec, et demandez conseil à votre pharmacien contre la douleur. Consultez si la douleur dure plus de trois jours ou s'aggrave, et appelez le 15 ou le 112 en cas de fièvre avec gonflement du visage ou d'un œil, de troubles de la vue ou de maux de tête intenses.</p>""",
    "body": """
<p>Le rhume traîne et une douleur s'installe sous les yeux : c'est peut-être une <strong>sinusite</strong>, le plus souvent bénigne. Voici que faire en cas de sinusite, ce qu'il vaut mieux éviter et quand consulter, d'après l'Assurance Maladie (ameli.fr), Santé.fr et le Vidal.</p>

<h2>Sinusite : de quoi s'agit-il ?</h2>
<p>Les sinus sont des cavités osseuses de la face qui communiquent avec les fosses nasales. La sinusite est une <strong>inflammation de ces sinus</strong>. Selon Santé.fr, elle est généralement <strong>virale</strong> et fait suite à un rhume ou à une rhinopharyngite ; les sinusites bactériennes qui compliquent ces infections sont rares. Une allergie respiratoire ou un abcès dentaire peuvent aussi en être à l'origine.</p>
<p>L'Assurance Maladie décrit les signes habituels :</p>
<ul>
  <li>des <strong>douleurs sous les yeux</strong> ou au niveau des sinus ;</li>
  <li>un <strong>nez bouché</strong> et un écoulement nasal, clair au début, parfois épais ensuite ;</li>
  <li>parfois une <strong>fièvre modérée</strong> et une toux.</li>
</ul>
<p>La forme la plus courante, la sinusite maxillaire (sous les yeux), est le plus souvent virale et guérit en quelques jours avec des soins simples et des lavages de nez, indique l'Assurance Maladie.</p>

<h2>Que faire pour se soulager ?</h2>
<p>L'Assurance Maladie et Santé.fr conseillent :</p>
<ul>
  <li><strong>Se laver le nez</strong> au sérum physiologique ou à l'eau de mer, par exemple avec un {{lien:Amazon spray eau de mer|spray d'eau de mer}}, sans partager l'embout. Pour choisir entre les solutions, voir notre guide <a href="/guides/eau-de-mer-serum-physiologique-lavage-nasal.html">eau de mer, sérum physiologique ou lavage nasal</a>.</li>
  <li><strong>Boire régulièrement</strong> et se reposer.</li>
  <li><strong>Dormir la tête surélevée.</strong></li>
  <li><strong>Garder un air ni trop chaud ni trop sec</strong> : une pièce autour de 18 à 20 °C, sans climatisation, que l'on aère. Ne vous couvrez pas trop.</li>
  <li><strong>Éviter le tabac</strong> et la fumée des autres.</li>
  <li><strong>Contre la douleur</strong>, demandez conseil à votre pharmacien : l'Assurance Maladie recommande le paracétamol, pris tôt, en respectant la notice, les contre-indications et la dose maximale par jour.</li>
  <li><strong>Protéger son entourage</strong> : lavage des mains, mouchoirs jetables, masque tant que vous êtes malade.</li>
</ul>
<p>Une question sur un produit ou sur les bons réflexes ? Vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair sans remplacer votre pharmacien ni votre médecin. D'autres soins du nez sont présentés dans le rayon <a href="/rayon/nez-bouche-rhume/">nez bouché et rhume</a>.</p>

<h2>Les médicaments à éviter</h2>
<p>L'Assurance Maladie met en garde contre plusieurs réflexes :</p>
<ul>
  <li><strong>pas d'anti-inflammatoires</strong> (ibuprofène, kétoprofène) <strong>ni d'aspirine</strong> en cas de sinusite : ils exposent à des complications infectieuses ;</li>
  <li><strong>pas de vasoconstricteurs par la bouche</strong> à base de pseudoéphédrine : ils ne sont plus délivrés que sur ordonnance depuis le 11 décembre 2024. Santé.fr rappelle que les vasoconstricteurs ne sont pas recommandés chez l'adulte et sont interdits avant 15 ans ;</li>
  <li>ne pas associer ni alterner plusieurs antidouleurs sans avis médical ;</li>
  <li>ne pas donner ses médicaments à un proche.</li>
</ul>
<p>Le Vidal conseille aussi d'éviter, pendant une sinusite aiguë, les <strong>baignades</strong> et les <strong>voyages en avion</strong> : à la descente, des sinus bouchés n'arrivent pas à équilibrer la pression, ce qui peut être très douloureux.</p>

<h2>Faut-il des antibiotiques ?</h2>
<p>Pas le plus souvent. Selon Santé.fr, la plupart des sinusites sont virales et guérissent seules ; seules les sinusites bactériennes justifient un antibiotique, et c'est le médecin qui décide de le prescrire. L'Assurance Maladie précise que le médecin suspecte une origine bactérienne devant certains signes : douleur qui persiste malgré 48 heures de traitement, douleur d'un seul côté ou pulsatile, écoulement plus abondant et purulent, surtout d'une seule narine.</p>

<h2>Chez l'enfant</h2>
<p>Chez l'enfant, l'Assurance Maladie recommande les lavages de nez au sérum physiologique en dosettes et l'apprentissage du mouchage. Les vasoconstricteurs nasaux sont contre-indiqués avant 15 ans, et l'ibuprofène, le kétoprofène ou l'aspirine ne se donnent pas sans avis médical. Voir aussi notre article <a href="/journal/laver-le-nez-de-bebe.html">laver le nez de bébé</a>.</p>

<h2>Quand consulter ?</h2>
<p>Consultez votre médecin <strong>dans les jours qui viennent</strong>, d'après l'Assurance Maladie et le Vidal :</p>
<ul>
  <li>si le rhume dure depuis plus d'une semaine et que des douleurs des sinus apparaissent ;</li>
  <li>si la fièvre reste sous 38,5 °C mais que les douleurs persistent plus de trois jours.</li>
</ul>
<p>Consultez <strong>dans la journée</strong> :</p>
<ul>
  <li>si la douleur s'intensifie malgré 48 à 72 heures de traitement ;</li>
  <li>si la douleur est d'un seul côté, irradie vers les dents ou bat comme un pouls ;</li>
  <li>si l'écoulement est purulent et ne vient que d'une narine.</li>
</ul>
<p><strong>Appelez le 15 ou le 112</strong> (ou rendez-vous aux urgences) en cas de fièvre au-dessus de 38,5 °C avec gonflement du visage ou autour d'un œil, de douleur de l'œil, de troubles de la vue, ou de maux de tête intenses et inhabituels avec nausées ou gêne à la lumière. Chez l'enfant, une grande fatigue avec écoulement purulent et gonflement autour d'un œil est aussi une urgence. En cas de doute, appelez le 15.</p>
<p>Pour revoir les bons gestes du début, lisez notre article <a href="/journal/rhume-que-faire.html">rhume : que faire</a>.</p>
""",
    "faq": [
        ("Comment savoir si c'est une sinusite ou un simple rhume ?", "<p>Une sinusite se manifeste surtout par des douleurs du visage, sous les yeux ou au niveau des sinus, avec un nez bouché, souvent après un rhume. Seul un médecin peut confirmer le diagnostic, en général par l'examen clinique (Assurance Maladie, Vidal).</p>"),
        ("Une sinusite guérit-elle toute seule ?", "<p>Le plus souvent, oui. Selon Santé.fr, la plupart des sinusites sont virales et guérissent seules ; l'Assurance Maladie indique qu'une sinusite maxillaire virale guérit en quelques jours avec des soins simples et des lavages de nez.</p>"),
        ("Peut-on prendre de l'ibuprofène pour une sinusite ?", "<p>L'Assurance Maladie déconseille les anti-inflammatoires (ibuprofène, kétoprofène) et l'aspirine en cas de sinusite, car ils exposent à des complications infectieuses. Demandez conseil à votre pharmacien.</p>"),
        ("Peut-on prendre l'avion avec une sinusite ?", "<p>Le Vidal conseille d'éviter l'avion pendant une sinusite aiguë : à la descente, les sinus bouchés n'équilibrent pas la pression, ce qui peut provoquer des douleurs intenses. Si le voyage est indispensable, parlez-en à votre médecin.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : sinusite aiguë, que faire et quand consulter ? (04/02/2026)", "https://www.ameli.fr/assure/sante/themes/sinusite/que-faire-quand-consulter"),
        ("Assurance Maladie : consultation et traitement de la sinusite aiguë (04/02/2026)", "https://www.ameli.fr/assure/sante/themes/sinusite/consultation-traitement"),
        ("Santé.fr (Antibio'Malin) : sinusite, comment la soigner avec ou sans antibiotiques (publié le 05/04/2022)", "https://www.sante.fr/antibiomalin-pour-savoir-comment-bien-utiliser-les-antibiotiques/sinusite"),
        ("Vidal : comment réagir en cas de sinusite ? (mis à jour le 06/11/2020)", "https://www.vidal.fr/maladies/nez-gorge-oreilles/sinusite/que-faire.html"),
    ],
},
{
    "slug": "bouton-de-fievre-que-faire",
    "title": "Bouton de fièvre : que faire et quand consulter ?",
    "h1": "Bouton de fièvre : que faire, et quand consulter ?",
    "description": "Bouton de fièvre (herpès labial) : les bons gestes dès les premiers picotements, ce qu'il faut éviter, comment protéger ses proches et quand consulter.",
    "date": "2026-12-21",
    "category": "Peau",
    "read": 5,
    "guide": None,
    "image": "/img/og/bouton-de-fievre-que-faire.jpg",
    "answer": """<p>Un bouton de fièvre (herpès labial) est une infection virale contagieuse, le plus souvent bénigne. Dès les premiers picotements, demandez conseil à votre pharmacien, ne touchez pas la lésion, lavez-vous les mains et évitez les baisers, surtout avec les jeunes enfants. Consultez dans la journée en cas de forte fièvre, de douleur intense, d'œil rouge ou douloureux ou si vos défenses immunitaires sont affaiblies ; au moindre doute sur une urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Un picotement au coin de la lèvre, puis de petites cloques en bouquet : le <strong>bouton de fièvre</strong> revient souvent en hiver, avec le froid, la fatigue ou un rhume. Il est banal, mais contagieux. Voici ce qu'il faut faire, ce qu'il vaut mieux éviter et quand consulter, d'après l'Assurance Maladie (ameli.fr) et le Vidal.</p>

<h2>Bouton de fièvre : de quoi s'agit-il ?</h2>
<p>L'Assurance Maladie décrit l'herpès labial, ou bouton de fièvre, comme une maladie virale de la peau qui évolue par poussées, à la limite entre la peau et la lèvre. Il est dû à un virus de l'herpès (HSV-1), qui ne touche que l'être humain et se transmet par contact direct avec les lésions ou par la salive, par exemple lors d'un baiser.</p>
<p>Le premier contact avec le virus a lieu le plus souvent dans la petite enfance et passe en général inaperçu. Le virus reste ensuite « endormi » dans l'organisme et peut se réveiller, au même endroit. Selon l'Assurance Maladie, environ 90 % des adultes sont porteurs du virus, mais 20 % seulement ont des poussées.</p>
<p>Une poussée suit en général le même déroulé :</p>
<ul>
  <li>des <strong>signes annonciateurs</strong> (chaleur, brûlure, picotements, démangeaisons), de quelques heures à deux jours avant l'éruption ;</li>
  <li>de <strong>petites vésicules groupées</strong>, remplies de liquide ;</li>
  <li>les vésicules se rompent, puis une <strong>croûte</strong> se forme et tombe en quelques jours.</li>
</ul>
<p>Les facteurs déclenchants cités par l'Assurance Maladie sont la fièvre ou une infection, l'exposition au soleil ou au froid, les règles, la fatigue, le stress, un traumatisme local et une baisse des défenses immunitaires.</p>

<h2>Que faire dès les premiers signes ?</h2>
<ul>
  <li><strong>Demandez conseil à votre pharmacien.</strong> L'Assurance Maladie indique qu'il peut proposer une crème antivirale, à commencer dès les premiers signes. Lisez la notice, qui précise notamment à partir de quel âge le produit peut être utilisé. Selon le Vidal, l'automédication se conçoit si l'herpès labial a déjà été diagnostiqué par un médecin et que vous en reconnaissez les signes.</li>
  <li><strong>Lavez-vous les mains</strong> avant et après chaque application, et chaque fois que vous avez touché la lésion.</li>
  <li><strong>N'appliquez pas la crème</strong> dans la bouche, dans les yeux ni sur les parties génitales.</li>
  <li><strong>Hydratez vos lèvres et protégez-les du soleil</strong>, surtout s'il déclenche vos poussées.</li>
</ul>
<p>À savoir : d'après l'Assurance Maladie, le traitement local ne supprime pas le virus « endormi » et n'empêche pas les récidives. Les antibiotiques, eux, sont inefficaces contre un virus. Une question sur une notice ou sur les bons réflexes ? Vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair, sans remplacer votre pharmacien ni votre médecin.</p>

<h2>Ce qu'il vaut mieux éviter</h2>
<p>L'Assurance Maladie et le Vidal déconseillent :</p>
<ul>
  <li>de <strong>toucher, gratter le bouton ou arracher la croûte</strong> : cela favorise la surinfection et le passage du virus vers d'autres zones, en particulier les yeux ;</li>
  <li>de <strong>désinfecter avec un produit à base d'alcool</strong> ;</li>
  <li>d'appliquer une <strong>crème à la cortisone</strong> ou une crème antibiotique ;</li>
  <li>de <strong>maquiller</strong> la lésion avec un produit couvrant ;</li>
  <li>si vous portez des lentilles de contact, de les <strong>humidifier avec votre salive</strong> : lavez-vous soigneusement les mains avant de les manipuler.</li>
</ul>

<h2>Comment éviter de le transmettre ?</h2>
<p>Selon l'Assurance Maladie, on est contagieux dès les signes annonciateurs et jusqu'à la formation des croûtes. Pendant cette période :</p>
<ul>
  <li><strong>pas de baisers</strong>, en particulier aux jeunes enfants et aux personnes dont les défenses immunitaires sont affaiblies, et pas de rapports bucco-génitaux ;</li>
  <li><strong>linge de toilette personnel</strong> : ne partagez ni serviette, ni gant, ni baume ou rouge à lèvres ;</li>
  <li>évitez les <strong>sports de contact</strong> jusqu'à la guérison ;</li>
  <li>reportez les <strong>soins du visage</strong> (dentaires, esthétiques, dermatologiques) après la guérison.</li>
</ul>

<h2>Peut-on prévenir les récidives ?</h2>
<p>Le virus ne s'élimine pas, mais l'Assurance Maladie conseille de repérer ce qui déclenche vos poussées pour mieux les éviter :</p>
<ul>
  <li><strong>le soleil</strong> : appliquez un écran solaire de haute protection sur les lèvres, par exemple un {{lien:Amazon stick levres spf 50|stick à lèvres d'indice 50}}, à la plage comme à la montagne (voir notre article sur <a href="/journal/soleil-au-ski-proteger-peau-yeux.html">le soleil au ski</a>) ;</li>
  <li><strong>le froid</strong> : couvrez-vous et protégez vos lèvres. Voir aussi notre article sur les <a href="/journal/engelures-que-faire.html">engelures</a>.</li>
</ul>

<h2>Quand consulter ?</h2>
<p>Consultez votre médecin <strong>dans la journée</strong>, d'après l'Assurance Maladie et le Vidal :</p>
<ul>
  <li>en cas de forte fièvre ou de douleur intense ;</li>
  <li>si un œil est douloureux, rouge ou gêné par la lumière, si la vue est troublée ou si des vésicules apparaissent près des yeux : le virus peut atteindre la cornée ;</li>
  <li>si vos défenses immunitaires sont affaiblies (maladie ou traitement) ;</li>
  <li>si les vésicules s'étendent.</li>
</ul>
<p>Consultez <strong>dans les jours qui viennent</strong> :</p>
<ul>
  <li>si vous n'êtes pas sûr qu'il s'agisse d'un bouton de fièvre ;</li>
  <li>si la poussée est plus sévère que d'habitude ;</li>
  <li>si le bouton n'a pas cicatrisé après dix jours ;</li>
  <li>si vous avez plus de six poussées par an.</li>
</ul>
<p>En cas de doute, contactez votre médecin traitant, à plus forte raison pour un nourrisson. D'après l'Assurance Maladie, un bouton de fièvre ne relève pas d'un appel d'urgence ; pour toute autre situation qui vous paraît urgente, appelez le <strong>15</strong> (Samu) ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Un bouton de fièvre est-il contagieux ?", "<p>Oui. Selon l'Assurance Maladie, la contagion dure des premiers signes annonciateurs (picotements, brûlure) jusqu'à la formation des croûtes. Le virus se transmet par contact direct avec la lésion ou par la salive.</p>"),
        ("Peut-on embrasser un bébé quand on a un bouton de fièvre ?", "<p>Non. L'Assurance Maladie recommande d'éviter les baisers pendant une poussée, en particulier avec les jeunes enfants et les personnes dont les défenses immunitaires sont affaiblies. Lavez-vous aussi les mains avant de vous occuper d'un enfant.</p>"),
        ("Faut-il percer un bouton de fièvre ?", "<p>Non. Il ne faut ni toucher, ni gratter les vésicules, ni arracher la croûte : cela expose à une surinfection et peut transporter le virus vers d'autres zones, notamment les yeux.</p>"),
        ("Pourquoi le bouton de fièvre revient-il toujours au même endroit ?", "<p>Après la première infection, le virus reste à l'état latent dans un ganglion nerveux, explique l'Assurance Maladie. Lorsqu'il se réactive, il regagne la même zone de peau. Fièvre, soleil, froid, fatigue ou stress peuvent déclencher une poussée.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : que faire et quand consulter en cas d'herpès labial ou bouton de fièvre ? (20/06/2025)", "https://www.ameli.fr/assure/sante/themes/herpes-labial/que-faire-cas-faut-consulter"),
        ("Assurance Maladie : reconnaître un herpès labial ou bouton de fièvre (20/06/2025)", "https://www.ameli.fr/assure/sante/themes/herpes-labial/reconnaitre-herpes-labial"),
        ("Assurance Maladie : prévenir la survenue de l'herpès labial (20/06/2025)", "https://www.ameli.fr/assure/sante/themes/herpes-labial/prevention"),
        ("Assurance Maladie : herpès de la lèvre, la consultation, le traitement et l'évolution (20/06/2025)", "https://www.ameli.fr/assure/sante/themes/herpes-labial/consultation-traitement-evolution"),
        ("Vidal : comment réagir en cas de bouton de fièvre ? (mis à jour le 14/09/2023)", "https://www.vidal.fr/maladies/peau-cheveux-ongles/bouton-fievre-herpes-labial/que-faire.html"),
    ],
},
{
    "slug": "medicaments-et-soleil-quelles-precautions",
    "title": "Médicaments et soleil : quelles précautions prendre ?",
    "h1": "Médicaments et soleil : quelles précautions, et quand consulter ?",
    "description": "Médicaments et soleil : comment savoir si un traitement est photosensibilisant, les précautions à prendre, les signes d'une réaction et quand consulter.",
    "date": "2026-12-20",
    "category": "Soleil & été",
    "read": 5,
    "guide": None,
    "image": "/img/og/medicaments-et-soleil-quelles-precautions.jpg",
    "answer": """<p>Certains médicaments rendent la peau plus sensible au soleil : on les dit photosensibilisants. Avant une exposition, lisez la notice et demandez à votre pharmacien ou à votre médecin si votre traitement est concerné ; si c'est le cas, évitez le soleil ou protégez-vous avec des vêtements couvrants, un chapeau et une crème solaire d'indice 50. En cas de rougeur ou de démangeaisons, demandez rapidement un avis médical ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Vacances au ski, voyage au soleil ou simple après-midi en terrasse : <strong>médicaments et soleil</strong> ne font pas toujours bon ménage. Certains traitements, pris par la bouche ou appliqués sur la peau, peuvent provoquer une réaction cutanée dès que l'on s'expose. Voici comment savoir si vous êtes concerné, quelles précautions prendre et quand consulter, d'après l'Agence nationale de sécurité du médicament (ANSM), l'Assurance Maladie (ameli.fr) et le Vidal.</p>

<h2>Qu'est-ce qu'un médicament photosensibilisant ?</h2>
<p>Le Vidal définit la photosensibilisation comme une réaction anormale de la peau, due à l'association d'un médicament et des rayons ultraviolets (UV), « parfois simplement la lumière du jour ». Il en distingue deux formes :</p>
<ul>
  <li>la <strong>phototoxicité</strong>, la plus fréquente : elle ressemble à un coup de soleil (rougeurs, brûlures, parfois cloques), survient quelques minutes à quelques heures après l'exposition et reste limitée aux zones exposées ;</li>
  <li>la <strong>photoallergie</strong>, beaucoup plus rare : elle ressemble à un eczéma ou à une urticaire, apparaît 5 à 21 jours après le début du traitement et peut s'étendre aux zones couvertes par les vêtements. En cas de nouvelle exposition, elle revient en 24 à 48 heures.</li>
</ul>
<p>Selon le Vidal, les médicaments pris par voie orale ou injectés provoquent surtout des réactions phototoxiques, et les produits appliqués sur la peau plutôt des photoallergies.</p>

<h2>Quels médicaments sont concernés ?</h2>
<p>La liste est longue. L'ANSM publie un document sur les principales familles de médicaments qui sensibilisent la peau au soleil, en précisant qu'il n'est pas exhaustif. On y trouve notamment :</p>
<ul>
  <li>par voie orale ou injectable : des anti-inflammatoires, des traitements de l'acné, de l'allergie, des infections et des mycoses, des médicaments pour le cœur ou l'hypertension, pour le diabète, et des traitements utilisés en neurologie ou en psychiatrie ;</li>
  <li>en application sur la peau : des gels anti-inflammatoires, des traitements de l'acné, des pommades contre l'allergie et des antiseptiques cutanés.</li>
</ul>
<p>Toutes les spécialités de ces familles ne sont pas concernées, et la sensibilité varie d'une personne à l'autre. D'autres produits du quotidien peuvent aussi jouer : l'Assurance Maladie invite à se méfier des parfums et des déodorants, qui peuvent provoquer une photoallergie, et le Vidal cite certaines plantes comme le millepertuis.</p>

<h2>Comment savoir si votre traitement est concerné ?</h2>
<ul>
  <li><strong>Regardez la boîte</strong> : d'après le Vidal, les médicaments photosensibilisants portent un pictogramme représentant un soleil partiellement voilé dans un triangle rouge. Sur les autres dessins de l'emballage, voyez notre article sur le <a href="/journal/pictogramme-voiture-medicament-conduite.html">pictogramme voiture</a>.</li>
  <li><strong>Lisez la notice</strong> : l'ANSM précise que l'information figure dans sa partie 2, celle des précautions à connaître avant de prendre le médicament.</li>
  <li><strong>Demandez à votre pharmacien ou à votre médecin</strong>, surtout avant un séjour à la montagne ou au soleil. Pensez à citer tous vos traitements, y compris ceux achetés sans ordonnance et ceux appliqués sur la peau.</li>
</ul>
<p>Une question sur une notice ? Vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair, sans remplacer votre pharmacien ni votre médecin.</p>

<h2>Médicaments et soleil : les précautions à prendre</h2>
<p>Si votre traitement est photosensibilisant, l'ANSM recommande :</p>
<ul>
  <li>d'<strong>éviter de s'exposer au soleil</strong>, même voilé, ainsi qu'aux UVA des cabines de bronzage ;</li>
  <li>si l'exposition est inévitable, de porter des <strong>vêtements couvrants</strong> et un <strong>chapeau</strong>, et d'appliquer une {{lien:Amazon creme solaire spf 50|crème solaire de haute protection (indice 50)}} sur les zones découvertes ;</li>
  <li>de garder ces précautions <strong>pendant le traitement et plusieurs jours après son arrêt</strong> : la durée dépend du temps que met le médicament à s'éliminer, votre pharmacien peut vous renseigner.</li>
</ul>
<p>Le Vidal ajoute un chapeau à large bord et des lunettes de soleil qui filtrent les UVA et les UVB. Ces conseils valent aussi en hiver : en altitude, la neige renvoie les UV, comme nous l'expliquons dans notre article sur <a href="/journal/soleil-au-ski-proteger-peau-yeux.html">le soleil au ski</a>.</p>
<p>Cas particulier signalé par l'ANSM : les <strong>gels anti-inflammatoires au kétoprofène</strong>. La zone traitée doit être protégée du soleil par un vêtement pendant toute la durée du traitement et pendant les deux semaines qui suivent son arrêt, et il faut bien se laver les mains après chaque application.</p>
<p>Enfin, ne modifiez pas un traitement prescrit de votre propre initiative avant un départ au soleil : parlez-en d'abord à votre médecin ou à votre pharmacien.</p>

<h2>Que faire en cas de réaction ?</h2>
<p>Les signes décrits par l'ANSM sont des rougeurs, des démangeaisons ou un coup de soleil avec cloques ; plus rarement, une réaction allergique peut toucher tout le corps. Si cela vous arrive :</p>
<ul>
  <li><strong>mettez-vous à l'abri du soleil</strong> et couvrez la zone touchée ;</li>
  <li><strong>contactez sans attendre votre médecin ou votre pharmacien</strong> : l'ANSM demande de les consulter immédiatement pour décider avec eux d'arrêter ou non le traitement, et le Vidal de ne pas le poursuivre sans avis médical ;</li>
  <li>avec un gel au kétoprofène, <strong>arrêtez immédiatement les applications</strong> si une réaction apparaît sur la zone traitée (ANSM) ;</li>
  <li>pour les gestes qui soulagent la peau, voyez notre article sur le <a href="/journal/coup-de-soleil-que-faire.html">coup de soleil</a>, sans appliquer de nouveau produit sans conseil.</li>
</ul>
<p>D'après le Vidal, la réaction disparaît généralement à l'arrêt du médicament et de l'exposition.</p>

<h2>Quand consulter ?</h2>
<p>Demandez un avis médical <strong>rapidement</strong> :</p>
<ul>
  <li>dès qu'une rougeur, des démangeaisons ou une éruption apparaissent après une exposition alors que vous prenez un médicament (ANSM, Assurance Maladie) ;</li>
  <li>si des cloques se forment ou si la réaction s'étend au-delà des zones exposées ;</li>
  <li>si la réaction ne s'améliore pas malgré l'arrêt de l'exposition ;</li>
  <li>pour un enfant, une femme enceinte ou une personne âgée, sans attendre.</li>
</ul>
<p>En cas de malaise, de gêne pour respirer, de gonflement du visage ou de réaction qui s'étend à tout le corps, appelez le <strong>15</strong> (Samu) ou le <strong>112</strong>. Vous pouvez aussi signaler un effet indésirable sur le portail officiel signalement-sante.gouv.fr.</p>
""",
    "faq": [
        ("Comment reconnaître un médicament photosensibilisant ?", "<p>D'après le Vidal, sa boîte porte un pictogramme représentant un soleil partiellement voilé dans un triangle rouge. La notice le mentionne aussi, dans sa partie 2 selon l'ANSM. En cas de doute, demandez à votre pharmacien.</p>"),
        ("Faut-il arrêter son traitement avant de partir au soleil ?", "<p>Ne le décidez pas seul. Parlez-en à votre médecin ou à votre pharmacien : ils vous diront si votre traitement est concerné et quelles précautions prendre. L'ANSM recommande surtout d'éviter l'exposition ou de bien se protéger.</p>"),
        ("Combien de temps après l'arrêt d'un médicament faut-il éviter le soleil ?", "<p>Cela dépend du médicament et du temps qu'il met à s'éliminer : l'ANSM et le Vidal parlent de plusieurs jours après l'arrêt. Pour les gels au kétoprofène, l'ANSM indique deux semaines. Votre pharmacien vous donnera le délai adapté.</p>"),
        ("Le risque existe-t-il aussi en hiver ou par temps couvert ?", "<p>Oui. Le Vidal précise que la simple lumière du jour suffit parfois, et l'ANSM recommande d'éviter le soleil même voilé. À la montagne, la neige renvoie les UV : la protection reste nécessaire.</p>"),
        ("La crème solaire suffit-elle si mon médicament est photosensibilisant ?", "<p>Non, pas à elle seule. L'ANSM conseille d'abord d'éviter l'exposition ; si elle est inévitable, la crème de haute protection (indice 50) complète les vêtements couvrants et le chapeau.</p>"),
    ],
    "sources": [
        ("ANSM : fortes chaleurs et médicaments, les bons réflexes (publié le 09/07/2024, mis à jour le 03/06/2026)", "https://ansm.sante.fr/dossiers-thematiques/produits-de-sante-en-ete/le-point-sur-vos-traitements"),
        ("ANSM : principales familles de médicaments qui sensibilisent la peau au soleil (PDF, 03/07/2025)", "https://ansm.sante.fr/uploads/2025/07/03/20250703-photosensibilisants-principales-familles-medicaments-4-2.pdf"),
        ("Vidal : médicaments et soleil (mis à jour le 16/06/2023)", "https://www.vidal.fr/medicaments/utilisation/prendre-traitement/medicaments-soleil.html"),
        ("Assurance Maladie : dangers du soleil, comment s'en protéger ? (10/03/2026)", "https://www.ameli.fr/assure/sante/themes/coup-soleil/prevention"),
    ],
},
{
    "slug": "fesses-rouges-bebe-que-faire",
    "title": "Fesses rouges de bébé : que faire et quand consulter ?",
    "h1": "Fesses rouges de bébé : que faire, et quand consulter ?",
    "description": "Fesses rouges de bébé (érythème fessier) : les bons gestes au change et à la toilette, ce qu'il vaut mieux éviter et les signes qui doivent faire consulter.",
    "date": "2026-12-18",
    "category": "Bébé & enfant",
    "read": 5,
    "guide": None,
    "image": "/img/og/fesses-rouges-bebe-que-faire.jpg",
    "answer": """<p>Les fesses rouges de bébé (érythème fessier) sont le plus souvent bénignes : changez la couche plus souvent, nettoyez à l'eau avec un nettoyant sans savon, séchez en tamponnant, laissez les fesses à l'air dès que possible et appliquez une crème protectrice pour le change. Consultez si les rougeurs persistent ou s'étendent après trois jours de soins, si bébé a de la fièvre, moins de six semaines, ou si la peau suinte ou se couvre de boutons. En cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Au moment du change, vous découvrez que votre <strong>bébé</strong> a les <strong>fesses rouges</strong>, et il pleure dès qu'on y touche. Cette irritation, que les médecins appellent érythème fessier ou dermite du siège, est très fréquente chez le nourrisson et guérit en général vite avec de bons gestes. Voici ce qu'il faut faire, ce qu'il vaut mieux éviter et quand consulter, d'après l'Assurance Maladie (ameli.fr), Santé.fr, le service public d'information en santé, et le Vidal.</p>

<h2>Pourquoi bébé a-t-il les fesses rouges ?</h2>
<p>L'Assurance Maladie définit l'érythème fessier comme une irritation de la peau des fesses due au <strong>contact prolongé avec les urines et les selles</strong>. Il peut apparaître dès la troisième semaine de vie et il est le plus fréquent entre 6 et 12 mois, notamment quand le bébé commence à s'asseoir et que la couche frotte davantage.</p>
<p>Plusieurs facteurs s'additionnent, selon l'Assurance Maladie :</p>
<ul>
  <li>l'ammoniaque des urines et l'<strong>acidité des selles</strong>, surtout en cas de diarrhée (voir nos conseils en cas de <a href="/journal/gastro-enfant-que-faire.html">gastro chez l'enfant</a>) ;</li>
  <li>les <strong>frottements</strong> de la couche ;</li>
  <li>des couches peu absorbantes ou des changes trop espacés, qui entretiennent chaleur, humidité et macération ;</li>
  <li>des produits de toilette irritants, comme les lingettes imprégnées de lotion ;</li>
  <li>un nettoyage insuffisant ou incomplet du siège.</li>
</ul>
<p>Santé.fr le rappelle : la peau du nourrisson s'irrite vite, mais elle guérit vite aussi, et les fesses rouges surviennent même avec des couches très absorbantes. Ce n'est pas un signe de négligence.</p>

<h2>Comment reconnaître un érythème fessier ?</h2>
<p>D'après l'Assurance Maladie, la rougeur est vive et dessine souvent une sorte de <strong>« W »</strong> sur l'intérieur des cuisses, les fesses et le pubis, c'est-à-dire les zones frottées par la couche. Le fond des plis et le pourtour de l'anus sont épargnés. La peau est d'abord sèche, puis peut devenir suintante, avec ou sans petits boutons.</p>
<p>Sans soins, la peau peut se retrouver à vif et douloureuse, et la rougeur s'étendre vers le bas du ventre et les plis. Une <strong>mycose</strong> peut aussi s'installer : les plis deviennent rouge vif, fissurés, couverts d'un enduit blanchâtre. Elle s'accompagne parfois d'un muguet, des plaques blanches dans la bouche. Dans ces situations, un avis médical est nécessaire.</p>

<h2>Au change : les bons gestes</h2>
<p>Pris dès les premières rougeurs, l'érythème fessier disparaît le plus souvent en trois ou quatre jours, indique l'Assurance Maladie. L'objectif est de limiter la macération et l'irritation :</p>
<ul>
  <li><strong>lavez-vous les mains</strong> avant et après chaque change ;</li>
  <li><strong>changez bébé souvent</strong> : au moins six fois par jour, et après chaque selle ;</li>
  <li>ne serrez pas trop la couche ;</li>
  <li><strong>laissez les fesses à l'air</strong> autant que possible, par exemple pendant les siestes ;</li>
  <li>si les rougeurs persistent, essayez des couches en coton jetables, une autre marque ou des couches très absorbantes ;</li>
  <li>avec des couches lavables, utilisez une lessive non allergisante et rincez bien ;</li>
  <li>évitez le body, qui frotte, et les pantalons serrés, qui retiennent l'humidité.</li>
</ul>

<h2>À la toilette : douceur et peau bien sèche</h2>
<p>L'Assurance Maladie conseille un bain chaque jour et, à chaque change, un nettoyage <strong>à l'eau avec un nettoyant sans savon</strong>, avec un gant de toilette propre à chaque fois. On rince, puis on <strong>sèche en tamponnant</strong>, sans frotter. Chez la petite fille, on nettoie d'avant en arrière ; chez le petit garçon, on prend soin de bien dégager les plis.</p>
<p>Elle recommande ensuite d'appliquer, au moins une fois par jour avant la nuit, une crème réparatrice au cuivre ou au zinc. Santé.fr parle de produits qui isolent la peau de l'humidité, disponibles sans ordonnance. Certains de ces produits sont des médicaments, d'autres de simples soins d'hygiène comme une {{lien:Amazon creme change bebe|crème pour le change}} : demandez à votre pharmacien lequel convient à votre bébé et lisez la notice. Santé.fr signale que la lanoline, présente dans certaines pommades, peut provoquer des réactions allergiques.</p>
<p>Ce qu'il vaut mieux éviter tant que les fesses sont rouges, selon l'Assurance Maladie :</p>
<ul>
  <li>les <strong>lingettes</strong> ;</li>
  <li>les produits parfumés ou contenant de l'alcool ;</li>
  <li>le <strong>talc</strong>, à ne jamais utiliser.</li>
</ul>
<p>Votre bébé a aussi des plaques sur le cuir chevelu ? Lisez notre article sur les <a href="/journal/croutes-de-lait-bebe-que-faire.html">croûtes de lait</a>. Et pour une question sur les soins du change, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à préparer l'échange avec votre pharmacien ou votre médecin, sans les remplacer.</p>

<h2>Quand consulter ?</h2>
<p>L'Assurance Maladie recommande de consulter votre médecin traitant ou le pédiatre si :</p>
<ul>
  <li>l'érythème est apparu dans les <strong>six premières semaines de vie</strong> ;</li>
  <li>votre bébé a de la <strong>fièvre</strong> ;</li>
  <li>il perd du poids ou mange moins bien ;</li>
  <li>les rougeurs <strong>persistent ou s'étendent après trois jours de soins</strong>, par exemple vers le ventre ou le dos ;</li>
  <li>des croûtes, des cloques, des boutons, des pustules ou un suintement apparaissent : ils peuvent évoquer une mycose ou un impétigo ;</li>
  <li>vous voyez des <strong>dépôts blancs dans sa bouche</strong>, signe possible de muguet.</li>
</ul>
<p>Santé.fr et le Vidal ajoutent : consultez dans les jours qui viennent si l'érythème est pénible pour le bébé, si des lésions blanchâtres ou jaunâtres apparaissent, ou si des rougeurs touchent aussi les plis du cou, les aisselles ou l'arrière des oreilles. Le médecin vérifie qu'il ne s'agit pas d'un autre problème de peau et prescrit, si besoin, un traitement adapté.</p>
<p>Si l'état de votre bébé vous inquiète (bébé très abattu, difficile à réveiller, qui respire mal ou refuse de boire), appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong>.</p>

<h2>Comment éviter que ça revienne ?</h2>
<p>Les mêmes gestes servent de prévention : des changes fréquents, le plus tôt possible après les selles, une peau bien séchée et des vêtements qui laissent respirer. Santé.fr conseille de préférer le coton aux pyjamas en matière synthétique et d'éviter les lingettes chez un bébé qui a tendance à avoir les fesses rouges. Si les rougeurs reviennent souvent, une réaction à une matière ou à un parfum est possible : changer de marque de couches peut aider. Parlez-en à votre médecin si les épisodes se répètent, il recherchera une cause.</p>
""",
    "faq": [
        ("Combien de temps durent les fesses rouges de bébé ?", "<p>Avec des soins commencés dès les premières rougeurs, l'érythème fessier disparaît le plus souvent en trois ou quatre jours (Assurance Maladie). S'il persiste ou s'étend après trois jours de soins, consultez.</p>"),
        ("Peut-on utiliser des lingettes quand bébé a les fesses rouges ?", "<p>Mieux vaut les éviter : l'Assurance Maladie conseille de nettoyer à l'eau avec un nettoyant sans savon, puis de rincer et de sécher en tamponnant. Santé.fr déconseille aussi les lingettes aux bébés qui ont tendance à avoir les fesses rouges.</p>"),
        ("Faut-il mettre du talc sur les fesses rouges ?", "<p>Non. L'Assurance Maladie indique de ne jamais utiliser de talc. Elle conseille plutôt une crème réparatrice au cuivre ou au zinc ; votre pharmacien peut vous aider à choisir.</p>"),
        ("Quelle crème mettre sur les fesses rouges de bébé ?", "<p>L'Assurance Maladie cite les crèmes réparatrices au cuivre ou au zinc, et Santé.fr les produits qui isolent la peau de l'humidité. Certains sont des médicaments : demandez conseil à votre pharmacien et lisez la notice.</p>"),
        ("Comment savoir si c'est une mycose ?", "<p>Des plis rouge vif, fissurés, avec un enduit blanchâtre ou de petites pustules en bordure peuvent évoquer une mycose du siège, parfois associée à des plaques blanches dans la bouche (Assurance Maladie). Seul un médecin peut le confirmer : consultez.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : que faire si votre nourrisson a les fesses rouges ? (19/06/2023)", "https://www.ameli.fr/assure/sante/themes/erytheme-fessier-du-nourisson-fesses-rouges/bons-reflexes-que-faire"),
        ("Assurance Maladie : érythème fessier du nourrisson, symptômes, causes et évolution (29/04/2026)", "https://www.ameli.fr/assure/sante/themes/erytheme-fessier-du-nourisson-fesses-rouges/reconnaitre-erytheme-fessier-nourrisson"),
        ("Santé.fr : fesses rouges du nourrisson (mis à jour le 12/08/2026)", "https://www.sante.fr/fesses-rouges-du-nourrisson"),
        ("Vidal : comment réagir en cas de fesses rouges ? (mis à jour le 28/03/2023)", "https://www.vidal.fr/maladies/chez-les-enfants/fesses-rouges-nourrisson/que-faire.html"),
    ],
},
{
    "slug": "pictogramme-voiture-medicament-conduite",
    "title": "Pictogramme voiture sur un médicament : que signifie-t-il ?",
    "h1": "Pictogramme voiture sur un médicament : que signifie-t-il, et peut-on conduire ?",
    "description": "Pictogramme voiture jaune, orange ou rouge sur un médicament : ce que veut dire chaque niveau, les bons réflexes avant de conduire et à qui demander conseil.",
    "date": "2026-12-17",
    "category": "Bon usage",
    "read": 5,
    "guide": None,
    "image": "/img/og/pictogramme-voiture-medicament-conduite.jpg",
    "answer": """<p>Le pictogramme voiture sur un médicament signale qu'il peut gêner la conduite : niveau 1 (jaune), soyez prudent et lisez la notice ; niveau 2 (orange), ne conduisez pas sans l'avis d'un professionnel de santé ; niveau 3 (rouge), ne conduisez pas. Dans le doute, demandez à votre pharmacien ou à votre médecin avant de prendre le volant, et en cas d'urgence appelez le 15 ou le 112.</p>""",
    "body": """
<p>Un rhume avant de partir en famille, un trajet de nuit pour les fêtes, un mal des transports à prévenir : en décembre, on prend souvent la route avec une boîte de médicaments dans le sac. Sur certaines boîtes figure un <strong>pictogramme voiture</strong> dans un triangle coloré. Ce petit dessin n'est pas décoratif : il indique que le <strong>médicament</strong> peut diminuer votre capacité à conduire. Voici comment le lire et quels réflexes adopter, d'après l'Agence nationale de sécurité du médicament (ANSM) et le Vidal.</p>

<h2>D'où vient ce pictogramme voiture ?</h2>
<p>Selon le Vidal, les médicaments susceptibles d'interférer avec la conduite portent depuis 1999 un pictogramme représentant une voiture dans un triangle. Depuis 2005, il existe en <strong>trois versions</strong>, selon le niveau de risque. Le Vidal indique qu'environ un tiers des médicaments commercialisés en porte un.</p>
<p>Ces médicaments peuvent provoquer de la somnolence, des vertiges, des troubles de la vision ou ralentir les réflexes. Or, rappelle le Vidal, quelques dixièmes de seconde de retard au volant peuvent avoir des conséquences graves. Le pictogramme concerne aussi bien des médicaments sur ordonnance que <strong>certains médicaments vendus sans ordonnance</strong>.</p>

<h2>Niveau 1, 2 ou 3 : ce que dit chaque couleur</h2>
<ul>
  <li><strong>Niveau 1, fond jaune</strong> : « Soyez prudent. Ne pas conduire sans avoir lu la notice. » Le risque est faible et dépend surtout de la sensibilité de chacun. La notice précise dans quels cas s'abstenir de conduire.</li>
  <li><strong>Niveau 2, fond orange</strong> : « Soyez très prudent. Ne pas conduire sans l'avis d'un professionnel de santé. » La compatibilité avec la conduite s'évalue au cas par cas avec le médecin ou le pharmacien.</li>
  <li><strong>Niveau 3, fond rouge</strong> : « Attention, danger : ne pas conduire. Pour la reprise de la conduite, demandez l'avis d'un médecin. » L'incapacité est en général temporaire, mais c'est le médecin qui dit quand reprendre le volant.</li>
</ul>
<p>Pas de pictogramme ne veut pas dire « aucun effet possible » : la <strong>notice</strong> reste la référence. Gardez-la toujours avec la boîte, comme nous le conseillons pour <a href="/journal/comment-conserver-ses-medicaments.html">bien conserver ses médicaments</a>.</p>

<h2>Quels médicaments sont concernés ?</h2>
<p>L'ANSM cite, parmi les médicaments de niveau 3, la plupart des somnifères, de nombreux tranquillisants, les anesthésiques généraux et les collyres qui dilatent la pupille. En niveau 2, on trouve par exemple certains antidépresseurs, antidouleurs, tranquillisants, traitements du diabète, de la maladie de Parkinson ou de l'épilepsie, ainsi que <strong>certains médicaments contre l'allergie et le rhume des foins</strong> et <strong>contre le mal des transports</strong>.</p>
<p>Côté armoire à pharmacie de l'hiver, le Vidal signale que certains médicaments contre le <strong>rhume ou la toux</strong> peuvent gêner la conduite, notamment ceux qui associent un antihistaminique sédatif, et que certains sirops contiennent de l'alcool. Le niveau exact dépend du produit : seule la boîte et la notice font foi.</p>

<h2>Les bons réflexes avant de prendre la route</h2>
<ul>
  <li><strong>Regardez la boîte</strong> et lisez la notice avant de conduire, même pour un médicament acheté sans ordonnance.</li>
  <li><strong>Dites que vous conduisez</strong> à votre médecin ou à votre pharmacien : l'ANSM le recommande, car ils peuvent parfois proposer une alternative ou adapter le moment de la prise.</li>
  <li>Soyez particulièrement vigilant <strong>en début de traitement</strong>, lors d'un changement de dose, d'un ajout de médicament ou d'un arrêt. L'ANSM conseille d'attendre quelques jours pour connaître les effets avant de conduire.</li>
  <li>N'arrêtez jamais un traitement quotidien de vous-même pour pouvoir conduire : parlez-en d'abord à votre médecin.</li>
  <li><strong>Pas d'alcool</strong> avec ces médicaments : selon l'ANSM, même une consommation modérée peut, associée à certains médicaments, altérer la conduite. Un point à garder en tête pendant les repas de fêtes.</li>
  <li>Méfiez-vous du <strong>lendemain</strong> : les effets sédatifs peuvent durer plusieurs heures, voire jusqu'au jour suivant, surtout avec les somnifères. Le café masque la fatigue mais ne rend pas l'aptitude à conduire, rappelle l'ANSM.</li>
  <li>Pour un long trajet, le Vidal conseille, avec un médicament de niveau 2 ou 3 autorisé par le médecin, d'éviter les longs parcours monotones et de faire des pauses régulières.</li>
</ul>
<p>Si quelqu'un d'autre peut conduire, laissez-lui le volant. Et pour une question rapide sur une boîte que vous avez sous la main, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair sans remplacer votre pharmacien ni votre médecin.</p>

<h2>Quand consulter ?</h2>
<p>Demandez l'avis de votre médecin ou de votre pharmacien :</p>
<ul>
  <li>avant de conduire avec un médicament de <strong>niveau 2</strong>, ou pour savoir quand reprendre le volant après un médicament de <strong>niveau 3</strong> ;</li>
  <li>si vous ressentez de la <strong>somnolence</strong>, des vertiges, une vision trouble ou des difficultés de concentration après une prise ;</li>
  <li>si vous prenez <strong>plusieurs médicaments</strong> en même temps, ou si un traitement vient d'être commencé, modifié ou arrêté ;</li>
  <li>si votre traitement quotidien vous semble incompatible avec vos trajets : le médecin peut réévaluer la situation.</li>
</ul>
<p>Au volant, si vous vous sentez somnolent ou mal, <strong>arrêtez-vous dès que possible</strong> dans un endroit sûr. En cas de malaise, de réaction inhabituelle après une prise ou d'accident, appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong>. Un dimanche ou un jour férié, trouvez la <a href="/journal/pharmacie-de-garde-comment-la-trouver.html">pharmacie de garde</a> la plus proche pour un conseil.</p>
""",
    "faq": [
        ("Que veut dire le pictogramme voiture sur une boîte de médicament ?", "<p>Il signale que le médicament peut diminuer la capacité à conduire. Il existe trois niveaux : jaune (niveau 1, prudence et lecture de la notice), orange (niveau 2, avis d'un professionnel de santé avant de conduire) et rouge (niveau 3, ne pas conduire) (ANSM, Vidal).</p>"),
        ("Peut-on conduire avec un médicament de niveau 1 ?", "<p>En général oui, mais avec prudence et après avoir lu la notice : le risque est faible et dépend de la sensibilité de chacun. La notice précise les situations où il faut s'abstenir de conduire (Vidal).</p>"),
        ("Un médicament sans ordonnance peut-il empêcher de conduire ?", "<p>Oui. Certains médicaments en vente libre, par exemple contre l'allergie, le rhume ou le mal des transports, portent un pictogramme. Regardez la boîte, lisez la notice et demandez conseil à votre pharmacien en précisant que vous conduisez (ANSM, Vidal).</p>"),
        ("Combien de temps attendre avant de reprendre le volant ?", "<p>Cela dépend du médicament et de la personne : pour un niveau 3, c'est le médecin qui indique quand reprendre la conduite. L'ANSM rappelle que les effets sédatifs peuvent durer jusqu'au lendemain, surtout avec les somnifères.</p>"),
        ("Un café suffit-il pour conduire après un médicament qui endort ?", "<p>Non. Selon l'ANSM, la caféine masque la fatigue mais ne rétablit pas les capacités de conduite. Si vous êtes somnolent, ne prenez pas le volant.</p>"),
    ],
    "sources": [
        ("ANSM : médicaments et conduite (06/06/2023)", "https://ansm.sante.fr/dossiers-thematiques/medicaments-et-conduite"),
        ("Vidal : comment savoir si un médicament peut affecter la conduite automobile ? (mis à jour le 10/01/2022)", "https://www.vidal.fr/medicaments/utilisation/prendre-traitement/medicaments-conduite-voiture/indications-emballages.html"),
        ("Vidal : médicaments et conduite automobile, les risques (mis à jour le 10/01/2022)", "https://www.vidal.fr/medicaments/utilisation/prendre-traitement/medicaments-conduite-voiture/risques.html"),
    ],
},
{
    "slug": "crampes-nocturnes-que-faire",
    "title": "Crampes la nuit : que faire et quand consulter ?",
    "h1": "Crampes la nuit : que faire, et quand consulter ?",
    "description": "Crampe au mollet qui réveille la nuit : les gestes qui soulagent, les étirements avant le coucher, la bonne position au lit et quand consulter. Conseils ameli.",
    "date": "2026-12-16",
    "category": "Sommeil & bien-être",
    "read": 5,
    "guide": "bouillotte-coussin-chauffant-poche-chaud-froid",
    "image": "/img/og/crampes-nocturnes-que-faire.jpg",
    "answer": """<p>Pendant une crampe la nuit, étirez le muscle : pour le mollet, jambe tendue, ramenez la pointe du pied vers vous, puis levez-vous et marchez quelques pas en massant. La chaleur et le massage aident aussi. Consultez votre médecin si les crampes se répètent et troublent votre sommeil, si une douleur persiste après la crampe ou si elles sont apparues avec un nouveau traitement. En cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Réveillé en pleine nuit par un mollet dur comme du bois et une douleur qui coupe le souffle : les <strong>crampes nocturnes</strong> sont fréquentes et, la plupart du temps, sans gravité. Elles peuvent pourtant gâcher les nuits quand elles reviennent souvent. Voici les gestes qui soulagent, comment limiter les récidives et quand consulter, d'après l'Assurance Maladie (ameli.fr), Santé.fr, le service public d'information en santé, et le Vidal.</p>

<h2>Qu'est-ce qu'une crampe nocturne ?</h2>
<p>L'Assurance Maladie définit la crampe comme une « contraction douloureuse, soudaine et involontaire d'un ou de plusieurs muscles ». Elle commence brutalement, sans signe annonciateur : le muscle devient très douloureux, raide, parfois déformé, et les orteils peuvent se tordre. Elle dure généralement <strong>moins de 15 minutes</strong>, peut revenir plusieurs fois, et le muscle peut rester sensible pendant plusieurs heures, jusqu'à 24 heures.</p>
<p>La nuit, elle touche surtout le <strong>mollet et le pied</strong> et réveille la personne, qui doit se lever, marcher ou étirer le muscle. Selon l'Assurance Maladie, ces crampes deviennent plus fréquentes avec l'âge et pendant la grossesse, surtout au troisième trimestre. Les sportifs y sont aussi plus exposés.</p>

<h2>D'où viennent ces crampes ?</h2>
<p>Le plus souvent, <strong>aucune cause particulière</strong> n'est trouvée : on parle de crampes idiopathiques, bénignes même si elles altèrent la qualité de vie. L'Assurance Maladie cite cependant plusieurs facteurs qui peuvent les favoriser :</p>
<ul>
  <li>la <strong>déshydratation</strong>, notamment après une transpiration abondante ;</li>
  <li>un effort intense, prolongé ou mal préparé, dans les heures qui suivent ;</li>
  <li>certains <strong>médicaments</strong> : diurétiques, laxatifs, certains traitements contre le cholestérol ou l'ostéoporose, entre autres. Consultez la notice, mais <strong>n'arrêtez jamais un traitement</strong> sans l'avis de votre médecin ;</li>
  <li>certaines maladies : maladie rénale chronique, hypothyroïdie, diabète, cirrhose, maladies neurologiques.</li>
</ul>

<h2>Pendant la crampe : les gestes qui soulagent</h2>
<p>Le réflexe clé est d'<strong>étirer le muscle</strong> contracté. Pour une crampe du mollet :</p>
<ul>
  <li>jambe tendue, <strong>ramenez la pointe du pied vers vous</strong> ; Santé.fr et le Vidal conseillent de saisir les orteils et de tirer prudemment le pied vers le genou ;</li>
  <li>levez-vous et marchez quelques minutes ; l'Assurance Maladie suggère de marcher sur les talons, et Santé.fr de faire quelques flexions des jambes ;</li>
  <li><strong>massez</strong> doucement le muscle ;</li>
  <li>appliquez de la <strong>chaleur</strong> sur le muscle tendu (bain chaud, sachet chauffant, coussin chauffant, selon Santé.fr). Un {{lien:Amazon coussin chauffant graines|coussin chauffant aux graines}} se réchauffe vite ; vérifiez toujours sa température avant de le poser sur la peau ;</li>
  <li>buvez un verre d'eau, l'Assurance Maladie conseillant de boire abondamment.</li>
</ul>
<p>Si la douleur persiste, un antidouleur peut être envisagé pour une durée limitée : demandez conseil à votre pharmacien et lisez la notice. Notre guide <a href="/guides/bouillotte-coussin-chauffant-poche-chaud-froid.html">bouillotte, coussin chauffant ou poche chaud-froid</a> vous aide à choisir l'accessoire adapté.</p>

<h2>Le soir et au lit : limiter les récidives</h2>
<p>L'Assurance Maladie recommande d'<strong>étirer avant le coucher</strong> les muscles habituellement touchés :</p>
<ul>
  <li><strong>Mollet</strong> : face à un mur, à environ un mètre, penchez-vous vers lui en gardant les talons au sol, tenez 10 secondes, relâchez 5 secondes, puis recommencez.</li>
  <li><strong>Arrière de la cuisse</strong> : posez la jambe tendue sur une chaise et penchez le buste vers l'avant.</li>
</ul>
<p>Au lit, évitez que la <strong>pointe du pied reste tendue</strong> : sur le ventre, laissez dépasser les pieds du bout du lit ou glissez un coussin sous les tibias ; sur le dos, calez la plante du pied contre un coussin au fond du lit, à angle droit avec la jambe.</p>
<p>Dans la journée, buvez régulièrement sans attendre la soif. L'Assurance Maladie conseille une alimentation variée, riche en magnésium (riz, pain complet, noix, bananes, soja germé). Santé.fr ajoute, pour les crampes nocturnes à répétition, de boire suffisamment. Côté sport, échauffez-vous progressivement et étirez-vous après l'effort. Et pour retrouver de bonnes nuits, lisez aussi nos conseils pour <a href="/journal/comment-mieux-dormir.html">mieux dormir</a>.</p>

<h2>Quand consulter ?</h2>
<p>Une crampe isolée, de temps en temps, ne nécessite généralement pas de consultation. L'Assurance Maladie et Santé.fr conseillent de voir un médecin, dans les jours qui viennent, si :</p>
<ul>
  <li>les crampes <strong>se répètent, troublent le sommeil</strong> ou cèdent de plus en plus difficilement ;</li>
  <li>une <strong>forte douleur persiste</strong> après la disparition de la crampe ;</li>
  <li>des douleurs musculaires sont apparues avec un <strong>nouveau traitement</strong>, notamment contre le cholestérol ;</li>
  <li>vous avez une maladie chronique, ou vous suivez un régime pauvre en sel ou un traitement diurétique ;</li>
  <li>les symptômes sont inhabituels : douleur sans contraction du muscle, fièvre.</li>
</ul>
<p>Consultez <strong>sans attendre</strong> si le pied devient froid et blanc, ou si la jambe est chaude et gonflée : ce ne sont pas des signes de crampe ordinaire. En cas d'urgence, appelez le <strong>15</strong> ou le <strong>112</strong>. Pendant la grossesse, parlez de vos crampes à la sage-femme ou au médecin qui vous suit avant de prendre quoi que ce soit.</p>
<p>Le médecin cherche une cause (médicament, maladie) et adapte le traitement si besoin. Pour une question rapide, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair sans remplacer votre pharmacien ni votre médecin.</p>
""",
    "faq": [
        ("Que faire quand une crampe au mollet réveille la nuit ?", "<p>Étirer le muscle : jambe tendue, ramenez la pointe du pied vers vous (ou tirez doucement les orteils vers le genou), puis levez-vous, marchez quelques pas et massez. La chaleur aide aussi (Assurance Maladie, Santé.fr).</p>"),
        ("Comment éviter les crampes nocturnes ?", "<p>Étirez mollets et cuisses avant le coucher, évitez de dormir la pointe du pied tendue, buvez régulièrement dans la journée et gardez une alimentation variée. Après le sport, pensez aux étirements (Assurance Maladie).</p>"),
        ("Faut-il prendre du magnésium contre les crampes ?", "<p>L'Assurance Maladie conseille une alimentation riche en magnésium (riz, pain complet, noix, bananes), notamment pour les sportifs et les femmes enceintes. Avant de prendre un complément ou un médicament, demandez l'avis de votre pharmacien ou de votre médecin.</p>"),
        ("Les crampes nocturnes sont-elles graves ?", "<p>Le plus souvent non : aucune cause n'est trouvée dans la majorité des cas. Consultez si elles se répètent et gênent le sommeil, si une douleur persiste après la crampe ou si elles ont commencé avec un nouveau traitement.</p>"),
        ("Un médicament peut-il donner des crampes ?", "<p>Oui, selon l'Assurance Maladie : diurétiques, laxatifs, certains traitements du cholestérol ou de l'ostéoporose, entre autres. Ne l'arrêtez pas de vous-même : parlez-en à votre médecin, qui pourra l'adapter.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : crampes, que faire et quand consulter ? (12/08/2025)", "https://www.ameli.fr/assure/sante/themes/crampes-musculaires/que-faire-crampes"),
        ("Assurance Maladie : comprendre les crampes musculaires (12/08/2025)", "https://www.ameli.fr/assure/sante/themes/crampes-musculaires/definition-fsymptomes-causes"),
        ("Assurance Maladie : traitement des crampes musculaires (12/08/2025)", "https://www.ameli.fr/assure/sante/themes/crampes-musculaires/traitement"),
        ("Santé.fr : douleurs musculaires, crampes et courbatures (mis à jour le 12/08/2026)", "https://www.sante.fr/douleurs-musculaires-crampes-et-courbatures"),
        ("Vidal : que faire en cas de courbatures ou de crampes ? (mis à jour le 14/09/2023)", "https://www.vidal.fr/maladies/appareil-locomoteur/douleurs-musculaires-crampes-courbatures/que-faire.html"),
    ],
},
{
    "slug": "entorse-de-la-cheville-que-faire",
    "title": "Entorse de la cheville : que faire et quand consulter ?",
    "h1": "Entorse de la cheville : que faire, et quand consulter ?",
    "description": "Entorse de la cheville : la reconnaître, les bons réflexes (règle GREC), ce qu'il faut éviter et quand consulter dans les 24 heures. Conseils ameli et Santé.fr.",
    "date": "2026-12-15",
    "category": "Trousse & premiers soins",
    "read": 5,
    "guide": "bouillotte-coussin-chauffant-poche-chaud-froid",
    "image": "/img/og/entorse-de-la-cheville-que-faire.jpg",
    "answer": """<p>Après une entorse de la cheville, arrêtez tout de suite l'activité et appliquez la règle GREC : glace (avec un linge), repos, élévation de la jambe et compression légère. Consultez dans les 24 heures si la douleur est intense, si vous ne pouvez pas poser le pied, si la cheville gonfle vite ou si vous avez entendu un craquement. En cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Un trottoir glissant, une marche ratée, un creux du sol en randonnée : l'<strong>entorse de la cheville</strong> arrive souvent sur un simple faux pas, et l'hiver, avec ses sols mouillés ou gelés, n'arrange rien. La plupart sont bénignes, mais une entorse mal soignée peut récidiver. Voici comment la reconnaître, les bons réflexes et quand consulter, d'après l'Assurance Maladie (ameli.fr) et Santé.fr, le service public d'information en santé.</p>

<h2>Qu'est-ce qu'une entorse de la cheville ?</h2>
<p>Une entorse est une lésion des <strong>ligaments</strong>, ces attaches solides qui maintiennent l'articulation. À la cheville, elle survient le plus souvent quand le pied se tord vers l'intérieur lors d'une torsion brutale, souvent sans chute. Selon l'Assurance Maladie, l'entorse du ligament latéral externe, sans fracture, représente 90 % des cas.</p>
<p>L'Assurance Maladie cite plusieurs situations qui la favorisent :</p>
<ul>
  <li>la <strong>marche ou la course sur un terrain glissant ou irrégulier</strong> ;</li>
  <li>les sports de contact et de pivot, avec des changements de direction brusques ;</li>
  <li>des <strong>chaussures instables</strong> (talons hauts), inadaptées ou usées ;</li>
  <li>certaines particularités du pied, comme le pied plat ;</li>
  <li>la fatigue, l'alcool ou une maladie qui perturbent la coordination.</li>
</ul>

<h2>Comment reconnaître sa gravité ?</h2>
<p>Santé.fr et l'Assurance Maladie distinguent trois stades :</p>
<ul>
  <li><strong>Entorse bénigne</strong> (la « foulure ») : le ligament est étiré sans être rompu. La douleur et le gonflement restent modérés et la cheville bouge encore.</li>
  <li><strong>Entorse moyenne</strong> : une partie du ligament est déchirée. La douleur est plus intense, la cheville gonfle vite, un bleu (ecchymose) apparaît en quelques heures et l'appui devient douloureux, voire impossible.</li>
  <li><strong>Entorse grave</strong> : rupture complète du ligament, parfois avec un arrachement osseux. Douleur immédiate et violente, parfois avec un malaise, gonflement immédiat, cheville instable et difficile à utiliser.</li>
</ul>
<p>Une entorse peut aussi cacher une <strong>fracture</strong>. Seul un médecin peut évaluer la gravité. Chez l'enfant, l'Assurance Maladie précise qu'une radiographie est indispensable, car une torsion peut en réalité être une fracture du cartilage de croissance.</p>

<h2>Les bons réflexes : la règle GREC</h2>
<p>Le premier geste est d'<strong>arrêter immédiatement</strong> l'activité : continuer à marcher ou à jouer peut aggraver les lésions. Appliquez ensuite la règle <strong>GREC</strong>, recommandée par l'Assurance Maladie et Santé.fr :</p>
<ul>
  <li><strong>G comme Glace</strong> : refroidissez la cheville environ 20 minutes avec une poche de froid, en mettant toujours un linge entre la glace et la peau pour éviter une brûlure. Une {{lien:Amazon poche chaud froid|poche chaud-froid réutilisable}} rangée au congélateur rend service dans la trousse de la maison ;</li>
  <li><strong>R comme Repos</strong> : évitez de forcer sur la cheville ;</li>
  <li><strong>E comme Élévation</strong> : surélevez la jambe, par exemple sur un coussin, pour limiter le gonflement ;</li>
  <li><strong>C comme Compression</strong> : bandez la cheville avec une bande élastique, <strong>sans trop serrer</strong>, en attendant la consultation.</li>
</ul>
<p>Pour comparer les accessoires chaud et froid, consultez notre guide <a href="/guides/bouillotte-coussin-chauffant-poche-chaud-froid.html">bouillotte, coussin chauffant ou poche chaud-froid</a>. Retenez que juste après un choc, c'est le <strong>froid</strong> qui convient, pas la chaleur.</p>

<h2>Douleur, maintien : demandez conseil au pharmacien</h2>
<p>Pour une entorse qui paraît bénigne, Santé.fr indique que le pharmacien peut conseiller une <strong>attelle</strong> ou une bande de maintien. L'Assurance Maladie cite la {{lien:Amazon chevillere elastique|chevillère élastique}} parmi les contentions possibles d'une entorse bénigne. Le choix du maintien dépend de la gravité : en cas de doute, faites d'abord examiner votre cheville.</p>
<p>Pour la douleur, l'Assurance Maladie mentionne les antidouleurs et les pommades anti-inflammatoires vendues sans ordonnance, <strong>après avis de votre pharmacien</strong>. Ces médicaments ont des contre-indications : ne prenez jamais deux anti-inflammatoires en même temps et lisez la notice. Santé.fr conseille d'<strong>éviter l'aspirine</strong>, qui peut aggraver les saignements. Et pour une question rapide, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair sans remplacer votre pharmacien ni votre médecin.</p>

<h2>Quand consulter ?</h2>
<p>L'Assurance Maladie conseille de <strong>consulter dans les 24 heures</strong> après une torsion de la cheville en cas de :</p>
<ul>
  <li>douleur intense, parfois avec un malaise, qui empêche de continuer l'activité ;</li>
  <li><strong>impossibilité de poser le pied</strong> par terre, boiterie ou difficulté à marcher ;</li>
  <li>gonflement qui s'étend à tout le pied en moins de 24 heures, avec parfois un bleu ;</li>
  <li><strong>craquement</strong> ou claquement au moment du choc, impression de déchirure ou de déboîtement ;</li>
  <li>cheville qui « a du jeu » ou ne fonctionne plus correctement ;</li>
  <li>douleur qui ne s'estompe pas rapidement.</li>
</ul>
<p>Santé.fr ajoute de consulter dans les jours qui suivent si rien ne s'améliore après 48 heures de soins à la maison. Consultez aussi pour un enfant qui s'est tordu la cheville. Le médecin évalue la gravité, ne prescrit une radiographie qu'en cas de suspicion de fracture, peut vous revoir après 3 à 5 jours, et propose si besoin une contention et des séances de kinésithérapie. Cette rééducation limite les récidives et l'instabilité de la cheville, selon l'Assurance Maladie.</p>
<p>En cas de déformation de la cheville, de plaie avec l'os visible, de malaise ou de perte de connaissance, appelez le <strong>15</strong> ou le <strong>112</strong>.</p>

<h2>Limiter le risque d'entorse</h2>
<p>Santé.fr recommande de porter des <strong>chaussures adaptées</strong>, de bien s'échauffer avant le sport sans forcer, d'adapter l'activité à ses capacités et, en cas de ligaments fragiles, de porter des bandes de maintien. En hiver, des chaussures stables qui tiennent bien sur les sols glissants aident à éviter le faux pas. Après une entorse, suivez la rééducation jusqu'au bout avant de reprendre le sport.</p>
""",
    "faq": [
        ("Que faire tout de suite après une entorse de la cheville ?", "<p>Arrêter l'activité, puis appliquer la règle GREC : glace (environ 20 minutes, avec un linge), repos, élévation de la jambe et compression avec une bande pas trop serrée (Assurance Maladie, Santé.fr).</p>"),
        ("Faut-il mettre du chaud ou du froid sur une entorse ?", "<p>Du froid. La glace, toujours protégée par un linge, fait partie de la règle GREC. La chaleur ne convient pas à une articulation qui vient d'être tordue et qui gonfle.</p>"),
        ("Comment savoir si c'est une entorse ou une fracture ?", "<p>On ne peut pas le savoir seul. Une douleur violente, l'impossibilité de poser le pied ou un craquement doivent faire consulter dans les 24 heures. Le médecin demande une radiographie s'il suspecte une fracture ; chez l'enfant, elle est indispensable (Assurance Maladie).</p>"),
        ("Peut-on marcher avec une entorse de la cheville ?", "<p>Le repos fait partie des premiers soins. Ensuite, c'est le médecin qui dit si l'appui est autorisé selon la douleur et la gravité ; des cannes peuvent aider à se déplacer (Assurance Maladie).</p>"),
        ("Quand consulter pour une cheville tordue ?", "<p>Dans les 24 heures en cas de douleur intense, d'appui impossible, de gonflement rapide, de craquement ou de cheville instable ; dans les jours qui suivent si rien ne s'améliore après 48 heures. En urgence, appelez le 15 ou le 112.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : entorse de la cheville, que faire et quand consulter ? (mis à jour le 02/07/2026)", "https://www.ameli.fr/assure/sante/themes/entorse-cheville/bons-reflexes-que-faire"),
        ("Assurance Maladie : entorse de la cheville, causes, stades de gravité et symptômes", "https://www.ameli.fr/assure/sante/themes/entorse-cheville/reconnaitre-entorse-cheville"),
        ("Assurance Maladie : entorse de la cheville, consultation et traitement (mis à jour le 03/07/2026)", "https://www.ameli.fr/assure/sante/themes/entorse-cheville/consultation-traitement"),
        ("Santé.fr : entorse (mis à jour le 13/08/2026)", "https://www.sante.fr/entorse"),
    ],
},
{
    "slug": "bouchon-de-cerumen-que-faire",
    "title": "Bouchon de cérumen : que faire et quand consulter ?",
    "h1": "Bouchon de cérumen : que faire, et quand consulter ?",
    "description": "Bouchon de cérumen : comment le reconnaître, pourquoi éviter le coton-tige et les bougies, nettoyer ses oreilles et quand consulter. Conseils Santé.fr et Vidal.",
    "date": "2026-12-14",
    "category": "Rhume & ORL",
    "read": 5,
    "guide": "bouchons-oreilles-mousse-cire-silicone",
    "image": "/img/og/bouchon-de-cerumen-que-faire.jpg",
    "answer": """<p>Un bouchon de cérumen donne une sensation d'oreille bouchée, souvent plus nette après la douche, et parfois une baisse de l'audition. Ne cherchez pas à le retirer avec un coton-tige ou une bougie auriculaire : seul un médecin peut confirmer le bouchon et le retirer sans risque. Consultez en cas de baisse de l'audition ou de douleur d'oreille ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Une oreille qui semble « pleine », un son étouffé après la douche : le <strong>bouchon de cérumen</strong> est une gêne fréquente, le plus souvent sans gravité. Encore faut-il éviter les mauvais réflexes, qui peuvent l'enfoncer davantage. Voici comment le reconnaître, ce que l'on peut faire soi-même et quand consulter, d'après Santé.fr (le service public d'information en santé) et le Vidal.</p>

<h2>Le cérumen, un nettoyant naturel de l'oreille</h2>
<p>Le cérumen n'est pas de la saleté. Santé.fr le décrit comme une matière grasse et jaune, fabriquée par des glandes de la peau du conduit auditif. Il piège les poussières et les particules étrangères, puis sort naturellement vers l'extérieur en emportant les petites peaux mortes. L'oreille se nettoie donc en grande partie toute seule.</p>
<p>Le problème survient quand le cérumen <strong>s'accumule</strong> au fond du conduit et forme un bouchon. Selon Santé.fr et le Vidal, plusieurs situations le favorisent :</p>
<ul>
  <li>le <strong>nettoyage au coton-tige</strong>, qui repousse le cérumen vers le fond : c'est une cause fréquente ;</li>
  <li>une production de cérumen plus importante, qui varie d'une personne à l'autre et au cours de la vie ;</li>
  <li>le port régulier de <strong>bouchons d'oreilles</strong> ou de prothèses auditives ;</li>
  <li>le travail en milieu poussiéreux ;</li>
  <li>un conduit auditif étroit, coudé ou très poilu, qui gêne l'évacuation naturelle.</li>
</ul>

<h2>Comment reconnaître un bouchon de cérumen ?</h2>
<p>Les signes décrits par Santé.fr et le Vidal sont :</p>
<ul>
  <li>une <strong>sensation d'oreille bouchée</strong>, qui s'accentue souvent après une douche ou une baignade (le cérumen gonfle au contact de l'eau) ;</li>
  <li>une <strong>baisse de l'audition</strong> du côté concerné ;</li>
  <li>parfois des <strong>bourdonnements</strong>, liés à la pression du bouchon.</li>
</ul>
<p>Attention : ces signes ne sont pas propres au bouchon. Une oreille bouchée peut aussi accompagner un rhume ou une otite. Le Vidal et Santé.fr rappellent que <strong>seul un médecin</strong>, en regardant dans l'oreille avec un otoscope, peut confirmer qu'il s'agit bien d'un bouchon de cérumen.</p>

<h2>Ce qu'il ne faut pas faire</h2>
<ul>
  <li><strong>Pas de coton-tige dans le conduit</strong> : il tasse le cérumen au fond de l'oreille au lieu de l'enlever.</li>
  <li><strong>Pas de bougie auriculaire</strong> : Santé.fr explique que cette méthode, censée « aspirer » le bouchon, est inefficace et peut provoquer des brûlures ; les ORL la déconseillent fortement. Le Vidal signale aussi des risques d'eczéma de contact ou d'aggravation du bouchon.</li>
  <li><strong>Pas d'objet pointu</strong> (épingle, trombone, ongle) : le conduit et le tympan sont fragiles.</li>
</ul>

<h2>Que peut-on faire soi-même ?</h2>
<p>Pour l'entretien courant, Santé.fr et le Vidal conseillent de <strong>nettoyer seulement l'entrée du conduit</strong>, par exemple avec un mouchoir en papier enroulé autour du petit doigt, sans aller plus loin. Un nettoyage tous les 8 à 10 jours suffit. Le Vidal mentionne aussi un jet d'eau tiède sous la douche ou un spray à base de sérum physiologique pour l'hygiène de l'oreille.</p>
<p>En pharmacie, il existe des <strong>solutions d'hygiène auriculaire</strong> qui aident à fragmenter le cérumen et à le garder humide, pour faciliter son évacuation naturelle. Selon le Vidal, l'automédication n'est envisageable que si vous avez <strong>déjà eu un bouchon confirmé par un médecin</strong> et que vous en reconnaissez les symptômes. Le Vidal précise de ne pas utiliser ces produits sans avis médical en cas de douleur d'oreille, d'aérateurs transtympaniques (les « yoyos »), de problèmes d'équilibre ou d'antécédents de chirurgie de l'oreille. Demandez conseil à votre pharmacien et suivez la notice du produit.</p>
<p>Vous portez souvent des bouchons d'oreilles pour dormir ou au travail ? Notre guide <a href="/guides/bouchons-oreilles-mousse-cire-silicone.html">bouchons d'oreilles : mousse, cire ou silicone</a> rappelle les bons gestes d'hygiène. En milieu poussiéreux, Santé.fr conseille plutôt des protections auditives de type casque que des bouchons. Et pour une question rapide, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair, sans remplacer votre pharmacien ni votre médecin.</p>

<h2>Chez le médecin : comment est retiré le bouchon ?</h2>
<p>Après avoir regardé dans l'oreille, le médecin (généraliste ou ORL) retire le bouchon avec un <strong>jet d'eau tiède</strong> ou un <strong>instrument adapté</strong>. Pour les personnes qui font souvent des bouchons, il peut prescrire une solution auriculaire qui ramollit le cérumen avant un lavage à la poire, en expliquant comment l'utiliser. Une fois retiré, le bouchon est généralement anodin, d'après Santé.fr et le Vidal.</p>

<h2>Quand consulter ?</h2>
<p>D'après Santé.fr et le Vidal, consultez un médecin dans les jours qui viennent :</p>
<ul>
  <li>en cas de <strong>baisse de l'audition</strong> ou de <strong>douleur d'oreille</strong> ;</li>
  <li>si l'automédication reste <strong>sans effet après 48 heures</strong> ;</li>
  <li>si les gouttes prescrites par votre médecin sont inefficaces ;</li>
  <li>si c'est la première fois : seul un examen permet d'être sûr qu'il s'agit d'un bouchon.</li>
</ul>
<p>Consultez aussi en cas d'écoulement de l'oreille, de fièvre, de vertiges, ou chez un enfant qui se plaint de l'oreille. En cas de perte brutale de l'audition, de vertige intense ou de malaise, appelez le <strong>15</strong> ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Comment savoir si j'ai un bouchon de cérumen ?", "<p>Une oreille qui paraît bouchée, surtout après la douche, une baisse de l'audition et parfois des bourdonnements peuvent l'évoquer. Mais seul un médecin, avec un otoscope, peut le confirmer : une otite ou un rhume donnent des signes proches (Santé.fr, Vidal).</p>"),
        ("Peut-on enlever un bouchon de cérumen avec un coton-tige ?", "<p>Non. Le coton-tige pousse le cérumen au fond du conduit et peut aggraver le bouchon. Santé.fr et le Vidal conseillent de nettoyer seulement l'entrée de l'oreille, par exemple avec un mouchoir enroulé autour du petit doigt.</p>"),
        ("Les bougies auriculaires sont-elles efficaces ?", "<p>Non. Santé.fr indique qu'elles sont inefficaces et peuvent provoquer des brûlures ; les ORL les déconseillent fortement. Le Vidal cite aussi un risque d'eczéma de contact ou d'aggravation du bouchon.</p>"),
        ("À quelle fréquence nettoyer ses oreilles ?", "<p>Selon Santé.fr et le Vidal, un nettoyage de l'entrée du conduit tous les 8 à 10 jours suffit, sans aller plus loin. Le cérumen s'évacue en grande partie tout seul.</p>"),
        ("Quand consulter pour une oreille bouchée ?", "<p>En cas de baisse de l'audition ou de douleur, si un produit d'hygiène reste sans effet après 48 heures, ou si c'est la première fois. Consultez aussi en cas d'écoulement, de fièvre ou de vertiges. En urgence, appelez le 15 ou le 112.</p>"),
    ],
    "sources": [
        ("Santé.fr : bouchon de cérumen (mis à jour le 13/08/2026)", "https://www.sante.fr/node/2055645"),
        ("Vidal : comment réagir en cas de bouchon de cérumen ? (mis à jour le 25/03/2021)", "https://www.vidal.fr/maladies/nez-gorge-oreilles/bouchon-cerumen/que-faire.html"),
        ("Vidal : le traitement du bouchon de cérumen (mis à jour le 25/03/2021)", "https://www.vidal.fr/maladies/nez-gorge-oreilles/bouchon-cerumen/traitements.html"),
    ],
},
{
    "slug": "poux-comment-s-en-debarrasser",
    "title": "Poux : comment s'en débarrasser efficacement ?",
    "h1": "Poux : comment s'en débarrasser, et quand consulter ?",
    "description": "Poux : comment les repérer, traiter toute la famille, passer le peigne fin, laver le linge et éviter la récidive. Les conseils de Santé.fr et du Vidal.",
    "date": "2026-12-13",
    "category": "Peau",
    "read": 5,
    "guide": None,
    "image": "/img/og/poux-comment-s-en-debarrasser.jpg",
    "answer": """<p>Pour se débarrasser des poux, on associe un produit antipoux, choisi avec le pharmacien et appliqué selon sa notice, à un peignage soigneux au peigne à dents très fines, puis une seconde application la semaine suivante. On traite toute la famille si besoin, on lave le linge de tête et la literie, et on prévient l'école. Consultez un médecin si les poux persistent malgré un traitement bien suivi ou si le cuir chevelu s'infecte ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Un enfant qui se gratte la tête, un mot de l'école : les <strong>poux</strong> font partie des petits tracas de l'hiver comme du reste de l'année. Ils sont gênants mais, comme le rappelle Santé.fr, inoffensifs en eux-mêmes ; le vrai risque vient du grattage, qui peut infecter la peau. Voici comment les repérer, s'en débarrasser et éviter qu'ils reviennent, d'après Santé.fr (le service public d'information en santé) et le Vidal.</p>

<h2>Comment savoir si c'est bien des poux ?</h2>
<p>Le signe qui alerte, ce sont les <strong>démangeaisons du cuir chevelu</strong>. Santé.fr décrit des poux gris de 2 à 4 mm et des <strong>lentes</strong> (les œufs) ovales, blanchâtres, d'environ 1 mm, collées près de la racine des cheveux. Cherchez-les à la lisière des cheveux, à la base du cou et derrière les oreilles, avec un peigne fin. Chez les jeunes enfants, les poux peuvent aussi se loger dans les sourcils et les cils.</p>
<p>Les poux ne sautent pas : ils passent d'une tête à l'autre par contact direct, ou par l'échange de bonnets, écharpes, taies d'oreiller, peignes, brosses ou barrettes. D'où leur présence fréquente en collectivité, surtout chez les enfants de 6 à 8 ans selon Santé.fr.</p>

<h2>Le traitement : produit antipoux et peigne fin</h2>
<p>Santé.fr indique que les insecticides ont été abandonnés à cause des résistances : les produits vendus aujourd'hui agissent de façon physique (par exemple à base de diméticone, d'huiles ou de cire). Il en existe beaucoup, chacun avec son mode d'emploi : demandez conseil à votre pharmacien, en lui précisant l'âge de l'enfant, une éventuelle grossesse ou un problème de peau, et suivez strictement la notice (durée de pose, rinçage, nombre d'applications).</p>
<p>Les grands principes communs, selon Santé.fr et le Vidal :</p>
<ul>
  <li>appliquer le produit <strong>au plus près de la racine</strong> des cheveux en massant le cuir chevelu ; les gels qui doivent rester plusieurs heures peuvent être protégés par un bonnet de piscine ;</li>
  <li><strong>renouveler l'application la semaine suivante</strong> : le Vidal parle de deux applications espacées de 7 à 10 jours, pour atteindre les poux sortis des lentes entre-temps ;</li>
  <li><strong>traiter toute la famille</strong> si d'autres personnes ont des poux, au même moment ;</li>
  <li>traiter vite : le traitement est plus efficace sur une infestation récente.</li>
</ul>

<h2>Bien passer le peigne fin</h2>
<p>Le produit ne suffit pas toujours à décoller les lentes. Le Vidal et Santé.fr recommandent un <strong>peigne spécial aux dents très serrées</strong>, comme un {{lien:Amazon peigne anti poux metal|peigne anti-poux en métal}}. Pour faciliter le retrait des lentes, on peut rincer les cheveux à l'eau vinaigrée (une cuillère à soupe de vinaigre dans un grand bol d'eau) ou poser une serviette chaude et humide sur la tête pendant 30 minutes.</p>
<p>Peignez sur cheveux mouillés, mèche par mèche, du cuir chevelu vers les pointes, en essuyant le peigne régulièrement. Le Vidal décrit un peignage long et soigneux, répété plusieurs fois par jour, pendant une période qui peut aller jusqu'à trois semaines. Couper les cheveux n'élimine pas les lentes, mais facilite les soins.</p>

<h2>Linge, maison, école : éviter la récidive</h2>
<ul>
  <li><strong>Laver à 60 °C</strong> si possible draps, taies, serviettes, bonnets et écharpes. Sinon, les enfermer une dizaine de jours dans un sac-poubelle fermé puis les laver à 40 °C, ou les placer 48 heures au congélateur (Santé.fr, Vidal).</li>
  <li><strong>Ne pas partager</strong> peignes, brosses et accessoires ; attacher les cheveux longs.</li>
  <li><strong>Prévenir l'école</strong> ou la crèche, pour que les autres familles vérifient aussi.</li>
  <li><strong>Pas de shampooing antipoux « préventif »</strong> : Santé.fr explique qu'ils n'ont pas montré d'intérêt et peuvent favoriser les résistances, et que l'efficacité des répulsifs préventifs n'est pas démontrée. Mieux vaut inspecter régulièrement la tête au peigne fin.</li>
</ul>
<p>Le week-end ou le soir, un pharmacien peut vous conseiller : voyez comment trouver <a href="/journal/pharmacie-de-garde-comment-la-trouver.html">une pharmacie de garde</a>. Et pour une question rapide, <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair, sans remplacer votre pharmacien ni votre médecin.</p>

<h2>Quand consulter ?</h2>
<p>Le Vidal conseille de consulter un médecin :</p>
<ul>
  <li>en cas de <strong>doute</strong> sur la nature de ce que vous voyez ;</li>
  <li>si le grattage a provoqué des <strong>lésions qui s'infectent</strong> (croûtes, suintement : c'est l'impétigo) ;</li>
  <li>si les <strong>poux persistent</strong> après un traitement bien suivi ;</li>
  <li>s'il s'agit de poux de corps ou de poux du pubis, qui relèvent d'une prise en charge médicale.</li>
</ul>
<p>Demandez aussi l'avis d'un médecin ou d'un pharmacien avant tout traitement chez un nourrisson, pendant la grossesse ou l'allaitement, ou si les paupières sont touchées. En cas d'urgence (réaction importante à un produit, gêne pour respirer, malaise), appelez le <strong>15</strong> ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Les poux sautent-ils d'une tête à l'autre ?", "<p>Non. Selon Santé.fr, les poux ne sautent pas : ils se transmettent par contact direct entre les têtes, ou par l'échange de bonnets, écharpes, taies d'oreiller, peignes, brosses ou barrettes.</p>"),
        ("Faut-il refaire le traitement contre les poux ?", "<p>Oui. Santé.fr et le Vidal conseillent une nouvelle application la semaine suivante ; le Vidal parle de deux applications espacées de 7 à 10 jours. Suivez la notice du produit choisi avec votre pharmacien.</p>"),
        ("Combien de temps un pou survit-il hors de la tête ?", "<p>D'après Santé.fr, un pou adulte survit jusqu'à un jour et demi hors du corps, et une lente jusqu'à six jours. D'où l'intérêt de laver ou d'isoler le linge de tête et la literie.</p>"),
        ("Les shampooings antipoux préventifs sont-ils utiles ?", "<p>Non : Santé.fr les déconseille, car ils n'ont pas montré d'intérêt et peuvent favoriser les résistances. L'efficacité des répulsifs préventifs n'est pas démontrée non plus. Mieux vaut vérifier régulièrement la tête au peigne fin.</p>"),
        ("Quand faut-il voir un médecin pour des poux ?", "<p>Si les poux persistent malgré un traitement bien suivi, si le cuir chevelu s'infecte à force de grattage, en cas de doute, ou pour des poux de corps ou du pubis (Vidal). Demandez aussi conseil avant de traiter un nourrisson ou pendant la grossesse.</p>"),
    ],
    "sources": [
        ("Santé.fr : tout savoir sur les poux (mis à jour le 13/08/2026)", "https://www.sante.fr/tout-savoir-surles-poux"),
        ("Vidal : comment réagir en cas de poux ? (mis à jour le 26/08/2025)", "https://www.vidal.fr/maladies/chez-les-enfants/poux/que-faire.html"),
    ],
},
{
    "slug": "coup-de-soleil-que-faire",
    "title": "Coup de soleil : que faire et quand consulter ?",
    "h1": "Coup de soleil : que faire, et quand faut-il consulter ?",
    "description": "Coup de soleil : les bons gestes (eau tempérée, hydratation), cloques à ne pas percer, zones fragiles, signes d'insolation et quand consulter un médecin.",
    "date": "2026-12-11",
    "category": "Soleil & été",
    "read": 5,
    "guide": None,
    "image": "/img/og/coup-de-soleil-que-faire.jpg",
    "answer": """<p>Un coup de soleil est une brûlure de la peau : arrêtez tout de suite l'exposition, rafraîchissez la zone environ 15 minutes à l'eau tempérée, buvez beaucoup et surveillez votre température. Ne percez pas les cloques et ne vous réexposez pas pendant plusieurs jours. Consultez si la brûlure est étendue, touche le visage, les mains ou les organes génitaux, ou s'accompagne de fièvre, de maux de tête ou de confusion ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Une après-midi en terrasse, une journée au ski ou à la plage, et le soir la peau est rouge, chaude et douloureuse : le <strong>coup de soleil</strong> est une vraie brûlure, et l'Assurance Maladie comme le Vidal demandent de la prendre en charge comme telle. Voici que faire, les erreurs à éviter et quand consulter, d'après ces deux sources officielles.</p>

<h2>Coup de soleil : les premiers gestes</h2>
<p>Quelle que soit l'intensité du coup de soleil, l'Assurance Maladie (ameli.fr) recommande les mêmes réflexes :</p>
<ul>
  <li><strong>Arrêter immédiatement l'exposition</strong> : rentrer, ou au moins se mettre à l'ombre et se couvrir.</li>
  <li><strong>Rafraîchir la peau</strong> avec de l'eau du robinet tempérée, entre 15 et 25 °C, pendant environ 15 minutes, jusqu'à ce que la douleur diminue. Si la zone est étendue, un bain tiède (pas froid) convient. Le Vidal précise de le faire seulement en l'absence de fièvre ou de frissons, et propose un linge mouillé pour une petite zone.</li>
  <li><strong>Boire abondamment</strong>, pour prévenir la déshydratation.</li>
  <li><strong>Surveiller sa température</strong> : la fièvre fait partie des signes qui doivent alerter.</li>
</ul>
<p>Contre la douleur ou les maux de tête, un antalgique peut soulager : demandez conseil à votre pharmacien, qui vous indiquera celui qui vous convient, et lisez attentivement la notice.</p>

<h2>Coup de soleil léger ou avec cloques : les soins</h2>
<p>Selon l'Assurance Maladie, on peut se soigner soi-même si la brûlure est du <strong>premier degré</strong> (peau rouge, sans cloque) ou du <strong>deuxième degré superficiel</strong> (avec des cloques), et peu étendue.</p>
<ul>
  <li><strong>Peau rouge sans cloque</strong> : une pommade apaisante peut être conseillée par le pharmacien. Une fois la peau refroidie, un {{lien:Flaconi après-soleil|soin après-soleil}} hydratant apporte du confort. Ne tirez pas sur la peau qui pèle.</li>
  <li><strong>Avec des cloques</strong> : nettoyez la zone au savon, avec un antiseptique pour la peau, et <strong>ne percez jamais les cloques</strong>. L'Assurance Maladie explique qu'elles peuvent s'infecter, car le soleil ne détruit pas les bactéries de la peau comme le fait une brûlure par contact. Si elles se rompent, le Vidal conseille de les désinfecter. Demandez à votre pharmacien quel pansement utiliser et couvrez la zone ; notre guide <a href="/guides/quel-pansement-choisir.html">quel pansement choisir</a> présente les grands types.</li>
</ul>
<p>Une brûlure du <strong>deuxième degré profond</strong> ne se soigne pas seul : elle doit être vue par un médecin.</p>

<h2>Les erreurs à éviter</h2>
<ul>
  <li><strong>Se réexposer trop vite</strong> : l'Assurance Maladie demande de ne pas s'exposer pendant plusieurs jours. Si c'est inévitable, couvrez les zones brûlées avec des vêtements amples en coton et appliquez une {{lien:Amazon creme solaire spf 50|crème solaire de très haute protection}} sur les zones découvertes, en la renouvelant toutes les deux heures.</li>
  <li><strong>Percer les cloques ou arracher la peau</strong> qui pèle : c'est ouvrir la porte à une infection.</li>
  <li><strong>Prendre une douche glacée</strong> : l'eau doit être tempérée, et le bain tiède pour une grande surface.</li>
  <li><strong>Appliquer n'importe quel produit</strong> sur une peau brûlée : demandez conseil à votre pharmacien avant d'utiliser une crème ou une pommade.</li>
</ul>

<h2>Prévenir le prochain coup de soleil</h2>
<p>L'Assurance Maladie rappelle les principes de base, valables en été comme à la montagne : éviter l'exposition entre 12 h et 16 h, privilégier l'ombre et les vêtements couvrants, appliquer la crème solaire environ 30 minutes avant de sortir et la renouveler toutes les deux heures, même par temps voilé. Un bébé de moins d'un an ne doit jamais être exposé directement au soleil. En altitude, la neige renvoie une grande partie des UV : voyez nos conseils sur <a href="/journal/soleil-au-ski-proteger-peau-yeux.html">le soleil au ski</a>. Les produits utiles sont réunis dans notre rayon <a href="/rayon/coup-de-soleil-protection-solaire/">coup de soleil et protection solaire</a>.</p>
<p>Un doute sur une rougeur ou une cloque ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair, sans remplacer votre pharmacien ni votre médecin.</p>

<h2>Quand consulter ?</h2>
<p>L'Assurance Maladie et le Vidal conseillent de consulter un médecin si :</p>
<ul>
  <li>le coup de soleil est <strong>étendu</strong> : plus de 10 % de la surface du corps (environ un bras entier, ou dix fois la paume de la main), ou des cloques de plus de 3 cm sur 3 cm ;</li>
  <li>il touche une <strong>zone fragile</strong> : visage et décolleté (risque de cicatrice), mains (risque d'infection), organes génitaux ;</li>
  <li>des <strong>signes d'infection</strong> apparaissent : rougeur qui s'étend, douleur, gonflement, pus ;</li>
  <li>vous avez des <strong>signes d'insolation</strong> (maux de tête, confusion, faiblesse, étourdissements) ou de <strong>déshydratation</strong> (forte fièvre, vomissements, malaise, soif, bouche et yeux secs) ;</li>
  <li>les <strong>yeux</strong> sont rouges, douloureux ou ne supportent plus la lumière.</li>
</ul>
<p>Le Vidal demande de consulter <strong>dans la journée</strong> si l'état général se dégrade (hébétude, malaise, évanouissement), en cas de fièvre ou de maux de tête intenses, ou de grosses bulles, et dans les jours qui viennent si des cloques crevées s'infectent ou si la douleur devient trop vive. Chez un jeune enfant, demandez l'avis d'un médecin. En cas de malaise, de confusion ou de doute sur la gravité, appelez le <strong>15</strong> (Samu) ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Combien de temps faut-il rafraîchir un coup de soleil ?", "<p>Environ 15 minutes, avec de l'eau tempérée entre 15 et 25 °C, jusqu'à ce que la douleur diminue, selon l'Assurance Maladie. Pour une grande surface, préférez un bain tiède, pas froid.</p>"),
        ("Faut-il percer les cloques d'un coup de soleil ?", "<p>Non. L'Assurance Maladie et le Vidal sont formels : les cloques ne doivent pas être percées, car elles peuvent s'infecter. Si elles se rompent, désinfectez la zone et demandez conseil à votre pharmacien pour le pansement.</p>"),
        ("Peut-on retourner au soleil après un coup de soleil ?", "<p>Mieux vaut l'éviter pendant plusieurs jours. Si c'est inévitable, couvrez les zones brûlées avec des vêtements amples en coton et protégez les zones découvertes avec une crème solaire de très haute protection, renouvelée toutes les deux heures (ameli.fr).</p>"),
        ("Quand un coup de soleil est-il grave ?", "<p>Quand il est étendu (plus d'un bras entier), qu'il forme de grosses cloques, touche le visage, les mains ou les organes génitaux, ou s'accompagne de fièvre, de maux de tête, de confusion ou de malaise. Consultez alors un médecin, et appelez le 15 ou le 112 en cas d'urgence.</p>"),
        ("Un coup de soleil peut-il arriver en hiver ?", "<p>Oui, notamment en montagne : selon le Vidal, les UV sont moins filtrés en altitude et la neige les réfléchit fortement. Les mêmes gestes s'appliquent, et la protection reste nécessaire même par temps nuageux.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : coup de soleil, que faire et quand consulter ? (publié le 10/03/2026)", "https://www.ameli.fr/assure/sante/themes/coup-soleil/bons-reflexes-consultation-medicale"),
        ("Vidal : comment réagir en cas de coup de soleil ? (mis à jour le 09/07/2026)", "https://www.vidal.fr/maladies/peau-cheveux-ongles/coup-soleil-erytheme-solaire/que-faire.html"),
        ("Assurance Maladie : dangers du soleil, comment s'en protéger ?", "https://www.ameli.fr/assure/sante/themes/coup-soleil/prevention"),
    ],
},
{
    "slug": "croutes-de-lait-bebe-que-faire",
    "title": "Croûtes de lait : que faire et quand consulter ?",
    "h1": "Croûtes de lait chez bébé : que faire, et quand consulter ?",
    "description": "Croûtes de lait chez bébé : d'où elles viennent, les gestes doux pour les faire partir (shampooing, vaseline, brosse), les erreurs à éviter et quand consulter.",
    "date": "2026-12-10",
    "category": "Bébé & enfant",
    "read": 5,
    "guide": None,
    "image": "/img/og/croutes-de-lait-bebe-que-faire.jpg",
    "answer": """<p>Les croûtes de lait sont des plaques blanchâtres ou jaunâtres sur le cuir chevelu du nourrisson, dues à un excès de sébum et sans aucun rapport avec le lait. Elles ne sont ni graves ni gênantes : un shampooing doux, de la vaseline laissée la nuit pour les ramollir puis un brossage délicat suffisent le plus souvent. Consultez si elles persistent malgré les soins, s'étendent au corps ou s'infectent ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Des petites plaques grasses, blanchâtres ou jaunâtres, collées au cuir chevelu de votre bébé : les <strong>croûtes de lait</strong> inquiètent souvent les jeunes parents, alors qu'elles sont très courantes et bénignes. Voici d'où elles viennent, comment les faire partir en douceur et quand consulter, d'après le Vidal et Santé.fr, le service public d'information en santé.</p>

<h2>Que sont les croûtes de lait ?</h2>
<p>Leur nom médical est <strong>dermite (ou dermatite) séborrhéique du nourrisson</strong>. Selon le Vidal, elles apparaissent souvent au cours des six premiers mois de vie. Ce sont des plaques le plus souvent blanchâtres, qui adhèrent à la peau, surtout sur le cuir chevelu à partir de la fontanelle, parfois aussi sur le visage (sourcils, front, derrière les oreilles).</p>
<p>Elles ne démangent pas et le bébé ne semble pas gêné. Santé.fr le résume ainsi : ni graves ni gênantes, elles peuvent néanmoins persister, s'étendre ou s'infecter. D'où l'intérêt de s'en occuper avec des gestes doux.</p>

<h2>D'où viennent-elles ?</h2>
<p>Malgré leur nom, ces croûtes <strong>n'ont aucun rapport avec le lait</strong> : ni l'allaitement, ni le lait infantile n'en sont la cause. Le Vidal et Santé.fr les attribuent à un <strong>excès de production de sébum</strong> par la peau du bébé. Elles ne sont pas non plus le signe d'un manque d'hygiène.</p>
<p>Santé.fr conseille en revanche de n'utiliser que des <strong>produits de toilette conçus pour les bébés</strong>, de préférence hypoallergéniques : des produits pour adultes, trop agressifs pour une peau aussi fragile, peuvent favoriser leur apparition.</p>

<h2>Comment enlever les croûtes de lait en douceur ?</h2>
<p>Le Vidal et Santé.fr décrivent la même routine, simple et sans danger :</p>
<ul>
  <li><strong>Laver la tête</strong> de l'enfant avec un {{lien:Amazon shampooing doux bebe|shampooing doux pour bébé}}, y compris au niveau de la fontanelle : elle ne craint pas un lavage délicat.</li>
  <li><strong>Ramollir les croûtes</strong> : appliquer de la vaseline sur les zones concernées en massant doucement, et la laisser agir toute la nuit.</li>
  <li><strong>Le lendemain matin</strong>, laver de nouveau la tête, puis brosser délicatement avec une {{lien:Amazon brosse bebe poils doux|brosse à poils très doux}} (en soie, par exemple) pour détacher les croûtes.</li>
  <li><strong>Recommencer</strong> ces gestes tant que les croûtes sont présentes.</li>
</ul>
<p>Selon le Vidal, les croûtes disparaissent habituellement en quelques jours ou quelques semaines. La perte de quelques cheveux au passage est sans gravité : ils repoussent vite. Les zones traitées peuvent d'abord paraître un peu rouges, puis plus claires, avant de retrouver leur couleur normale.</p>
<p>En pharmacie, il existe aussi des produits d'hygiène pour bébé, hydratants ou kératorégulateurs, qui aident à éliminer les croûtes. Demandez conseil à votre pharmacien et suivez le mode d'emploi indiqué sur l'emballage.</p>

<h2>Les erreurs à éviter</h2>
<ul>
  <li><strong>Gratter ou arracher les croûtes</strong> avec les ongles ou un peigne dur : on risque d'irriter la peau et de favoriser une infection. Le brossage doit rester délicat.</li>
  <li><strong>Utiliser des produits pour adultes</strong> (shampooing antipelliculaire, savon parfumé) : préférez les produits spécifiques pour bébé.</li>
  <li><strong>Appliquer une crème ou une pommade sans avis</strong> : si les soins d'hygiène ne suffisent pas, c'est au médecin de juger si un traitement est utile.</li>
</ul>
<p>Pour prévenir leur retour, Santé.fr conseille de laver la tête du bébé deux à trois fois par semaine avec un shampooing doux et de la brosser chaque jour avec une brosse très douce. D'autres petits soins du quotidien vous attendent : notre article <a href="/journal/laver-le-nez-de-bebe.html">laver le nez de bébé, pas à pas</a> détaille les bons gestes. Une question sur la peau de votre enfant ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à y voir plus clair, sans remplacer votre pharmacien ni votre médecin.</p>

<h2>Quand consulter ?</h2>
<p>Le Vidal et Santé.fr conseillent de consulter un médecin (médecin traitant ou pédiatre) <strong>dans les jours qui viennent</strong> si :</p>
<ul>
  <li>les croûtes <strong>persistent malgré les soins</strong> (au-delà de deux semaines selon le Vidal) ;</li>
  <li>elles <strong>s'étendent au reste du corps</strong>, ou les fesses de l'enfant deviennent rouges ;</li>
  <li>elles <strong>s'infectent</strong> : rougeur qui s'étend, suintement, croûtes qui changent d'aspect.</li>
</ul>
<p>Le Vidal précise que les croûtes de lait peuvent, dans certains cas, évoluer vers un eczéma : des plaques qui démangent et rendent l'enfant inconfortable justifient aussi un avis médical. Le diagnostic repose sur l'examen de la peau, sans examen complémentaire ; si nécessaire, le médecin peut prescrire un traitement local adapté.</p>
<p>Chez un nourrisson, une fièvre, un bébé qui refuse de boire, qui est anormalement somnolent ou qui respire mal justifient d'appeler un médecin sans attendre. En cas d'urgence ou de doute sur la gravité, appelez le <strong>15</strong> (Samu) ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Les croûtes de lait sont-elles dues au lait ?", "<p>Non. Selon le Vidal et Santé.fr, elles sont liées à un excès de sébum produit par la peau du bébé et n'ont aucun rapport avec le lait, qu'il soit maternel ou infantile.</p>"),
        ("Peut-on toucher la fontanelle en lavant la tête de bébé ?", "<p>Oui, avec douceur. Le Vidal conseille de laver la tête avec un shampooing doux, y compris au niveau de la fontanelle.</p>"),
        ("Combien de temps durent les croûtes de lait ?", "<p>Avec des soins réguliers, elles disparaissent habituellement en quelques jours ou quelques semaines, selon le Vidal. Si elles persistent malgré les soins, consultez votre médecin.</p>"),
        ("Faut-il gratter les croûtes de lait ?", "<p>Non. Ramollissez-les plutôt avec de la vaseline laissée la nuit, puis brossez délicatement avec une brosse très douce après le shampooing. Gratter peut irriter la peau et favoriser une infection.</p>"),
        ("Les croûtes de lait sont-elles contagieuses ou dues à un manque d'hygiène ?", "<p>Ce n'est pas une question d'hygiène : il s'agit d'une dermite séborrhéique, fréquente chez le nourrisson. Utilisez simplement des produits de toilette conçus pour les bébés.</p>"),
    ],
    "sources": [
        ("Vidal : croûtes de lait (dermite séborrhéique), que faire ?", "https://www.vidal.fr/maladies/chez-les-enfants/croutes-lait-dermite-seborrheique/que-faire.html"),
        ("Vidal : croûtes de lait (dermite séborrhéique)", "https://www.vidal.fr/maladies/chez-les-enfants/croutes-lait-dermite-seborrheique.html"),
        ("Santé.fr : croûtes de lait (dermite séborrhéique)", "https://www.sante.fr/croutes-de-lait-dermite-seborrheique"),
    ],
},
{
    "slug": "pharmacie-de-garde-comment-la-trouver",
    "title": "Pharmacie de garde : comment la trouver ?",
    "h1": "Pharmacie de garde : comment la trouver la nuit, le dimanche et les jours fériés ?",
    "description": "Pharmacie de garde : comment la trouver (3237, MonPharmacien, mairie), le passage par le commissariat la nuit, l'ordonnance à prévoir et quand appeler le 15.",
    "date": "2026-12-09",
    "category": "Bon usage",
    "read": 5,
    "guide": None,
    "image": "/img/og/pharmacie-de-garde-comment-la-trouver.jpg",
    "answer": """<p>Pour trouver une pharmacie de garde, consultez le site 3237.fr ou appelez le 3237 ; en Île-de-France, le service MonPharmacien de l'ARS donne aussi la pharmacie ouverte la plus proche, et la mairie peut fournir la liste des gardes. La nuit, dans de nombreuses villes, il faut d'abord passer par le commissariat, avec une ordonnance du jour. En cas d'urgence grave ou de doute sur la gravité, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Une fièvre qui monte un dimanche soir, une boîte de traitement oubliée pendant un week-end prolongé, un jour férié où tout est fermé : savoir trouver une <strong>pharmacie de garde</strong> évite de perdre du temps quand on en a besoin. Voici comment la trouver, ce qu'il faut emporter et quand il vaut mieux appeler le 15, d'après Service-Public.fr, les agences régionales de santé (ARS) et Santé.fr.</p>

<h2>Qu'est-ce qu'une pharmacie de garde ?</h2>
<p>Les pharmacies d'officine sont tenues d'assurer un service de garde et d'urgence, rappelle l'ARS Nouvelle-Aquitaine. Concrètement, quand les autres pharmacies sont fermées (la nuit, le dimanche et les jours fériés), une pharmacie du secteur reste disponible à tour de rôle. Selon l'ARS Île-de-France, les gardes sont organisées dans chaque département par les instances représentatives des pharmaciens, et <strong>les modalités varient d'un département à l'autre</strong> : horaires, accès de nuit, consignes de sécurité.</p>
<p>C'est l'équivalent, côté pharmacie, de la permanence des soins des médecins, qui couvre selon Santé.fr les soirs de 20 h à 8 h, le samedi à partir de midi, les dimanches et les jours fériés.</p>

<h2>Comment trouver la pharmacie de garde la plus proche ?</h2>
<ul>
  <li><strong>Le 3237</strong> : le service RésoGardes se consulte sur le site {{lien:3237 pharmacie de garde|3237.fr}} ou par téléphone au 3237. Selon Santé.fr, la recherche sur le site est gratuite, alors que l'appel au numéro est payant.</li>
  <li><strong>MonPharmacien en Île-de-France</strong> : l'ARS Île-de-France soutient ce service, accessible en ligne et sur application, qui indique la pharmacie de garde la plus proche.</li>
  <li><strong>La mairie</strong> : Service-Public.fr indique qu'on peut obtenir auprès d'elle la liste des médecins et pharmacies de garde.</li>
</ul>
<p>Avant de vous déplacer, l'ARS Île-de-France conseille de <strong>toujours vérifier les consignes d'accès</strong>, car elles changent selon le lieu et l'heure.</p>

<h2>La nuit : pourquoi passer par le commissariat ?</h2>
<p>Pour des raisons de sécurité, la nuit, beaucoup de pharmacies de garde ne sont accessibles qu'après un passage par la police ou la gendarmerie. L'ARS Île-de-France indique que, de 20 h à 8 h et hors Paris, les coordonnées de la pharmacie de garde sont généralement communiquées par le commissariat. L'ARS Nouvelle-Aquitaine cite plusieurs villes (Poitiers, Niort, La Rochelle, Angoulême…) où il faut contacter le commissariat avant de se présenter à la pharmacie.</p>
<p>Ce qu'il faut emporter, selon l'ARS Île-de-France :</p>
<ul>
  <li>une <strong>pièce d'identité</strong> ;</li>
  <li>une <strong>ordonnance datée du jour</strong> : pour une urgence de nuit, elle est généralement exigée ;</li>
  <li>votre <strong>carte Vitale</strong> et, si possible, votre attestation de mutuelle.</li>
</ul>
<p>En journée, le dimanche ou un jour férié, l'ARS précise qu'on peut en revanche venir sans ordonnance pour des besoins courants. Santé.fr rappelle aussi que la prise en charge des frais liés à la délivrance hors des horaires habituels est subordonnée à la présentation d'une ordonnance.</p>

<h2>Bien utiliser la pharmacie de garde</h2>
<p>La pharmacie de garde est là pour les besoins qui ne peuvent pas attendre. Quelques réflexes évitent d'y aller en pleine nuit :</p>
<ul>
  <li><strong>Anticiper les renouvellements</strong> de traitement avant un week-end ou des vacances.</li>
  <li><strong>Tenir à jour une petite trousse</strong> pour les maux courants : thermomètre, pansements, sérum physiologique, désinfectant. Nos guides <a href="/guides/quel-thermometre-choisir.html">quel thermomètre choisir</a> et <a href="/guides/quel-pansement-choisir.html">quel pansement choisir</a> vous aident à la composer, et notre article <a href="/journal/comment-conserver-ses-medicaments.html">comment conserver ses médicaments</a> explique comment la ranger.</li>
  <li><strong>Demander conseil</strong> : selon l'ARS Île-de-France, un pharmacien peut vous conseiller et vous orienter selon votre situation. Ne prenez pas de médicament sans avoir lu la notice.</li>
</ul>
<p>Vous hésitez sur ce qu'il faut faire d'ici l'ouverture ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a> : c'est une IA qui vous aide à y voir plus clair, sans remplacer un pharmacien ni un médecin.</p>

<h2>Quand consulter ?</h2>
<p>La pharmacie de garde ne remplace pas un médecin. Selon l'ARS Île-de-France, le premier réflexe reste de contacter votre <strong>médecin traitant</strong> ; s'il n'est pas disponible, un autre professionnel de santé ou un pharmacien peut vous orienter. Le soir et le week-end, le <strong>116 117</strong>, numéro national d'accès au médecin de garde, peut vous orienter là où il est en service.</p>
<p>Appelez le <strong>15</strong> (Samu) en cas d'urgence vitale, de doute sur la gravité ou d'absence de solution : un médecin régulateur évalue la situation et vous oriente, y compris vers le service d'accès aux soins (SAS). Selon Service-Public.fr, vous pouvez aussi composer le <strong>112</strong>, qui vous oriente vers le bon service ; les personnes sourdes ou malentendantes peuvent joindre le <strong>114</strong>, 24 h sur 24 et 7 jours sur 7. Une difficulté à respirer, une douleur dans la poitrine, un malaise ou une personne qui ne réagit plus justifient d'appeler sans attendre.</p>
""",
    "faq": [
        ("Comment savoir quelle pharmacie est de garde aujourd'hui ?", "<p>Consultez le site 3237.fr ou appelez le 3237 ; en Île-de-France, utilisez aussi le service MonPharmacien de l'ARS. La mairie peut aussi fournir la liste des pharmacies de garde, selon Service-Public.fr.</p>"),
        ("Faut-il une ordonnance pour aller à la pharmacie de garde ?", "<p>La nuit, pour une urgence, une ordonnance datée du jour est généralement exigée, selon l'ARS Île-de-France. En journée, le dimanche ou un jour férié, on peut venir sans ordonnance pour des besoins courants.</p>"),
        ("Le 3237 est-il gratuit ?", "<p>Selon Santé.fr, la recherche sur le site 3237.fr est gratuite, mais l'appel au numéro 3237 est payant.</p>"),
        ("Pourquoi la police m'envoie-t-elle à la pharmacie de garde ?", "<p>Pour des raisons de sécurité, dans de nombreuses villes, l'accès à la pharmacie de garde la nuit passe par le commissariat ou la gendarmerie, qui donne l'adresse. Munissez-vous d'une pièce d'identité et de votre ordonnance.</p>"),
        ("Que faire si c'est grave ?", "<p>N'allez pas chercher une pharmacie : appelez le 15 (Samu) ou le 112. En cas de doute sur la gravité, appelez aussi le 15, un médecin régulateur vous orientera.</p>"),
    ],
    "sources": [
        ("Service-Public.fr : quels sont les numéros en cas d'urgence ? (vérifié le 3 décembre 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F33954"),
        ("ARS Île-de-France : trouver la pharmacie de garde la plus proche avec MonPharmacien", "https://www.iledefrance.ars.sante.fr/trouver-la-pharmacie-de-garde-la-plus-proche-monpharmacien?rubrique=18115"),
        ("ARS Île-de-France : besoin de soins ou de consultation urgente, les bons réflexes", "https://www.iledefrance.ars.sante.fr/besoin-de-soins"),
        ("ARS Nouvelle-Aquitaine : pharmacies de garde de nuits, dimanches et jours fériés", "https://www.nouvelle-aquitaine.ars.sante.fr/pharmacies-de-garde-de-nuits-dimanches-et-jours-feries"),
        ("Santé.fr : permanence des soins, comment accéder aux soins en dehors des horaires classiques ?", "https://www.sante.fr/node/771729"),
    ],
},
{
    "slug": "ronflement-que-faire",
    "title": "Ronflement : que faire et quand consulter ?",
    "h1": "Ronflement : que faire pour moins ronfler, et quand consulter ?",
    "description": "Ronflement : d'où il vient, les gestes qui aident à moins ronfler (côté, alcool, tabac, poids), le cas de l'enfant et les signes d'apnée du sommeil à consulter.",
    "date": "2026-12-08",
    "category": "Sommeil & bien-être",
    "read": 5,
    "guide": None,
    "image": "/img/og/ronflement-que-faire.jpg",
    "answer": """<p>Pour moins ronfler, l'Assurance Maladie conseille de dormir sur le côté, de limiter l'alcool le soir, d'arrêter de fumer et de perdre du poids en cas de surpoids ; les médicaments pris au coucher qui relâchent les muscles peuvent aussi jouer, à voir avec votre pharmacien ou votre médecin. Consultez si le ronflement persiste, s'accompagne de pauses respiratoires, de réveils avec sensation d'étouffement ou de somnolence dans la journée : ce sont des signes possibles d'apnée du sommeil.</p>""",
    "body": """
<p>Un bruit rauque qui réveille la chambre, un conjoint qui part dormir sur le canapé : le <strong>ronflement</strong> est très fréquent et souvent pris à la légère. Selon l'Assurance Maladie, il touche de façon régulière plus de 40 % des adultes de plus de 50 ans, et il peut aussi concerner les enfants. Le plus souvent, il est bénin, mais il peut révéler une apnée du sommeil. Voici d'où il vient, que faire pour moins ronfler et quand consulter, d'après l'Assurance Maladie (ameli.fr) et le Vidal.</p>

<h2>Pourquoi ronfle-t-on ?</h2>
<p>Pendant le sommeil profond, les muscles de l'arrière-gorge, du voile du palais et de la langue se relâchent. Ces tissus prennent plus de place et rétrécissent le passage de l'air. À l'inspiration, l'air passe plus difficilement et les fait vibrer : c'est le ronflement. L'Assurance Maladie indique que ce bruit peut atteindre 100 décibels, l'équivalent d'un camion qui passe.</p>
<p>Plusieurs facteurs le favorisent, selon l'Assurance Maladie :</p>
<ul>
  <li><strong>le sexe et l'âge</strong> : les hommes ronflent plus que les femmes, et le ronflement augmente avec les années ;</li>
  <li><strong>le surpoids et l'obésité</strong>, qui favorisent les ronflements quotidiens, avec ou sans apnées ;</li>
  <li><strong>la position sur le dos</strong> ;</li>
  <li><strong>l'alcool</strong>, surtout le soir ;</li>
  <li><strong>le tabac</strong>, qui entretient une inflammation des voies respiratoires ;</li>
  <li>un <strong>nez bouché</strong> (rhume, allergie) ;</li>
  <li>certains <strong>médicaments pris au coucher</strong> (somnifères, tranquillisants, antihistaminiques), qui diminuent le tonus des muscles.</li>
</ul>

<h2>Que faire pour moins ronfler ?</h2>
<p>L'Assurance Maladie rappelle qu'une bonne hygiène de vie peut diminuer, voire faire disparaître, les ronflements. Ses conseils pour l'adulte :</p>
<ul>
  <li><strong>Dormir sur le côté</strong> plutôt que sur le dos.</li>
  <li><strong>Limiter l'alcool</strong>, surtout le soir, et si possible le supprimer au dîner : il aide à s'endormir mais perturbe la seconde partie de la nuit.</li>
  <li><strong>Arrêter de fumer</strong> : votre pharmacien ou votre médecin peuvent vous accompagner.</li>
  <li><strong>Perdre du poids</strong> en cas de surpoids, en adaptant son alimentation et en bougeant davantage.</li>
  <li>Si vous prenez des <strong>médicaments pour dormir</strong>, ne les arrêtez pas seul : l'Assurance Maladie conseille de les arrêter progressivement en demandant conseil à votre pharmacien. Pour un traitement antidépresseur ou anxiolytique, parlez-en à votre médecin, qui pourra peut-être l'adapter.</li>
</ul>
<p>Un nez dégagé aide aussi à mieux respirer la nuit : en cas de rhume, nos conseils pour <a href="/journal/rhume-que-faire.html">soulager un rhume sans risque</a> et notre guide <a href="/guides/eau-de-mer-serum-physiologique-lavage-nasal.html">eau de mer, sérum physiologique ou lavage nasal</a> vous aideront. Pour le reste, les bons réflexes de notre article <a href="/journal/comment-mieux-dormir.html">comment mieux dormir</a> s'appliquent aussi.</p>

<h2>Et pour celui ou celle qui partage la chambre ?</h2>
<p>L'Assurance Maladie cite les tensions dans le couple parmi les conséquences du ronflement, et même parmi les raisons de consulter. En attendant que les mesures fassent effet, des {{lien:Amazon bouchons oreilles mousse|bouchons d'oreilles en mousse}} peuvent aider le conjoint à dormir. Le conjoint a aussi un rôle précieux : c'est souvent lui qui remarque les <strong>pauses respiratoires</strong> pendant la nuit, note le Vidal. S'il en observe, parlez-en à votre médecin.</p>
<p>En pharmacie, on trouve des sprays et d'autres dispositifs vendus contre le ronflement. Demandez conseil à votre pharmacien avant de les utiliser, et lisez la notice : ils ne remplacent pas un avis médical si des signes d'apnée du sommeil sont présents. Vous hésitez ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à préparer l'échange avec votre pharmacien ou votre médecin.</p>

<h2>Ronflement de l'enfant : ce qu'il faut savoir</h2>
<p>Un enfant peut ronfler, notamment pendant une rhinopharyngite. Dans ce cas, l'Assurance Maladie conseille de lui <strong>laver le nez</strong> pour dégager les voies respiratoires (voir <a href="/journal/laver-le-nez-de-bebe.html">laver le nez de bébé, pas à pas</a>) ; le ronflement cesse en général à la guérison. Il faut aussi éviter le <strong>tabagisme passif</strong>.</p>
<p>En revanche, des ronflements importants et prolongés peuvent altérer le sommeil de l'enfant, son comportement et ses apprentissages. Si les ronflements durent, consultez le médecin traitant ou le pédiatre, qui recherchera la cause.</p>

<h2>Ronflement ou apnée du sommeil ?</h2>
<p>Le ronflement devient un problème quand il s'accompagne de <strong>pauses respiratoires</strong> : c'est le syndrome d'apnées du sommeil. Selon l'Assurance Maladie, un ronflement sévère, présent chaque nuit depuis longtemps, est retrouvé dans 95 % des cas d'apnée du sommeil. Les autres signes à connaître :</p>
<ul>
  <li>la nuit : respiration haletante, réveils en sursaut avec sensation d'étouffement, sommeil agité, sueurs, envies d'uriner ;</li>
  <li>le jour : sommeil non réparateur, fatigue, maux de tête le matin, difficultés de concentration, irritabilité ;</li>
  <li>une <strong>somnolence</strong> : s'endormir devant la télévision, en réunion ou au volant.</li>
</ul>
<p>Le Vidal précise que si vous dormez seul, c'est souvent la somnolence dans la journée qui alerte. Seul un enregistrement du sommeil, prescrit par le médecin, permet de confirmer le diagnostic. Tant qu'une apnée avec somnolence excessive n'est pas traitée, le Vidal déconseille de conduire.</p>

<h2>Quand consulter ?</h2>
<p>Consultez votre <strong>médecin traitant</strong>, selon l'Assurance Maladie, si :</p>
<ul>
  <li>les ronflements persistent malgré les conseils ci-dessus ;</li>
  <li>ils altèrent la qualité de votre sommeil, ou celui de votre entourage, au point de créer des tensions ;</li>
  <li>votre conjoint remarque des pauses respiratoires ou une respiration haletante, ou vous vous réveillez en sursaut avec une sensation d'étouffement ;</li>
  <li>vous vous réveillez fatigué et la fatigue s'accentue dans la journée ;</li>
  <li>vous vous assoupissez dans la journée, en particulier au volant : dans ce cas, évitez de conduire en attendant l'avis médical ;</li>
  <li>chez l'enfant, les ronflements durent.</li>
</ul>
<p>Le médecin recherche une cause (médicament, problème ORL, allergie) et peut orienter vers un ORL ou un centre du sommeil. En cas d'<strong>urgence</strong>, par exemple une difficulté à respirer, une douleur dans la poitrine ou un malaise, appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Pourquoi ronfle-t-on plus sur le dos ?", "<p>Sur le dos, les tissus relâchés de l'arrière-gorge et la langue gênent davantage le passage de l'air. L'Assurance Maladie conseille de dormir sur le côté.</p>"),
        ("L'alcool fait-il ronfler ?", "<p>Oui, l'alcool fait partie des facteurs qui favorisent le ronflement. L'Assurance Maladie conseille de le limiter le soir et, si possible, de le supprimer au dîner.</p>"),
        ("Le ronflement est-il dangereux ?", "<p>Le plus souvent, il est bénin mais peut gêner le sommeil et le couple. Il doit faire consulter s'il s'accompagne de pauses respiratoires, de réveils avec sensation d'étouffement ou de somnolence dans la journée, signes possibles d'apnée du sommeil.</p>"),
        ("Mon enfant ronfle, faut-il s'inquiéter ?", "<p>Pendant un rhume, c'est fréquent : laver le nez aide et le ronflement cesse en général à la guérison. S'il dure, consultez le médecin ou le pédiatre, car des ronflements prolongés peuvent gêner le sommeil et les apprentissages.</p>"),
        ("Les sprays anti-ronflement vendus en pharmacie sont-ils utiles ?", "<p>Demandez conseil à votre pharmacien et lisez la notice. Ces produits ne remplacent pas un avis médical : en cas de pauses respiratoires ou de somnolence dans la journée, consultez votre médecin.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : comprendre le ronflement et ses causes", "https://www.ameli.fr/assure/sante/themes/ronflements/comprendre-ronflement"),
        ("Assurance Maladie : ronflement de l'adulte et de l'enfant, que faire ?", "https://www.ameli.fr/assure/sante/themes/ronflements/bons-relexes"),
        ("Assurance Maladie : symptômes et diagnostic de l'apnée du sommeil", "https://www.ameli.fr/assure/sante/themes/apnee-du-sommeil/symptomes-diagnostic-evolution"),
        ("Vidal : est-ce que je souffre d'apnée du sommeil ?", "https://www.vidal.fr/maladies/voies-respiratoires/apnee-sommeil-saos/diagnostic.html"),
    ],
},
{
    "slug": "saignement-de-nez-que-faire",
    "title": "Saignement de nez : que faire et quand consulter ?",
    "h1": "Saignement de nez : que faire pour l'arrêter ?",
    "description": "Saignement de nez : les bons gestes pour l'arrêter (tête penchée en avant, compression 10 minutes), les erreurs à éviter, la prévention et quand consulter.",
    "date": "2026-12-07",
    "category": "Trousse & premiers soins",
    "read": 5,
    "guide": "eau-de-mer-serum-physiologique-lavage-nasal",
    "image": "/img/og/saignement-de-nez-que-faire.jpg",
    "answer": """<p>En cas de saignement de nez, asseyez-vous, penchez la tête légèrement en avant et pincez le bas du nez, juste sous l'os, pendant au moins 10 minutes en respirant par la bouche, sans relâcher pour vérifier. Ne penchez pas la tête en arrière et ne mettez pas de coton dans le nez. Consultez si le saignement ne s'arrête pas malgré deux compressions, s'il est abondant, se répète ou suit un choc au visage ; appelez le 15 ou le 112 en cas de saignement important avec malaise ou pâleur.</p>""",
    "body": """
<p>Un mouchoir taché de sang au réveil, quelques gouttes après s'être mouché un peu fort : en hiver, avec le chauffage et l'air sec, le <strong>saignement de nez</strong> est fréquent. Il impressionne, mais il est bénin dans la grande majorité des cas, à condition d'avoir les bons gestes. Voici que faire, ce qu'il faut éviter et quand consulter, d'après l'Assurance Maladie (ameli.fr), Santé.fr et le Vidal.</p>

<h2>Saignement de nez : d'où vient-il ?</h2>
<p>Le saignement de nez, appelé <strong>épistaxis</strong> par les médecins, est une hémorragie de la muqueuse qui tapisse l'intérieur du nez. Selon l'Assurance Maladie, il vient le plus souvent de l'<strong>avant du nez</strong>, d'une petite zone très riche en vaisseaux sanguins, facile à atteindre et donc à blesser. Environ 60 % des personnes en font au moins un dans leur vie, enfants comme adultes.</p>
<p>Santé.fr indique que, souvent, <strong>aucune cause n'est retrouvée</strong>, notamment chez l'enfant et pendant la grossesse. Il peut aussi être favorisé par :</p>
<ul>
  <li>une petite lésion de la muqueuse : choc, doigt dans le nez, éternuement violent bouche fermée ;</li>
  <li>l'<strong>air trop sec</strong>, un rhume ou une allergie ;</li>
  <li>certains médicaments ou produits pris par le nez ;</li>
  <li>plus rarement, une hypertension artérielle, un trouble de la coagulation ou un traitement qui fluidifie le sang (anticoagulant, antiagrégant plaquettaire).</li>
</ul>

<h2>Que faire pour arrêter un saignement de nez ?</h2>
<p>Les consignes de l'Assurance Maladie, de Santé.fr et du Vidal se rejoignent :</p>
<ol>
  <li><strong>Mouchez-vous très doucement, une seule fois</strong>, pour évacuer les caillots.</li>
  <li><strong>Asseyez-vous et penchez la tête légèrement en avant</strong>, en respirant par la bouche. Recrachez le sang qui coule dans la bouche plutôt que de l'avaler.</li>
  <li><strong>Pincez le bas du nez</strong> entre le pouce et l'index, juste sous la partie osseuse.</li>
  <li>Maintenez la pression <strong>au moins 10 minutes</strong>, montre en main, <strong>sans relâcher pour vérifier</strong> : l'Assurance Maladie rappelle que la coagulation prend au moins 7 minutes.</li>
  <li>Vous pouvez appliquer du <strong>froid</strong> (de la glace, ou une {{lien:Amazon poche chaud froid|poche de froid}} enveloppée dans un linge) sur le haut du nez, pour aider les vaisseaux à se resserrer.</li>
</ol>
<p>Si le saignement reprend, mouchez-vous doucement pour retirer les caillots, puis <strong>recommencez la compression</strong>. Selon Santé.fr et le Vidal, si le saignement persiste après cette seconde tentative bien menée, il faut consulter un médecin.</p>

<h2>Les erreurs à éviter</h2>
<p>Certains réflexes, pourtant très répandus, sont déconseillés :</p>
<ul>
  <li><strong>pencher la tête en arrière</strong> : le sang descend dans la gorge, on l'avale, et on ne voit plus s'il s'arrête (Assurance Maladie) ;</li>
  <li><strong>introduire un objet dans le nez</strong> : coton, compresse imbibée d'eau oxygénée ou d'un autre produit. Le Vidal fait une seule exception, les mèches de coton hémostatique vendues en pharmacie, à demander à votre pharmacien ;</li>
  <li>se moucher fort, se frotter le nez ou <strong>gratter les croûtes</strong> qui se forment ;</li>
  <li>prendre de l'<strong>aspirine ou un anti-inflammatoire</strong> sans avis médical : l'Assurance Maladie les déconseille après un saignement de nez. Pour tout médicament, demandez conseil à votre pharmacien et lisez la notice.</li>
</ul>

<h2>Après le saignement : les bons réflexes</h2>
<p>Une fois le saignement arrêté, le caillot reste fragile. L'Assurance Maladie conseille de :</p>
<ul>
  <li><strong>ne pas se moucher pendant au moins 12 heures</strong>, puis le faire délicatement, une narine à la fois ;</li>
  <li><strong>éternuer et tousser la bouche ouverte</strong> ;</li>
  <li>éviter les efforts physiques, le port de charges lourdes et le fait de pencher la tête vers le bas pendant deux semaines ;</li>
  <li>dormir la tête surélevée quelques jours si le saignement a été long ou difficile à arrêter.</li>
</ul>

<h2>Prévenir les saignements de nez en hiver</h2>
<p>Le chauffage assèche l'air et la muqueuse du nez, qui devient plus fragile. Pour limiter les récidives, l'Assurance Maladie et Santé.fr conseillent de :</p>
<ul>
  <li><strong>humidifier l'air</strong> de la maison, en particulier la chambre, par exemple avec un {{lien:Amazon humidificateur air chambre|humidificateur d'air}} bien entretenu ;</li>
  <li>garder la muqueuse humide avec du <strong>sérum physiologique</strong> : notre guide <a href="/guides/eau-de-mer-serum-physiologique-lavage-nasal.html">eau de mer, sérum physiologique ou lavage nasal</a> vous aide à choisir ;</li>
  <li>se moucher doucement, d'un côté à la fois, et éviter de mettre les doigts dans le nez ;</li>
  <li>limiter les gouttes et sprays décongestionnants pour le nez, et faire contrôler régulièrement sa tension artérielle ;</li>
  <li>si vous prenez un anticoagulant ou un antiagrégant, respecter les bilans prévus par votre médecin.</li>
</ul>
<p>Si votre nez saigne pendant un rhume, relisez aussi nos conseils pour <a href="/journal/rhume-que-faire.html">soulager un rhume sans risque</a>. Une question sur votre situation ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à préparer l'échange avec votre pharmacien ou votre médecin.</p>

<h2>Quand consulter ?</h2>
<p>Appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong>, selon l'Assurance Maladie, en cas de :</p>
<ul>
  <li>saignement important par les <strong>deux narines</strong> et vers l'arrière-gorge ;</li>
  <li>saignement accompagné de <strong>pâleur, sueurs, malaise, pouls rapide</strong> ou agitation, en particulier chez une personne âgée fragile ;</li>
  <li>saignement abondant chez une personne qui a un trouble de la coagulation ou prend un anticoagulant ou un antiagrégant ;</li>
  <li>saignement après un <strong>choc violent au visage</strong>.</li>
</ul>
<p>Consultez un médecin <strong>dans la journée</strong>, selon Santé.fr et le Vidal, si :</p>
<ul>
  <li>le saignement est abondant ou se répète souvent ;</li>
  <li>il ne s'arrête pas après 10 minutes de compression, malgré plusieurs tentatives ;</li>
  <li>il semble lié à un coup reçu sur le visage ou la tête ;</li>
  <li>vous prenez un médicament qui fluidifie le sang (anticoagulant ou aspirine).</li>
</ul>
<p>Des saignements de nez à répétition méritent aussi un avis médical : le médecin cherche leur origine et peut orienter vers un ORL.</p>
""",
    "faq": [
        ("Faut-il pencher la tête en arrière quand on saigne du nez ?", "<p>Non. L'Assurance Maladie le déconseille : le sang descend dans la gorge. Asseyez-vous, penchez la tête légèrement en avant et pincez le bas du nez au moins 10 minutes en respirant par la bouche.</p>"),
        ("Combien de temps faut-il pincer le nez ?", "<p>Au moins 10 minutes, montre en main, sans relâcher pour vérifier. Si le saignement reprend, mouchez-vous doucement puis recommencez. S'il persiste après une seconde compression bien faite, consultez un médecin.</p>"),
        ("Peut-on mettre du coton dans le nez ?", "<p>Le Vidal déconseille d'introduire coton ou compresse dans le nez. Seules les mèches de coton hémostatique vendues en pharmacie font exception : demandez conseil à votre pharmacien.</p>"),
        ("Pourquoi saigne-t-on plus du nez en hiver ?", "<p>L'air sec, notamment avec le chauffage, fragilise la muqueuse du nez, tout comme les rhumes à répétition. Santé.fr conseille de bien humidifier les pièces et d'hydrater le nez avec du sérum physiologique.</p>"),
        ("Un saignement de nez chez l'enfant, est-ce grave ?", "<p>Le plus souvent non : Santé.fr indique qu'aucune cause n'est souvent retrouvée chez l'enfant. Les gestes sont les mêmes. Consultez s'il est abondant, se répète ou suit un choc, et appelez le 15 en cas de malaise ou de pâleur.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : saignement de nez ou épistaxis", "https://www.ameli.fr/assure/sante/urgence/pathologies/epistaxis-saignement-de-nez"),
        ("Santé.fr : saignement de nez (épistaxis)", "https://www.sante.fr/saignement-de-nez-epistaxis"),
        ("Vidal : comment réagir en cas de saignement de nez ?", "https://www.vidal.fr/maladies/nez-gorge-oreilles/saignement-nez/que-faire.html"),
    ],
},
{
    "slug": "rhume-que-faire",
    "title": "Rhume : que faire pour se soigner sans risque ?",
    "h1": "Rhume : que faire pour se soulager quand on est adulte ?",
    "description": "Rhume de l'adulte : que faire pour soulager un nez qui coule ou bouché, pourquoi éviter les vasoconstricteurs oraux, combien de temps il dure, quand consulter.",
    "date": "2026-12-06",
    "category": "Rhume & ORL",
    "read": 5,
    "guide": "eau-de-mer-serum-physiologique-lavage-nasal",
    "image": "/img/og/rhume-que-faire.jpg",
    "answer": """<p>Un rhume est une infection virale bénigne qui guérit d'elle-même : les antibiotiques n'y changent rien. Pour se soulager, on lave son nez (sérum physiologique ou spray d'eau de mer), on boit bien, on dort la tête surélevée dans une pièce fraîche et aérée, et on évite les médicaments vasoconstricteurs par voie orale, déconseillés par l'ANSM. Consultez si les symptômes ne s'améliorent pas, s'aggravent ou s'accompagnent de forte fièvre ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Nez qui coule, éternuements, tête lourde : en décembre, le <strong>rhume</strong> fait partie du quotidien. Alors, que faire quand on est enrhumé ? Bonne nouvelle, les gestes qui soulagent sont simples et sans risque. Moins bonne nouvelle : certains médicaments très connus contre le nez bouché sont aujourd'hui déconseillés. Voici ce qu'il faut savoir, d'après l'Assurance Maladie (ameli.fr), l'Agence nationale de sécurité du médicament (ANSM) et le Vidal.</p>

<h2>Rhume : de quoi parle-t-on ?</h2>
<p>Pour l'Assurance Maladie, le rhume, aussi appelé rhinopharyngite ou rhinite aiguë, est une <strong>infection virale bénigne</strong> de la muqueuse du nez et de l'arrière-nez. Plusieurs virus peuvent en être la cause, dont les rhinovirus. Il est <strong>contagieux</strong>, et la vie en communauté, en famille comme au travail, favorise sa transmission.</p>
<p>Typiquement, il commence par une légère fatigue, des frissons et une sensation de tête lourde. Viennent ensuite des démangeaisons du nez avec éternuements, des yeux qui pleurent, puis un nez bouché et un écoulement clair, parfois abondant. La fièvre est en général absente ou faible.</p>

<h2>Combien de temps dure un rhume ?</h2>
<p>L'Assurance Maladie indique qu'un rhume dure en général <strong>de 5 à 20 jours</strong> selon les personnes ; l'ANSM rappelle qu'il guérit le plus souvent spontanément en 7 à 10 jours. Après deux ou trois jours, les sécrétions deviennent souvent plus épaisses et jaune-verdâtre : selon l'Assurance Maladie, <strong>ce changement de couleur ne signifie pas</strong> une infection bactérienne. Elles s'éclaircissent ensuite, puis le nez se débouche.</p>
<p>Le Vidal le rappelle : les <strong>antibiotiques sont inutiles</strong> contre un rhume, car ils ne le raccourcissent pas. Ils ne se justifient qu'en cas de complication bactérienne diagnostiquée par un médecin.</p>

<h2>Que faire pour soulager un rhume ?</h2>
<p>Les conseils de l'ANSM et du Vidal se rejoignent :</p>
<ul>
  <li><strong>laver son nez</strong> régulièrement avec une solution adaptée : sérum physiologique, spray d'eau de mer ou d'eau thermale. Nous comparons ces solutions dans notre guide <a href="/guides/eau-de-mer-serum-physiologique-lavage-nasal.html">eau de mer, sérum physiologique ou lavage nasal</a> ;</li>
  <li><strong>se moucher</strong> dans des mouchoirs à usage unique, jetés aussitôt ; des {{lien:Amazon mouchoirs doux|mouchoirs extra-doux}} ménagent le nez irrité ;</li>
  <li><strong>boire suffisamment</strong> tout au long de la journée ;</li>
  <li><strong>dormir la tête surélevée</strong> ;</li>
  <li>garder la chambre et les pièces de vie <strong>fraîches, autour de 18 à 20 °C</strong>, et les aérer régulièrement ;</li>
  <li>éviter le tabac et la fumée des autres, ainsi que la climatisation, qui assèche les muqueuses (ANSM).</li>
</ul>
<p>Si ces gestes ne suffisent pas, l'ANSM conseille de <strong>demander l'avis de votre pharmacien avant de prendre un médicament</strong>, et de toujours lire la notice. Vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à préparer cet échange.</p>

<h2>Vasoconstricteurs oraux : pourquoi les éviter ?</h2>
<p>Certains comprimés « rhume » associent un antidouleur à un <strong>vasoconstricteur</strong> (comme la pseudoéphédrine), qui décongestionne le nez. L'ANSM recommande de ne pas les utiliser pour soigner un rhume, en raison de risques rares mais graves : infarctus du myocarde, accident vasculaire cérébral et certains troubles neurologiques, qui peuvent survenir quels que soient la dose et la durée du traitement.</p>
<p>Depuis le <strong>11 décembre 2024</strong>, les médicaments à base de pseudoéphédrine ne sont plus délivrés <strong>que sur ordonnance</strong>, selon l'ANSM : leur utilisation nécessite désormais un avis médical. Si l'un de ces médicaments vous a été prescrit, suivez la prescription et la notice, et ne l'associez jamais à un autre médicament contre le rhume sans en parler à votre pharmacien.</p>

<h2>Éviter de transmettre son rhume</h2>
<p>Pour protéger son entourage, l'ANSM conseille de :</p>
<ul>
  <li>se <strong>laver les mains</strong> régulièrement, à l'eau et au savon ;</li>
  <li><strong>tousser et éternuer dans son coude</strong> ;</li>
  <li>utiliser des <strong>mouchoirs à usage unique</strong> ;</li>
  <li>porter un <strong>masque</strong> quand on est malade, surtout près des personnes fragiles et des bébés.</li>
</ul>
<p>Si c'est un tout-petit qui est enrhumé, voyez notre article <a href="/journal/laver-le-nez-de-bebe.html">laver le nez de bébé, pas à pas</a>, et si la gorge s'y met aussi, nos conseils pour <a href="/journal/mal-de-gorge-que-faire.html">soulager un mal de gorge</a>.</p>

<h2>Quand consulter ?</h2>
<p>Appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong> en cas de difficulté importante à respirer, de malaise, ou de signes d'AVC (bouche déformée, faiblesse d'un côté du corps, trouble de la parole, mal de tête brutal et intense, baisse de la vision) ou d'infarctus (douleur dans la poitrine en étau, sueurs, essoufflement), en particulier après la prise d'un médicament vasoconstricteur.</p>
<p>Consultez un médecin <strong>dans la journée</strong>, selon le Vidal, en cas de forte fièvre, de douleur d'oreille, de violents maux de tête ou de gêne respiratoire.</p>
<p>Prenez rendez-vous <strong>dans les jours qui viennent</strong> si :</p>
<ul>
  <li>les symptômes ne s'améliorent pas ou persistent après une dizaine de jours ;</li>
  <li>les sécrétions sont régulièrement teintées de sang ;</li>
  <li>la gêne est très importante, ou de nouveaux symptômes apparaissent ;</li>
  <li>vous êtes enceinte, allaitez, avez une maladie chronique ou un traitement au long cours : demandez conseil avant tout médicament.</li>
</ul>
""",
    "faq": [
        ("Combien de temps dure un rhume ?", "<p>L'Assurance Maladie indique de 5 à 20 jours selon les personnes, et l'ANSM rappelle qu'il guérit le plus souvent spontanément en 7 à 10 jours. Consultez s'il ne s'améliore pas ou s'il s'aggrave.</p>"),
        ("Faut-il des antibiotiques pour un rhume ?", "<p>Non. Le rhume est dû à des virus, et le Vidal rappelle que les antibiotiques ne le raccourcissent pas. Seul un médecin peut en prescrire en cas de complication bactérienne.</p>"),
        ("Un mouchoir vert ou jaune, c'est grave ?", "<p>Pas forcément. Selon l'Assurance Maladie, les sécrétions deviennent souvent épaisses et jaune-verdâtre après deux ou trois jours de rhume, sans que cela signale une infection bactérienne. Consultez si cela s'accompagne de fièvre élevée, de douleurs ou si cela dure.</p>"),
        ("Peut-on encore acheter des médicaments à la pseudoéphédrine sans ordonnance ?", "<p>Non. Depuis le 11 décembre 2024, l'ANSM impose une ordonnance pour toute délivrance de médicament à base de pseudoéphédrine, et elle déconseille les vasoconstricteurs oraux pour soigner un rhume.</p>"),
        ("Comment éviter de contaminer ses proches ?", "<p>Lavez-vous les mains régulièrement, toussez et éternuez dans votre coude, utilisez des mouchoirs jetables et portez un masque quand vous êtes malade, comme le conseille l'ANSM.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : reconnaître la rhinopharyngite de l'adulte", "https://www.ameli.fr/assure/sante/themes/rhinopharyngite-adulte/symptomes"),
        ("ANSM : rhume, ordonnance obligatoire pour toute dispensation de médicament à base de pseudoéphédrine", "https://ansm.sante.fr/actualites/rhume-ordonnance-obligatoire-pour-toute-dispensation-de-medicament-a-base-de-pseudoephedrine"),
        ("ANSM : vous avez un rhume, que faire ? (document d'information patients)", "https://ansm.sante.fr/uploads/2021/09/13/information-pour-les-patients-vous-avez-un-rhume-que-faire-2.pdf"),
        ("Vidal : comment réagir en cas de rhume ?", "https://www.vidal.fr/maladies/nez-gorge-oreilles/rhume-rhinite/que-faire.html"),
    ],
},
{
    "slug": "engelures-que-faire",
    "title": "Engelures : que faire et quand consulter ?",
    "h1": "Engelures : que faire et comment les éviter cet hiver ?",
    "description": "Engelures aux doigts et aux orteils : reconnaître les plaques rouges qui démangent, réchauffer sans danger, les éviter et savoir quand consulter un médecin.",
    "date": "2026-12-05",
    "category": "Peau",
    "read": 5,
    "guide": None,
    "image": "/img/og/engelures-que-faire.jpg",
    "answer": """<p>Une engelure se reconnaît à de petites plaques rouges ou violacées, gonflées, qui démangent surtout au réchauffement, le plus souvent sur les doigts et les orteils. Réchauffez la zone progressivement (sous l'aisselle, dans une couverture ou dans un bain tiède), sans frotter ni utiliser de chaleur sèche, puis protégez mains et pieds du froid. Une peau blanche, cireuse ou insensible doit être vue par un médecin, et une peau cloquée ou noirâtre relève des urgences : appelez le 15 ou le 112.</p>""",
    "body": """
<p>Les doigts qui gonflent, rougissent et démangent après une promenade dans le froid : en décembre, les <strong>engelures</strong> font partie des petits maux de saison. Elles sont le plus souvent bénignes, mais il faut savoir les distinguer des gelures, bien plus graves. Voici ce qu'il faut faire, ce qu'il faut éviter et quand consulter, d'après l'Assurance Maladie (ameli.fr), Santé.fr et le Vidal.</p>

<h2>Engelure ou gelure : quelle différence ?</h2>
<p>Les deux mots se ressemblent, mais ils ne décrivent pas la même chose. Selon l'Assurance Maladie :</p>
<ul>
  <li>l'<strong>engelure</strong> vient d'une contraction des petits vaisseaux de la peau face au froid, et non du gel des tissus. Elle touche surtout les doigts et les orteils ;</li>
  <li>la <strong>gelure</strong> est une lésion des tissus due au gel. Elle atteint les parties les plus exposées (pieds, mains, oreilles, nez, visage) et peut, dans les cas graves, toucher les tissus profonds : nerfs, muscles, tendons.</li>
</ul>
<p>Le Vidal précise que les symptômes peuvent n'apparaître que plusieurs minutes après l'exposition au froid : on s'en rend souvent compte une fois rentré au chaud.</p>

<h2>Reconnaître une engelure</h2>
<p>L'Assurance Maladie décrit de <strong>petites plaques rouges, voire violacées</strong>, qui gonflent et démangent. Les démangeaisons s'intensifient au moment du réchauffement, ce qui est typique.</p>
<p>Une gelure qui débute se présente autrement : la peau devient <strong>blanche</strong>, avec un léger engourdissement et des picotements, sans douleur. Pour l'Assurance Maladie, c'est un signal d'alerte qui invite à mieux se protéger tout de suite. Si l'exposition continue, la zone devient rouge et gonflée, puis des cloques peuvent apparaître : le traitement est alors urgent.</p>

<h2>Que faire en cas d'engelure ?</h2>
<p>Pour une engelure ou un début de gelure, l'Assurance Maladie conseille de <strong>réchauffer progressivement</strong> la zone :</p>
<ul>
  <li>en glissant les mains sous les aisselles, ou en enveloppant la zone dans une couverture ;</li>
  <li>ou dans un <strong>bain tiède</strong>, dont on augmente doucement la température sans jamais dépasser 42 °C, surtout s'il y a des plaies. On laisse la zone dans l'eau jusqu'à ce qu'elle redevienne rougeâtre ;</li>
  <li>en faisant revenir le sang vers les extrémités : moulinets des bras, frapper dans ses mains, piétiner sur place.</li>
</ul>
<p>Une fois la peau réchauffée et sèche, une {{lien:Amazon creme mains reparatrice|crème mains réparatrice}} aide à garder une peau souple face au froid sec, comme nous l'expliquons dans notre article sur <a href="/journal/mains-seches-crevassees.html">les mains sèches et crevassées en hiver</a>. Ne mettez pas de crème sur une peau abîmée, avec cloques ou plaies, et demandez conseil à votre pharmacien avant d'appliquer un produit sur une engelure : lisez toujours la notice.</p>

<h2>Les gestes à éviter</h2>
<p>Certains réflexes aggravent les lésions. L'Assurance Maladie déconseille de :</p>
<ul>
  <li><strong>frotter, masser ou manipuler</strong> la zone atteinte, ce qui risque de détruire les tissus ;</li>
  <li>utiliser une <strong>chaleur sèche</strong> : sèche-cheveux, radiateur soufflant. Elle peut aggraver les lésions, d'autant qu'une peau engourdie sent mal la chaleur et se brûle facilement (voir <a href="/journal/brulure-legere-que-faire.html">brûlure légère : que faire</a>) ;</li>
  <li>boire de l'<strong>alcool</strong> pour « se réchauffer » : il dilate les vaisseaux et augmente la perte de chaleur. Le Vidal rappelle qu'il ne protège pas du froid et favorise l'hypothermie.</li>
</ul>
<p>Un doute sur une rougeur ou une démangeaison qui ne passe pas ? Vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à préparer l'échange avec votre pharmacien ou votre médecin.</p>

<h2>Prévenir les engelures cet hiver</h2>
<p>Selon l'Assurance Maladie, on évite les engelures en protégeant correctement les mains et les pieds du froid. Concrètement, d'après le Vidal et Santé.fr :</p>
<ul>
  <li><strong>superposer plusieurs couches</strong> de vêtements secs : chaque couche d'air isole du froid ;</li>
  <li>porter des <strong>gants fourrés</strong>, un bonnet qui couvre les oreilles, une écharpe ou un cache-nez, et ne pas laisser les mains découvertes ;</li>
  <li>choisir des <strong>chaussures larges et souples</strong> et des chaussettes en laine <strong>non serrées</strong> : le Vidal souligne que des chaussures ou chaussettes trop serrées favorisent les engelures ;</li>
  <li><strong>changer au plus vite les vêtements mouillés</strong> (neige, pluie, transpiration), car l'humidité amplifie l'action du froid ;</li>
  <li>ne pas rester immobile face au vent, manger suffisamment et boire chaud.</li>
</ul>
<p>Si vos doigts deviennent soudain très blancs et froids par crises, l'Assurance Maladie conseille aussi de préférer les moufles aux gants et d'arrêter le tabac : c'est le cas du phénomène de Raynaud, qui mérite d'en parler à son médecin.</p>

<h2>Quand consulter ?</h2>
<p>Appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong>, ou rendez-vous aux urgences, si :</p>
<ul>
  <li>la peau est <strong>insensible, bleu-noirâtre ou cloquée</strong> : ce sont des signes de gelure grave selon Santé.fr, qui nécessitent des soins à l'hôpital ;</li>
  <li>une personne qui a eu froid parle lentement, semble confuse, perd sa coordination ou est très fatiguée : ce sont des signes d'hypothermie.</li>
</ul>
<p>Consultez votre médecin :</p>
<ul>
  <li>si la peau est <strong>blanche ou jaune-gris, ferme, cireuse et engourdie</strong> (Santé.fr) ;</li>
  <li>si les lésions ne s'améliorent pas, s'ouvrent ou forment une plaie ;</li>
  <li>si les engelures reviennent souvent, ou si vous avez une maladie chronique (diabète, maladie cardiaque ou respiratoire), car Santé.fr range ces personnes parmi les plus exposées au froid ;</li>
  <li>si vos doigts blanchissent par crises, d'un seul côté, sans froid, ou si les épisodes s'aggravent (Assurance Maladie, phénomène de Raynaud).</li>
</ul>
<p>Chez un bébé ou un jeune enfant, au moindre doute, demandez l'avis du médecin.</p>
""",
    "faq": [
        ("Comment reconnaître une engelure ?", "<p>Selon l'Assurance Maladie, l'engelure forme de petites plaques rouges, voire violacées, qui gonflent et démangent, surtout sur les doigts et les orteils. Les démangeaisons augmentent quand la peau se réchauffe.</p>"),
        ("Faut-il frotter une engelure pour la réchauffer ?", "<p>Non. L'Assurance Maladie déconseille de frotter ou de masser la zone, ce qui peut abîmer les tissus. Réchauffez-la progressivement, sous l'aisselle, dans une couverture ou dans un bain tiède, sans dépasser 42 °C.</p>"),
        ("Peut-on utiliser un sèche-cheveux sur une engelure ?", "<p>Non. La chaleur sèche (sèche-cheveux, radiateur soufflant) peut aggraver les lésions, selon l'Assurance Maladie. Une peau engourdie sent mal la chaleur et se brûle facilement.</p>"),
        ("Quelle est la différence entre engelure et gelure ?", "<p>L'engelure vient d'une contraction des petits vaisseaux de la peau au froid ; la gelure est une lésion des tissus due au gel, qui peut être profonde. Une peau insensible, noirâtre ou cloquée évoque une gelure grave : appelez le 15 ou le 112.</p>"),
        ("Comment éviter les engelures ?", "<p>Protégez mains et pieds : gants fourrés, plusieurs couches de vêtements secs, chaussures larges et chaussettes en laine non serrées, et changez vite les vêtements mouillés, conseillent l'Assurance Maladie et le Vidal.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : les gelures, des lésions à traiter rapidement", "https://www.ameli.fr/assure/sante/themes/froid-pathologies-sante/gelures"),
        ("Santé.fr (ministère chargé de la santé) : grand froid, information du public", "https://www.sante.fr/grand-froid-information-du-public"),
        ("Vidal : se protéger du froid", "https://www.vidal.fr/sante/voyage/pendant-voyage/protection-froid.html"),
        ("Assurance Maladie : doigts blancs et froids, que faire et quand consulter ?", "https://www.ameli.fr/assure/sante/themes/phenomene-raynaud/bons-reflexes-cas-faut-consulter-que-faire"),
    ],
},
{
    "slug": "soleil-au-ski-proteger-peau-yeux",
    "title": "Soleil au ski : comment protéger sa peau et ses yeux ?",
    "h1": "Soleil au ski : comment protéger sa peau et ses yeux en montagne ?",
    "description": "Soleil au ski : pourquoi les UV sont plus forts en montagne, quelle crème et quelles lunettes choisir, enfants, ophtalmie des neiges et quand consulter.",
    "date": "2026-12-04",
    "category": "Soleil & été",
    "read": 5,
    "guide": None,
    "image": "/img/og/soleil-au-ski-proteger-peau-yeux.jpg",
    "answer": """<p>Au ski, le soleil est plus agressif qu'en plaine : les UV sont moins filtrés en altitude et la neige les renvoie fortement. Protégez la peau avec une crème à indice élevé renouvelée régulièrement, les lèvres avec un stick à filtre UV et les yeux avec des lunettes ou un masque de catégorie 3 ou 4. Un œil très douloureux qui ne supporte plus la lumière doit être vu le jour même ; en cas d'urgence, appelez le 15 ou le 112.</p>""",
    "body": """
<p>Il fait froid, le ciel est parfois voilé, et pourtant on rentre de la piste avec le visage rouge et les yeux qui piquent. Le <strong>soleil au ski</strong> est trompeur : le Vidal rappelle que « le froid fait souvent oublier les dangers du soleil ». Voici comment protéger sa peau, ses lèvres et ses yeux en montagne, d'après l'Assurance Maladie (ameli.fr) et le Vidal.</p>

<h2>Pourquoi le soleil est plus dangereux en montagne</h2>
<p>Deux raisons se cumulent. D'abord l'<strong>altitude</strong> : selon le Vidal, les ultraviolets y sont moins filtrés par l'atmosphère. Ensuite la <strong>réverbération</strong> : la neige est une surface très réfléchissante, qui renvoie 85 % des UV d'après le Vidal (contre 20 % pour le sable). On reçoit donc les rayons d'en haut et d'en bas, y compris sous le menton et le nez.</p>
<p>L'Assurance Maladie classe d'ailleurs le sol réfléchissant (neige, sable, eau) et l'altitude parmi les circonstances qui comportent un risque supplémentaire, tout comme une couverture nuageuse légère, qui donne une fausse impression de sécurité. Les nuages ne dispensent pas de se protéger.</p>

<h2>Protéger la peau : crème solaire et vêtements</h2>
<ul>
  <li><strong>Un indice élevé</strong> : le Vidal conseille d'emporter une crème à facteur de protection d'au moins 30 pour les sports d'hiver. L'Assurance Maladie rappelle qu'aucune crème n'est un « écran total » : ce terme n'est plus autorisé.</li>
  <li><strong>Appliquer avant de partir</strong> : une couche généreuse environ 30 minutes avant l'exposition, même par temps nuageux (ameli.fr), sans oublier le nez, les oreilles, le dessous du menton et la nuque.</li>
  <li><strong>Renouveler</strong> : toutes les deux heures, et après un effort intense ou une transpiration abondante, selon l'Assurance Maladie. Un petit tube dans la poche de la veste facilite la chose ; pour le visage, il existe des {{lien:Flaconi crème solaire visage|crèmes solaires visage}} faciles à emporter.</li>
  <li><strong>Couvrir</strong> : bonnet ou casque, cagoule ou tour de cou, gants. Les vêtements restent la protection la plus simple.</li>
  <li><strong>Choisir ses heures</strong> : l'Assurance Maladie conseille d'éviter l'exposition entre 12 h et 16 h, quand les rayons sont les plus intenses. Une pause à l'ombre à midi a donc du sens.</li>
</ul>
<p>Et l'air froid, sec et venteux assèche aussi la peau : voyez nos conseils sur <a href="/journal/mains-seches-crevassees.html">les mains sèches et crevassées en hiver</a>.</p>

<h2>Les lèvres, souvent oubliées</h2>
<p>Exposées au vent, au froid et au soleil, les lèvres gercent et brûlent vite en altitude. Le Vidal recommande un baume pour les lèvres avec filtre UV : un {{lien:Amazon stick levres spf 50|stick lèvres SPF 50}} se glisse dans une poche et se réapplique facilement, notamment après avoir bu ou mangé.</p>

<h2>Protéger les yeux : lunettes et masque</h2>
<p>Le Vidal met en garde contre l'<strong>ophtalmie des neiges</strong>, une inflammation des yeux due à une lumière trop intense. Pour l'éviter, il conseille des lunettes intégrales (qui protègent aussi sur les côtés) avec des verres filtrants de <strong>catégorie 3 ou 4</strong>, en demandant conseil à un opticien ou dans un magasin de matériel de montagne.</p>
<p>D'après l'Assurance Maladie :</p>
<ul>
  <li>les lunettes doivent porter le <strong>marquage CE</strong> et la mention <strong>UV 400</strong>, qui indique un filtrage de 100 % des UV ;</li>
  <li>la catégorie 3 convient à une forte luminosité, la catégorie 4 à la haute montagne, mais elle <strong>n'est pas adaptée à la conduite</strong> : prévoyez une autre paire pour le trajet en voiture ;</li>
  <li>un verre foncé ne protège pas forcément des UV, et des verres de catégorie 0 n'offrent aucune protection.</li>
</ul>
<p>Pour comparer les modèles, vous pouvez {{lien:Optical Center lunettes de soleil|voir des lunettes de soleil}} et vérifier ces mentions sur la fiche produit.</p>

<h2>Enfants : une protection renforcée</h2>
<p>L'Assurance Maladie rappelle que la peau des enfants est moins bien protégée et que les expositions de l'enfance pèsent sur le risque de mélanome à l'âge adulte. Un <strong>bébé de moins d'un an</strong> ne doit jamais être exposé directement au soleil. Pour les enfants à la montagne, le Vidal conseille une crème d'indice 30 au minimum sur le visage, renouvelée toutes les deux heures, un stick pour les lèvres et des lunettes intégrales attachées par un cordon pour ne pas les perdre.</p>
<p>Une question sur un coup de soleil ou une rougeur au retour des pistes ? Vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui vous aide à préparer l'échange avec votre pharmacien.</p>

<h2>Quand consulter ?</h2>
<p>Appelez le <strong>15</strong> (ou le <strong>112</strong>) devant des signes d'insolation ou de coup de chaleur, que le Vidal décrit comme graves : très forte fièvre, état de choc, convulsions. Même réflexe devant une personne qui fait un malaise.</p>
<p>Consultez un médecin rapidement en cas de :</p>
<ul>
  <li><strong>coup de soleil étendu avec cloques</strong>, fièvre, nausées ou gonflement de la peau, des signes de forme plus grave selon le Vidal ;</li>
  <li>coup de soleil chez un <strong>bébé ou un jeune enfant</strong> ;</li>
  <li><strong>douleur intense de l'œil</strong>, baisse de la vision ou impossibilité de supporter la lumière : l'Assurance Maladie demande alors de voir un ophtalmologiste ou de se rendre aux urgences le jour même ;</li>
  <li>œil rouge qui ne s'améliore pas en quelques jours.</li>
</ul>
<p>Pour une brûlure d'une autre origine, voyez aussi <a href="/journal/brulure-legere-que-faire.html">brûlure légère : que faire</a>. Avant d'utiliser un produit sur un coup de soleil, lisez la notice et demandez conseil à votre pharmacien.</p>
""",
    "faq": [
        ("Faut-il mettre de la crème solaire au ski quand il fait gris ?", "<p>Oui. L'Assurance Maladie rappelle que les nuages ne dispensent pas de se protéger : une couverture nuageuse légère donne une fausse impression de sécurité. Appliquez la crème environ 30 minutes avant de sortir, même par temps couvert.</p>"),
        ("Quel indice de crème solaire pour la montagne ?", "<p>Le Vidal conseille un facteur de protection d'au moins 30 pour les sports d'hiver. Renouvelez l'application toutes les deux heures et après un effort intense, selon l'Assurance Maladie.</p>"),
        ("Quelle catégorie de lunettes pour le ski ?", "<p>Le Vidal recommande des verres de catégorie 3 ou 4, de préférence en lunettes intégrales. Vérifiez le marquage CE et la mention UV 400. La catégorie 4 ne convient pas à la conduite automobile.</p>"),
        ("Qu'est-ce que l'ophtalmie des neiges ?", "<p>C'est une inflammation des yeux due à une lumière trop intense, notamment réfléchie par la neige, selon le Vidal. Un œil très douloureux, qui ne supporte plus la lumière ou voit moins bien, doit être examiné le jour même par un ophtalmologiste ou aux urgences.</p>"),
        ("Peut-on emmener un bébé au soleil à la montagne ?", "<p>L'Assurance Maladie indique qu'un bébé de moins d'un an ne doit jamais être exposé directement au soleil : ombre, chapeau à larges bords et vêtements couvrants. Demandez conseil à votre médecin avant un séjour en altitude avec un nourrisson.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : dangers du soleil, comment s'en protéger ?", "https://www.ameli.fr/assure/sante/themes/coup-soleil/prevention"),
        ("Vidal : s'équiper pour les sports d'hiver", "https://www.vidal.fr/sante/voyage/pendant-voyage/montagne-securite/equipement.html"),
        ("Vidal : protéger ses enfants aux sports d'hiver", "https://www.vidal.fr/sante/enfants/prevention-accidents/proteger-montagne/sports-hiver.html"),
        ("Vidal : coup de soleil (érythème solaire)", "https://www.vidal.fr/maladies/peau-cheveux-ongles/coup-soleil-erytheme-solaire.html"),
        ("Assurance Maladie : œil rouge, que faire et quand consulter ?", "https://www.ameli.fr/assure/sante/themes/oeil-rouge/que-faire-quand-consulter"),
    ],
},
{
    "slug": "gastro-enfant-que-faire",
    "title": "Gastro chez l'enfant : que faire et quand consulter ?",
    "h1": "Gastro chez l'enfant : que faire pour éviter la déshydratation ?",
    "description": "Gastro chez l'enfant : solution de réhydratation orale, lait et repas à poursuivre, signes de déshydratation à surveiller et quand consulter sans tarder.",
    "date": "2026-12-03",
    "category": "Bébé & enfant",
    "read": 5,
    "guide": None,
    "image": "/img/og/gastro-enfant-que-faire.jpg",
    "answer": """<p>En cas de gastro chez l'enfant, le plus important est d'éviter la déshydratation : proposez une solution de réhydratation orale (SRO, en pharmacie) par petites quantités et souvent, continuez l'allaitement ou le lait habituel et une alimentation normale. Consultez rapidement un bébé de moins de 2 ans qui a déjà eu au moins trois selles liquides en quelques heures, et appelez le 15 (ou le 112) devant un enfant très fatigué, pâle, qui ne boit plus ou vomit tout.</p>""",
    "body": """
<p>Diarrhée soudaine, vomissements, ventre qui fait mal : l'hiver est la saison de la <strong>gastro chez l'enfant</strong>, qui circule surtout dans les crèches et les écoles. Elle guérit en général seule ; le vrai danger, surtout chez le nourrisson, c'est la déshydratation. Voici les bons gestes recommandés par l'Assurance Maladie (ameli.fr) et Santé.fr</p>

<h2>Gastro de l'enfant : de quoi parle-t-on ?</h2>
<p>On parle de diarrhée quand les selles deviennent plus fréquentes et plus liquides, au-delà de trois par jour. La gastro-entérite s'accompagne souvent de vomissements brutaux, de douleurs au ventre, de nausées, d'une perte d'appétit, de fièvre et de fatigue.</p>
<p>Selon l'Assurance Maladie, il s'agit le plus souvent d'une <strong>infection virale</strong> ; le rotavirus est le virus le plus fréquent chez les moins de 5 ans. Les vomissements durent en général un à deux jours, la diarrhée peut persister une à deux semaines. Santé.fr rappelle que les antibiotiques ne servent à rien dans la plupart des gastros, puisqu'elles sont virales.</p>

<h2>Faire boire : la solution de réhydratation orale</h2>
<p>La <strong>solution de réhydratation orale (SRO)</strong> est le traitement de base. Vendue en pharmacie sous forme de sachets de poudre à diluer, elle apporte l'eau, le sucre et le sel perdus. Sur prescription, elle est prise en charge par l'Assurance Maladie chez l'enfant de moins de 5 ans. Préparez-la exactement comme indiqué sur la notice : ne changez jamais la dilution.</p>
<ul>
  <li>Commencez dès les premières selles liquides, avant même la consultation, et poursuivez tant que dure la gastro.</li>
  <li>Proposez-la en <strong>très petites quantités, plusieurs fois par heure</strong>, puis augmentez peu à peu, selon la soif de l'enfant.</li>
  <li>S'il vomit, donnez-la bien fraîche, à petites gorgées ou à la cuillère, très régulièrement, puis laissez-le boire à sa soif.</li>
</ul>
<p>À éviter, selon l'Assurance Maladie : l'eau pure seule (pas assez salée ni sucrée), les sodas et les boissons uniquement sucrées. Pour les quantités adaptées à l'âge de votre enfant, demandez au médecin ou au pharmacien.</p>

<h2>Que donner à manger ?</h2>
<p>On ne met plus l'enfant « à la diète ». L'Assurance Maladie conseille :</p>
<ul>
  <li><strong>bébé allaité</strong> : continuez l'allaitement comme d'habitude et proposez la SRO entre les tétées ;</li>
  <li><strong>bébé nourri au lait en poudre</strong> : la SRO remplace le lait pendant quelques heures seulement, puis on reprend le lait habituel, avec la SRO entre les biberons tant que le risque de déshydratation persiste ;</li>
  <li><strong>enfant qui mange de tout</strong> : gardez une alimentation variée en évitant les aliments difficiles à digérer ou laxatifs (légumes verts, fruits acides). Riz, pomme râpée ou en compote, banane, compote de coing, pain grillé sont de bonnes options, avec des bouillons de légumes pour boire.</li>
</ul>
<p>Une fois la diarrhée terminée, revenez progressivement aux repas habituels sur trois à quatre jours.</p>

<h2>Surveiller votre enfant et les médicaments à éviter</h2>
<p>Chez le nourrisson, l'Assurance Maladie conseille de le <strong>peser</strong> (une perte de poids est un signe de déshydratation), de prendre sa température avec un {{lien:Amazon thermometre digital|thermomètre électronique}}, de noter le nombre de selles, de vomissements et ce qu'il a bu, et d'observer son comportement (voir notre guide <a href="/guides/quel-thermometre-choisir.html">quel thermomètre choisir</a>).</p>
<p>Ne donnez <strong>aucun médicament de vous-même</strong> : l'Assurance Maladie déconseille chez l'enfant les médicaments contre les vomissements, les antidiarrhéiques et les antiseptiques intestinaux vendus sans ordonnance, ainsi que les argiles avant 2 ans. En cas de fièvre, les anti-inflammatoires sont contre-indiqués si l'enfant est déshydraté. Demandez toujours conseil au médecin ou au pharmacien, et lisez la notice. Vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a> pour préparer cet échange.</p>

<h2>Limiter la contagion à la maison</h2>
<p>Les virus de la gastro passent par les mains, les objets et les surfaces, et un enfant peut rester contagieux quelques jours après avoir guéri. Les gestes conseillés par l'Assurance Maladie et Santé.fr :</p>
<ul>
  <li>lavez-vous les mains <strong>à l'eau et au savon</strong>, et celles de l'enfant, après les toilettes, après chaque change et avant les repas. Le gel hydroalcoolique ne dépanne que sur des mains propres ;</li>
  <li>nettoyez les toilettes, le pot et les surfaces souillées, en portant des gants jetables, et lavez à part, à haute température, le linge sali ;</li>
  <li>ne partagez ni verres, ni couverts, ni brosses à dents ; une personne malade ne prépare pas les repas ;</li>
  <li>gardez l'enfant à la maison pendant la phase aiguë plutôt que de l'envoyer à la crèche ou à l'école.</li>
</ul>
<p>Un <strong>vaccin contre le rotavirus</strong>, qui se boit, est recommandé pour tous les nourrissons de 6 semaines à 6 mois : parlez-en à votre médecin ou à votre sage-femme. Il ne protège pas contre les autres virus de la gastro.</p>

<h2>Quand consulter ?</h2>
<p>Appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong> en cas de signes de déshydratation : enfant anormalement agité ou au contraire mou, somnolent, difficile à réveiller, qui gémit ; teint pâle, yeux cernés, langue sèche, respiration rapide, peu d'urines, perte de poids rapide ; ou vomissements qui continuent malgré la SRO. Les bébés de moins de 6 mois et les enfants atteints d'une maladie chronique se déshydratent plus vite.</p>
<p>Consultez un médecin <strong>sans tarder</strong> si :</p>
<ul>
  <li>votre bébé a moins de 2 ans et a eu au moins trois selles liquides en quelques heures, avec ou sans vomissements ;</li>
  <li>l'enfant ne mange plus et ne boit plus, ou vomit à chaque prise ;</li>
  <li>la fièvre dépasse 38,5 °C ;</li>
  <li>les selles contiennent des glaires ou du sang ;</li>
  <li>la diarrhée dure plus de deux jours ou s'aggrave ;</li>
  <li>vous revenez d'un voyage dans un pays tropical, ou son comportement vous inquiète.</li>
</ul>
""",
    "faq": [
        ("Combien de temps dure une gastro chez l'enfant ?", "<p>Selon l'Assurance Maladie, les vomissements durent en général un à deux jours et la diarrhée peut persister une à deux semaines. Consultez si la diarrhée dure plus de deux jours ou s'aggrave, et toujours rapidement chez un bébé de moins de 2 ans.</p>"),
        ("Peut-on donner de l'eau à un enfant qui a la gastro ?", "<p>L'eau seule ne suffit pas : elle n'apporte ni le sel ni le sucre perdus. L'Assurance Maladie recommande une solution de réhydratation orale, préparée selon la notice, et déconseille les sodas et boissons seulement sucrées.</p>"),
        ("Faut-il arrêter le lait pendant une gastro ?", "<p>Non pour l'allaitement, qui se poursuit avec de la SRO entre les tétées. Pour le lait en poudre, la SRO le remplace quelques heures seulement, puis on reprend le lait habituel. Demandez conseil au médecin si votre bébé tolère mal la reprise.</p>"),
        ("Mon enfant peut-il aller à la crèche ou à l'école ?", "<p>Pour une gastro virale, l'Assurance Maladie conseille d'éviter la collectivité pendant la phase aiguë. Pour une gastro bactérienne, le retour se fait selon l'avis du médecin, après des analyses de selles.</p>"),
        ("Existe-t-il un vaccin contre la gastro ?", "<p>Il existe un vaccin oral contre le rotavirus, recommandé pour tous les nourrissons de 6 semaines à 6 mois et remboursé par l'Assurance Maladie. Il ne protège pas contre les autres causes de gastro. Parlez-en à votre médecin.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : diarrhée et gastro-entérite de l'enfant, que faire et quand consulter ?", "https://www.ameli.fr/assure/sante/themes/gastro-enterite-enfant/que-faire-quand-consulter"),
        ("Assurance Maladie : symptômes et causes de la gastro-entérite chez l'enfant", "https://www.ameli.fr/assure/sante/themes/gastro-enterite-enfant/comprendre-gastro-enterite-enfant"),
        ("Assurance Maladie : prévenir la gastro-entérite chez l'enfant et vaccination des nourrissons", "https://www.ameli.fr/assure/sante/themes/gastro-enterite-enfant/prevention"),
        ("Santé.fr (Antibio'Malin) : gastro-entérite aiguë", "https://www.sante.fr/antibiomalin-pour-savoir-comment-bien-utiliser-les-antibiotiques/gastro-enterite-definition-diagnostic-traitement-prevention"),
        ("HAS : la vaccination des nourrissons contre les infections à rotavirus", "https://www.has-sante.fr/jcms/p_3352137/fr/la-has-recommande-la-vaccination-des-nourrissons-contre-les-infections-a-rotavirus"),
    ],
},
{
    "slug": "comment-conserver-ses-medicaments",
    "title": "Comment conserver ses médicaments à la maison ?",
    "h1": "Comment conserver ses médicaments à la maison : les bons réflexes",
    "description": "Comment conserver ses médicaments : boîte d'origine et notice, à l'abri de la chaleur et de l'humidité, hors de portée des enfants, et retour en pharmacie.",
    "date": "2026-12-02",
    "category": "Bon usage",
    "read": 5,
    "guide": None,
    "image": "/img/og/comment-conserver-ses-medicaments.jpg",
    "answer": """<p>Pour bien conserver ses médicaments, gardez-les dans leur boîte d'origine avec la notice, regroupés en un seul endroit, hors de portée des enfants, à l'abri de la lumière, de la chaleur et de l'humidité, et respectez la température indiquée sur l'emballage (certains vont au réfrigérateur). Triez-les deux à trois fois par an et rapportez en pharmacie ceux qui sont périmés, inutilisés ou dont l'aspect a changé.</p>""",
    "body": """
<p>Boîtes entamées, sirop ouvert l'hiver dernier, collyre qui traîne dans la salle de bains : savoir <strong>comment conserver ses médicaments</strong> à la maison évite qu'ils perdent leur efficacité, qu'un enfant les avale par accident ou qu'on reprenne un traitement qui n'est plus adapté. Voici les règles données par l'ANSM (Agence nationale de sécurité du médicament), Santé.fr et le Vidal.</p>

<h2>Un seul endroit, fermé et hors de portée des enfants</h2>
<p>Santé.fr conseille de <strong>regrouper tous les médicaments au même endroit</strong>, hors de portée des enfants, à l'abri de la lumière, de l'humidité et de la chaleur. Concrètement :</p>
<ul>
  <li>choisissez un meuble ou une boîte <strong>en hauteur</strong>, idéalement qui ferme, plutôt qu'un tiroir accessible ou le dessus de la table de nuit ;</li>
  <li>évitez les pièces où la température et l'humidité varient beaucoup : une salle de bains embuée ou le dessus d'un radiateur ne sont pas de bons endroits ;</li>
  <li>ne laissez pas traîner un médicament « pour ne pas oublier de le prendre » : c'est souvent ainsi qu'un tout-petit y accède.</li>
</ul>
<p>Une {{lien:Amazon boite rangement medicaments|boîte de rangement à couvercle}}, rangée en hauteur, suffit souvent à garder l'ensemble au même endroit. Pour savoir quoi y mettre, voyez aussi notre rayon <a href="/rayon/armoire-a-pharmacie/">l'armoire à pharmacie idéale</a>.</p>

<h2>Toujours dans la boîte d'origine, avec la notice</h2>
<p>L'ANSM recommande de garder chaque médicament <strong>dans sa boîte d'origine, avec sa notice et son dispositif d'administration</strong> (pipette, cuillère-mesure, seringue doseuse). La boîte permet d'identifier le médicament, son dosage, son numéro de lot et sa date de péremption ; la notice indique comment le prendre, les contre-indications et les conditions de conservation. Le Vidal insiste : ne jetez pas les notices.</p>
<p>Évitez de mélanger des comprimés de plusieurs boîtes ou de découper les plaquettes au point de perdre le nom et la date. Un pilulier sert à préparer quelques jours de traitement, pas à stocker des médicaments sur la durée.</p>

<h2>Température : lisez l'emballage</h2>
<p>Santé.fr et l'ANSM distinguent trois cas, indiqués sur la boîte :</p>
<ul>
  <li><strong>à conserver entre 2 et 8 °C</strong> : au réfrigérateur. Une fois sorti, le médicament doit être utilisé assez rapidement, sans le laisser longtemps hors du froid ;</li>
  <li><strong>à conserver en dessous de 25 °C ou de 30 °C</strong> : à la maison, dans sa boîte, à l'abri du soleil direct ;</li>
  <li><strong>sans mention particulière</strong> : la température ambiante convient.</li>
</ul>
<p>En déplacement, l'ANSM conseille une trousse ou un sac isotherme (avec des éléments réfrigérants, sans contact direct ni congélation, pour les médicaments qui se conservent au froid) et rappelle qu'une voiture garée au soleil peut être dangereuse pour les médicaments. En avion, gardez votre traitement en bagage cabine, dans sa boîte, avec la notice et l'ordonnance. Une {{lien:Amazon trousse isotherme medicaments|trousse isotherme}} peut être utile pour les trajets.</p>

<h2>Dates de péremption et produits déjà ouverts</h2>
<p>Avant de prendre un médicament, vérifiez <strong>qu'il n'est pas périmé</strong>, comme le rappelle l'ANSM. Certains produits se gardent moins longtemps une fois ouverts : la notice précise alors le délai d'utilisation après ouverture. Notez la date d'ouverture sur la boîte au feutre, c'est un réflexe simple.</p>
<p>Le Vidal conseille de <strong>ne pas conserver les collyres déjà utilisés ni les antibiotiques en suspension buvable</strong> une fois le traitement terminé. Et si l'aspect d'un médicament a changé (couleur, odeur, comprimé qui s'effrite, sirop trouble), ne le prenez pas.</p>
<p>Enfin, Santé.fr rappelle qu'avant de réutiliser un médicament prescrit pour un épisode précédent, il faut en parler à un médecin : un traitement adapté hier ne l'est pas forcément aujourd'hui. En cas de doute sur un produit, demandez à votre pharmacien, ou <a href="/#lea">posez votre question à notre pharmacienne virtuelle</a> pour préparer cet échange.</p>

<h2>Trier et rapporter en pharmacie</h2>
<p>Le Vidal recommande de <strong>trier son armoire à pharmacie deux à trois fois par an</strong>. Les médicaments à usage humain non utilisés, périmés ou non, entamés ou non (comprimés, gélules, sirops, ampoules, aérosols, crèmes et pommades), se rapportent en pharmacie, qui les collecte gratuitement. Selon le ministère de la Transition écologique, ils sont ensuite incinérés pour produire de l'énergie. Les <strong>cartons et les notices</strong>, eux, vont dans la poubelle de tri.</p>
<p>Ne jetez jamais de médicaments à la poubelle, dans l'évier ou les toilettes : ils polluent et peuvent intoxiquer un enfant ou un animal. Pour un vieux thermomètre à mercure, voyez notre guide <a href="/guides/quel-thermometre-choisir.html">quel thermomètre choisir</a>.</p>

<h2>Quand consulter ?</h2>
<ul>
  <li><strong>Un enfant (ou un adulte) a avalé un médicament par erreur</strong> : appelez sans attendre le <strong>15</strong> (SAMU), le <strong>112</strong> ou un centre antipoison, même s'il ne présente aucun symptôme, en gardant la boîte à portée de main.</li>
  <li><strong>Un médicament conservé au froid est resté longtemps à température ambiante</strong>, a gelé ou a été exposé à une forte chaleur : demandez à votre pharmacien s'il peut encore être utilisé.</li>
  <li><strong>Les symptômes d'une ancienne maladie reviennent</strong> : consultez votre médecin plutôt que de reprendre seul un reste de traitement.</li>
  <li>Vous avez un doute sur un médicament (aspect, date, mélange de boîtes) : ne le prenez pas et montrez-le au pharmacien.</li>
</ul>
""",
    "faq": [
        ("Peut-on ranger ses médicaments dans la salle de bains ?", "<p>Ce n'est pas l'endroit idéal : Santé.fr conseille de les garder à l'abri de l'humidité et de la chaleur, ce qui est rarement le cas d'une salle de bains après une douche. Préférez un placard fermé, en hauteur, dans une pièce tempérée.</p>"),
        ("Faut-il garder la boîte et la notice ?", "<p>Oui. L'ANSM recommande de conserver chaque médicament dans sa boîte d'origine avec sa notice et son dispositif d'administration (pipette, cuillère-mesure) : c'est ce qui permet de l'identifier et de savoir comment l'utiliser.</p>"),
        ("Peut-on prendre un médicament périmé ?", "<p>Non : vérifiez toujours la date de péremption avant la prise, et rapportez les médicaments périmés en pharmacie. Pour certains produits, la notice fixe aussi un délai d'utilisation après ouverture.</p>"),
        ("Où jeter ses médicaments périmés ?", "<p>À la pharmacie, qui reprend gratuitement les médicaments à usage humain, périmés ou non, entamés ou non. Les cartons et notices vont dans la poubelle de tri. Jamais à la poubelle ordinaire, dans l'évier ni dans les toilettes.</p>"),
        ("Un médicament à conserver au frigo est resté dehors : que faire ?", "<p>Ne l'utilisez pas sans avis : demandez à votre pharmacien, en lui précisant combien de temps et à quelle température il est resté hors du réfrigérateur.</p>"),
    ],
    "sources": [
        ("ANSM : transport et conservation des médicaments", "https://ansm.sante.fr/dossiers-thematiques/transport-et-conservation-des-medicaments"),
        ("ANSM : médicaments, les bons réflexes (dépliant)", "https://ansm.sante.fr/uploads/2023/06/06/depliant-bon-usage.pdf"),
        ("Santé.fr : bon usage du médicament", "https://sante.fr/bon-usage-du-medicament"),
        ("Vidal : la pharmacie à la maison", "https://www.vidal.fr/medicaments/pharmacie-familiale/pharmacie-maison.html"),
        ("Ministère de la Transition écologique : que faire de mes médicaments non utilisés ?", "https://www.ecologie.gouv.fr/je-veux-savoir-faire-mes-medicaments-non-utilises"),
    ],
},
{
    "slug": "comment-mieux-dormir",
    "title": "Comment mieux dormir : conseils et quand consulter",
    "h1": "Comment mieux dormir ? Les bons réflexes et quand consulter",
    "description": "Comment mieux dormir ? Horaires réguliers, pas de café après 16 h, écrans coupés le soir, chambre fraîche et sombre, et les signes qui doivent faire consulter.",
    "date": "2026-12-01",
    "category": "Sommeil & bien-être",
    "read": 5,
    "guide": None,
    "image": "/img/og/comment-mieux-dormir.jpg",
    "answer": """<p>Pour mieux dormir, couchez-vous et levez-vous à heures régulières, évitez café, thé et sodas après 16 h et l'alcool le soir, coupez les écrans bien avant le coucher et gardez une chambre sombre, calme, entre 18 et 20 °C. Si le sommeil ne vient pas, levez-vous pour une activité calme. Consultez si les nuits difficiles reviennent plusieurs fois par semaine depuis plusieurs semaines.</p>""",
    "body": """
<p>Difficulté à s'endormir, réveils au milieu de la nuit, fatigue au lever : se demander <strong>comment mieux dormir</strong> est très courant. Santé.fr indique qu'un Français sur trois se plaint d'insomnie et que l'insomnie chronique touche près de 20 % de la population. Bonne nouvelle : dans beaucoup de cas, quelques habitudes simples, appelées « hygiène du sommeil », suffisent à améliorer les nuits. Voici les conseils de Santé.fr et du Vidal, et les signes qui doivent amener à consulter.</p>

<h2>Insomnie passagère ou chronique : de quoi parle-t-on ?</h2>
<p>Santé.fr distingue deux situations :</p>
<ul>
  <li>l'<strong>insomnie aiguë</strong> (ou passagère), qui dure d'une nuit à quelques semaines, souvent liée à un stress, un bruit, un déménagement, une douleur ;</li>
  <li>l'<strong>insomnie chronique</strong>, quand les troubles surviennent au moins 3 nuits par semaine pendant au moins 3 mois.</li>
</ul>
<p>Ce qui compte, ce n'est pas seulement le nombre d'heures dormies, mais les conséquences dans la journée : fatigue, difficultés de concentration, irritabilité, troubles de la mémoire. Parmi les causes fréquentes, Santé.fr cite l'anxiété et le stress, le bruit, les ronflements du conjoint, les douleurs, une literie inadaptée ou un excès de caféine ou d'alcool.</p>

<h2>Les habitudes de la journée qui préparent la nuit</h2>
<ul>
  <li><strong>Des horaires réguliers</strong> : se coucher et se lever à peu près à la même heure, y compris le week-end, aide l'horloge biologique.</li>
  <li><strong>La lumière du jour le matin</strong> : le Vidal conseille de s'exposer à la lumière naturelle dès le lever.</li>
  <li><strong>Du sport, mais pas trop tard</strong> : l'activité physique dans la journée favorise le sommeil ; Santé.fr et le Vidal conseillent d'éviter le sport après 20 h.</li>
  <li><strong>Pas d'excitants l'après-midi</strong> : café, thé, sodas caféinés et boissons énergisantes sont à éviter après 16 h. Le soir, évitez aussi l'alcool, qui perturbe le sommeil, et le tabac.</li>
  <li><strong>Une sieste courte</strong> : une vingtaine de minutes en début d'après-midi peut aider ; au-delà de 30 minutes ou trop tard, elle risque de gêner la nuit suivante.</li>
</ul>

<h2>Le soir : écrans, dîner et rituel du coucher</h2>
<ul>
  <li><strong>Couper les écrans</strong> : le Vidal recommande d'éviter téléphone, tablette et ordinateur dans l'heure et demie qui précède le coucher, et de ne pas regarder la télévision au lit.</li>
  <li><strong>Dîner léger</strong>, ni trop copieux ni trop tard.</li>
  <li><strong>Un rituel calme</strong> : lecture, musique douce, bain tiède. Santé.fr et le Vidal citent aussi une tisane ou un bol de lait pour leur effet relaxant ; une {{lien:Amazon tisane tilleul verveine|tisane tilleul-verveine}} peut faire partie de ce rituel, sans en attendre un effet sur le sommeil lui-même.</li>
  <li><strong>Se coucher quand le sommeil arrive</strong> : bâillements, paupières lourdes, nuque qui se relâche. Santé.fr conseille de ne pas lutter contre ces signaux.</li>
</ul>

<h2>Une chambre qui aide à dormir</h2>
<ul>
  <li><strong>Température</strong> : entre 18 et 20 °C, selon Santé.fr et le Vidal. Aérez la pièce chaque jour.</li>
  <li><strong>Obscurité</strong> : le Vidal conseille de faire le noir, l'obscurité favorisant la sécrétion de mélatonine, l'hormone du sommeil. Si vous ne pouvez pas occulter la fenêtre, un {{lien:Amazon masque de nuit|masque de nuit occultant}} est une solution simple.</li>
  <li><strong>Calme</strong> : rue bruyante, voisins, ronflements ? Des {{lien:Amazon bouchons oreilles mousse|bouchons d'oreilles en mousse}} peuvent limiter le bruit.</li>
  <li><strong>Literie</strong> : un lit ni trop mou ni trop dur, un oreiller adapté.</li>
  <li><strong>Pas de réveil sous les yeux</strong> : le Vidal rappelle que regarder l'heure trop souvent entretient l'insomnie.</li>
</ul>
<p>Ces accessoires sont regroupés dans le rayon <a href="/rayon/mal-dormir-sommeil/">mal dormir et sommeil</a>. Si c'est un rhume qui vous gâche les nuits en ce moment, voyez aussi nos conseils pour <a href="/journal/mal-de-gorge-que-faire.html">soulager un mal de gorge</a>.</p>

<h2>Et si on ne s'endort pas ?</h2>
<p>Inutile de rester à tourner dans son lit en regardant l'heure : le Vidal conseille de se lever et d'avoir une activité calme (lire, écouter de la musique douce), puis de retourner se coucher quand le sommeil revient.</p>
<p>Plantes, compléments alimentaires, somnifères : <strong>ne vous traitez pas seul</strong>. Santé.fr rappelle que les somnifères ne doivent jamais être pris sans avis médical, qu'ils exposent à une accoutumance et à une dépendance, et que leur durée doit rester courte. Le Vidal souligne que les remèdes à base de plantes n'ont pas de preuve scientifique solide d'efficacité. Avant tout produit, même vendu sans ordonnance, demandez conseil à votre pharmacien, surtout en cas de grossesse, d'allaitement, de traitement en cours ou chez l'enfant, et respectez la notice. Vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a> pour préparer cet échange.</p>

<h2>Quand consulter ?</h2>
<p>Parlez-en à votre médecin traitant, selon les critères du Vidal et de Santé.fr, si :</p>
<ul>
  <li>vous dormez mal <strong>plus de trois fois par semaine depuis plus de trois semaines</strong>, ou si les bons réflexes et l'automédication n'apportent pas d'amélioration au bout de quelques jours ;</li>
  <li>vous vous réveillez fatigué ou êtes <strong>somnolent dans la journée</strong> (attention au volant) ;</li>
  <li>vous <strong>ronflez fort</strong>, avec maux de tête au réveil : ce sont des signes possibles d'apnée du sommeil ;</li>
  <li>vous avez des impatiences ou des mouvements des jambes la nuit ;</li>
  <li>les troubles sont apparus avec un <strong>nouveau médicament</strong> ;</li>
  <li>vous vous réveillez très tôt sans pouvoir vous rendormir, vous vous sentez triste, anxieux ou sans énergie : les troubles du sommeil peuvent révéler une dépression, qui se soigne.</li>
</ul>
<p>Si vous avez des idées noires, appelez le <strong>3114</strong> (numéro national de prévention du suicide, 24 h/24). En cas d'urgence, appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong>.</p>
""",
    "faq": [
        ("Combien de temps avant de dormir faut-il arrêter les écrans ?", "<p>Le Vidal recommande d'éviter les écrans dans l'heure et demie qui précède le coucher, et de ne pas regarder la télévision au lit.</p>"),
        ("Quelle est la bonne température pour dormir ?", "<p>Santé.fr et le Vidal conseillent une chambre entre 18 et 20 °C, aérée chaque jour, calme et sombre.</p>"),
        ("Que faire quand on n'arrive pas à se rendormir ?", "<p>Plutôt que de rester au lit à regarder l'heure, levez-vous pour une activité calme (lecture, musique douce) et recouchez-vous dès que le sommeil revient.</p>"),
        ("La sieste empêche-t-elle de bien dormir ?", "<p>Pas si elle est courte : une vingtaine de minutes en début d'après-midi. Une sieste de plus de 30 minutes ou trop tardive peut gêner l'endormissement le soir.</p>"),
        ("Peut-on prendre un somnifère sans ordonnance ?", "<p>Santé.fr rappelle de ne jamais prendre de somnifère sans avis médical. Pour tout produit en vente libre (plantes, compléments), demandez conseil à votre pharmacien et lisez la notice ; si les troubles persistent, consultez votre médecin.</p>"),
    ],
    "sources": [
        ("Santé.fr : insomnie", "https://www.sante.fr/insomnie"),
        ("Vidal : quelques conseils pour bien dormir", "https://www.vidal.fr/maladies/psychisme/insomnie/que-faire.html"),
        ("Santé publique France : sommeil, les enjeux de santé", "https://www.santepubliquefrance.fr/sommeil/les-enjeux-de-sante"),
    ],
},
{
    "slug": "brulure-legere-que-faire",
    "title": "Brûlure légère : que faire et quand consulter ?",
    "h1": "Brûlure légère : que faire tout de suite et quand consulter ?",
    "description": "Brûlure légère : eau froide 10 à 15 minutes, ne pas percer les cloques, pansement adapté, et les signes qui imposent d'appeler le 15 ou le 112 sans attendre.",
    "date": "2026-11-30",
    "category": "Trousse & premiers soins",
    "read": 5,
    "guide": "quel-pansement-choisir",
    "image": "/img/og/brulure-legere-que-faire.jpg",
    "answer": """<p>Face à une brûlure légère, faites couler de l'eau froide sur la zone brûlée le plus vite possible, pendant 10 à 15 minutes, puis couvrez-la d'un tissu propre. Ne percez pas les cloques et n'appliquez ni beurre, ni huile, ni farine, ni lait. Appelez le 15 ou le 112 pour un enfant, une brûlure étendue, au visage, aux mains ou aux organes génitaux, ou causée par l'électricité ou un produit chimique.</p>""",
    "body": """
<p>Une éclaboussure d'huile, une casserole saisie trop vite, l'eau bouillante de la bouilloire : la <strong>brûlure légère</strong> est l'un des accidents domestiques les plus courants. Selon Santé.fr, plus de la moitié des brûlures sont dues à des liquides chauds. Les premières minutes comptent : un bon geste limite la douleur et la profondeur de la brûlure. Voici que faire tout de suite, comment soigner ensuite et quand il ne faut surtout pas attendre.</p>

<h2>Le premier geste : de l'eau froide, tout de suite</h2>
<p>Santé.fr et le Vidal sont d'accord sur l'essentiel : <strong>refroidir immédiatement la brûlure sous l'eau froide courante pendant 10 à 15 minutes</strong>, le plus vite possible après l'accident. Le Vidal précise qu'on peut prolonger tant que la douleur persiste.</p>
<ul>
  <li>Si un vêtement <strong>colle</strong> à la peau brûlée, n'essayez pas de le retirer.</li>
  <li>Après le refroidissement, <strong>couvrez</strong> la brûlure avec un tissu propre pour la protéger de la saleté.</li>
</ul>

<h2>Ce qu'il ne faut pas faire</h2>
<ul>
  <li><strong>Ne pas percer les cloques</strong> : elles protègent la peau en dessous.</li>
  <li><strong>Ne jamais appliquer</strong> de beurre, d'huile, de farine, de lait ni aucun autre « remède de grand-mère » sur la brûlure, comme le rappellent Santé.fr et le Vidal.</li>
  <li>Ne pas appliquer de traitement local sur une brûlure grave sans avis médical.</li>
</ul>

<h2>Brûlure légère ou grave : comment faire la différence ?</h2>
<p>La gravité dépend de trois éléments : la <strong>profondeur</strong> (le degré), l'<strong>étendue</strong> et la <strong>localisation</strong>.</p>
<ul>
  <li><strong>1er degré</strong> : peau rouge, sans cloque, comme un coup de soleil.</li>
  <li><strong>2e degré</strong> : apparition de cloques remplies de liquide.</li>
  <li><strong>3e degré</strong> : peau blanchâtre ou noire, insensible au toucher.</li>
</ul>
<p>Selon le Vidal, on peut se soigner soi-même s'il s'agit d'une <strong>simple rougeur</strong>, hors zone sensible, pas plus grande que la moitié de la paume d'un adulte (ou qu'une pièce de 2 euros chez l'enfant, mais pour un enfant, l'appel au 15 reste la règle : voir plus bas). Les zones sensibles sont notamment le visage (yeux, nez, bouche), les mains, les organes génitaux et le voisinage des orifices naturels, où la cicatrisation peut être difficile.</p>

<h2>Comment soigner une brûlure légère ensuite ?</h2>
<p>Une fois la brûlure refroidie, séchez la zone <strong>sans frotter</strong> et désinfectez-la. Pour une brûlure superficielle et peu étendue, Santé.fr et le Vidal citent plusieurs options :</p>
<ul>
  <li>un <strong>pansement hydrocolloïde ou hydrogel</strong>, qui forme un gel humide favorable à la cicatrisation et protège la plaie. Le Vidal conseille de le choisir assez grand pour qu'il dépasse de 2 à 3 cm la zone abîmée ; il peut rester en place plusieurs jours. Vous en trouverez parmi les {{lien:Amazon pansement hydrocolloide brulure|pansements hydrocolloïdes}} ;</li>
  <li>une crème ou une pommade protectrice adaptée aux brûlures, recouverte si besoin d'une {{lien:Amazon compresses steriles|compresse stérile}} qui ne colle pas à la peau.</li>
</ul>
<p>Le choix du produit, et d'un éventuel antidouleur, se fait <strong>avec votre pharmacien</strong> : respectez la notice. Le Vidal signale que certaines pommades peuvent provoquer un eczéma de contact chez les personnes sensibles. Pour comparer les types de pansements, consultez notre guide <a href="/guides/quel-pansement-choisir.html">quel pansement choisir</a>, et pour compléter votre trousse, le rayon <a href="/rayon/petites-plaies-coupures/">petites plaies et coupures</a>.</p>

<h2>Quand consulter ?</h2>
<p><strong>Appelez immédiatement le 15 (SAMU) ou le 112</strong> si :</p>
<ul>
  <li>la victime est un <strong>nourrisson ou un enfant</strong> ;</li>
  <li>la brûlure présente une ou plusieurs cloques dont la surface totale dépasse la <strong>moitié de la paume</strong> de la victime, ou la peau est blanchâtre, noire ou insensible ;</li>
  <li>elle touche les <strong>yeux</strong>, la <strong>bouche</strong> (risque de brûlure des voies respiratoires) ou un autre orifice naturel ;</li>
  <li>elle est due à l'<strong>électricité</strong> ou à un <strong>produit chimique</strong> ;</li>
  <li>elle s'accompagne de fièvre, de frissons ou de troubles du comportement.</li>
</ul>
<p>Dans les autres cas, prenez rapidement l'avis de votre médecin traitant si la brûlure touche une zone sensible (mains, visage, organes génitaux) ou si vous hésitez sur sa gravité. Consultez aussi si une brûlure légère <strong>n'a pas cicatrisé au bout d'une semaine</strong>, ou si elle semble s'infecter : Santé.fr rappelle que l'infection est l'un des principaux risques, d'où l'importance d'une hygiène rigoureuse. <strong>Dans le doute, n'hésitez jamais à appeler le 15 ou le 112.</strong></p>
<p>Une question sur un soin ou un produit ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, puis faites le point avec votre pharmacien.</p>

<h2>Prévenir les brûlures à la maison</h2>
<p>Santé.fr rappelle quelques réflexes simples, surtout avec de jeunes enfants : ne jamais les laisser seuls près d'une source de chaleur, vérifier la température de l'eau du bain, ne pas boire de boisson chaude avec un enfant sur les genoux et ranger les produits ménagers et de bricolage hors de portée.</p>
""",
    "faq": [
        ("Combien de temps passer une brûlure sous l'eau froide ?", "<p>Santé.fr et le Vidal recommandent 10 à 15 minutes sous l'eau froide courante, le plus tôt possible après l'accident. Le Vidal précise qu'on peut continuer tant que la brûlure fait mal.</p>"),
        ("Faut-il percer une cloque de brûlure ?", "<p>Non. Il ne faut pas percer les cloques. Si elles sont étendues (plus de la moitié de la paume de la victime au total), appelez le 15 ou le 112.</p>"),
        ("Peut-on mettre du beurre ou de l'huile sur une brûlure ?", "<p>Non. Santé.fr déconseille formellement d'appliquer beurre, huile, farine, lait ou tout autre produit de ce type. Refroidissez à l'eau, puis demandez conseil à votre pharmacien pour le soin adapté.</p>"),
        ("Quel pansement pour une brûlure légère ?", "<p>Après refroidissement et désinfection, un pansement hydrocolloïde ou hydrogel est une option pour une brûlure superficielle et peu étendue : il maintient un milieu humide favorable à la cicatrisation. Votre pharmacien vous aide à choisir.</p>"),
        ("Une brûlure chez l'enfant, que faire ?", "<p>Refroidissez immédiatement à l'eau froide courante pendant 10 à 15 minutes et appelez le 15 ou le 112 : pour un nourrisson ou un enfant, Santé.fr et le Vidal recommandent d'appeler sans attendre.</p>"),
    ],
    "sources": [
        ("Santé.fr : brûlure", "https://www.sante.fr/brulure"),
        ("Vidal : comment réagir en cas de brûlure ?", "https://www.vidal.fr/maladies/peau-cheveux-ongles/brulure/que-faire.html"),
        ("Vidal : comment soigner des brûlures légères ?", "https://www.vidal.fr/maladies/peau-cheveux-ongles/brulure/traitements.html"),
    ],
},
{
    "slug": "mal-de-gorge-que-faire",
    "title": "Mal de gorge : que faire et quand consulter ?",
    "h1": "Mal de gorge : que faire pour le soulager et quand consulter ?",
    "description": "Mal de gorge : que faire ? Boire souvent, pastilles, air humide, test angine en pharmacie dès 10 ans, et les signes qui doivent faire consulter le jour même.",
    "date": "2026-11-29",
    "category": "Rhume & ORL",
    "read": 5,
    "guide": None,
    "image": "/img/og/mal-de-gorge-que-faire.jpg",
    "answer": """<p>En cas de mal de gorge, buvez souvent par petites gorgées, sucez des pastilles ou des bonbons, évitez le tabac et l'air trop sec, et ménagez votre voix. Le plus souvent d'origine virale, il guérit seul en quelques jours, sans antibiotique. Consultez si la douleur ne passe pas après quelques jours (dès 2 jours chez l'enfant), et le jour même en cas de difficulté à respirer ou à avaler.</p>""",
    "body": """
<p>En automne et en hiver, le <strong>mal de gorge</strong> fait partie des petits maux les plus fréquents. Que faire pour le soulager, faut-il un antibiotique, et quand consulter ? L'Assurance Maladie et Santé.fr rappellent qu'il s'agit le plus souvent d'une infection virale bénigne, qui se soigne à la maison. Voici les bons gestes, le test rapide disponible en pharmacie et les signes qui doivent alerter.</p>

<h2>D'où vient le mal de gorge ?</h2>
<p>La cause la plus courante est une <strong>infection virale</strong>, souvent dans le cadre d'un rhume : le nez coule, on tousse, la voix s'enroue. Quand les amygdales sont enflammées, on parle d'<strong>angine</strong>. Selon l'Assurance Maladie, l'angine est elle aussi le plus souvent virale ; une partie seulement est due à une bactérie, le streptocoque du groupe A, et cette forme est très rare avant 3 ans.</p>
<p>Santé.fr cite aussi des causes non infectieuses : air sec, poussières, tabac, voix trop sollicitée (parler fort, crier), reflux gastro-œsophagien ou allergie. Dans ces cas, c'est la cause qu'il faut traiter ou éviter.</p>

<h2>Que faire pour soulager un mal de gorge ?</h2>
<ul>
  <li><strong>Boire beaucoup</strong>, par petites gorgées : de l'eau, ou une {{lien:Amazon tisane thym|tisane}} tiède sucrée au miel, comme le suggère Santé.fr. Évitez les boissons brûlantes, qui irritent.</li>
  <li><strong>Sucer des pastilles ou des bonbons</strong> (au miel, par exemple) : la salive produite apaise la gorge. Un peu de {{lien:Amazon miel de thym|miel}} dans une boisson tiède est aussi agréable, mais <strong>jamais avant 1 an</strong> : l'Anses le déconseille chez le nourrisson en raison du risque de botulisme infantile.</li>
  <li><strong>Manger frais et doux</strong> : purées, soupes tièdes, yaourts. Limitez les aliments acides (agrumes, tomates, vinaigre) et trop salés.</li>
  <li><strong>Ménager sa voix</strong> : ne forcez pas et évitez de vous racler la gorge, ce qui augmente la douleur.</li>
  <li><strong>Soigner l'air de la maison</strong> : chambre aérée chaque jour, température autour de 18 à 20 °C, pas de fumée de tabac (surtout près des enfants). Si l'air est très sec, un {{lien:Amazon humidificateur air chambre|humidificateur d'air}} bien entretenu peut aider.</li>
  <li><strong>Chez l'enfant enrhumé</strong>, des <a href="/journal/laver-le-nez-de-bebe.html">lavages de nez</a> réguliers font partie des soins conseillés par l'Assurance Maladie.</li>
</ul>
<p>Retrouvez d'autres idées dans le rayon <a href="/rayon/mal-de-gorge-toux/">mal de gorge et toux</a>.</p>

<h2>Et les médicaments ?</h2>
<p>Si la douleur est gênante, un antidouleur adapté peut être utilisé pendant une durée limitée, et des traitements locaux (pastilles, sprays, bains de bouche) existent. Le choix dépend de l'âge, d'une grossesse ou d'un allaitement, de vos autres traitements et de vos antécédents : <strong>demandez conseil à votre pharmacien</strong> et respectez la notice. Ne mélangez pas plusieurs antidouleurs sans avis médical. Certains produits locaux qui « endorment » la gorge peuvent favoriser les fausses routes : Santé.fr conseille de ne pas les prendre juste avant un repas.</p>
<p>Les <strong>antibiotiques</strong> n'agissent pas sur les virus : ils sont inutiles pour un rhume ou une angine virale et ne sont justifiés qu'en cas d'angine à streptocoque confirmée. Ne prenez jamais d'antibiotique sans avis d'un professionnel de santé : un mauvais usage rend les bactéries plus résistantes.</p>

<h2>Le test rapide de l'angine en pharmacie</h2>
<p>Pour savoir si une angine est due au streptocoque, il existe un <strong>test rapide d'orientation diagnostique (Trod)</strong>. Un prélèvement indolore est fait au fond de la gorge avec un écouvillon ; le résultat s'affiche en quelques minutes. Chez le médecin, il est recommandé à partir de 3 ans.</p>
<p>En <strong>pharmacie</strong>, le pharmacien peut le réaliser sans consultation préalable, chez les adultes et les enfants de <strong>10 ans et plus</strong>, si les symptômes le justifient. Selon Santé.fr, depuis juin 2024, en cas d'angine bactérienne confirmée par ce test, le pharmacien peut délivrer un antibiotique sans consultation médicale. Si le test est négatif, l'angine est virale : pas d'antibiotique, seulement des soins pour soulager. Renseignez-vous auprès de votre pharmacie, et en cas de fièvre mesurez-la avec un thermomètre fiable (voir <a href="/guides/quel-thermometre-choisir.html">quel thermomètre choisir</a>).</p>

<h2>Quand consulter ?</h2>
<p><strong>Dans les jours qui viennent</strong>, prenez rendez-vous avec votre médecin si :</p>
<ul>
  <li>le mal de gorge ne s'améliore pas après quelques jours de soins (l'Assurance Maladie parle de 5 jours chez l'adulte et de <strong>2 jours chez l'enfant</strong> ; Santé.fr conseille de consulter au-delà de 48 heures sans amélioration) ;</li>
  <li>il revient souvent, ou une grande fatigue persiste plus d'une semaine.</li>
</ul>
<p><strong>Le jour même</strong>, consultez si :</p>
<ul>
  <li>vous avez du mal à <strong>respirer</strong> ou à <strong>avaler</strong> (même votre salive) ;</li>
  <li>la douleur est difficilement supportable, ou s'accompagne de fièvre, de maux de tête, de vomissements ;</li>
  <li>chez l'adulte, des signes de <strong>déshydratation</strong> apparaissent : soif intense, bouche sèche, peu d'urines, étourdissements en se levant ;</li>
  <li>chez l'enfant : il refuse de boire ou ne mange plus, il est très pâle, ses lèvres ou ses doigts bleuissent, sa respiration est irrégulière, ou il est agité, somnolent, confus ou très fatigué.</li>
</ul>
<p>En cas de détresse respiratoire, de malaise ou si l'état se dégrade brutalement, appelez le <strong>15</strong> (SAMU) ou le <strong>112</strong>. Pour un nourrisson de moins de 3 mois qui a de la fièvre, consultez rapidement.</p>
<p>Un doute sur vos symptômes ou un produit ? <a href="/#lea">Posez votre question à notre pharmacienne virtuelle</a>, puis faites le point avec votre pharmacien.</p>
""",
    "faq": [
        ("Comment savoir si c'est une angine ?", "<p>L'angine associe souvent mal de gorge, difficulté à avaler et fièvre, avec des amygdales gonflées. Seul un examen, complété si besoin par le test rapide (Trod), permet de savoir si elle est virale ou due au streptocoque.</p>"),
        ("Faut-il des antibiotiques pour un mal de gorge ?", "<p>Le plus souvent non : la plupart des maux de gorge et des angines sont viraux, et les antibiotiques n'agissent pas sur les virus. Ils sont réservés aux angines à streptocoque confirmées par un test.</p>"),
        ("Peut-on faire le test de l'angine en pharmacie ?", "<p>Oui, à partir de 10 ans et chez l'adulte, si les symptômes le justifient, sans consultation préalable. Si le test confirme une angine bactérienne, le pharmacien peut délivrer un antibiotique ; sinon il vous conseille des soins pour soulager.</p>"),
        ("Le miel est-il bon pour la gorge ?", "<p>Une tisane tiède sucrée au miel ou des bonbons au miel adoucissent la gorge. En revanche, l'Anses déconseille le miel chez les enfants de moins d'un an.</p>"),
        ("Combien de temps dure un mal de gorge ?", "<p>Un mal de gorge viral guérit en général en quelques jours. S'il ne s'améliore pas après quelques jours de soins (2 jours chez l'enfant), consultez votre médecin.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : mal de gorge, que faire et quand consulter ?", "https://www.ameli.fr/assure/sante/themes/mal-gorge/que-faire-consultation-medicale"),
        ("Assurance Maladie : consultation et traitement en cas de mal de gorge", "https://www.ameli.fr/assure/sante/themes/mal-gorge/consultation-traitement"),
        ("Assurance Maladie : définition, symptômes et diagnostic de l'angine", "https://www.ameli.fr/assure/sante/themes/angine/definition-symptomes-diagnostic"),
        ("Santé.fr : angine et mal de gorge de l'adulte", "https://www.sante.fr/angine-et-mal-de-gorge-de-ladulte"),
        ("Anses : pas de miel pour les enfants de moins d'un an", "https://www.anses.fr/fr/article/pas-de-miel-les-enfants-de-moins-dun-an"),
    ],
},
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
<p>Le soin de base de la peau sèche, c'est l'hydratation. Appliquez une {{lien:Flaconi crème mains|crème réparatrice pour les mains}} <strong>après chaque lavage</strong>, en massant bien les doigts, le dos des mains et le pourtour des ongles. Santé.fr précise que les produits pénètrent plus facilement sur une peau encore légèrement humide.</p>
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
