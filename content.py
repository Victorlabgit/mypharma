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
    "slug": "protection-periodique-serviette-tampon-cup-culotte",
    "title": "Protection périodique : serviette, tampon, cup ou culotte ?",
    "h1": "Protection périodique : serviette, tampon, coupe ou culotte menstruelle ?",
    "description": "Serviette, tampon, cup ou culotte menstruelle : que choisir, les règles contre le choc toxique et le remboursement des protections réutilisables depuis 2026.",
    "date": "2027-01-01",
    "read": 7,
    "image": "/img/og/protection-periodique-serviette-tampon-cup-culotte.jpg",
    "intro": """<p>Serviettes jetables ou lavables, tampons, coupes menstruelles (les « cups »), culottes menstruelles : au rayon, les <strong>protections périodiques</strong> ne manquent pas. Le bon choix dépend de votre flux, du moment de la journée et de vos habitudes, mais aussi de quelques règles de sécurité : les protections portées à l'intérieur du vagin exposent à un risque rare mais grave, le <strong>syndrome de choc toxique menstruel</strong> (Anses, Santé.fr). Et depuis le 1<sup>er</sup> octobre 2026, les coupes et les culottes menstruelles achetées en pharmacie peuvent être remboursées aux moins de 26 ans et aux bénéficiaires de la complémentaire santé solidaire (Service-Public.fr).</p>
<p>Ce comparatif présente ces protections par type, sans classement de marques, d'après l'Anses (Agence nationale de sécurité sanitaire de l'alimentation, de l'environnement et du travail), Santé.fr, le service public d'information en santé, Service-Public.fr et le ministère chargé de la santé.</p>""",
    "verdict": """<ul>
  <li><strong>La nuit</strong> : une <strong>protection externe</strong>, serviette ou culotte menstruelle, comme le recommandent l'Anses et Santé.fr.</li>
  <li><strong>En journée, avec un tampon ou une coupe</strong> : <strong>6 heures maximum</strong>, une seule protection à la fois, uniquement pendant les règles, avec une absorption adaptée à votre flux (Anses).</li>
  <li><strong>Sans risque de choc toxique</strong> : les protections externes (serviettes, protège-slips, culottes menstruelles) ne peuvent pas le provoquer (Santé.fr, d'après l'Anses). Si un choc toxique vous a déjà été diagnostiqué, évitez les protections internes.</li>
  <li><strong>Pour une protection réutilisable</strong> : coupe, culotte ou serviette lavable. Seules la coupe et la culotte peuvent être remboursées, aux moins de 26 ans et aux bénéficiaires de la C2S, si elles sont achetées en pharmacie, dans la limite de <strong>deux produits par an</strong> (Service-Public.fr).</li>
</ul>""",
    "options": [
        {"id": "serviette-jetable", "name": "Serviette hygiénique jetable",
         "best_for": "De jour comme de nuit, sans risque de choc toxique",
         "watch": "À changer régulièrement ; composition à lire sur l'emballage si la peau réagit",
         "body": """<p>Portée contre la culotte, la serviette jetable est une <strong>protection externe</strong> : comme le protège-slip et la culotte menstruelle, elle ne peut pas provoquer de syndrome de choc toxique menstruel, selon l'Anses (Santé.fr). C'est aussi le type de protection que l'Anses conseille de <strong>privilégier la nuit</strong>.</p>
<p>Choisissez une absorption adaptée à votre flux et changez-la régulièrement. Depuis le 1<sup>er</sup> avril 2024, l'emballage ou la notice des protections intimes doit indiquer la liste de leurs composants et les risques liés à leur composition, comme les irritations, les intolérances ou les allergies (Service-Public.fr) : lisez-les si votre peau réagit. {{lien:Amazon serviettes hygieniques|voir des modèles}}</p>""",
         "pros": ["Aucun risque de choc toxique (protection externe)", "Conseillée pour la nuit", "Plusieurs niveaux d'absorption"],
         "cons": ["Usage unique : à racheter à chaque cycle", "Davantage de déchets", "Non remboursée"]},
        {"id": "serviette-lavable", "name": "Serviette hygiénique lavable",
         "best_for": "Une protection externe réutilisable, de jour comme de nuit",
         "watch": "Non remboursée ; lavage et séchage à prévoir",
         "body": """<p>Même usage qu'une serviette jetable, mais en tissu, lavable et réutilisable. Comme toutes les protections externes, elle ne peut pas provoquer de syndrome de choc toxique menstruel (Santé.fr). Suivez les consignes de lavage du fabricant et prévoyez-en plusieurs, pour pouvoir en changer régulièrement pendant que les autres sèchent : c'est le conseil que l'Anses donne pour les culottes menstruelles, lavables elles aussi.</p>
<p>Attention : seules les coupes et les culottes menstruelles peuvent être prises en charge par l'Assurance maladie ; la serviette lavable ne l'est pas (Service-Public.fr). {{lien:Amazon serviettes lavables|voir des modèles}}</p>""",
         "pros": ["Aucun risque de choc toxique (protection externe)", "Réutilisable d'un cycle à l'autre", "Convient aussi la nuit"],
         "cons": ["Lavage et séchage à organiser", "Plusieurs serviettes nécessaires", "Non remboursée"]},
        {"id": "tampon", "name": "Tampon",
         "best_for": "La journée, pour qui préfère une protection interne",
         "watch": "Risque rare de choc toxique : 6 heures maximum, pas la nuit, absorption la plus adaptée au flux",
         "body": """<p>Le tampon est une <strong>protection interne</strong>, placée dans le vagin. Avec la coupe menstruelle, c'est le type de protection lié au <strong>syndrome de choc toxique menstruel</strong> : une maladie rare (une vingtaine de cas recensés chaque année en France, un chiffre probablement sous-estimé) mais grave, causée par une toxine produite par une souche de staphylocoque (Santé.fr, d'après l'Anses). Le risque augmente quand on garde une même protection trop longtemps, ou quand elle est plus absorbante que nécessaire.</p>
<p>Pour le limiter, l'Anses recommande de <strong>ne pas dépasser 6 heures</strong>, de n'utiliser qu'une protection à la fois et uniquement pendant les règles, de préférer une protection externe la nuit, de choisir le pouvoir absorbant adapté à votre flux et de vous laver les mains avant et après chaque changement. Depuis le 1<sup>er</sup> avril 2024, la durée maximale de port doit figurer sur l'emballage ou la notice (Service-Public.fr). {{lien:Amazon tampons|voir des modèles}}</p>""",
         "pros": ["Porté à l'intérieur, ne se voit pas", "Plusieurs niveaux d'absorption", "Facile à trouver"],
         "cons": ["Risque rare mais grave de choc toxique", "6 heures maximum, à éviter la nuit", "Usage unique, non remboursé"]},
        {"id": "coupe", "name": "Coupe menstruelle (cup)",
         "best_for": "Une protection interne réutilisable, en journée",
         "watch": "Mêmes précautions que le tampon : à vider toutes les 4 à 6 heures, sans dépasser 6 heures de port",
         "body": """<p>Faite de silicone ou d'élastomère de qualité médicale, la coupe menstruelle se place dans le vagin et <strong>recueille</strong> le flux au lieu de l'absorber. C'est une <strong>protection interne</strong> : comme le tampon, elle expose au syndrome de choc toxique menstruel (Santé.fr). Les recommandations de l'Anses, relayées par Service-Public.fr, demandent de la <strong>vider régulièrement, toutes les 4 à 6 heures</strong>, de se laver les mains avant et après, et de respecter la notice, y compris pour son entretien entre deux utilisations.</p>
<p>Elle peut être <strong>remboursée</strong> si elle est achetée en pharmacie et inscrite sur la liste du ministère chargé de la santé. Pour y figurer, elle doit notamment porter l'Écolabel européen ou avoir été testée selon la norme ISO 10993-1, qui s'applique aux dispositifs médicaux en contact avec le corps (Service-Public.fr). {{lien:Amazon coupe menstruelle|voir des modèles}}</p>""",
         "pros": ["Réutilisable d'un cycle à l'autre", "Remboursée en pharmacie pour les moins de 26 ans et la C2S", "Se vide et se remet en place, selon la notice"],
         "cons": ["Risque rare de choc toxique, comme le tampon", "À vider toutes les 4 à 6 heures", "Mise en place et entretien à apprendre (voir la notice)"]},
        {"id": "culotte", "name": "Culotte menstruelle",
         "best_for": "De jour comme de nuit, en réutilisable, sans risque de choc toxique",
         "watch": "En prévoir plusieurs pour le lavage et le séchage ; vérifier la certification du textile",
         "body": """<p>Culotte dotée d'une zone absorbante, lavable et réutilisable, c'est une <strong>protection externe</strong> : elle ne peut pas provoquer de syndrome de choc toxique menstruel (Santé.fr). L'Anses souligne l'importance de changer régulièrement de protection, pour l'hygiène, et donc de disposer de <strong>plusieurs culottes</strong> au cours d'un cycle, en tenant compte du temps de lavage et de séchage. Suivez les consignes de lavage du fabricant.</p>
<p>Pour être remboursée, elle doit être achetée en pharmacie et certifiée <strong>Oeko-Tex Standard 100</strong> de classe I ou II, une norme qui garantit que les textiles au contact de la peau sont exempts de substances nocives (Service-Public.fr) ; l'Anses recommande la classe I, plus protectrice pour un contact avec les muqueuses. {{lien:Amazon culotte menstruelle|voir des modèles}}</p>""",
         "pros": ["Aucun risque de choc toxique (protection externe)", "Réutilisable et remboursée en pharmacie pour les moins de 26 ans et la C2S", "Convient la nuit"],
         "cons": ["Plusieurs culottes nécessaires", "Lavage et séchage à organiser", "À changer dans la journée selon le flux"]},
    ],
    "how_to_choose": """<h3>1. Le moment : jour ou nuit</h3>
<p>La nuit, l'Anses et Santé.fr conseillent de <strong>privilégier une protection externe</strong> : serviette ou culotte menstruelle. Réservez le tampon et la coupe à la journée, sans dépasser 6 heures de port (Anses).</p>
<h3>2. Votre flux</h3>
<p>Choisissez une protection dont le pouvoir absorbant correspond à votre flux, et changez-la régulièrement : une protection interne plus absorbante que nécessaire augmente le risque de choc toxique (Anses). Votre gynécologue peut vous donner des recommandations adaptées (Service-Public.fr).</p>
<h3>3. Vos antécédents et l'hygiène</h3>
<p>Si un professionnel de santé vous a déjà diagnostiqué un syndrome de choc toxique, évitez les protections internes (Anses). Pour toutes les protections, lavez-vous les mains avant et après chaque changement ; pour choisir entre l'eau et le savon ou une solution hydroalcoolique, voyez notre guide <a href="/guides/savon-ou-gel-hydroalcoolique.html">savon ou gel hydroalcoolique</a>.</p>
<h3>4. La composition</h3>
<p>Depuis le 1<sup>er</sup> avril 2024, l'emballage ou la notice des protections intimes doit indiquer la liste de leurs composants, la durée maximale de port pour les protections internes, le risque de choc toxique et les autres risques liés au produit, comme les irritations, intolérances ou allergies (Service-Public.fr). Dans son évaluation des protections intimes, l'Anses « n'a pas mis en évidence de risque chimique pour la santé des femmes exposées », tout en recommandant aux fabricants d'améliorer la qualité des matières premières.</p>
<h3>5. Le remboursement</h3>
<p>Depuis le 1<sup>er</sup> octobre 2026, l'Assurance maladie prend en charge les <strong>coupes et les culottes menstruelles</strong> réutilisables (Service-Public.fr, ministère chargé de la santé) :</p>
<ul>
  <li>pour les assurées de <strong>moins de 26 ans</strong>, à 60 %, le reste pouvant être couvert par la mutuelle si le contrat est dit « responsable » ;</li>
  <li>pour les bénéficiaires de la <strong>complémentaire santé solidaire (C2S)</strong>, sans condition d'âge, à 100 %, sans rien avoir à payer ;</li>
  <li>sans ordonnance, pour des produits <strong>achetés en pharmacie</strong> et inscrits sur la liste établie par le ministère ;</li>
  <li>dans la limite de <strong>deux produits par an</strong>, la période démarrant à la date du premier achat.</li>
</ul>
<p>Les protections jetables (tampons, serviettes à usage unique, protège-slips) ne sont pas concernées, pas plus que les serviettes lavables.</p>
<h3>6. Quand consulter ?</h3>
<p>Les premiers signes du syndrome de choc toxique menstruel apparaissent en 3 à 5 jours : <strong>forte fièvre (plus de 39 °C)</strong>, symptômes de type grippal (douleurs musculaires, maux de gorge) ou de gastro-entérite (vomissements, diarrhée), <strong>éruption cutanée ressemblant à un coup de soleil</strong>. Si ces signes apparaissent pendant vos règles alors que vous portez une protection interne, <strong>retirez-la rapidement et consultez immédiatement un médecin</strong>, en lui précisant que vous avez vos règles et que vous avez utilisé un tampon ou une coupe (Santé.fr, Service-Public.fr). En cas d'urgence, appelez le <strong>15</strong> ou le <strong>112</strong>.</p>
<p>Demandez aussi conseil à votre médecin, à votre gynécologue ou à votre sage-femme si une protection vous irrite ou si une gêne persiste. Un effet indésirable lié à une protection peut être déclaré sur le portail officiel de signalement des événements sanitaires indésirables (signalement.social-sante.gouv.fr), le plus adapté selon l'Anses. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace ni votre médecin ni votre pharmacien.</p>""",
    "faq": [
        ("Peut-on dormir avec un tampon ou une coupe menstruelle ?", "<p>Mieux vaut l'éviter : pour la nuit, l'Anses et Santé.fr conseillent de privilégier une protection externe, serviette ou culotte menstruelle. Les protections internes ne doivent pas être portées plus de 6 heures, et un port prolongé augmente le risque de syndrome de choc toxique menstruel.</p>"),
        ("Combien de temps peut-on garder une coupe menstruelle ?", "<p>Videz-la régulièrement, toutes les 4 à 6 heures, selon les recommandations de l'Anses relayées par Service-Public.fr, sans dépasser 6 heures de port. Lavez-vous les mains avant et après, et suivez la notice pour son entretien.</p>"),
        ("Une culotte menstruelle peut-elle provoquer un choc toxique ?", "<p>Non. Le syndrome de choc toxique menstruel est lié aux protections internes, comme les tampons et les coupes. Les protections externes (serviettes, protège-slips, culottes menstruelles) ne peuvent pas le provoquer, selon l'Anses (Santé.fr). Changez-la tout de même régulièrement, pour l'hygiène.</p>"),
        ("Les culottes et coupes menstruelles sont-elles remboursées ?", "<p>Oui, depuis le 1<sup>er</sup> octobre 2026, pour les assurées de moins de 26 ans (à 60 %, le reste pouvant être couvert par la mutuelle) et pour les bénéficiaires de la C2S, sans condition d'âge (à 100 %). Elles doivent être achetées en pharmacie, parmi les produits inscrits sur la liste du ministère, dans la limite de deux produits par an ; aucune ordonnance n'est nécessaire (Service-Public.fr).</p>"),
        ("Quels sont les signes d'un choc toxique menstruel ?", "<p>Dans les 3 à 5 jours : forte fièvre (plus de 39 °C), symptômes de type grippal ou de gastro-entérite, éruption cutanée ressemblant à un coup de soleil (Santé.fr). Retirez aussitôt la protection interne et consultez immédiatement un médecin, en lui disant que vous avez vos règles ; en cas d'urgence, appelez le 15 ou le 112.</p>"),
    ],
    "sources": [
        ("Santé.fr (Anses) : choc toxique menstruel, respecter les conditions de port des protections intimes (publié le 11/05/2023)", "https://www.sante.fr/node/7005479"),
        ("Service-Public.fr : produits de protection intime, quelles sont les recommandations d'utilisation de l'Anses ? (publié le 19/03/2024)", "https://www.service-public.gouv.fr/particuliers/actualites/A17236"),
        ("Anses : les protections intimes sont-elles sans danger pour les femmes ? (publié le 12/03/2024)", "https://www.anses.fr/fr/content/les-protections-intimes-sont-elles-sans-danger-pour-les-femmes"),
        ("Service-Public.fr : les protections hygiéniques sont-elles remboursées par la Sécurité sociale ? (vérifié le 30/10/2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F37700"),
        ("Service-Public.fr : les protections hygiéniques réutilisables remboursées à partir du 1er octobre (mis à jour le 30/09/2026)", "https://www.service-public.gouv.fr/particuliers/actualites/A18883"),
        ("Ministère chargé de la santé : précarité menstruelle, prise en charge des protections périodiques réutilisables (mis à jour le 10/12/2026)", "https://sante.gouv.fr/precarite-menstruelle-prise-en-charge-des-protections-periodiques-reutilisables-par-lassurance-maladie"),
        ("Anses : avis sur le cahier des charges des protections périodiques réutilisables prises en charge (saisine 2026-SA-0069, 22/06/2026)", "https://www.anses.fr/system/files/CONSO-2026-SA-0069.pdf"),
    ],
},
{
    "slug": "trousse-pharmacie-voyage-laquelle-choisir",
    "title": "Trousse à pharmacie de voyage : laquelle choisir ?",
    "h1": "Trousse à pharmacie de voyage : toute prête, à composer ou isotherme ?",
    "description": "Trousse à pharmacie de voyage toute prête, à composer, isotherme ou de cabine : que choisir, que mettre dedans et comment transporter ses médicaments en voyage.",
    "date": "2026-12-30",
    "read": 6,
    "image": "/img/og/trousse-pharmacie-voyage-laquelle-choisir.jpg",
    "intro": """<p>Vacances au ski, week-end à l'étranger ou long voyage ? Avant de partir, une question revient : <strong>quelle trousse à pharmacie de voyage</strong> emporter ? Au rayon, on trouve des trousses de secours toutes prêtes, des trousses vides à garnir et des pochettes isothermes. Mais, rappellent Santé.fr et le Vidal, <strong>il n'existe pas de trousse de voyage type</strong> : son contenu dépend de votre état de santé, de vos antécédents, de la destination, de la durée du séjour et des conditions d'hébergement.</p>
<p>Ce comparatif présente ces solutions, sans classement de marques, d'après le Vidal, Santé.fr (le service public d'information en santé) et l'ANSM (Agence nationale de sécurité du médicament et des produits de santé). Pour les médicaments eux-mêmes, demandez conseil à votre médecin et à votre pharmacien : ce guide ne propose aucun lien vers un médicament.</p>""",
    "verdict": """<ul>
  <li><strong>Pour partir vite avec l'essentiel des petits soins</strong> : une <strong>trousse de secours toute prête</strong>, à compléter selon le voyage (Vidal).</li>
  <li><strong>Pour un traitement habituel, des enfants ou une destination lointaine</strong> : une <strong>trousse vide à composer</strong> avec votre médecin et votre pharmacien.</li>
  <li><strong>Par forte chaleur</strong> : une <strong>pochette isotherme</strong>, non réfrigérée pour la plupart des médicaments, réfrigérée sans congélation pour ceux qui se gardent au réfrigérateur (ANSM).</li>
  <li><strong>En avion</strong> : votre traitement au long cours reste <strong>avec vous, en cabine</strong> (ANSM), dans sa boîte, avec la notice et l'ordonnance.</li>
</ul>""",
    "options": [
        {"id": "toute-prete", "name": "Trousse de secours toute prête",
         "best_for": "Partir vite avec l'essentiel des petits soins",
         "watch": "Contenu standard, à compléter selon votre santé et votre destination",
         "body": """<p>Le Vidal le rappelle : des <strong>trousses de voyage contenant les produits de base</strong> sont vendues en pharmacie. Elles peuvent être complétées avec quelques produits propres à votre voyage, sur les conseils de votre médecin et de votre pharmacien.</p>
<p>Avant d'en choisir une, regardez ce qu'elle contient et comparez avec la liste des petits soins plus bas : pansements, compresses, pince, thermomètre… Ajoutez ensuite ce qui manque pour votre séjour. {{lien:Amazon trousse premiers secours|voir des modèles}}</p>""",
         "pros": ["Prête à partir", "Rassemble les produits de base des petits soins", "Format pensé pour le transport"],
         "cons": ["Contenu identique pour tous", "À compléter selon le voyage", "Ne contient pas votre traitement habituel"]},
        {"id": "a-composer", "name": "Trousse vide à composer soi-même",
         "best_for": "Traitement au long cours, enfants, voyage lointain ou séjour long",
         "watch": "Demande un peu de préparation avec votre médecin et votre pharmacien",
         "body": """<p>Puisqu'il n'existe pas de trousse type, composer la sienne permet de l'adapter. Santé.fr conseille de prévoir de quoi <strong>poursuivre ses traitements habituels</strong>, <strong>soigner les blessures et les affections bénignes</strong> et, selon la destination, <strong>prévenir certaines maladies infectieuses ou parasitaires</strong>, en particulier celles transmises par les moustiques comme le paludisme.</p>
<p>Le Vidal précise qu'avec des enfants, mieux vaut emporter les médicaments conseillés dans leur forme pédiatrique, et qu'il vaut mieux éviter les formes liquides (sirops, solutions buvables) et les suppositoires. Une trousse à compartiments aide à tout ranger et à tout retrouver. {{lien:Amazon trousse pharmacie vide voyage|voir des modèles}}</p>""",
         "pros": ["Adaptée à votre santé et à votre destination", "Se compose avec votre médecin et votre pharmacien", "Réutilisable d'un voyage à l'autre"],
         "cons": ["Demande de la préparation", "Contenu à vérifier avant chaque départ", "Vite encombrante si l'on emporte trop"]},
        {"id": "isotherme", "name": "Pochette ou trousse isotherme",
         "best_for": "Protéger les médicaments de la chaleur pendant le trajet",
         "watch": "Réfrigérée seulement pour les médicaments qui se gardent au réfrigérateur, sans les congeler",
         "body": """<p>La chaleur peut altérer certains médicaments. Pour le transport par forte chaleur, l'ANSM recommande :</p>
<ul>
  <li>pour <strong>tous les médicaments, sauf ceux qui se conservent au réfrigérateur</strong>, un emballage <strong>isotherme mais non réfrigéré</strong> ;</li>
  <li>pour les médicaments <strong>habituellement conservés au réfrigérateur</strong>, un emballage isotherme <strong>réfrigéré</strong>, par exemple avec des blocs de glace, en veillant à ce qu'ils ne congèlent pas.</li>
</ul>
<p>Même dans une pochette isotherme, ne les laissez pas trop longtemps au chaud : l'ANSM met en garde contre le coffre ou l'habitacle d'une voiture en plein soleil, même en roulant. Respectez toujours les conditions de conservation indiquées dans la notice. {{lien:Amazon trousse isotherme medicaments|voir des modèles}}</p>""",
         "pros": ["Recommandée par l'ANSM pour le transport par forte chaleur", "S'utilise avec ou sans blocs de glace", "Utile en voiture, en train ou en randonnée"],
         "cons": ["Ne protège pas indéfiniment de la chaleur", "Les blocs de glace ne doivent pas congeler les médicaments", "Un peu plus encombrante"]},
        {"id": "cabine", "name": "Petite trousse de bagage à main",
         "best_for": "Garder sur soi son traitement habituel pendant le trajet, surtout en avion",
         "watch": "Se renseigner auprès de la compagnie aérienne sur les règles en cabine",
         "body": """<p>En avion, l'ANSM demande de garder <strong>avec vous, en cabine</strong>, votre traitement au long cours. Le Vidal ajoute que les médicaments indispensables ou la trousse d'urgence doivent toujours rester dans le bagage à main, et conseille de <strong>répartir son traitement en deux lots</strong>, l'un en cabine, l'autre dans la valise, pour ne pas en manquer en cas de perte ou de vol d'un bagage.</p>
<p>Renseignez-vous auprès de votre compagnie aérienne sur les contrôles de sécurité : le Vidal signale que les médicaments doivent parfois être placés dans un sac transparent et que les flacons contenant beaucoup de liquide peuvent être interdits. Gardez chaque médicament dans sa boîte, avec sa notice et l'ordonnance. {{lien:Amazon pochette transparente cabine|voir des modèles}}</p>""",
         "pros": ["Votre traitement reste toujours avec vous", "Limite le risque d'en manquer si une valise se perd", "Petit format, facile à présenter au contrôle"],
         "cons": ["Règles de sécurité à vérifier pour chaque vol", "Liquides parfois limités en cabine", "Ne remplace pas la trousse de petits soins du séjour"]},
    ],
    "how_to_choose": """<h3>1. Partez de votre voyage</h3>
<p>Destination, durée, hébergement, âge des voyageurs, maladie chronique : la trousse s'adapte à tout cela (Santé.fr, Vidal). Santé.fr conseille de consulter votre médecin traitant <strong>au moins six semaines avant un départ à l'étranger</strong> : il vous conseillera et fera, si besoin, les vaccinations nécessaires. Les recommandations sanitaires de chaque pays sont publiées sur le site « Conseils aux voyageurs » du ministère de l'Europe et des Affaires étrangères.</p>
<h3>2. Les petits soins à ne pas oublier</h3>
<p>Pour faire face aux petites blessures, le Vidal cite notamment :</p>
<ul>
  <li>du sérum physiologique en unidoses, pour nettoyer le nez et les yeux ;</li>
  <li>des pansements stériles, des sutures adhésives et des pansements hydrocolloïdes pour les ampoules ou les plaies ;</li>
  <li>une bande de contention élastique et du sparadrap ;</li>
  <li>un thermomètre incassable ;</li>
  <li>des épingles de sûreté et une pince à écharde ou à épiler ;</li>
  <li>une crème solaire à indice de protection élevé ;</li>
  <li>du gel ou de la solution hydroalcoolique pour les mains ;</li>
  <li>des préservatifs aux normes (NF), si nécessaire.</li>
</ul>
<p>Il mentionne aussi une solution antiseptique pour désinfecter les plaies et, selon la destination, des produits pour désinfecter l'eau de boisson : demandez conseil à votre pharmacien. Pour les pansements, voir notre guide <a href="/guides/quel-pansement-choisir.html">quel pansement choisir</a> ; pour les ampoules de marche, notre article <a href="/journal/ampoule-au-pied-que-faire.html">ampoule au pied : que faire</a>.</p>
<h3>3. Les médicaments : dans leur boîte, avec la notice et l'ordonnance</h3>
<p>Ne choisissez pas seul les médicaments à emporter : demandez conseil à votre médecin et à votre pharmacien. Santé.fr et l'ANSM recommandent de :</p>
<ul>
  <li>garder chaque médicament <strong>dans sa boîte, avec sa notice</strong>, et d'avoir l'ordonnance correspondante ;</li>
  <li>pour un traitement au long cours, emporter une <strong>quantité suffisante</strong> pour couvrir au moins la durée du voyage ;</li>
  <li>demander une ordonnance rédigée en <strong>DCI</strong> (dénomination commune internationale, le nom de la substance active), à présenter à un médecin ou à un pharmacien à l'étranger si nécessaire ;</li>
  <li>vous renseigner sur la réglementation du pays visité (ordonnance, voire autorisation spécifique à présenter aux douanes) ;</li>
  <li>respecter les conditions de conservation de la notice et ne pas exposer vos médicaments directement au soleil ;</li>
  <li>ne pas acheter de médicaments à l'étranger sans l'avis d'un médecin ou d'un pharmacien.</li>
</ul>
<p>Un pilulier aide à préparer les prises (voir notre guide <a href="/guides/pilulier-journalier-semainier-electronique.html">pilulier</a>), mais il ne remplace pas les boîtes : le Vidal rappelle que les médicaments s'emportent avec leur emballage, pour éviter les erreurs. Pour les règles de conservation, lisez aussi <a href="/journal/comment-conserver-ses-medicaments.html">comment conserver ses médicaments</a>.</p>
<h3>4. Zones à moustiques</h3>
<p>Dans une région où existent le paludisme ou d'autres maladies transmises par les moustiques (dengue, chikungunya…), le Vidal ajoute un répulsif contre les moustiques, des produits pour imprégner les moustiquaires et, s'ils sont prescrits par votre médecin, des médicaments préventifs contre le paludisme. Pour les territoires d'outre-mer où ces maladies circulent, Santé.fr recommande une protection contre les moustiques tout au long du séjour : vêtements longs et amples, répulsif pour la peau et {{lien:Amazon moustiquaire lit|moustiquaire}}. Choisissez le répulsif avec votre pharmacien.</p>
<h3>5. Quand consulter ?</h3>
<p>Prenez rendez-vous avec votre médecin bien avant le départ (au moins six semaines avant un voyage à l'étranger, selon Santé.fr), surtout en cas de maladie chronique ou si vous partez avec des enfants. Au retour de Guyane ou de Mayotte, par exemple, Santé.fr recommande de consulter rapidement un médecin en cas de fièvre sur place ou dans les trois mois qui suivent le retour. En France, en cas d'urgence, appelez le <strong>15</strong> ou le <strong>112</strong>. Pour une question rapide sur votre trousse, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace ni votre médecin ni votre pharmacien.</p>""",
    "faq": [
        ("Que mettre dans une trousse à pharmacie de voyage ?", "<p>Il n'existe pas de trousse type : tout dépend de votre santé, de la destination et de la durée du séjour (Santé.fr, Vidal). Pour les petits soins, le Vidal cite notamment du sérum physiologique en unidoses, des pansements stériles et hydrocolloïdes, des sutures adhésives, une bande élastique, un thermomètre incassable, une pince à épiler, de la crème solaire et du gel hydroalcoolique. Pour les médicaments, demandez conseil à votre médecin et à votre pharmacien.</p>"),
        ("Peut-on garder ses médicaments en cabine dans l'avion ?", "<p>Oui, c'est même conseillé : l'ANSM recommande de garder son traitement au long cours avec soi, en cabine. Renseignez-vous auprès de la compagnie sur les règles de sécurité : le Vidal signale qu'il faut parfois placer les médicaments dans un sac transparent et que les flacons contenant beaucoup de liquide peuvent être interdits.</p>"),
        ("Comment protéger ses médicaments de la chaleur en voyage ?", "<p>Respectez les conditions de conservation de la notice et évitez le soleil direct. Pour le transport par forte chaleur, l'ANSM conseille un emballage isotherme non réfrigéré pour la plupart des médicaments, et réfrigéré, sans congélation, pour ceux qui se conservent au réfrigérateur. Ne les laissez pas dans une voiture en plein soleil.</p>"),
        ("Faut-il garder les boîtes et les notices en voyage ?", "<p>Oui. Santé.fr, l'ANSM et le Vidal conseillent de garder chaque médicament dans sa boîte, avec sa notice, et d'emporter l'ordonnance, de préférence rédigée en DCI (le nom de la substance active), pour éviter les erreurs et pouvoir la présenter à l'étranger.</p>"),
        ("Peut-on acheter ses médicaments sur place, à l'étranger ?", "<p>Mieux vaut éviter sans l'avis d'un médecin ou d'un pharmacien, pour éviter tout risque d'erreur (Santé.fr, ANSM). Le Vidal rappelle aussi le nombre important de contrefaçons de médicaments dans de nombreux pays : emportez votre traitement en quantité suffisante.</p>"),
    ],
    "sources": [
        ("Vidal : la pharmacie de voyage (mis à jour le 05/07/2023)", "https://www.vidal.fr/sante/voyage/avant-voyage/pharmacie-voyage.html"),
        ("Vidal : emporter ses médicaments en voyage (mis à jour le 16/03/2015)", "https://www.vidal.fr/sante/voyage/avant-voyage/medicaments-voyage.html"),
        ("ANSM : transport et conservation des médicaments (publié le 26/05/2026)", "https://ansm.sante.fr/dossiers-thematiques/produits-de-sante-en-ete/transport-et-conservation-des-medicaments"),
        ("Santé.fr (ministère chargé de la santé) : pour des vacances sereines à l'étranger (publié le 03/07/2025)", "https://www.sante.fr/pour-des-vacances-sereines-letranger"),
        ("Santé.fr (ministère chargé de la santé) : recommandations sanitaires pour les voyageurs (publié le 06/11/2026)", "https://www.sante.fr/recommandations-sanitaires-pour-les-voyageurs"),
    ],
},
{
    "slug": "anneau-de-dentition-lequel-choisir",
    "title": "Anneau de dentition : lequel choisir pour bébé ?",
    "h1": "Anneau de dentition : lequel choisir pour soulager bébé ?",
    "description": "Anneau de dentition plein ou rempli d'eau, massage, biscuit, collier d'ambre : que choisir pour soulager la poussée dentaire de bébé, et quand consulter.",
    "date": "2026-12-27",
    "read": 5,
    "image": "/img/og/anneau-de-dentition-lequel-choisir.jpg",
    "intro": """<p>Gencives gonflées, salive abondante, joues rouges, envie de tout mordiller, sommeil perturbé : ce sont, selon l'Assurance Maladie, les signes habituels d'une <strong>poussée dentaire</strong>. La première dent de lait perce en général entre 4 et 7 mois, parfois dès 3 mois ou plus tard, et les 20 dents de lait sont le plus souvent en place avant 3 ans. Pour soulager les gencives, le rayon puériculture propose des <strong>anneaux de dentition</strong> de toutes sortes, et l'on croise encore des colliers d'ambre ou des biscuits de dentition.</p>
<p>Ce comparatif passe ces solutions en revue, sans classement de marques, d'après l'Assurance Maladie, le Vidal et Santé.fr, le service public d'information en santé. À retenir : un <strong>anneau plein</strong>, propre et rafraîchi au <strong>réfrigérateur</strong> (jamais au congélateur), et <strong>aucun collier</strong> autour du cou de bébé. La poussée dentaire ne provoque pas de fièvre au-delà de 38 °C, précise l'Assurance Maladie : si votre enfant a de la fièvre, lisez notre article <a href="/journal/fievre-enfant-que-faire.html">fièvre de l'enfant : que faire et quand consulter</a>.</p>""",
    "verdict": """<ul>
  <li><strong>Pour mordiller</strong> : un <strong>anneau de dentition plein</strong>, sans liquide, homologué conforme aux normes, propre et rafraîchi au réfrigérateur (Assurance Maladie).</li>
  <li><strong>Sans rien acheter</strong> : un <strong>massage des gencives</strong> avec un doigt parfaitement lavé ou un linge propre et humide (Assurance Maladie, Vidal).</li>
  <li><strong>Si votre enfant mange déjà ce type d'aliments</strong>, selon l'avis du médecin qui le suit : des plats froids adaptés à son âge, comme une compote ou un yaourt (Assurance Maladie).</li>
  <li><strong>À éviter</strong> : l'anneau rempli d'eau ou de gel, les biscuits de dentition, les fruits et légumes crus à mordre.</li>
  <li><strong>À proscrire</strong> : tout <strong>collier</strong>, d'ambre ou non, à cause du risque d'étranglement ou d'étouffement (Santé.fr).</li>
</ul>""",
    "options": [
        {"id": "anneau-plein", "name": "Anneau de dentition plein",
         "best_for": "Mordiller au frais : le choix conseillé par l'Assurance Maladie",
         "watch": "Au réfrigérateur, jamais au congélateur ; toujours propre",
         "body": """<p>C'est la solution que proposent l'Assurance Maladie, le Vidal et Santé.fr : un anneau en <strong>matière élastique</strong> que bébé peut mordre. L'Assurance Maladie le veut <strong>homologué conforme aux normes en vigueur</strong>, <strong>propre</strong> et <strong>préalablement réfrigéré</strong>. Pas de congélateur en revanche : l'anneau serait trop froid, et Santé.fr évoque un risque de brûlure par le froid.</p>
<p>L'Assurance Maladie conseille aussi de le choisir <strong>sans liquide</strong>, car la partie contenant de l'eau pourrait se rompre : un anneau plein évite ce risque. Gardez-en un au réfrigérateur et lavez-le souvent. {{lien:Amazon anneau de dentition|voir des modèles}}</p>""",
         "pros": ["Conseillé par l'Assurance Maladie et le Vidal", "Aucun liquide qui pourrait fuir", "Se rafraîchit simplement au réfrigérateur"],
         "cons": ["Jamais au congélateur", "À laver souvent", "À choisir homologué, conforme aux normes"]},
        {"id": "anneau-liquide", "name": "Anneau rempli d'eau ou de gel",
         "best_for": "À éviter : l'Assurance Maladie conseille un anneau sans liquide",
         "watch": "La partie contenant le liquide pourrait se rompre",
         "body": """<p>Ces anneaux renferment de l'eau ou un gel, censés garder le froid. L'Assurance Maladie conseille pourtant de choisir un anneau de dentition <strong>sans liquide</strong>, car la partie contenant de l'eau <strong>pourrait se rompre</strong>.</p>
<p>Si vous en avez déjà un, le plus prudent est de le remplacer par un anneau plein. Et comme tout anneau, il ne va jamais au congélateur (Assurance Maladie, Vidal).</p>""",
         "pros": ["Se rafraîchit au réfrigérateur, comme un anneau plein"],
         "cons": ["Déconseillé par l'Assurance Maladie", "La partie liquide pourrait se rompre", "Jamais au congélateur"]},
        {"id": "massage", "name": "Massage des gencives",
         "best_for": "Soulager sans rien acheter, à la maison comme en sortie",
         "watch": "Mains parfaitement lavées ; ni alcool ni gel sur la gencive",
         "body": """<p>L'Assurance Maladie et le Vidal proposent un geste simple : <strong>frotter doucement les gencives</strong> de bébé avec un doigt parfaitement lavé, ou avec un linge propre et humide. Pensez aussi à essuyer délicatement et régulièrement son visage avec un linge propre, pour prévenir les irritations dues à la salive (Assurance Maladie).</p>
<p>Ne frottez jamais ses gencives avec de l'alcool, n'y placez pas d'aspirine et n'appliquez pas de gels « anesthésiants » : l'Assurance Maladie les juge dangereux, car bébé peut les avaler. Ne percez jamais la gencive pour aider la dent à sortir.</p>""",
         "pros": ["Gratuit et immédiat", "Proposé par l'Assurance Maladie et le Vidal", "Possible partout"],
         "cons": ["Mains ou linge parfaitement propres indispensables", "Jamais avec de l'alcool ou un gel anesthésiant", "Ne remplace pas un avis médical si la douleur est forte"]},
        {"id": "biscuit", "name": "Biscuits de dentition",
         "best_for": "À éviter : ils ne soulagent pas, selon l'Assurance Maladie",
         "watch": "Contiennent du sucre, qui peut provoquer des caries",
         "body": """<p>Vendus pour être mâchouillés, les biscuits de dentition sont <strong>déconseillés</strong> par l'Assurance Maladie : ils ne soulagent pas et contiennent du sucre, qui peut provoquer des caries. Ne donnez pas non plus de légumes ou de fruits crus à mordre : ils risqueraient de rester coincés dans sa gorge (Assurance Maladie, Vidal).</p>
<p>Si votre enfant est en âge de manger ce type d'aliments, selon l'avis du médecin qui le suit, l'Assurance Maladie indique que vous pouvez lui donner des plats froids adaptés à son âge, par exemple une compote ou un yaourt.</p>""",
         "pros": ["Aucun bénéfice pour soulager selon l'Assurance Maladie"],
         "cons": ["Contiennent du sucre", "Risque de caries", "Ne soulagent pas"]},
        {"id": "collier", "name": "Collier d'ambre et colliers de dentition",
         "best_for": "À proscrire : risque d'étranglement ou d'étouffement",
         "watch": "Aucun collier ni chaîne autour du cou d'un nourrisson",
         "body": """<p>Les colliers d'ambre restent populaires, mais <strong>aucune preuve d'efficacité n'existe</strong>, rappelle Santé.fr, et le Vidal ne les recommande pas. Surtout, le risque d'accident par <strong>étranglement ou étouffement</strong> est réel, et il concerne tout type de collier, sans exception (Santé.fr). L'Assurance Maladie demande d'éviter tout collier de dentition, car bébé pourrait inhaler une pièce.</p>
<p>Santé.fr rappelle aussi que la DGCCRF (répression des fraudes) a identifié, lors d'une enquête en 2015, 28 bracelets et colliers dangereux en raison d'un risque d'étranglement ou de suffocation, la plupart en perles d'ambre, et qu'en 2011 l'ANSM a interdit 8 publicités pour ces colliers, qui mettaient en avant des bienfaits pour la santé non prouvés.</p>""",
         "pros": ["Aucune efficacité démontrée selon Santé.fr et le Vidal"],
         "cons": ["Risque d'étranglement ou d'étouffement", "Bébé pourrait inhaler une perle", "Le risque vaut pour tout collier, pas seulement l'ambre"]},
    ],
    "how_to_choose": """<h3>1. Un anneau plein et homologué</h3>
<p>Choisissez un anneau de dentition <strong>sans liquide</strong>, en matière élastique, <strong>homologué conforme aux normes en vigueur</strong>, comme le conseillent l'Assurance Maladie et le Vidal. Gardez-le propre et lavez-le souvent.</p>
<h3>2. Au frais, jamais au congélateur</h3>
<p>Placez-le au réfrigérateur avant de le donner à bébé, jamais au congélateur : il serait trop froid (Assurance Maladie, Vidal), avec un risque de brûlure par le froid selon Santé.fr.</p>
<h3>3. Rien autour du cou</h3>
<p>Ni collier d'ambre, ni collier de dentition, ni chaîne : Santé.fr rappelle que le risque d'étranglement ou d'étouffement concerne tout type de collier. Évitez aussi les biscuits de dentition et les fruits ou légumes crus à mordre (Assurance Maladie).</p>
<h3>4. Dès la première dent, le brossage</h3>
<p>L'Assurance Maladie conseille de nettoyer les dents de lait dès leur éruption, vers 6 mois, avec une compresse humide ou une brosse à dents et une trace de dentifrice fluoré adapté à l'âge ; jusqu'à 3 ans, c'est un adulte qui brosse. Elle déconseille le biberon de lait, de jus de fruits ou de soda au coucher, et recommande une première visite chez le chirurgien-dentiste entre 6 et 12 mois.</p>
<h3>5. Quand consulter ?</h3>
<p>Selon l'Assurance Maladie, la poussée dentaire ne provoque ni fièvre au-delà de 38 °C, ni diarrhée, ni dégradation de l'état général : si bébé pleure beaucoup ou semble mal en point, la cause peut être une maladie ou une autre douleur. Consultez votre médecin si la douleur est trop importante et que sa température dépasse 38,5 °C, s'il a d'autres symptômes ou s'il ne vous semble pas dans son état habituel. Le Vidal conseille aussi de consulter dans les jours qui viennent si la fièvre dure sans raison apparente ou si la diarrhée persiste.</p>
<p>Avant tout médicament contre la douleur, lisez la notice et demandez conseil à votre médecin ou à votre pharmacien : l'Assurance Maladie conseille de n'utiliser qu'un seul médicament pour traiter la fièvre et la douleur de l'enfant. Si votre enfant s'étouffe, respire mal ou paraît très abattu, appelez le <strong>15</strong> ou le <strong>112</strong>. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace ni votre médecin ni votre pharmacien.</p>""",
    "faq": [
        ("Faut-il mettre l'anneau de dentition au congélateur ?", "<p>Non. L'Assurance Maladie et le Vidal conseillent de le rafraîchir au réfrigérateur, jamais au congélateur : il serait trop froid. Santé.fr évoque un risque de brûlure par le froid.</p>"),
        ("Anneau rempli d'eau ou anneau plein : lequel choisir ?", "<p>Un anneau plein. L'Assurance Maladie conseille de choisir un anneau de dentition sans liquide, car la partie contenant de l'eau pourrait se rompre. Il doit aussi être homologué conforme aux normes en vigueur, et propre.</p>"),
        ("Le collier d'ambre soulage-t-il les poussées dentaires ?", "<p>Aucune preuve d'efficacité n'existe, rappelle Santé.fr, et le risque d'étranglement ou d'étouffement est réel, quel que soit le collier. L'Assurance Maladie demande d'éviter tout collier de dentition, car bébé pourrait inhaler une pièce.</p>"),
        ("La poussée dentaire donne-t-elle de la fièvre ?", "<p>Pas au-delà de 38 °C, selon l'Assurance Maladie, qui précise qu'elle ne provoque pas non plus de diarrhée ni de dégradation de l'état général. Si votre enfant a de la fièvre, parlez-en à votre médecin ; appelez le 15 ou le 112 s'il respire mal ou paraît très abattu.</p>"),
        ("À quel âge sortent les premières dents ?", "<p>La première dent de lait perce en général entre 4 et 7 mois, parfois dès 3 mois ou plus tard, selon l'Assurance Maladie. Ce sont le plus souvent les incisives centrales du bas, et les 20 dents de lait sont en général en place avant 3 ans. Les dates varient d'un enfant à l'autre.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : poussée dentaire, comment soulager son enfant et quand consulter ? (27/11/2026)", "https://www.ameli.fr/assure/sante/themes/poussee-dentaire/que-faire-quand-consulter"),
        ("Assurance Maladie : les symptômes de la poussée dentaire (27/11/2026)", "https://www.ameli.fr/assure/sante/themes/poussee-dentaire/symptomes-poussee-dentaire"),
        ("Assurance Maladie : comprendre les poussées dentaires (27/11/2026)", "https://www.ameli.fr/assure/sante/themes/poussee-dentaire/comprendre-poussee-dents-de-lait"),
        ("Assurance Maladie : dents de lait, importance et risque lié aux caries (27/11/2026)", "https://www.ameli.fr/assure/sante/themes/poussee-dentaire/dents-lait-importance-risque-lie-caries"),
        ("Vidal : comment réagir en cas de poussée dentaire ? (mis à jour le 12/06/2020)", "https://www.vidal.fr/maladies/chez-les-enfants/poussee-dentaire/que-faire.html"),
        ("Santé.fr : les colliers d'ambre soulagent-ils les poussées dentaires des bébés ? (20/03/2023)", "https://www.sante.fr/decryptage/nos-reponses/les-colliers-dambre-soulagent-ils-les-poussees-dentaires-des-bebes"),
    ],
},
{
    "slug": "pilulier-journalier-semainier-electronique",
    "title": "Pilulier : journalier, semainier ou électronique ?",
    "h1": "Pilulier journalier, semainier ou électronique : lequel choisir ?",
    "description": "Pilulier journalier, semainier ou avec alarme : lequel choisir pour éviter les oublis de médicaments, comment le préparer avec le pharmacien et les précautions.",
    "date": "2026-12-25",
    "read": 5,
    "image": "/img/og/pilulier-journalier-semainier-electronique.jpg",
    "intro": """<p>Plusieurs boîtes sur la table de la cuisine, des prises le matin, le midi et le soir, la crainte d'oublier ou de prendre deux fois le même comprimé : quand les traitements s'accumulent, le <strong>pilulier</strong> devient un allié. L'Assurance Maladie et le site officiel Pour les personnes âgées expliquent qu'il aide à éviter les oublis et les erreurs de dosage, surtout quand on prend plusieurs médicaments par jour.</p>
<p>Ce comparatif présente les principaux types de piluliers et de rappels, sans classement de marques, d'après l'Assurance Maladie, l'ANSM, le Vidal et le site Pour les personnes âgées du Service public de l'autonomie. Un pilulier sert à préparer quelques jours de traitement, pas à stocker des médicaments : gardez les boîtes d'origine et leurs notices, comme nous l'expliquons dans notre article <a href="/journal/comment-conserver-ses-medicaments.html">comment conserver ses médicaments</a>.</p>""",
    "verdict": """<ul>
  <li><strong>Traitement quotidien, plusieurs prises par jour</strong> : un <strong>pilulier semainier</strong>, préparé une fois par semaine, celui que citent l'Assurance Maladie et le Vidal.</li>
  <li><strong>Traitement court ou journée hors de chez soi</strong> : un <strong>pilulier journalier</strong>, à glisser dans un sac.</li>
  <li><strong>Oublis fréquents de l'heure de prise</strong> : un <strong>pilulier avec alarme</strong>, ou un semainier associé à une alarme.</li>
  <li><strong>Un seul médicament par jour</strong> : un <strong>calendrier de prises</strong> et une alarme peuvent suffire, sans rien acheter.</li>
  <li><strong>Difficultés à manipuler les comprimés ou à s'y retrouver</strong> : demandez à un proche ou à votre pharmacien de préparer le pilulier, comme le suggère l'ANSM.</li>
</ul>""",
    "options": [
        {"id": "semainier", "name": "Pilulier semainier (7 jours)",
         "best_for": "Un traitement quotidien avec plusieurs prises par jour",
         "watch": "Se prépare pour toute la semaine : prenez votre temps, ordonnance sous les yeux",
         "body": """<p>C'est le modèle que décrit le Vidal : <strong>sept compartiments</strong>, un par jour de la semaine, chacun divisé en <strong>quatre ou cinq cases</strong> selon le moment de la journée. Il se prépare pour une semaine entière, s'emporte facilement et permet de vérifier d'un coup d'œil qu'une prise n'a pas été oubliée. L'Assurance Maladie le cite aussi pour préparer ses médicaments sur une semaine et limiter les oublis et les erreurs de dosage.</p>
<p>On en trouve en pharmacie, en parapharmacie ou dans les magasins de matériel médical, selon le Vidal. Certains modèles ont des boîtes journalières détachables, pratiques pour n'emporter qu'une journée. {{lien:Amazon pilulier semainier|voir des modèles}}</p>""",
         "pros": ["Toute la semaine d'un coup d'œil", "Repère facilement une prise oubliée", "Modèle cité par l'Assurance Maladie et le Vidal"],
         "cons": ["Préparation hebdomadaire à faire avec soin", "Petites cases parfois difficiles à ouvrir", "Encombrant pour une seule journée"]},
        {"id": "journalier", "name": "Pilulier journalier",
         "best_for": "Un traitement court, ou une journée hors de chez soi",
         "watch": "À remplir chaque jour : plus de manipulations qu'avec un semainier",
         "body": """<p>Une seule journée, découpée en cases pour les différents moments de prise : le pilulier journalier se glisse dans une poche ou un sac, pour le travail, une sortie ou un repas de famille. Les pages officielles consultées pour ce guide décrivent surtout le pilulier de la semaine ; le journalier reprend le même principe sur un jour.</p>
<p>Il convient bien à un traitement court ou à peu de prises. Pour un traitement long, le remplir tous les jours multiplie les manipulations : un semainier, éventuellement à boîtes détachables, peut être plus simple. {{lien:Amazon pilulier journalier|voir des modèles}}</p>""",
         "pros": ["Compact, tient dans une poche", "Simple à comprendre", "Pratique pour une sortie"],
         "cons": ["À remplir tous les jours", "Pas de vue d'ensemble de la semaine", "Facile à égarer"]},
        {"id": "alarme", "name": "Pilulier électronique avec alarme",
         "best_for": "Ceux qui oublient l'heure de la prise",
         "watch": "Vérifier l'heure programmée et les piles ; l'alarme ne contrôle pas le contenu des cases",
         "body": """<p>Pour ne pas oublier, le Vidal relève que certains patients utilisent l'alarme d'une montre ou d'un petit réveil électronique. Le pilulier électronique réunit les deux : des cases à remplir et un rappel, sonore ou lumineux selon les modèles, à l'heure choisie.</p>
<p>Il ne dispense pas de bien préparer les cases ni de garder les boîtes d'origine. Choisissez un modèle dont l'écran et les boutons sont lisibles pour la personne qui l'utilise, et faites-vous aider pour le réglage si besoin. {{lien:Amazon pilulier electronique alarme|voir des modèles}}</p>""",
         "pros": ["Rappel à l'heure de la prise", "Utile pour les prises à horaire fixe", "Réunit pilulier et réveil"],
         "cons": ["Réglage à faire au départ", "Piles ou batterie à surveiller", "Plus encombrant qu'un pilulier simple"]},
        {"id": "calendrier", "name": "Calendrier de prises et alarme",
         "best_for": "Un seul médicament par jour, ou en complément d'un pilulier",
         "watch": "Pensez à cocher chaque prise pour en garder la trace",
         "body": """<p>Sans rien acheter, le Vidal cite plusieurs astuces de patients : un <strong>calendrier de prises</strong> affiché sur le réfrigérateur, l'alarme d'une montre ou d'un réveil, ou un proche qui rappelle l'heure. Selon le Vidal, le meilleur moyen de prévenir les oublis reste d'associer la prise à un geste quotidien : un repas, la toilette, le brossage des dents ou le coucher.</p>
<p>Cette solution peut suffire pour un médicament unique pris chaque jour. Avec plusieurs médicaments, elle complète utilement un pilulier.</p>""",
         "pros": ["Gratuit", "Facile à mettre en place", "Peut être partagé avec un proche"],
         "cons": ["Ne prépare pas les prises", "Demande de la régularité", "Moins pratique avec plusieurs médicaments"]},
    ],
    "how_to_choose": """<h3>1. Comptez vos prises</h3>
<p>Un seul médicament le matin ? Un calendrier ou un pilulier simple peut suffire. Plusieurs médicaments à différents moments de la journée ? Un semainier à quatre cases par jour (matin, midi, soir, coucher) permet de tout préparer à l'avance. Si les horaires comptent, ajoutez une alarme.</p>
<h3>2. Pensez à la personne qui l'utilise</h3>
<p>Chez les personnes âgées, l'ANSM cite parmi les facteurs de risque une diminution de l'agilité pour manipuler les médicaments, l'isolement et une possible perte d'autonomie. Préférez alors de grandes cases, faciles à ouvrir et bien lisibles. Si besoin, demandez à un proche ou à votre pharmacien de préparer le pilulier, comme le suggère l'ANSM.</p>
<h3>3. Remplissez-le sans prendre de risques</h3>
<ul>
  <li>Préparez-le au calme, ordonnance et boîtes sous les yeux.</li>
  <li>Ne coupez pas et n'écrasez pas un comprimé sans l'avis de votre pharmacien, rappelle le site Pour les personnes âgées. L'ANSM précise par exemple qu'il ne faut pas piler les comprimés pelliculés ni ouvrir les gélules.</li>
  <li>Gardez les médicaments dans leur <strong>boîte d'origine</strong>, avec la notice, pour bien les identifier (ANSM).</li>
  <li>Respectez les doses, les horaires, la durée et les conditions de prise (avant, pendant ou après le repas) indiquées par l'ordonnance et la notice.</li>
  <li>Rangez le pilulier hors de portée des enfants, surtout quand des petits-enfants viennent pour les fêtes.</li>
</ul>
<h3>4. Faites le point sur vos traitements</h3>
<p>Le site Pour les personnes âgées recommande de revoir ses traitements avec son médecin au moins une fois par an, ou en cas de changement de santé. L'Assurance Maladie indique qu'un bilan des traitements peut aussi se faire sur rendez-vous avec le pharmacien. Signalez à chaque professionnel tous vos médicaments, y compris ceux pris sans ordonnance, les plantes et les compléments alimentaires. Pendant les fêtes, pensez aussi aux <a href="/journal/alcool-et-medicaments-quels-risques.html">risques de l'alcool avec les médicaments</a>.</p>
<h3>5. Quand consulter ?</h3>
<p>Ne modifiez jamais un traitement sans avis médical : parlez-en à votre médecin ou à votre pharmacien avant d'arrêter, de diminuer ou d'ajouter un médicament. Signalez rapidement une chute, une fatigue, une confusion, des troubles digestifs ou des vertiges, recommande le site Pour les personnes âgées. En cas d'oubli ou de prise en double, ne rattrapez pas au hasard : lisez la notice et demandez conseil à votre pharmacien. En cas de malaise, ou si un enfant a avalé des médicaments, appelez le <strong>15</strong> ou le <strong>112</strong>, ou un centre antipoison. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas votre pharmacien.</p>""",
    "faq": [
        ("À quoi sert un pilulier ?", "<p>À préparer ses médicaments à l'avance pour éviter les oublis et les erreurs de dosage, surtout quand on en prend plusieurs par jour, selon l'Assurance Maladie et le site officiel Pour les personnes âgées.</p>"),
        ("Pilulier journalier ou semainier : lequel choisir ?", "<p>Pour un traitement quotidien avec plusieurs prises par jour, le semainier, préparé une fois par semaine, donne la vue de toute la semaine (Vidal, Assurance Maladie). Le journalier dépanne pour un traitement court ou une journée hors de chez soi.</p>"),
        ("Le pharmacien peut-il préparer mon pilulier ?", "<p>Oui : l'ANSM indique que vous pouvez demander à vos proches ou à votre pharmacien de préparer vos médicaments dans un pilulier si besoin. Selon l'Assurance Maladie, un bilan de vos traitements peut aussi se faire sur rendez-vous avec le pharmacien.</p>"),
        ("Peut-on couper ou écraser un comprimé pour le mettre dans le pilulier ?", "<p>Pas sans l'avis de votre pharmacien. L'ANSM précise qu'il ne faut pas piler les comprimés pelliculés ni ouvrir les gélules, même en cas de difficulté à avaler : parlez-en à votre médecin ou à votre pharmacien.</p>"),
        ("Faut-il garder les boîtes une fois le pilulier rempli ?", "<p>Oui. L'ANSM conseille de conserver les médicaments dans leur boîte d'origine pour mieux les identifier, et de garder les ordonnances les plus récentes pour les montrer au médecin ou au pharmacien.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : médicaments après 65 ans, effets indésirables fréquents (21/10/2025)", "https://www.ameli.fr/assure/sante/medicaments/medicaments-et-situation-de-vie/iatrogenie-medicamenteuse"),
        ("ANSM : bon usage des médicaments chez les personnes âgées (publié le 06/06/2023)", "https://ansm.sante.fr/dossiers-thematiques/bon-usage-du-medicament/bon-usage-des-medicaments-chez-les-personnes-agees"),
        ("Vidal : vivre au quotidien avec son traitement (mis à jour le 08/11/2020)", "https://www.vidal.fr/medicaments/utilisation/prendre-traitement/bien-prendre-son-traitement/au-quotidien.html"),
        ("Pour les personnes âgées (Service public de l'autonomie) : bien prendre ses médicaments, c'est important (mis à jour le 12/05/2026)", "https://www.pour-les-personnes-agees.gouv.fr/preserver-son-autonomie/preserver-son-autonomie-et-sa-sante/bien-prendre-ses-medicaments-c-est-important"),
    ],
},
{
    "slug": "savon-ou-gel-hydroalcoolique",
    "title": "Savon ou gel hydroalcoolique : que choisir ?",
    "h1": "Savon liquide, pain, surgras ou gel hydroalcoolique : que choisir pour les mains ?",
    "description": "Savon liquide, savon en pain, savon surgras ou gel hydroalcoolique : lequel choisir pour se laver les mains en hiver, avec des enfants ou la peau sèche.",
    "date": "2026-12-23",
    "read": 5,
    "image": "/img/og/savon-ou-gel-hydroalcoolique.jpg",
    "intro": """<p>Rhumes, grippe, gastro, repas de fêtes : l'hiver, on se lave les mains plus souvent. Au rayon hygiène, le choix va du <strong>savon liquide</strong> au <strong>savon en pain</strong>, en passant par les <strong>savons surgras</strong> pour les peaux sèches et le <strong>gel hydroalcoolique</strong> de poche. Ils ne servent pas tout à fait à la même chose.</p>
<p>Ce comparatif présente ces types de produits, sans classement de marques, d'après Santé.fr, le service public d'information en santé, le ministère de la Santé (sante.gouv.fr) et le Vidal. Le principe à retenir : le lavage à l'<strong>eau et au savon</strong> reste la référence, et le gel hydroalcoolique sert <strong>à défaut</strong>, sur des mains qui ne sont pas visiblement sales. Si vos mains sont très sèches ou abîmées, voyez aussi notre article sur les <a href="/journal/mains-seches-crevassees.html">mains sèches et crevassées</a>.</p>""",
    "verdict": """<ul>
  <li><strong>À la maison, au quotidien</strong> : de l'<strong>eau et du savon</strong>, de préférence <strong>liquide</strong> comme le conseille Santé.fr, en frottant 30 secondes.</li>
  <li><strong>Si vous préférez le solide</strong> : un <strong>savon en pain</strong> fait aussi le travail ; ce qui compte, c'est le savon, la durée et le rinçage.</li>
  <li><strong>Mains sèches, lavages fréquents</strong> : un <strong>savon ou un pain surgras</strong>, à l'eau tiède, puis une crème pour les mains.</li>
  <li><strong>Hors de chez soi, sans point d'eau</strong> : le <strong>gel hydroalcoolique</strong>, sur des mains non souillées, en frictionnant 30 secondes.</li>
  <li><strong>Avec de jeunes enfants</strong> : l'eau et le savon d'abord ; si vous utilisez du gel, mettez-le dans vos mains avant de frotter les leurs.</li>
</ul>""",
    "options": [
        {"id": "liquide", "name": "Savon liquide",
         "best_for": "Le lavage des mains de tous les jours, à la maison et au travail",
         "watch": "Frotter 30 secondes et bien rincer : l'eau seule ne suffit pas",
         "body": """<p>C'est la forme que cite Santé.fr : se laver les mains à l'eau et au savon, « de préférence liquide », en frottant pendant 30 secondes les ongles, le bout des doigts, les paumes, le dos des mains, les jointures et les poignets, puis rincer et sécher avec une serviette propre ou à l'air libre.</p>
<p>Santé.fr explique aussi pourquoi l'eau seule ne suffit pas : elle n'enlève pas bien les graisses et les saletés qui retiennent les germes, alors que le savon les capture et les entraîne au rinçage. Un flacon à pompe près de chaque évier aide à y penser. {{lien:Amazon savon liquide mains doux|voir des modèles}}</p>""",
         "pros": ["Forme conseillée par Santé.fr", "Pratique à doser avec une pompe", "Facile à partager en famille"],
         "cons": ["Flacons à racheter ou recharger", "Certains produits parfumés peuvent irriter une peau sensible"]},
        {"id": "pain", "name": "Savon en pain (solide)",
         "best_for": "Ceux qui préfèrent le solide, à la maison",
         "watch": "Les sources officielles consultées citent de préférence le savon liquide",
         "body": """<p>Le savon solide lave aussi : ce qui fait l'efficacité du lavage, selon Santé.fr, c'est l'action du savon, les 30 secondes de frottement et le rinçage. Les pages officielles consultées pour ce guide recommandent toutefois le savon « de préférence liquide » et ne détaillent pas l'usage du pain.</p>
<p>Si vous choisissez un pain, prenez-le doux et sans parfum si votre peau est sensible, et suivez les indications de l'emballage. {{lien:Amazon savon solide doux|voir des modèles}}</p>""",
         "pros": ["Sans flacon à jeter", "Se garde longtemps", "Compact en voyage dans une boîte"],
         "cons": ["Moins cité par les sources officielles que le savon liquide", "Partagé par toute la maison"]},
        {"id": "surgras", "name": "Savon ou pain surgras",
         "best_for": "Peaux sèches, mains qui tiraillent ou se crevassent, lavages répétés",
         "watch": "Il ne remplace pas la crème pour les mains après le lavage",
         "body": """<p>Les lavages répétés, l'air froid et l'eau chaude dessèchent la peau. Pour les peaux sèches, Santé.fr conseille des savons ou gels « surgras », qui contiennent des substances graissantes, et de préférer l'eau tiède, « moins agressive », à l'eau chaude. Santé.fr cite aussi les cosmétiques contenant de l'alcool parmi les causes de sécheresse de la peau.</p>
<p>Après le lavage, une crème pour les mains s'applique plus facilement sur une peau encore légèrement humide : notre guide <a href="/guides/creme-mains-fluide-riche-baume-stick.html">crème mains fluide, riche, baume ou stick</a> aide à choisir. {{lien:Amazon pain surgras peau seche|voir des modèles}}</p>""",
         "pros": ["Conseillé par Santé.fr pour les peaux sèches", "Lave sans décaper", "Existe en liquide et en pain"],
         "cons": ["Texture parfois moins moussante", "Demande quand même une crème après"]},
        {"id": "gel", "name": "Gel hydroalcoolique",
         "best_for": "Transports, courses, sorties : quand il n'y a pas de point d'eau",
         "watch": "Seulement sur des mains non visiblement sales ; tenir hors de portée des jeunes enfants",
         "body": """<p>Le ministère de la Santé et Santé.fr présentent la friction hydroalcoolique comme une solution <strong>à défaut</strong> de lavage, sur des mains non souillées : on frictionne pendant 30 secondes, jusqu'à ce que les mains soient sèches. Sur des mains sales, après le jardinage ou avant de cuisiner, l'eau et le savon restent indispensables.</p>
<p>Avec de jeunes enfants, le Vidal relaie des cas de projections de solution hydroalcoolique dans les yeux, souvent avec un distributeur à pédale dont la sortie arrive à hauteur de leur visage. Il conseille de privilégier l'eau et le savon, de ne pas laisser les jeunes enfants se servir seuls et, si besoin, de verser le produit dans les mains de l'adulte avant de frotter celles de l'enfant. En cas de projection dans l'œil, rincez immédiatement à l'eau, et consultez en urgence si la douleur est vive ou persiste. Un petit flacon de poche se glisse dans un sac. {{lien:Amazon gel hydroalcoolique poche|voir des modèles}}</p>""",
         "pros": ["Utilisable partout, sans eau", "Rapide", "Format de poche"],
         "cons": ["Ne lave pas des mains sales", "Peut assécher les peaux fragiles", "Risque de projection dans les yeux des enfants"]},
    ],
    "how_to_choose": """<h3>1. Le savon d'abord, le gel en dépannage</h3>
<p>À la maison, au travail, avant de cuisiner ou de s'occuper d'un bébé : eau et savon. Gardez le gel hydroalcoolique pour les moments sans point d'eau, sur des mains qui ne sont pas visiblement sales.</p>
<h3>2. Choisissez selon votre peau</h3>
<ul>
  <li>Peau normale : savon liquide ou pain doux.</li>
  <li>Peau sèche ou mains qui tiraillent : savon surgras, eau tiède, puis crème pour les mains.</li>
  <li>Peau qui réagit aux parfums : produit sans parfum, à choisir avec votre pharmacien.</li>
</ul>
<h3>3. Le bon geste compte plus que le produit</h3>
<p>Santé.fr et le ministère de la Santé recommandent de frotter <strong>30 secondes</strong>, ongles, bout des doigts, paumes, dos des mains, jointures et poignets compris, puis de rincer et de sécher avec une serviette propre ou à l'air libre. Lavez-vous les mains en particulier après vous être mouché, avoir toussé ou éternué, après les transports et les toilettes, avant de cuisiner, de manger ou de vous occuper d'un bébé, et avant et après une visite à une personne malade.</p>
<h3>4. Les autres gestes barrières de l'hiver</h3>
<p>Le ministère de la Santé conseille aussi d'aérer chaque jour, plusieurs fois par jour, fenêtres ouvertes 5 à 10 minutes, et de porter un masque en cas de fièvre, de toux ou d'éternuements, surtout près de personnes fragiles. Ces gestes s'ajoutent à la vaccination. Pour le nez qui coule, voyez notre article <a href="/journal/rhume-que-faire.html">rhume : que faire</a>.</p>
<h3>5. Quand consulter ?</h3>
<p>Demandez conseil à votre pharmacien ou à votre médecin si vos mains restent rouges, crevassées ou démangent malgré les soins, ou si un produit provoque une réaction : il peut s'agir d'un eczéma. En cas de projection de gel hydroalcoolique dans l'œil, rincez aussitôt à l'eau et consultez en urgence si la douleur est vive ou persiste. En cas d'urgence ou de doute sur la gravité, appelez le <strong>15</strong> ou le <strong>112</strong>. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas une consultation.</p>""",
    "faq": [
        ("Savon ou gel hydroalcoolique : lequel est le plus efficace ?", "<p>Le lavage à l'eau et au savon est la référence. Santé.fr et le ministère de la Santé présentent le gel hydroalcoolique comme une solution à défaut, quand il n'y a pas de point d'eau, et seulement sur des mains non visiblement sales.</p>"),
        ("Combien de temps faut-il se laver les mains ?", "<p>30 secondes, selon Santé.fr et le ministère de la Santé, en frottant les ongles, le bout des doigts, les paumes, le dos des mains, les jointures et les poignets, puis en rinçant et en séchant.</p>"),
        ("Se rincer les mains à l'eau suffit-il ?", "<p>Non. Santé.fr classe cette idée parmi les idées reçues : l'eau seule n'enlève pas bien les graisses et les saletés qui retiennent les germes. Il faut du savon.</p>"),
        ("Peut-on mettre du gel hydroalcoolique à un enfant ?", "<p>Le Vidal conseille de privilégier l'eau et le savon chez les jeunes enfants, de ne pas les laisser utiliser seuls les distributeurs et, si besoin, de verser le produit dans les mains de l'adulte avant de frotter les leurs. En cas de projection dans l'œil, rincez aussitôt à l'eau.</p>"),
        ("Quel savon choisir quand on a les mains sèches ?", "<p>Un savon ou un gel surgras, à l'eau tiède plutôt que chaude, comme le conseille Santé.fr, puis une crème pour les mains après le lavage. Votre pharmacien peut vous orienter si votre peau est très réactive.</p>"),
    ],
    "sources": [
        ("Santé.fr : pourquoi, quand et comment bien se laver les mains ? (publié le 02/10/2025)", "https://www.sante.fr/node/8423371"),
        ("Santé.fr : « Se passer les mains sous l'eau, cela suffit à se protéger » (publié le 15/10/2026)", "https://www.sante.fr/node/8425761"),
        ("Ministère de la Santé : les gestes barrières face aux virus de l'hiver (mis à jour le 13/11/2025)", "https://sante.gouv.fr/les-gestes-barrieres-des-reflexes-simples-pour-se-proteger-et-proteger-ses-proches-face-aux-virus-de-lhiver"),
        ("Santé.fr : sécheresse de la peau et des ongles (mis à jour le 06/07/2026)", "https://www.sante.fr/secheresse-de-la-peau-et-des-ongles-0"),
        ("Vidal : solutions hydroalcooliques, attention aux projections dans les yeux des enfants (16/02/2021)", "https://www.vidal.fr/actualites/26655-solutions-hydro-alcooliques-attention-aux-projections-dans-les-yeux-des-enfants.html"),
    ],
},
{
    "slug": "creme-solaire-creme-lait-spray-stick",
    "title": "Crème solaire : crème, lait, spray ou stick ?",
    "h1": "Crème solaire : crème, lait, spray ou stick, quelle protection choisir ?",
    "description": "Crème solaire en crème, lait, spray ou stick, indice 30 ou 50, vêtements anti-UV : les repères officiels pour choisir sa protection solaire, été comme hiver.",
    "date": "2026-12-20",
    "read": 6,
    "image": "/img/og/creme-solaire-creme-lait-spray-stick.jpg",
    "intro": """<p>Départ au ski, voyage au soleil ou préparation de l'été : au rayon, la <strong>crème solaire</strong> existe en <strong>crème</strong>, en <strong>lait</strong>, en <strong>spray</strong>, en <strong>stick</strong>, avec des indices qui vont de 6 à 50+. Et la protection la plus sûre ne sort pas d'un tube : ce sont les <strong>vêtements</strong>.</p>
<p>Ce comparatif présente ces types de produits, sans classement de marques, d'après l'Assurance Maladie (ameli.fr), le Vidal et Santé.fr, le service public d'information en santé. Un rappel avant de choisir : selon le Vidal, « la meilleure protection contre les effets néfastes du rayonnement ultraviolet reste les vêtements », et les produits solaires en sont le complément indispensable. Aucun produit n'arrête tous les UV : la mention « écran total » ne devrait plus être utilisée, précise le Vidal. Ce guide ne remplace pas l'avis de votre médecin ou de votre pharmacien, notamment si vous avez une maladie de peau ou si vous prenez un traitement : voyez notre article <a href="/journal/medicaments-et-soleil-quelles-precautions.html">médicaments et soleil</a>.</p>""",
    "verdict": """<ul>
  <li><strong>Visage et cou</strong> : une <strong>crème</strong>, la forme que citent l'Assurance Maladie et le Vidal pour cette zone.</li>
  <li><strong>Corps, grandes surfaces</strong> : un <strong>lait</strong> ou un gel, plus fluide et plus facile à étaler.</li>
  <li><strong>Corps, application rapide</strong> : un <strong>spray</strong>, à condition d'en mettre assez et de bien l'étaler.</li>
  <li><strong>Lèvres, nez, contour des yeux</strong> : un <strong>stick</strong>, pratique dans une poche, au ski comme à la plage.</li>
  <li><strong>Dans tous les cas</strong> : indice <strong>30 au minimum</strong>, <strong>50 de préférence</strong> et pour les enfants (Assurance Maladie), en complément des <strong>vêtements</strong>, du chapeau et des lunettes.</li>
</ul>""",
    "options": [
        {"id": "creme", "name": "Crème solaire (visage et cou)",
         "best_for": "Visage, cou, petites surfaces",
         "watch": "Moins pratique à étaler sur tout le corps",
         "body": """<p>C'est la forme de référence pour le visage : l'Assurance Maladie conseille « une crème pour le visage », et le Vidal réserve les crèmes au visage et au cou. Sa texture plus épaisse permet de voir où l'on en a mis et de ne pas oublier une zone : front, nez, oreilles, nuque.</p>
<p>L'Assurance Maladie demande d'appliquer le produit en couche épaisse, 30 minutes avant de s'exposer, et de vérifier l'indice : 30 au minimum, 50 de préférence. {{lien:Flaconi crème solaire visage|voir des modèles}}</p>""",
         "pros": ["Forme citée par les sources pour le visage", "On voit bien où le produit est appliqué", "Petit format facile à emporter"],
         "cons": ["Longue à étaler sur de grandes surfaces", "Certaines textures laissent un film"]},
        {"id": "lait", "name": "Lait ou gel solaire (corps)",
         "best_for": "Corps, grandes surfaces, toute la famille",
         "watch": "En mettre généreusement : on en applique souvent trop peu",
         "body": """<p>Pour le corps, l'Assurance Maladie cite le lait, le spray ou le gel ; le Vidal y ajoute les huiles solaires. Le principe, résumé par le Vidal : plus la surface à protéger est grande, plus le produit doit être fluide. Un lait s'étale vite sur les bras, les jambes et le dos.</p>
<p>Le Vidal rappelle que l'on applique souvent moins de produit que la quantité utilisée pour mesurer l'indice, si bien que la protection réelle peut être bien inférieure à celle affichée. Mieux vaut donc avoir la main généreuse et renouveler. {{lien:Amazon lait solaire spf 50|voir des modèles}}</p>""",
         "pros": ["S'étale facilement sur le corps", "Grands formats adaptés à la famille", "Permet une couche généreuse"],
         "cons": ["Flacon plus encombrant", "Moins précis pour les petites zones du visage"]},
        {"id": "spray", "name": "Spray solaire",
         "best_for": "Corps, application rapide, renouvellements dans la journée",
         "watch": "Bien étaler et ne pas se contenter d'un voile léger",
         "body": """<p>Le spray fait partie des formes que l'Assurance Maladie cite pour le corps. Son intérêt est pratique : il se dégaine vite, ce qui aide à respecter le renouvellement toutes les deux heures, et après chaque baignade ou forte transpiration.</p>
<p>Comme pour les autres formes, la protection dépend de la quantité déposée : pulvérisez généreusement, étalez à la main pour couvrir toute la zone, et suivez le mode d'emploi indiqué sur le flacon. {{lien:Amazon spray solaire spf 50|voir des modèles}}</p>""",
         "pros": ["Rapide à appliquer", "Facilite les renouvellements", "Pratique pour le dos et les jambes"],
         "cons": ["Difficile de juger la quantité déposée", "À étaler quand même à la main"]},
        {"id": "stick", "name": "Stick solaire",
         "best_for": "Lèvres, nez, contour des yeux, sports d'hiver",
         "watch": "Ne couvre que de petites zones : il complète la crème, il ne la remplace pas",
         "body": """<p>L'Assurance Maladie et le Vidal indiquent le stick pour les lèvres, le nez et le contour des yeux. Ce sont des zones très exposées, notamment en altitude, où la neige renvoie les UV : notre article sur <a href="/journal/soleil-au-ski-proteger-peau-yeux.html">le soleil au ski</a> détaille les précautions.</p>
<p>Solide et compact, le stick tient dans une poche de blouson et se réapplique sans se salir les mains. {{lien:Amazon stick solaire spf 50|voir des modèles}}</p>""",
         "pros": ["Application précise", "Format de poche", "Mains propres"],
         "cons": ["Petites zones seulement", "À réappliquer souvent sur les lèvres"]},
        {"id": "vetements", "name": "Vêtements anti-UV, chapeau et lunettes",
         "best_for": "Enfants, plage, expositions longues, peaux très sensibles",
         "watch": "La crème reste nécessaire sur les zones découvertes",
         "body": """<p>Ce n'est pas une crème, mais c'est la première des protections. L'Assurance Maladie indique que les vêtements amples, longs et de couleur sombre protègent le mieux, et qu'un chapeau à larges bords arrête 70 % des UV. Pour les enfants à la plage, Santé.fr recommande des vêtements anti-UV adaptés et un chapeau à bords larges plutôt qu'une casquette.</p>
<p>Pour les yeux, l'Assurance Maladie conseille des lunettes portant le marquage CE, de catégorie 3 ou 4 en cas de forte luminosité (mer, montagne) ; la catégorie 4 n'est pas adaptée à la conduite. {{lien:Amazon vetement anti uv enfant|voir des modèles}}</p>""",
         "pros": ["Protection qui ne s'efface pas au fil des heures", "Réutilisables", "Moins de surface à crémer"],
         "cons": ["Ne couvrent pas tout : visage, mains, pieds", "À compléter par un chapeau et des lunettes"]},
    ],
    "how_to_choose": """<h3>1. Choisissez d'abord l'indice</h3>
<p>Le Vidal rappelle les quatre catégories affichées sur les emballages : protection <strong>faible</strong> (indices 6 et 10), <strong>moyenne</strong> (15, 20, 25), <strong>haute</strong> (30, 50) et <strong>très haute</strong> (50+). L'Assurance Maladie recommande un indice de <strong>30 au minimum</strong>, l'indice <strong>50</strong> étant préférable et indispensable pour les enfants. Plus la peau est claire et plus l'exposition est intense (neige, tropiques), plus l'indice doit être élevé.</p>
<h3>2. Vérifiez la protection UVA</h3>
<p>L'indice mesure la protection contre les UVB, responsables des coups de soleil. D'après le Vidal, le logo « UVA » dans un cercle signale que le produit protège aussi des UVA, à hauteur d'au moins un tiers de l'indice affiché.</p>
<h3>3. Adaptez la forme à la zone</h3>
<ul>
  <li><strong>Visage et cou</strong> : crème.</li>
  <li><strong>Corps</strong> : lait, gel ou spray.</li>
  <li><strong>Lèvres, nez, contour des yeux</strong> : stick.</li>
</ul>
<p>Si vous vous baignez ou transpirez, le Vidal conseille de préférer un produit annoncé comme résistant à l'eau, sans se dispenser de le renouveler.</p>
<h3>4. Appliquez assez, et souvent</h3>
<p>L'Assurance Maladie recommande une couche épaisse, 30 minutes avant l'exposition, renouvelée <strong>toutes les deux heures</strong> et après chaque baignade ou forte transpiration. Un indice élevé ne permet pas de rester plus longtemps au soleil : évitez les heures les plus chaudes, entre 12 h et 16 h en métropole l'été.</p>
<h3>5. Pour les enfants</h3>
<p>Les nourrissons ne doivent jamais rester au soleil (Assurance Maladie). Pour les enfants, Santé.fr conseille un produit résistant à l'eau, d'indice 50 ou 50+, en notant que les filtres minéraux semblent préférables, avec une application renouvelée au minimum toutes les deux heures, en plus des vêtements, du chapeau et des lunettes.</p>
<h3>6. Vérifiez le flacon de l'an dernier</h3>
<p>Le Vidal recommande de respecter la date de péremption et la durée d'utilisation après ouverture, de garder le produit fermé, à l'abri de la chaleur et de la lumière, et de ne pas l'utiliser si son aspect ou son odeur a changé.</p>
<h3>7. Quand consulter ?</h3>
<p>Arrêtez un produit qui provoque rougeurs, gonflement ou démangeaisons et demandez conseil à votre pharmacien ou à votre médecin. Consultez aussi en cas de <a href="/journal/coup-de-soleil-que-faire.html">coup de soleil</a> étendu, avec cloques, ou touchant un jeune enfant, et si vous prenez un médicament susceptible de rendre la peau sensible au soleil. En cas de malaise, de confusion, de forte fièvre ou de doute sur la gravité, appelez le <strong>15</strong> ou le <strong>112</strong>. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas une consultation.</p>""",
    "faq": [
        ("Quel indice de crème solaire choisir ?", "<p>L'Assurance Maladie recommande un indice de 30 au minimum ; l'indice 50 est préférable, et indispensable pour les enfants. Plus la peau est claire et l'ensoleillement intense (neige, tropiques), plus l'indice doit être élevé.</p>"),
        ("Crème, lait ou spray : la protection est-elle la même ?", "<p>La protection dépend de l'indice affiché et surtout de la quantité appliquée, pas de la forme. Les sources officielles associent la crème au visage, le lait, le gel ou le spray au corps, et le stick aux lèvres et aux petites zones.</p>"),
        ("Tous les combien faut-il remettre de la crème solaire ?", "<p>Toutes les deux heures, et après chaque baignade ou forte transpiration, selon l'Assurance Maladie. La première application se fait en couche épaisse, 30 minutes avant de s'exposer.</p>"),
        ("Peut-on utiliser la crème solaire de l'année dernière ?", "<p>Vérifiez la date de péremption et la durée d'utilisation après ouverture indiquées sur l'emballage. Le Vidal conseille de ne pas utiliser un produit dont l'aspect ou l'odeur a changé. Dans le doute, demandez à votre pharmacien.</p>"),
        ("Faut-il une crème solaire au ski ?", "<p>Oui. L'Assurance Maladie rappelle que la réverbération sur la neige augmente l'intensité du rayonnement. Prévoyez une protection d'indice élevé sur le visage, un stick pour les lèvres et des lunettes de catégorie 3 ou 4.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : dangers du soleil, comment s'en protéger ? (10/03/2026)", "https://www.ameli.fr/assure/sante/themes/coup-soleil/prevention"),
        ("Vidal : comment choisir un écran solaire ? (mis à jour le 09/07/2026)", "https://www.vidal.fr/maladies/peau-cheveux-ongles/coup-soleil-erytheme-solaire/ecran-solaire.html"),
        ("Santé.fr : comment protéger son enfant du soleil ? (publié le 06/07/2023)", "https://www.sante.fr/comment-proteger-son-enfant-du-soleil"),
    ],
},
{
    "slug": "tensiometre-bras-ou-poignet-lequel-choisir",
    "title": "Tensiomètre : bras ou poignet, lequel choisir ?",
    "h1": "Tensiomètre de bras ou de poignet : lequel choisir pour prendre sa tension à la maison ?",
    "description": "Tensiomètre de bras ou de poignet, modèle à mémoire, taille du brassard : les repères officiels pour choisir un appareil d'automesure et bien s'en servir.",
    "date": "2026-12-18",
    "read": 6,
    "image": "/img/og/tensiometre-bras-ou-poignet-lequel-choisir.jpg",
    "intro": """<p>Votre médecin vous a demandé de prendre votre tension à la maison, ou vous voulez la suivre entre deux consultations : il vous faut un <strong>tensiomètre</strong>. Au rayon, on trouve des modèles <strong>de bras</strong>, des modèles <strong>de poignet</strong>, des appareils qui gardent les mesures <strong>en mémoire</strong> et des <strong>brassards</strong> de plusieurs tailles.</p>
<p>Ce comparatif présente ces types d'appareils, sans classement de marques, d'après l'Assurance Maladie (ameli.fr), la Haute Autorité de santé (HAS) et le Vidal. Un tensiomètre est un dispositif médical, pas un gadget : il sert à apporter des mesures fiables à votre médecin, pas à poser un diagnostic seul ni à modifier un traitement. L'Assurance Maladie précise que votre médecin ou votre pharmacien peuvent vous conseiller dans le choix de l'appareil, et qu'il existe une liste d'appareils validés. Ce guide ne remplace pas leur avis.</p>""",
    "verdict": """<ul>
  <li><strong>Dans la plupart des cas</strong> : un <strong>tensiomètre électronique de bras</strong>, celui que recommande l'Assurance Maladie et que la HAS préfère (brassard huméral).</li>
  <li><strong>Bras difficile à équiper, besoin d'un appareil peu encombrant</strong> : un <strong>tensiomètre de poignet</strong>, à condition de bien placer le poignet à hauteur du cœur. Demandez l'avis de votre médecin ou de votre pharmacien.</li>
  <li><strong>Pour ne pas se tromper en recopiant</strong> : un modèle <strong>à mémoire</strong>, qui garde les valeurs.</li>
  <li><strong>Dans tous les cas</strong> : un <strong>brassard adapté à la taille de votre bras</strong>.</li>
</ul>""",
    "options": [
        {"id": "bras", "name": "Tensiomètre électronique de bras",
         "best_for": "La plupart des personnes, usage à domicile",
         "watch": "Le brassard doit correspondre à la taille du bras",
         "body": """<p>C'est le modèle de référence. L'Assurance Maladie recommande un tensiomètre électronique de bras, avec un brassard adapté à la taille du bras. La HAS conseille de son côté d'utiliser « un appareil validé et de préférence avec un brassard huméral », c'est-à-dire placé sur le bras. Le Vidal le juge souvent plus facile à positionner et recommande un modèle au bras si l'appareil ne sert qu'à domicile.</p>
<p>Il se pose sur le bras nu, appuyé sur une table, le brassard à hauteur du cœur : la position est simple à retrouver d'une mesure à l'autre. {{lien:Amazon tensiometre bras|voir des modèles}}</p>""",
         "pros": ["Recommandé par l'Assurance Maladie", "Préféré par la HAS", "Position facile à reproduire"],
         "cons": ["Plus encombrant qu'un modèle de poignet", "Brassard à choisir selon le tour de bras"]},
        {"id": "poignet", "name": "Tensiomètre de poignet",
         "best_for": "Appareil peu encombrant, bras difficile à équiper d'un brassard",
         "watch": "Risque d'erreur de positionnement plus élevé : le poignet doit être placé à hauteur du cœur",
         "body": """<p>Petit et léger, le tensiomètre de poignet se glisse facilement dans un sac. Le Vidal note qu'il est peu encombrant et qu'il convient bien aux personnes obèses, mais qu'il faut bien placer le poignet par rapport au cœur. L'Assurance Maladie prévient que les appareils de poignet présentent un risque d'erreur de positionnement plus élevé.</p>
<p>Si vous choisissez ce type d'appareil, demandez à votre pharmacien de vous montrer la bonne position et suivez la notice à chaque mesure. {{lien:Amazon tensiometre poignet|voir des modèles}}</p>""",
         "pros": ["Compact et léger", "Facile à emporter", "Pas de brassard de bras à ajuster"],
         "cons": ["Position plus délicate", "Risque d'erreur plus élevé selon l'Assurance Maladie"]},
        {"id": "memoire", "name": "Tensiomètre à mémoire",
         "best_for": "Suivre une série de mesures sans erreur de recopie",
         "watch": "La mémoire ne dispense pas d'apporter le relevé à son médecin",
         "body": """<p>L'Assurance Maladie indique que certains modèles mesurent aussi le rythme cardiaque ou mémorisent les valeurs. C'est utile quand on applique la « règle des 3 » décrite par la HAS et l'Assurance Maladie : trois mesures le matin, trois le soir, trois jours de suite, soit dix-huit valeurs à transmettre au médecin, qui en calcule la moyenne.</p>
<p>La mémoire évite les oublis, mais le plus important reste le relevé remis au médecin : l'Assurance Maladie propose une fiche à remplir. Si plusieurs personnes utilisent l'appareil à la maison, vérifiez dans la notice comment séparer les mesures de chacun. {{lien:Amazon tensiometre bras memoire|voir des modèles}}</p>""",
         "pros": ["Garde les valeurs", "Pratique pour la règle des 3", "Affiche souvent aussi le rythme cardiaque"],
         "cons": ["Fonctions à apprendre dans la notice", "Ne remplace pas le relevé pour le médecin"]},
        {"id": "brassard", "name": "Brassard de taille adaptée",
         "best_for": "Bras plus fin ou plus fort que la moyenne",
         "watch": "Vérifier la compatibilité avec son appareil et le tour de bras indiqué",
         "body": """<p>Le brassard compte autant que l'appareil. L'Assurance Maladie insiste sur un brassard adapté à la taille du bras, et le Vidal rappelle qu'il doit être adapté à la morphologie. De nombreux appareils sont vendus avec un brassard standard ; certains fabricants proposent d'autres tailles.</p>
<p>Avant d'acheter, mesurez votre tour de bras et comparez-le à la plage indiquée sur la boîte ou dans la notice. En cas de doute, votre pharmacien peut vérifier avec vous : l'Assurance Maladie précise qu'il peut repérer un dysfonctionnement de l'appareil ou du brassard. {{lien:Amazon brassard tensiometre|voir des modèles}}</p>""",
         "pros": ["Condition d'une mesure fiable", "Plusieurs tailles selon les fabricants", "Le pharmacien peut aider à vérifier"],
         "cons": ["Pas toujours compatible d'une marque à l'autre", "Achat parfois séparé"]},
    ],
    "how_to_choose": """<h3>1. Demandez d'abord l'avis de votre médecin ou de votre pharmacien</h3>
<p>C'est le conseil commun de l'Assurance Maladie et du Vidal. La HAS recommande un appareil <strong>validé</strong> ; l'Assurance Maladie met à disposition une liste d'appareils validés. Le Vidal rappelle que les tensiomètres sont des dispositifs médicaux.</p>
<h3>2. Préférez le bras, sauf raison particulière</h3>
<p>L'Assurance Maladie recommande le tensiomètre électronique de bras ; les appareils de poignet exposent davantage aux erreurs de position.</p>
<h3>3. Vérifiez la taille du brassard</h3>
<p>Un brassard qui ne correspond pas à votre bras fausse l'intérêt de la mesure. Mesurez votre tour de bras avant l'achat.</p>
<h3>4. Mesurez dans de bonnes conditions</h3>
<p>D'après l'Assurance Maladie : pas d'effort, de cigarette, de repas ni de caféine dans les 30 minutes qui précèdent ; quelques minutes assis au calme ; dos calé, jambes non croisées, pieds à plat, bras nu posé sur une table, brassard à hauteur du cœur ; sans parler ni bouger pendant la mesure, toujours au même bras. Notez les valeurs sur une fiche de relevé. Le Vidal précise que les valeurs obtenues à domicile sont généralement inférieures à celles mesurées chez le médecin.</p>
<h3>5. Quand consulter ?</h3>
<p>Le tensiomètre ne remplace pas la consultation : c'est votre médecin qui interprète la moyenne de vos mesures, et l'Assurance Maladie rappelle que c'est lui qui fixe la fréquence des mesures. Elle indique qu'en automesure la tension est considérée comme normale en dessous de 135/85 mmHg. Montrez votre relevé à votre médecin si vos valeurs dépassent ce repère de façon répétée, et contactez-le rapidement si vous constatez un écart important entre les deux bras. <strong>Ne modifiez et n'arrêtez jamais un traitement</strong> de vous-même à cause d'un chiffre. En cas de malaise, de douleur dans la poitrine, de difficulté à respirer ou à parler, appelez le <strong>15</strong> ou le <strong>112</strong>. Pour une question pratique, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas une consultation. Si votre nez saigne souvent, notre article sur le <a href="/journal/saignement-de-nez-que-faire.html">saignement de nez</a> rappelle aussi quand faire contrôler sa tension.</p>""",
    "faq": [
        ("Tensiomètre de bras ou de poignet : lequel est le plus fiable ?", "<p>L'Assurance Maladie recommande un tensiomètre électronique de bras et indique que les appareils de poignet présentent un risque d'erreur de positionnement plus élevé. La HAS conseille un appareil validé, de préférence avec un brassard huméral.</p>"),
        ("Qu'est-ce que la règle des 3 ?", "<p>Trois mesures le matin avant le petit-déjeuner et avant les médicaments, trois mesures le soir avant le coucher, espacées d'une à deux minutes, pendant trois jours de suite. Les dix-huit valeurs sont transmises au médecin, qui en calcule la moyenne (Assurance Maladie, HAS).</p>"),
        ("Comment savoir si un tensiomètre est validé ?", "<p>L'Assurance Maladie propose une liste d'appareils validés pour l'automesure, et votre médecin ou votre pharmacien peuvent vous orienter. Le Vidal rappelle que les tensiomètres sont des dispositifs médicaux.</p>"),
        ("À quel moment prendre sa tension ?", "<p>Le matin avant le petit-déjeuner et la prise des médicaments, et le soir avant le coucher, après quelques minutes de repos assis, sans effort, cigarette, repas ni caféine dans les 30 minutes précédentes (Assurance Maladie). Votre médecin précise la fréquence.</p>"),
        ("Pourquoi ma tension est-elle différente à la maison et chez le médecin ?", "<p>Les valeurs mesurées à domicile sont généralement inférieures à celles du cabinet (Vidal). L'Assurance Maladie cite l'effet « blouse blanche » et l'hypertension masquée : votre pharmacien ou votre médecin peuvent vous l'expliquer à partir de votre relevé.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : comment prendre sa tension artérielle à domicile ? (11/05/2026)", "https://www.ameli.fr/assure/sante/bons-gestes/soins/prendre-tension-arterielle-domicile"),
        ("HAS : fiche mémo, prise en charge de l'hypertension artérielle de l'adulte (septembre 2016)", "https://www.has-sante.fr/upload/docs/application/pdf/2016-10/fiche_memo_hta__mel.pdf"),
        ("Vidal : le dépistage de l'hypertension artérielle (mis à jour le 11/03/2022)", "https://www.vidal.fr/maladies/coeur-circulation-veines/hypertension-arterielle/complications-depistage.html"),
    ],
},
{
    "slug": "creme-mains-fluide-riche-baume-stick",
    "title": "Crème mains : fluide, riche, baume ou stick ?",
    "h1": "Crème pour les mains : fluide, réparatrice, baume ou stick, que choisir ?",
    "description": "Mains sèches ou crevassées en hiver : crème fluide, crème réparatrice riche, baume, stick ou gants de ménage ? Les repères pour choisir, et quand consulter.",
    "date": "2026-12-16",
    "read": 6,
    "image": "/img/og/creme-mains-fluide-riche-baume-stick.jpg",
    "intro": """<p>Froid dehors, chauffage dedans, lavages répétés : en hiver, les mains tiraillent, rougissent et finissent parfois par se fendiller. Au rayon, la <strong>crème pour les mains</strong> se décline en textures très différentes : <strong>crème fluide</strong>, <strong>crème réparatrice</strong> plus riche, <strong>baume</strong> ou cérat, <strong>stick</strong> pour les crevasses. Et la meilleure protection se met parfois par-dessus : les <strong>gants</strong>.</p>
<p>Ce comparatif présente ces types de produits, sans classement de marques, d'après Santé.fr (le service public d'information en santé), l'Assurance Maladie et le Vidal. Le principe de base, rappelé par Santé.fr et le Vidal, est simple : une peau sèche a besoin d'être <strong>hydratée régulièrement</strong>, et les produits s'appliquent plus facilement sur une peau encore légèrement humide. Pour les gestes du quotidien (lavage, froid, ménage), lisez aussi notre article <a href="/journal/mains-seches-crevassees.html">mains sèches et crevassées</a>. Ce guide ne remplace pas l'avis de votre médecin ou de votre pharmacien si la peau est rouge, suintante ou ne s'améliore pas.</p>""",
    "verdict": """<ul>
  <li><strong>Dans la journée</strong>, au bureau ou après chaque lavage : une <strong>crème fluide</strong>, qui se fait vite oublier.</li>
  <li><strong>Mains sèches qui tiraillent</strong>, le soir : une <strong>crème réparatrice</strong> plus riche, à masser jusqu'au pourtour des ongles.</li>
  <li><strong>Mains très sèches, rugueuses</strong> : un <strong>baume</strong> ou un cérat, de préférence au coucher.</li>
  <li><strong>Petites fissures au bout des doigts</strong> : un <strong>stick</strong> à appliquer précisément sur la zone, facile à glisser dans une poche.</li>
  <li><strong>Vaisselle, ménage</strong> : des <strong>gants en plastique doublés de coton</strong>, comme le conseille Santé.fr, avant même la crème.</li>
</ul>""",
    "options": [
        {"id": "fluide", "name": "Crème fluide ou lotion pour les mains",
         "best_for": "Journée, mains peu sèches, lavages fréquents",
         "watch": "Peut ne pas suffire sur une peau très sèche ou crevassée",
         "body": """<p>Santé.fr cite les « crèmes fluides et lotions hydratantes », vendues en pharmacie comme en grande surface. Leur texture légère pénètre en général rapidement : on peut reprendre son clavier ou son téléphone peu après, ce qui facilite les applications répétées dans la journée.</p>
<p>C'est le bon choix pour entretenir des mains simplement sèches, à condition d'en remettre après chaque lavage. Si la peau reste rêche malgré tout, passez à une texture plus riche le soir. {{lien:Amazon creme mains texture legere|voir des modèles}}</p>""",
         "pros": ["Pénètre vite", "Pratique à réappliquer souvent", "Facile à trouver"],
         "cons": ["Peut être trop légère pour les mains très sèches", "À réappliquer plus souvent"]},
        {"id": "reparatrice", "name": "Crème réparatrice riche",
         "best_for": "Mains sèches qui tiraillent, soin du soir, pourtour des ongles",
         "watch": "Texture plus grasse : laisser pénétrer avant de toucher papier ou écran",
         "body": """<p>Plus nourrissante, la crème réparatrice convient aux mains sèches qui tiraillent ou rougissent avec le froid. Santé.fr conseille par exemple de masser régulièrement la base des ongles avec « une crème grasse pour les mains » ; pour des ongles cassants, il mentionne une crème à base de glycérine.</p>
<p>L'Assurance Maladie rappelle, à propos de la peau atopique, que les compositions varient et que certains composants peuvent être mal tolérés : si votre peau est réactive, demandez conseil au pharmacien et préférez un produit sans parfum. {{lien:Amazon creme mains reparatrice|voir des modèles}}</p>""",
         "pros": ["Plus nourrissante qu'une crème fluide", "Bonne option pour le soin du soir", "Large choix en pharmacie"],
         "cons": ["Laisse un film un moment", "Parfums parfois mal tolérés"]},
        {"id": "baume", "name": "Baume ou cérat",
         "best_for": "Mains très sèches, rugueuses, soin de nuit",
         "watch": "Texture épaisse : à garder pour le soir ou pour les zones les plus abîmées",
         "body": """<p>Parmi les produits hydratants de parapharmacie, le Vidal recense des formes très riches : baumes, cérats, concentrés. Leur texture épaisse et grasse les rend moins pratiques en journée, mais intéressants pour les mains très sèches, appliqués au coucher pour agir pendant la nuit.</p>
<p>Attention : certains produits « protecteurs cutanés » à base de vaseline ou de glycérol sont des <strong>médicaments</strong>, à utiliser sur conseil du pharmacien. Le baume de parapharmacie, lui, est un soin cosmétique. {{lien:Amazon baume mains tres seches|voir des modèles}}</p>""",
         "pros": ["Texture la plus riche", "Adapté au soin de nuit", "Une petite quantité suffit souvent"],
         "cons": ["Gras au toucher", "Peu pratique en journée"]},
        {"id": "stick", "name": "Stick pour crevasses",
         "best_for": "Fissures localisées au bout des doigts ou autour des ongles",
         "watch": "Ne remplace pas la crème sur l'ensemble des mains ; une crevasse qui saigne ou s'infecte se montre au médecin",
         "body": """<p>Le Vidal cite aussi des soins en format « stick SOS » parmi les hydratants de parapharmacie. Le stick permet de cibler précisément une crevasse sans graisser toute la main, et se glisse dans une poche ou un sac pour les journées dehors.</p>
<p>C'est un complément : la crème reste nécessaire sur le reste de la main. Si la fissure devient rouge, chaude, douloureuse ou suintante, consultez. {{lien:Amazon stick crevasses mains|voir des modèles}}</p>""",
         "pros": ["Application précise", "Mains propres, sans film gras", "Format nomade"],
         "cons": ["Ne couvre qu'une petite zone", "Complète la crème sans la remplacer"]},
        {"id": "gants", "name": "Gants de ménage doublés de coton",
         "best_for": "Vaisselle, ménage, contact avec l'eau et les produits d'entretien",
         "watch": "Choisir la bonne taille et garder l'intérieur bien sec",
         "body": """<p>La crème répare, les gants protègent. Santé.fr conseille de porter des gants pour la vaisselle et le ménage, et précise que les meilleurs sont « en plastique à l'extérieur et garnis d'une couche de coton à l'intérieur » : le plastique arrête l'eau et les produits, le coton absorbe la transpiration.</p>
<p>Dehors, par temps froid, des gants chauds limitent aussi le dessèchement. Notre article sur les <a href="/journal/engelures-que-faire.html">engelures</a> rappelle les bons réflexes face au froid. {{lien:Amazon gants menage doublure coton|voir des modèles}}</p>""",
         "pros": ["Protège de l'eau et des détergents", "Réutilisables", "Complètent n'importe quelle crème"],
         "cons": ["À penser à chaque corvée", "Intérieur à faire sécher"]},
    ],
    "how_to_choose": """<h3>1. Partez de l'état de vos mains</h3>
<ul>
  <li><strong>Un peu sèches</strong> : crème fluide en journée.</li>
  <li><strong>Sèches qui tiraillent</strong> : crème réparatrice, surtout le soir.</li>
  <li><strong>Très sèches, rugueuses</strong> : baume ou cérat au coucher.</li>
  <li><strong>Crevasses localisées</strong> : stick en complément de la crème.</li>
</ul>
<h3>2. Appliquez au bon moment</h3>
<p>Santé.fr et le Vidal conseillent d'hydrater la peau <strong>au moins une fois par jour</strong> et notent que les produits s'appliquent plus facilement sur une peau encore légèrement humide : le meilleur moment est juste après le lavage. L'Assurance Maladie, à propos de la peau atopique, recommande d'appliquer les crèmes émollientes plus souvent par temps froid et sec.</p>
<h3>3. Ménagez vos mains au lavage</h3>
<p>Santé.fr conseille des savons ou gels « surgras », à choisir avec le pharmacien, et d'éviter l'eau trop chaude au profit de l'eau tiède. Séchez en tamponnant, sans frotter.</p>
<h3>4. Quand consulter ?</h3>
<p>Selon Santé.fr, consultez un médecin si la peau sèche s'accompagne de <strong>rougeurs ou d'une éruption</strong>, si les crèmes hydratantes ne soulagent pas, si les démangeaisons vous réveillent la nuit, si des lésions semblent <strong>infectées</strong>, ou si la sécheresse persiste malgré les soins : elle peut révéler un eczéma ou une autre maladie de peau. Arrêtez un produit qui provoque brûlures, rougeurs ou démangeaisons, et parlez-en à votre pharmacien (Assurance Maladie). En cas d'urgence, appelez le <strong>15</strong> ou le <strong>112</strong>. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas une consultation.</p>""",
    "faq": [
        ("Quelle crème choisir pour des mains très sèches ?", "<p>Une texture riche : crème réparatrice le soir, ou baume et cérat pour les mains les plus rugueuses. En journée, une crème fluide permet de réappliquer après chaque lavage. Votre pharmacien peut vous orienter selon l'état de votre peau.</p>"),
        ("Quand appliquer sa crème pour les mains ?", "<p>Après chaque lavage, sur une peau encore légèrement humide, où les produits s'appliquent plus facilement (Santé.fr, Vidal), et le soir en couche plus généreuse. Par temps froid et sec, on en remet plus souvent.</p>"),
        ("Crème, baume ou stick : quelle différence ?", "<p>C'est surtout une question de texture : la crème fluide pénètre vite, la crème réparatrice nourrit davantage, le baume ou le cérat est le plus riche, et le stick cible une crevasse précise sans graisser toute la main.</p>"),
        ("La vaseline est-elle une crème pour les mains ?", "<p>Certaines vaselines et préparations à base de vaseline ou de glycérol vendues en pharmacie sont des médicaments, classés comme protecteurs cutanés par le Vidal. Demandez conseil à votre pharmacien avant de les utiliser.</p>"),
        ("Mains rouges qui démangent : simple sécheresse ou eczéma ?", "<p>On ne peut pas toujours le savoir seul. Rougeurs, éruption, démangeaisons qui réveillent la nuit ou crèmes inefficaces doivent faire consulter un médecin (Santé.fr).</p>"),
    ],
    "sources": [
        ("Santé.fr : sécheresse de la peau et des ongles (mis à jour le 13/08/2026)", "https://www.sante.fr/secheresse-de-la-peau-et-des-ongles"),
        ("Assurance Maladie : dermatite atopique, que faire et quand consulter ? (10/06/2026)", "https://www.ameli.fr/assure/sante/themes/eczema-dermatite-atopique/que-faire-quand-consulter"),
        ("Vidal : les traitements pour soulager la peau sèche (mis à jour le 02/03/2021)", "https://www.vidal.fr/maladies/peau-cheveux-ongles/secheresse-peau-ongles/traitements.html"),
    ],
},
{
    "slug": "bouchons-oreilles-mousse-cire-silicone",
    "title": "Bouchons d'oreilles : mousse, cire ou silicone ?",
    "h1": "Bouchons d'oreilles : mousse, cire, silicone ou casque, que choisir ?",
    "description": "Bouchons d'oreilles en mousse, en cire, en silicone, à filtre pour la musique ou casque antibruit : lequel pour dormir, un concert ou les travaux ?",
    "date": "2026-12-13",
    "read": 6,
    "image": "/img/og/bouchons-oreilles-mousse-cire-silicone.jpg",
    "intro": """<p>Un conjoint qui ronfle, une rue passante, un concert, une perceuse chez le voisin : les <strong>bouchons d'oreilles</strong> sont l'un des accessoires les plus simples pour se protéger du bruit. Au rayon, on trouve des bouchons en <strong>mousse</strong>, en <strong>cire</strong>, en <strong>silicone</strong>, des modèles à <strong>filtre</strong> pensés pour la musique, et des <strong>casques antibruit</strong>.</p>
<p>Ce comparatif présente ces types de protections, sans classement de marques, d'après Santé.fr (le service public d'information en santé), Santé publique France et les informations publiées par un fabricant de protections auditives. Santé publique France le rappelle : <strong>mal insérés, les bouchons n'ont aucune utilité</strong>. Et Santé.fr fixe le repère à garder en tête : à partir de <strong>85 dB(A)</strong>, le bruit présente un risque pour l'audition, et la durée d'exposition compte. Ce guide ne remplace pas l'avis de votre médecin en cas de douleur, d'acouphènes ou de baisse de l'audition.</p>""",
    "verdict": """<ul>
  <li><strong>Pour dormir</strong> (ronflements, bruit de la rue) : la <strong>cire</strong>, décrite comme confortable pour un port prolongé, ou la <strong>mousse</strong>, à condition de bien l'insérer.</li>
  <li><strong>Concert, festival, répétition</strong> : des bouchons <strong>à filtre « musique »</strong>, qui baissent le volume sans trop déformer le son ; à défaut, de la mousse.</li>
  <li><strong>Open space, transports, bruit ponctuel</strong> : la <strong>mousse</strong>, simple et facile à emporter.</li>
  <li><strong>Tondeuse, perceuse, bricolage bruyant</strong> : un <strong>casque antibruit</strong>, comme le conseille Santé.fr.</li>
  <li><strong>Conduit sensible</strong> ou si l'on ne supporte rien dans l'oreille : le <strong>silicone</strong> modelable, posé à l'entrée du conduit, ou le casque.</li>
</ul>""",
    "options": [
        {"id": "mousse", "name": "Bouchons en mousse",
         "best_for": "Sommeil, open space, transports, bruit ponctuel",
         "watch": "Efficaces seulement s'ils sont bien roulés et insérés ; souvent à usage unique selon les fabricants",
         "body": """<p>C'est le modèle le plus répandu : une petite mousse qui se comprime entre les doigts puis regonfle dans le conduit pour l'obturer. Le fabricant consulté décrit le geste : rouler le bouchon avec des doigts propres pour l'affiner, l'introduire dans le conduit en tirant le haut de l'oreille ou le lobe vers l'arrière, puis le maintenir le temps qu'il regonfle. Il existe des formats plus petits pour les conduits étroits.</p>
<p>Leur point faible tient à la pose : Santé publique France insiste sur le fait que des bouchons mal insérés ne protègent pas. Si vous entendez presque aussi bien qu'avant, retirez-le et recommencez. Vérifiez sur l'emballage s'ils sont à usage unique. {{lien:Amazon bouchons oreilles mousse|voir des modèles}}</p>""",
         "pros": ["Faciles à trouver et à emporter", "Conviennent à de nombreux usages", "Formats adaptés aux petits conduits"],
         "cons": ["Pose à apprendre pour être efficaces", "Souvent jetables", "Pression ressentie par certaines personnes"]},
        {"id": "cire", "name": "Bouchons en cire",
         "best_for": "Port prolongé, notamment la nuit (ronflements)",
         "watch": "Se placent à l'entrée du conduit, sans l'enfoncer ; suivre la notice pour l'hygiène",
         "body": """<p>Les bouchons en cire (souvent mêlée de coton) se ramollissent à la chaleur des doigts et se modèlent pour fermer l'entrée du conduit. Le fabricant consulté les présente comme confortables pour un port prolongé, y compris la nuit, et les conseille notamment en cas de ronflement du partenaire. Si les ronflements sont les vôtres, notre article <a href="/journal/ronflement-que-faire.html">ronflement : que faire et quand consulter</a> fait le point.</p>
<p>Comme pour tout bouchon, mains propres et oreilles sèches, et pas question de les pousser au fond de l'oreille. {{lien:Amazon bouchons oreilles cire|voir des modèles}}</p>""",
         "pros": ["Confortables la nuit", "Se modèlent à chaque oreille", "Pas de pression dans le conduit"],
         "cons": ["Peuvent coller aux cheveux ou à l'oreiller", "Moins pratiques à remettre en journée", "Hygiène à surveiller"]},
        {"id": "silicone", "name": "Bouchons en silicone modelable",
         "best_for": "Conduits sensibles, personnes qui ne supportent pas un bouchon inséré",
         "watch": "À poser contre l'entrée du conduit, jamais à l'intérieur ; ne pas couper le bouchon",
         "body": """<p>Le silicone modelable se façonne en petite galette que l'on pose contre l'entrée du conduit auditif, sur une oreille propre et sèche, en pressant les bords pour qu'il adhère. Le fabricant consulté précise de ne pas l'introduire dans le conduit et de ne pas le couper.</p>
<p>C'est une option pour ceux que la mousse gêne. Le silicone existe aussi en versions destinées à la baignade : ce sont d'autres produits, à choisir selon l'usage indiqué sur l'emballage. {{lien:Amazon bouchons oreilles silicone|voir des modèles}}</p>""",
         "pros": ["Rien d'enfoncé dans le conduit", "Se modèle facilement", "Discret"],
         "cons": ["Tient moins bien en bougeant", "Souvent à usage unique", "Peut se déformer avec la chaleur"]},
        {"id": "filtre-musique", "name": "Bouchons à filtre « musique »",
         "best_for": "Concerts, festivals, discothèques, musiciens",
         "watch": "Ne dispense pas de s'éloigner des enceintes et de faire des pauses",
         "body": """<p>Réutilisables pour la plupart, ces bouchons intègrent un filtre qui abaisse le volume de façon plus régulière, pour continuer à entendre la musique sans déformation, selon la description du fabricant consulté. Santé.fr conseille de mettre des « bouchons d'oreille adaptés » en concert, en festival ou lors d'un match, et d'en porter quand on joue d'un instrument.</p>
<p>Santé.fr rappelle aussi que la limite légale dans une salle de concert ou une discothèque est de 102 dB(A), sur 15 minutes : bien au-dessus du seuil de risque de 85 dB(A). Avec ou sans bouchons, éloignez-vous des enceintes et faites des pauses dans des zones calmes. {{lien:Amazon bouchons oreilles musique filtre|voir des modèles}}</p>""",
         "pros": ["Son plus naturel que la mousse", "Souvent réutilisables avec un étui", "Pensés pour les concerts et la pratique musicale"],
         "cons": ["Demandent un étui pour ne pas les perdre", "À nettoyer et ranger avec soin", "Ne conviennent pas pour dormir"]},
        {"id": "casque", "name": "Casque antibruit",
         "best_for": "Tondeuse, perceuse, bricolage, personnes qui ne supportent rien dans l'oreille",
         "watch": "Ne pas confondre avec un casque audio : on ne dort pas avec un casque ou des écouteurs",
         "body": """<p>Le casque antibruit (ou serre-tête) entoure l'oreille sans rien introduire dans le conduit. C'est la protection que Santé.fr cite pour les appareils bruyants comme la tondeuse. Il se met et s'enlève en une seconde, ce qui le rend pratique pour un bruit ponctuel.</p>
<p>Il n'est pas fait pour dormir : Santé.fr conseille de ne pas dormir avec des écouteurs ou un casque. Le casque antibruit protège ; un casque audio ou des écouteurs, utilisés trop fort, peuvent au contraire abîmer l'audition (Santé.fr cite environ 90 dB pour l'écoute au casque). {{lien:Amazon casque antibruit|voir des modèles}}</p>""",
         "pros": ["Rien dans le conduit auditif", "Rapide à mettre et à enlever", "Réutilisable longtemps"],
         "cons": ["Encombrant", "Chaud en été", "Inadapté au sommeil"]},
    ],
    "how_to_choose": """<h3>1. Partez de la situation</h3>
<ul>
  <li><strong>Nuit</strong> : cire ou mousse.</li>
  <li><strong>Musique</strong> : bouchons à filtre.</li>
  <li><strong>Travaux, appareils bruyants</strong> : casque antibruit.</li>
  <li><strong>Journée, transports</strong> : mousse.</li>
</ul>
<h3>2. Apprenez la bonne pose</h3>
<p>Mains propres, oreilles sèches, et suivez la notice : un bouchon en mousse se roule puis s'insère, la cire et le silicone se posent à l'entrée du conduit sans l'enfoncer. Santé publique France le rappelle : un bouchon mal mis ne protège pas.</p>
<h3>3. Pensez à vos oreilles</h3>
<p>Santé.fr indique que le port de bouchons d'oreilles et l'usage de coton-tiges favorisent les bouchons de cérumen. Ne nettoyez que l'entrée de l'oreille, sans coton-tige, et évitez les bougies auriculaires, que les ORL déconseillent fortement selon Santé.fr. Réduisez aussi le bruit à la source : Santé.fr conseille de ne pas dépasser la moitié du volume de ses écouteurs et de limiter la durée d'écoute.</p>
<h3>4. Quand consulter ?</h3>
<p>Parlez-en à votre médecin en cas de bourdonnements ou de sifflements qui persistent (acouphènes), de sensation de baisse de l'audition, ou de douleur d'oreille : Santé.fr conseille alors de consulter dans les jours qui viennent. Un bouchon d'oreille coincé que vous n'arrivez pas à retirer doit être enlevé par un professionnel de santé, sans rien introduire dans le conduit. En cas d'urgence, appelez le <strong>15</strong> ou le <strong>112</strong>. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas une consultation.</p>""",
    "faq": [
        ("Quels bouchons d'oreilles choisir pour dormir ?", "<p>La cire est souvent présentée comme la plus confortable pour un port prolongé la nuit ; la mousse convient aussi si elle est bien insérée. Évitez de dormir avec des écouteurs ou un casque, comme le conseille Santé.fr.</p>"),
        ("Dormir avec des bouchons d'oreilles est-il dangereux ?", "<p>Pas en soi, mais Santé.fr indique que le port de bouchons d'oreilles favorise les bouchons de cérumen. Mains propres, oreilles sèches, pas de coton-tige, et consultez en cas de douleur, de gêne qui persiste ou de baisse de l'audition.</p>"),
        ("À partir de quel niveau de bruit faut-il se protéger ?", "<p>Santé.fr situe le seuil de risque pour l'audition à 85 dB(A), la durée d'exposition comptant aussi. Une rue à fort trafic est autour de 80 dB(A), et une salle de concert peut monter jusqu'à 102 dB(A).</p>"),
        ("Quels bouchons pour un concert ?", "<p>Des bouchons à filtre « musique », qui baissent le volume en gardant un son plus fidèle ; à défaut, des bouchons en mousse bien insérés. Santé.fr conseille aussi de s'éloigner des enceintes et de faire des pauses dans des zones calmes.</p>"),
        ("J'ai les oreilles qui sifflent après une soirée : que faire ?", "<p>Mettez vos oreilles au calme. Si les bourdonnements ou la sensation d'oreille bouchée persistent, parlez-en à votre médecin, qui pourra envisager un bilan auditif (Santé.fr).</p>"),
    ],
    "sources": [
        ("Santé.fr : comment limiter les effets du bruit sur la santé ? (mis à jour le 06/07/2026)", "https://sante.fr/comment-limiter-les-effets-du-bruit-sur-la-sante"),
        ("Santé publique France : bouchons d'oreilles, vidéo « mode d'emploi » (24/05/2017)", "https://www.santepubliquefrance.fr/les-actualites/bouchons-doreilles-video-mode-demploi-pour-proteger-son-oreille-et-prevenir-les-risques-auditifs"),
        ("Santé.fr : bouchon de cérumen (mis à jour le 13/08/2026)", "https://www.sante.fr/node/2055645"),
        ("Quies (fabricant) : quelles protections auditives sont les plus adaptées pour vous ? (mis à jour le 23/12/2025)", "https://www.quies.fr/quelles-protections-auditives-sont-les-plus-adaptees-pour-vous/"),
    ],
},
{
    "slug": "humidificateur-deshumidificateur-purificateur-air",
    "title": "Humidificateur, déshumidificateur ou purificateur ?",
    "h1": "Humidificateur, déshumidificateur ou purificateur d'air : que choisir ?",
    "description": "Air trop sec ou trop humide, pollution intérieure : hygromètre, humidificateur, déshumidificateur, purificateur d'air. Ce que disent Santé.fr et l'Anses.",
    "date": "2026-12-11",
    "read": 6,
    "image": "/img/og/humidificateur-deshumidificateur-purificateur-air.jpg",
    "intro": """<p>En hiver, les fenêtres restent fermées et le chauffage tourne : l'air de la maison paraît tantôt trop sec (nez irrité, peau qui tiraille), tantôt trop humide (buée, odeur de renfermé, moisissures). Au rayon, trois appareils promettent d'y remédier : l'<strong>humidificateur</strong>, le <strong>déshumidificateur</strong> et le <strong>purificateur d'air</strong>, sans oublier le simple <strong>hygromètre</strong> qui mesure l'humidité.</p>
<p>Ce comparatif présente ces types d'appareils, sans classement de marques, d'après Santé.fr (le service public d'information en santé), Santé publique France et l'Anses (Agence nationale de sécurité sanitaire). Retenez d'emblée leur message commun : aucun appareil ne remplace l'<strong>aération</strong> et la réduction des sources de pollution. Ce guide ne remplace pas l'avis de votre médecin si vous êtes asthmatique, allergique ou si vous avez une maladie respiratoire.</p>""",
    "verdict": """<ul>
  <li><strong>D'abord, mesurer</strong> : un <strong>hygromètre</strong> dit si l'air est vraiment trop sec ou trop humide. Santé.fr situe l'humidité idéale entre 40 et 60 %, dans une pièce chauffée entre 18 et 22 °C.</li>
  <li><strong>Air durablement trop sec</strong> (chambre surchauffée, nez qui saigne) : un <strong>humidificateur</strong> bien entretenu, sans dépasser la zone conseillée.</li>
  <li><strong>Air durablement trop humide</strong> malgré l'aération : chercher la cause (fuite, infiltration, linge qui sèche), puis éventuellement un <strong>déshumidificateur</strong>.</li>
  <li><strong>Purificateur d'air</strong> : efficacité variable, voire faible en conditions réelles selon Santé.fr ; jamais à la place de l'aération.</li>
  <li><strong>À éviter</strong> : les appareils à ozone, plasma, photocatalyse ou ionisation, dont l'Anses n'a pas pu démontrer l'efficacité ni l'innocuité.</li>
</ul>""",
    "options": [
        {"id": "hygrometre", "name": "Hygromètre (thermo-hygromètre)",
         "best_for": "Savoir si l'air est trop sec ou trop humide avant d'acheter un appareil",
         "watch": "Le placer loin d'un radiateur, d'une fenêtre ou de la salle de bains pour une mesure représentative",
         "body": """<p>C'est un petit boîtier qui affiche le taux d'humidité de l'air, souvent avec la température. Santé.fr indique que l'humidité se mesure avec un hygromètre et situe la zone idéale <strong>entre 40 et 60 %</strong>, dans une pièce chauffée entre 18 et 22 °C.</p>
<p>C'est le premier achat logique : il évite d'humidifier un air qui ne le demande pas, ou de déshumidifier à l'aveugle. Observez la mesure sur plusieurs jours, à différents moments, plutôt que de réagir à un chiffre ponctuel après une douche ou la cuisine. {{lien:Amazon hygrometre interieur|voir des modèles}}</p>""",
         "pros": ["Peu encombrant, sans entretien particulier", "Évite des achats inutiles", "Aide à régler aération et chauffage"],
         "cons": ["Ne corrige rien par lui-même", "Mesure sensible à l'emplacement", "Précision variable selon les modèles"]},
        {"id": "humidificateur", "name": "Humidificateur d'air",
         "best_for": "Un air durablement trop sec, souvent la chambre en période de chauffage",
         "watch": "Ne pas dépasser la zone conseillée ; nettoyage et changement d'eau selon la notice",
         "body": """<p>L'humidificateur diffuse de la vapeur d'eau ou une fine brume pour remonter le taux d'humidité. Santé.fr conseille de bien humidifier les pièces lorsque l'air sec, notamment avec le chauffage, fragilise la muqueuse du nez : c'est l'une des causes de saignement de nez en hiver (voir notre article <a href="/journal/saignement-de-nez-que-faire.html">saignement de nez : que faire</a>).</p>
<p>Attention à l'excès inverse : au-delà de la zone conseillée, l'humidité favorise les moisissures, que Santé.fr associe à des réactions allergiques, des irritations et une aggravation de l'asthme. Gardez un œil sur l'hygromètre, et suivez la notice du fabricant pour le nettoyage du réservoir, le changement de l'eau et l'ajout éventuel de produits (huiles essentielles notamment). {{lien:Amazon humidificateur air chambre|voir des modèles}}</p>""",
         "pros": ["Soulage la sensation d'air sec", "Utile dans une chambre surchauffée", "Nombreux formats, du petit modèle de chevet à la pièce entière"],
         "cons": ["Risque d'humidité excessive si mal réglé", "Réservoir à nettoyer régulièrement", "Ne remplace pas une température modérée dans la chambre"]},
        {"id": "deshumidificateur", "name": "Déshumidificateur",
         "best_for": "Une pièce durablement trop humide (buée, odeur de renfermé), une fois la cause recherchée",
         "watch": "Ne traite pas la cause : fuite, infiltration ou ventilation insuffisante doivent être réglées",
         "body": """<p>Électrique ou à absorbeur (sels qui captent l'eau), il retire une partie de l'humidité de l'air. Il peut dépanner dans une pièce mal ventilée, un sous-sol ou pendant le séchage du linge à l'intérieur.</p>
<p>Santé.fr insiste toutefois sur les causes : activités quotidiennes (cuisson, toilette, linge), fuites, infiltrations, remontées par le sol, ponts thermiques. Elle conseille d'aérer pendant la cuisine et après la toilette, de faire sécher le linge dehors ou fenêtre ouverte, et de faire intervenir un professionnel en cas de fuite ou d'infiltration. Les moisissures se nettoient avec masque et gants, sans les repeindre ni les gratter à sec. {{lien:Amazon deshumidificateur|voir des modèles}}</p>""",
         "pros": ["Fait baisser l'humidité d'une pièce", "Utile en complément d'une aération insuffisante", "Version à absorbeur sans électricité"],
         "cons": ["Ne règle ni fuite ni infiltration", "Bac ou recharge à vider et remplacer", "Modèles électriques encombrants et parfois bruyants"]},
        {"id": "purificateur-filtre", "name": "Purificateur d'air à filtres",
         "best_for": "Un complément, jamais un substitut à l'aération",
         "watch": "Efficacité variable en conditions réelles ; filtres à entretenir et remplacer selon la notice",
         "body": """<p>Ces appareils font passer l'air à travers des filtres qui piègent une partie des particules. Santé.fr est prudente : l'efficacité des purificateurs est <strong>variable, voire faible</strong>, et « même si l'efficacité peut être démontrée en laboratoire, elle ne l'est plus dans la pièce d'un logement ». Sans entretien, un appareil peut même dégrader la qualité de l'air.</p>
<p>Si vous en utilisez un, choisissez-le adapté à la taille de la pièce, suivez scrupuleusement la notice pour les filtres et continuez d'aérer. Pour les allergies aux acariens ou au pollen, voyez aussi notre rayon <a href="/rayon/allergies-pollen-acariens/">allergies, pollen et acariens</a> et parlez-en à votre médecin. {{lien:Amazon purificateur air chambre|voir des modèles}}</p>""",
         "pros": ["Technique de piégeage, sans réaction chimique recherchée", "Fonctionne en continu, fenêtres fermées", "Peut compléter l'aération dans une chambre"],
         "cons": ["Efficacité réelle non garantie selon Santé.fr", "Filtres à changer, appareil à entretenir", "Ne traite ni l'humidité ni la cause de la pollution"]},
        {"id": "epurateurs-chimiques", "name": "Appareils à ozone, plasma, photocatalyse ou ionisation",
         "best_for": "À éviter dans l'état actuel des connaissances",
         "watch": "Risque de former des polluants secondaires ; prudence particulière en cas d'asthme",
         "body": """<p>Ces appareils cherchent à détruire ou transformer les polluants plutôt qu'à les filtrer. Dans un avis publié le 17/10/2017, l'Anses a conclu que les données disponibles ne permettent pas de démontrer l'<strong>efficacité</strong> ni l'<strong>innocuité</strong> de l'ozonation, du plasma, de la photocatalyse et de l'ionisation en conditions réelles d'utilisation.</p>
<p>L'Anses signale qu'une dégradation incomplète des polluants peut former des composés plus nocifs que ceux de départ, que des matériaux photocatalytiques pourraient libérer des nanoparticules en vieillissant, et que l'état des personnes asthmatiques peut s'aggraver, notamment avec des appareils produisant de l'ozone. Santé.fr évoque aussi la formation de polluants secondaires. Nous ne proposons donc pas de lien vers ce type d'appareil.</p>""",
         "pros": ["Aucun avantage démontré en conditions réelles selon l'Anses"],
         "cons": ["Efficacité et innocuité non démontrées", "Polluants secondaires possibles", "Aggravation possible de l'asthme selon l'Anses"]},
    ],
    "how_to_choose": """<h3>1. Mesurez avant d'acheter</h3>
<p>Un hygromètre placé dans la pièce concernée, observé quelques jours : en dessous de 40 %, l'air est sec ; au-dessus de 60 %, il est trop humide, d'après la zone conseillée par Santé.fr.</p>
<h3>2. Aérez et réduisez les sources, gratuitement</h3>
<ul>
  <li>Aérer au moins 10 minutes deux fois par jour, fenêtre grande ouverte, et pendant la cuisine, le ménage, la toilette ou le bricolage (Santé.fr, Santé publique France).</li>
  <li>Ne jamais boucher les entrées et sorties d'air, entretenir la ventilation, faire vérifier chaque année les appareils de chauffage à combustion (Santé publique France).</li>
  <li>Éviter tabac, encens, bougies et sprays parfumés à l'intérieur, limiter les produits ménagers.</li>
</ul>
<h3>3. Ensuite seulement, l'appareil adapté</h3>
<ul>
  <li>Air sec qui persiste : humidificateur, en surveillant l'hygromètre.</li>
  <li>Air humide qui persiste, cause recherchée : déshumidificateur.</li>
  <li>Purificateur à filtres : en complément, avec un entretien rigoureux ; pas d'appareil à ozone, plasma, photocatalyse ou ionisation.</li>
</ul>
<h3>4. Quand consulter ?</h3>
<p>Consultez votre médecin si une toux, une gêne respiratoire, des crises d'asthme ou des symptômes allergiques s'installent ou s'aggravent, notamment dans un logement humide ou avec des moisissures, et si des saignements de nez se répètent. Appelez le <strong>15</strong> ou le <strong>112</strong> en cas de difficulté importante à respirer ou de malaise. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas une consultation.</p>""",
    "faq": [
        ("Quel est le bon taux d'humidité dans une maison ?", "<p>Santé.fr situe l'humidité idéale entre 40 et 60 %, dans une pièce chauffée entre 18 et 22 °C. Un hygromètre permet de la mesurer.</p>"),
        ("Un humidificateur est-il utile quand on a le nez sec ou qui saigne ?", "<p>Il peut aider si l'air est réellement trop sec : Santé.fr conseille de bien humidifier les pièces, car l'air sec fragilise la muqueuse du nez. Vérifiez avec un hygromètre pour ne pas dépasser la zone conseillée, et consultez si les saignements se répètent.</p>"),
        ("Les purificateurs d'air sont-ils efficaces ?", "<p>Selon Santé.fr, leur efficacité est variable, voire faible : démontrée en laboratoire, elle ne l'est pas toujours dans une pièce d'habitation. Ils ne remplacent pas l'aération ni la réduction des sources de pollution.</p>"),
        ("Pourquoi éviter les purificateurs à ozone, plasma ou photocatalyse ?", "<p>Dans son avis du 17/10/2017, l'Anses a conclu que leur efficacité et leur innocuité ne sont pas démontrées en conditions réelles, et qu'ils peuvent former des composés plus nocifs que les polluants de départ.</p>"),
        ("Combien de temps faut-il aérer en hiver ?", "<p>Santé.fr conseille d'aérer 10 minutes deux fois par jour, fenêtre grande ouverte, et Santé publique France au moins 10 minutes par jour, en hiver comme en été, ainsi que pendant la cuisine, le ménage et après la douche.</p>"),
    ],
    "sources": [
        ("Santé.fr : les purificateurs d'air améliorent-ils la qualité de l'air intérieur chez soi ? (mis à jour le 06/07/2026)", "https://www.sante.fr/les-purificateurs-dair-ameliorent-ils-la-qualite-de-lair-interieur-chez-soi"),
        ("Santé.fr : comment limiter l'humidité dans son logement ? (mis à jour le 06/07/2026)", "https://www.sante.fr/comment-limiter-lhumidite-dans-son-logement"),
        ("Santé publique France : comment réduire les polluants de l'air intérieur ? (mis à jour le 30/01/2024)", "https://inpes.santepubliquefrance.fr/air-et-environnements-interieurs/comment-peut-reduire-les-polluants-de-lair-interieur"),
        ("Anses : épurateurs d'air intérieur, une efficacité encore à démontrer (17/10/2017)", "https://www.anses.fr/fr/content/epurateurs-dair-interieur-une-efficacite-encore-demontrer"),
        ("Santé.fr : saignement de nez (épistaxis)", "https://www.sante.fr/saignement-de-nez-epistaxis"),
    ],
},
{
    "slug": "brosse-a-dents-manuelle-ou-electrique",
    "title": "Brosse à dents manuelle ou électrique : que choisir ?",
    "h1": "Brosse à dents manuelle ou électrique, fil ou brossettes : que choisir ?",
    "description": "Brosse à dents manuelle souple ou électrique, fil dentaire, brossettes interdentaires, hydropulseur : à quoi sert chacun, pour qui, et quand voir le dentiste.",
    "date": "2026-12-09",
    "read": 6,
    "image": "/img/og/brosse-a-dents-manuelle-ou-electrique.jpg",
    "intro": """<p>Au rayon hygiène bucco-dentaire, le choix ne se limite plus à la couleur du manche : <strong>brosse à dents manuelle</strong> à poils souples, <strong>brosse à dents électrique</strong>, fil dentaire, brossettes interdentaires, hydropulseur. Tous ces produits servent le même but, retirer la plaque dentaire pour prévenir les caries et les maladies des gencives, mais ils ne nettoient pas les mêmes zones.</p>
<p>Ce comparatif présente les grands types de produits, sans classement de marques, d'après les conseils de l'Assurance Maladie, de Santé.fr et du Vidal. Il ne remplace pas l'avis de votre chirurgien-dentiste ou de votre pharmacien, en particulier si vous avez des gencives fragiles, un appareil dentaire ou des implants.</p>""",
    "verdict": """<ul>
  <li><strong>La base, pour tout le monde</strong> : une <strong>brosse à dents à poils souples</strong> et à petite tête, manuelle ou électrique, avec un dentifrice fluoré, au moins deux fois par jour pendant deux minutes.</li>
  <li><strong>Pour être aidé dans le geste</strong> : la <strong>brosse électrique</strong>, que Santé.fr juge plus efficace sur la plaque qu'un brossage manuel ; le bon geste reste nécessaire.</li>
  <li><strong>Entre des dents serrées</strong> : le <strong>fil dentaire</strong>, une fois par jour.</li>
  <li><strong>Espaces larges, gencives fragiles, appareil orthodontique</strong> : les <strong>brossettes interdentaires</strong>, à la bonne taille.</li>
  <li><strong>En plus, jamais à la place</strong> : l'<strong>hydropulseur</strong>, à discuter avec votre dentiste.</li>
</ul>""",
    "options": [
        {"id": "manuelle", "name": "Brosse à dents manuelle à poils souples",
         "best_for": "Le brossage de tous les jours, à la maison comme en voyage",
         "watch": "Poils souples et petite tête ; à changer tous les trois mois ou dès que les poils s'évasent",
         "body": """<p>L'Assurance Maladie recommande une brosse à <strong>poils souples</strong>, qui préserve les gencives et l'émail, et une <strong>petite tête</strong> qui atteint les dents du fond. Il existe aussi des brosses à poils moyens ou durs, rappelle Santé.fr, mais ce sont les poils souples qui sont conseillés.</p>
<p>Le geste compte plus que l'outil : brosse inclinée à 45 degrés par rapport aux dents, en commençant toujours dans le même ordre, deux minutes au moins deux fois par jour, sans oublier la langue. On la remplace tous les trois mois, ou plus tôt si les poils se courbent. Une version extra-souple convient aux gencives sensibles. {{lien:Amazon brosse a dents extra souple|voir des modèles}}</p>""",
         "pros": ["Simple, sans batterie ni recharge", "Légère et facile à emporter", "Choix large de tailles et de souplesses"],
         "cons": ["L'efficacité dépend entièrement du geste", "Pas de minuteur pour tenir les deux minutes", "Ne nettoie pas bien entre les dents"]},
        {"id": "electrique", "name": "Brosse à dents électrique",
         "best_for": "Ceux qui veulent un brossage plus régulier, ou qui ont du mal avec le geste",
         "watch": "Tête de brosse souple, à changer aussi régulièrement ; ne pas frotter fort",
         "body": """<p>Les brosses électriques font tourner ou vibrer la tête à la place de la main. Selon Santé.fr, leur efficacité sur la plaque est supérieure à celle d'un brossage manuel ; le Vidal note pour les enfants qu'elles recréent un mouvement circulaire à la bonne cadence et sont assez efficaces, et conseille de demander au dentiste un modèle adapté à l'âge.</p>
<p>Il en existe à tête ronde qui oscille et tourne, et à tête allongée qui vibre (dites « soniques ») : les sources officielles consultées ne départagent pas ces technologies. Les mêmes règles s'appliquent : tête à poils souples, deux minutes au moins deux fois par jour, tête changée dès qu'elle s'use. Certains modèles ont un minuteur, pratique pour tenir la durée. Lisez la notice si vous portez un dispositif médical implanté ou un appareil dentaire. {{lien:Amazon brosse a dents electrique|voir des modèles}}</p>""",
         "pros": ["Plus efficace sur la plaque selon Santé.fr", "Minuteur sur certains modèles", "Aide les personnes qui ont du mal à faire le geste"],
         "cons": ["Têtes de rechange à racheter", "Recharge ou piles", "Plus encombrante en voyage"]},
        {"id": "fil", "name": "Fil dentaire",
         "best_for": "Nettoyer entre des dents serrées, là où la brosse ne passe pas",
         "watch": "Glisser le fil sans le faire claquer sur la gencive",
         "body": """<p>La brosse ne nettoie pas les espaces entre les dents. L'Assurance Maladie conseille de les nettoyer avec du fil dentaire : on en découpe 30 à 40 centimètres, on l'enroule autour des doigts et on nettoie les deux côtés de chaque dent, sans oublier l'arrière des dernières molaires. Santé.fr recommande de l'utiliser au moins une fois par jour.</p>
<p>Il existe du fil ciré, non ciré ou en ruban, et des porte-fil jetables plus faciles à manier. Les gencives peuvent saigner un peu au début : selon l'Assurance Maladie, le saignement s'arrête en général après quelques jours, sinon consultez votre dentiste. {{lien:Amazon fil dentaire|voir des modèles}}</p>""",
         "pros": ["Passe entre les dents les plus serrées", "Peu encombrant", "Utile en complément de toutes les brosses"],
         "cons": ["Geste à apprendre", "Moins pratique avec un appareil dentaire", "Peut blesser la gencive s'il est forcé"]},
        {"id": "brossettes", "name": "Brossettes interdentaires",
         "best_for": "Espaces entre les dents larges, gencives fragiles, appareil orthodontique",
         "watch": "Choisir la bonne taille, sans forcer ; plusieurs tailles possibles dans une même bouche",
         "body": """<p>Ce sont de petites brosses coniques ou cylindriques montées sur un manche. L'Assurance Maladie les préconise en cas d'espaces entre les dents larges, de problèmes de gencives ou de traitement orthodontique, en remplacement du fil. La taille doit permettre de passer <strong>sans forcer</strong> ; on l'humidifie et on l'introduit perpendiculairement entre les dents.</p>
<p>Une brossette se change lorsqu'elle est abîmée et au minimum tous les 15 jours, selon l'Assurance Maladie. Votre dentiste ou votre pharmacien peut vous aider à trouver les tailles qui conviennent. {{lien:Amazon brossettes interdentaires|voir des modèles}}</p>""",
         "pros": ["Remplacent le fil quand les espaces sont larges", "Adaptées aux appareils et aux espaces larges", "Plusieurs tailles disponibles"],
         "cons": ["Taille à bien choisir", "Ne passent pas entre des dents très serrées", "À renouveler souvent"]},
        {"id": "hydropulseur", "name": "Hydropulseur (jet dentaire)",
         "best_for": "Un complément, par exemple avec un appareil dentaire, sur avis du dentiste",
         "watch": "Ne remplace ni la brosse ni le nettoyage entre les dents",
         "body": """<p>L'hydropulseur envoie un jet d'eau entre les dents et le long des gencives. Les conseils de l'Assurance Maladie consultés pour ce guide reposent sur la brosse et sur le fil ou les brossettes, et ne citent pas l'hydropulseur : considérez-le comme un appareil en plus, pas comme un substitut.</p>
<p>Si vous portez un appareil orthodontique, des implants ou avez une maladie des gencives, demandez à votre chirurgien-dentiste s'il est utile dans votre cas et comment l'utiliser. Suivez la notice pour le réglage de la pression et l'entretien du réservoir. {{lien:Amazon hydropulseur|voir des modèles}}</p>""",
         "pros": ["Jet d'eau, sans geste fin à maîtriser", "Peut compléter l'hygiène sur avis du dentiste"],
         "cons": ["Pas un substitut au brossage ni au fil", "Encombrant, prise ou batterie nécessaire", "Réservoir à nettoyer"]},
    ],
    "how_to_choose": """<h3>1. Commencez par la brosse</h3>
<p>Manuelle ou électrique, les règles sont les mêmes : poils souples, petite tête, deux minutes au moins deux fois par jour avec un dentifrice fluoré, et une brosse ou une tête changée tous les trois mois. Si vous avez du mal à tenir la durée ou à atteindre toutes les faces, une brosse électrique peut aider.</p>
<h3>2. Ajoutez le nettoyage entre les dents</h3>
<ul>
  <li>Dents serrées : fil dentaire, une fois par jour.</li>
  <li>Espaces plus larges, gencives fragiles, bagues : brossettes interdentaires, à la bonne taille.</li>
  <li>Hydropulseur : seulement en complément, sur avis du dentiste.</li>
</ul>
<h3>3. Pour les enfants</h3>
<p>L'Assurance Maladie conseille de nettoyer les dents dès leur apparition, vers 6 mois ; entre 0 et 3 ans le brossage est fait par un adulte, entre 3 et 6 ans il est fait ou aidé par un adulte selon les capacités de l'enfant. Choisissez une brosse à petite tête adaptée à l'âge, et demandez au dentiste avant de passer à l'électrique.</p>
<p>Ces produits figurent aussi dans notre rayon <a href="/rayon/aphtes-gencives-dents/">aphtes, gencives et dents</a>. Pour vos autres achats de trousse, voyez notre guide <a href="/guides/quel-pansement-choisir.html">quel pansement choisir</a>.</p>
<h3>4. Quand consulter ?</h3>
<p>L'Assurance Maladie conseille un examen chez le chirurgien-dentiste <strong>au moins une fois par an</strong>. Consultez-le dans les jours qui viennent en cas de dent sensible au chaud et au froid ou douloureuse à la pression, ou si vos gencives saignent encore après quelques jours de bon brossage ; dans la journée en cas de douleur insupportable ou de dent cassée, déplacée ou tombée après un choc.</p>
<p>Appelez le <strong>15</strong> ou le <strong>112</strong> en cas de difficulté à avaler ou à respirer, de visage ou de cou très enflé d'un côté, ou de choc violent à la tête avec perte de connaissance ou vomissements, comme l'indique l'Assurance Maladie. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas une consultation.</p>""",
    "faq": [
        ("Brosse à dents électrique ou manuelle : laquelle est la meilleure ?", "<p>Selon Santé.fr, la brosse électrique est plus efficace sur la plaque qu'un brossage manuel. Une brosse manuelle souple bien utilisée, deux minutes au moins deux fois par jour, reste une bonne solution : l'important est le geste et la régularité.</p>"),
        ("Quand faut-il changer de brosse à dents ?", "<p>Tous les trois mois, ou plus tôt si les poils s'évasent ou se courbent, selon l'Assurance Maladie. Pour une brosse électrique, la même règle s'applique à la tête de brosse.</p>"),
        ("Poils souples, moyens ou durs ?", "<p>Souples. L'Assurance Maladie recommande une brosse à poils souples, qui préserve les gencives et l'émail des dents.</p>"),
        ("Fil dentaire ou brossettes interdentaires ?", "<p>Le fil convient aux dents serrées. L'Assurance Maladie préconise les brossettes en cas d'espaces larges, de problèmes de gencives ou d'appareil orthodontique. Votre dentiste peut vous dire lequel convient à votre bouche.</p>"),
        ("Mes gencives saignent quand je me brosse les dents, que faire ?", "<p>Continuez un brossage doux avec une brosse souple et nettoyez entre les dents : selon l'Assurance Maladie, le saignement s'arrête en général après quelques jours. S'il persiste, consultez votre dentiste.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : comment bien se brosser les dents ?", "https://www.ameli.fr/assure/sante/bons-gestes/quotidien/brosser-dents"),
        ("Assurance Maladie : prévenir la maladie des gencives", "https://www.ameli.fr/assure/sante/themes/maladie-gencives/prevention"),
        ("Assurance Maladie : mal de dent et douleurs de la bouche, que faire et quand consulter ?", "https://www.ameli.fr/assure/sante/themes/douleurs-dentaires-bouche/bons-reflexes-quand-consulter"),
        ("Santé.fr : une bonne hygiène dentaire", "https://www.sante.fr/node/1248371"),
        ("Vidal : l'hygiène dentaire des enfants", "https://www.vidal.fr/sante/enfants/suivi-medical/proteger-dents/hygiene-dentaire.html"),
    ],
},
{
    "slug": "eau-de-mer-serum-physiologique-lavage-nasal",
    "title": "Eau de mer, sérum physiologique ou lavage nasal ?",
    "h1": "Eau de mer, sérum physiologique ou lavage nasal : que choisir pour le nez ?",
    "description": "Sérum physiologique en dosettes, spray d'eau de mer isotonique ou hypertonique, kit de lavage nasal : différences, usages, précautions et quand consulter.",
    "date": "2026-12-06",
    "read": 6,
    "image": "/img/og/eau-de-mer-serum-physiologique-lavage-nasal.jpg",
    "intro": """<p>Rhume, nez bouché, saison des virus : laver son nez fait partie des premiers gestes conseillés. L'ANSM recommande d'humidifier l'intérieur du nez avec des solutions de lavage, comme le <strong>sérum physiologique</strong> ou les <strong>sprays d'eau de mer ou d'eau thermale</strong>, et le Vidal cite aussi les <strong>kits d'irrigation nasale</strong>. Au rayon, ces produits se ressemblent mais ne s'utilisent pas tout à fait de la même façon.</p>
<p>Ce comparatif présente les grands types de solutions, sans classement de marques. Ce ne sont en général pas des médicaments : ces produits sont le plus souvent vendus comme dispositifs médicaux (la mention figure sur l'emballage). Il ne remplace pas l'avis de votre médecin ou de votre pharmacien, et pour un tout-petit, voyez plutôt notre article <a href="/journal/laver-le-nez-de-bebe.html">laver le nez de bébé, pas à pas</a>. Pour les autres gestes contre le rhume, lisez <a href="/journal/rhume-que-faire.html">rhume : que faire pour se soulager</a>.</p>""",
    "verdict": """<ul>
  <li><strong>Pour toute la famille, en dépannage et en voyage</strong> : le <strong>sérum physiologique en dosettes</strong>, à usage unique et hygiénique.</li>
  <li><strong>Pour l'hygiène du nez au quotidien chez l'adulte et l'enfant</strong> : le <strong>spray d'eau de mer isotonique</strong>, en choisissant une version adaptée à l'âge.</li>
  <li><strong>Pour un nez encombré pendant un rhume</strong> : le <strong>spray d'eau de mer hypertonique</strong>, en vérifiant l'âge minimal et la composition sur la notice.</li>
  <li><strong>Pour un lavage abondant, sur conseil d'un médecin</strong> (sinusite, rhinite chronique) : le <strong>kit de lavage nasal à grand volume</strong>.</li>
  <li>Quel que soit le produit : un flacon ou un kit par personne, un embout nettoyé après chaque usage, et un avis médical si le nez reste bouché plus d'une dizaine de jours.</li>
</ul>""",
    "options": [
        {"id": "serum", "name": "Sérum physiologique en dosettes",
         "best_for": "Un lavage simple et hygiénique, pour toute la famille",
         "watch": "Dosette à usage unique : la jeter après usage, ne pas la garder ouverte",
         "body": """<p>Le sérum physiologique est une solution salée à la même concentration que les liquides du corps (chlorure de sodium à 0,9 %). Vendu en <strong>dosettes à usage unique</strong>, il sert à laver le nez, mais aussi à rincer les yeux ou nettoyer une petite plaie selon les produits. Le Vidal recommande ce conditionnement en dosettes pour le lavage du nez pendant un rhume.</p>
<p>C'est la solution de référence chez le bébé, avec le geste décrit par l'Assurance Maladie. Chez l'adulte, une dosette contient un petit volume : elle humidifie et fluidifie, sans « rincer » en profondeur. Une dosette ouverte se jette, même si elle n'est pas vide. {{lien:Amazon serum physiologique|voir des modèles}}</p>""",
         "pros": ["Usage unique, donc hygiénique", "Convient à tous les âges, y compris les nourrissons", "Pratique à emporter"],
         "cons": ["Petit volume, lavage peu abondant chez l'adulte", "Beaucoup d'emballages jetables", "Geste un peu moins pratique qu'un spray"]},
        {"id": "isotonique", "name": "Spray d'eau de mer isotonique",
         "best_for": "L'hygiène du nez au quotidien, pendant et en dehors des rhumes",
         "watch": "Choisir la version adaptée à l'âge : le jet adulte est trop fort pour un nourrisson",
         "body": """<p>Ces sprays contiennent de l'<strong>eau de mer</strong> ramenée à la même concentration en sel que le corps (isotonique). Sur la fiche Vidal d'une gamme de ce type, ils sont classés dispositifs médicaux et présentés pour le lavage et l'hygiène du nez, avec un effet fluidifiant sur le mucus.</p>
<p>La même fiche distingue plusieurs versions selon l'âge : une diffusion douce pour les bébés, un spray à partir de 2 ans, un jet plus puissant pour les plus grands, car la pression d'un jet adulte est jugée trop forte pour un nourrisson. Elle conseille de laver l'embout à l'eau chaude après chaque utilisation puis de bien le sécher, et de consulter si les symptômes persistent au-delà de 10 jours chez l'adulte. {{lien:Amazon spray eau de mer|voir des modèles}}</p>""",
         "pros": ["Spray pratique, utilisable plusieurs fois par jour selon la notice", "Versions bébé, enfant et adulte", "Flacon qui dure plus qu'une dosette"],
         "cons": ["Embout à nettoyer après chaque usage", "Un flacon par personne pour éviter de partager les microbes", "Jet parfois inconfortable au début"]},
        {"id": "hypertonique", "name": "Spray d'eau de mer hypertonique",
         "best_for": "Un nez encombré pendant un rhume",
         "watch": "Âge minimal, picotements possibles, composition (huiles essentielles, menthol) à vérifier",
         "body": """<p>Plus concentrée en sel que le corps, l'eau de mer <strong>hypertonique</strong> est présentée par les fabricants comme décongestionnant la muqueuse du nez par effet osmotique. D'après la fiche Vidal d'un spray de ce type, il s'agit d'un dispositif médical réservé aux adultes et aux enfants à partir de 2 ans ; un léger picotement est possible à la première application si la muqueuse est très irritée.</p>
<p>Certaines formules ajoutent des huiles essentielles, du menthol ou de l'alcool : la notice indique alors des contre-indications propres (par exemple grossesse, allaitement ou asthme pour l'une d'elles). Lisez-la attentivement et demandez conseil à votre pharmacien en cas de doute. Ce n'est pas un vasoconstricteur, et il ne remplace pas une consultation si le nez reste bouché. {{lien:Amazon spray eau de mer hypertonique|voir des modèles}}</p>""",
         "pros": ["Pensé pour le nez bouché", "Pas un médicament vasoconstricteur", "Format spray facile à utiliser"],
         "cons": ["Pas avant l'âge indiqué sur la notice", "Picotements possibles", "Formules avec additifs à éviter chez certaines personnes"]},
        {"id": "irrigation", "name": "Kit de lavage nasal à grand volume (irrigation)",
         "best_for": "Rincer abondamment les fosses nasales, souvent sur conseil d'un médecin",
         "watch": "Utiliser uniquement les sachets de sels prévus ; respecter les contre-indications de la notice",
         "body": """<p>Le kit comprend un flacon souple et des <strong>sachets de sels</strong> à dissoudre : on fait passer un grand volume de solution d'une narine à l'autre. Sur la fiche Vidal d'un kit de ce type (dispositif médical de classe I), il est indiqué notamment pour les rhinites et sinusites aiguës ou chroniques et les soins après une chirurgie du nez, pour les adultes et les enfants de plus de 4 ans.</p>
<p>La fiche fixe des règles précises : ne pas utiliser d'eau de source ou minérale sans sachet, ne pas remplacer les sachets par une préparation maison, un dispositif par personne. Elle le contre-indique notamment en cas de nez totalement bouché, de forte hémorragie nasale, d'otite ou de troubles de l'équilibre. Suivez la notice pour l'eau à utiliser et le nettoyage, et demandez d'abord l'avis de votre médecin ou de votre pharmacien. {{lien:Amazon kit lavage nasal|voir des modèles}}</p>""",
         "pros": ["Lavage abondant", "Sachets dosés, sans calcul", "Flacon réutilisable"],
         "cons": ["Geste à apprendre, un peu salissant", "Contre-indications à connaître", "Pas pour les jeunes enfants"]},
    ],
    "how_to_choose": """<h3>1. Partez de l'âge de la personne</h3>
<p>Pour un nourrisson, le sérum physiologique en dosettes reste la référence, avec le geste montré par le médecin ou le pharmacien. Les sprays et kits portent un âge minimal sur la notice : à respecter.</p>
<h3>2. Puis de l'usage</h3>
<ul>
  <li>Hygiène du nez au quotidien : spray isotonique ou dosettes.</li>
  <li>Nez encombré pendant un rhume : spray isotonique ou hypertonique.</li>
  <li>Sinusite, rhinite qui dure, après une opération : kit d'irrigation, sur conseil médical.</li>
</ul>
<h3>3. Les bons réflexes d'hygiène</h3>
<ul>
  <li>Un flacon ou un kit par personne, jamais partagé.</li>
  <li>Embout lavé et séché après chaque usage, dosette ouverte jetée.</li>
  <li>Se moucher dans un mouchoir à usage unique et se laver les mains après.</li>
</ul>
<p>Ces produits figurent aussi dans notre rayon <a href="/rayon/nez-bouche-rhume/">nez bouché et rhume</a>.</p>
<h3>4. Quand consulter ?</h3>
<p>Appelez le <strong>15</strong> ou le <strong>112</strong> en cas de difficulté importante à respirer, de malaise, ou si un bébé respire mal ou refuse de boire. Consultez un médecin dans la journée en cas de forte fièvre, de douleur d'oreille, de violents maux de tête ou de gêne respiratoire, et dans les jours qui viennent si le rhume ne passe pas après une dizaine de jours ou si les sécrétions sont régulièrement teintées de sang, comme l'indique le Vidal. Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas une consultation.</p>""",
    "faq": [
        ("Quelle différence entre sérum physiologique et eau de mer ?", "<p>Le sérum physiologique est une solution de chlorure de sodium à 0,9 %, souvent en dosettes. Les sprays d'eau de mer utilisent de l'eau de mer, isotonique ou hypertonique. Les deux servent à laver le nez ; l'ANSM cite l'un et l'autre parmi les solutions de lavage en cas de rhume.</p>"),
        ("Isotonique ou hypertonique : lequel choisir ?", "<p>L'isotonique convient à l'hygiène quotidienne. L'hypertonique est proposé pour le nez bouché, avec un âge minimal et parfois des picotements. Le Vidal ne tranche pas entre les deux : demandez conseil à votre pharmacien selon votre situation.</p>"),
        ("Un spray d'eau de mer est-il un médicament ?", "<p>En général non : les sprays d'eau de mer et les kits de lavage nasal présentés dans ce guide sont des dispositifs médicaux, ce que précise l'emballage. Ils ne contiennent pas de vasoconstricteur, ces médicaments contre le nez bouché que l'ANSM déconseille en cas de rhume.</p>"),
        ("Peut-on préparer soi-même sa solution de lavage de nez ?", "<p>Mieux vaut éviter. La fiche Vidal d'un kit d'irrigation demande de ne pas remplacer les sachets par des préparations maison et de ne pas utiliser d'eau de source ou minérale seule. Utilisez les produits prévus et suivez leur notice.</p>"),
        ("Combien de temps peut-on laver son nez ?", "<p>Suivez la notice du produit. Si le nez reste bouché ou si les symptômes persistent au-delà d'une dizaine de jours chez l'adulte, consultez un médecin.</p>"),
    ],
    "sources": [
        ("ANSM : vous avez un rhume, que faire ? (document d'information patients)", "https://ansm.sante.fr/uploads/2021/09/13/information-pour-les-patients-vous-avez-un-rhume-que-faire-2.pdf"),
        ("Vidal : comment soigner un rhume ?", "https://www.vidal.fr/maladies/nez-gorge-oreilles/rhume-rhinite/traitements.html"),
        ("Vidal : comment réagir en cas de rhume ?", "https://www.vidal.fr/maladies/nez-gorge-oreilles/rhume-rhinite/que-faire.html"),
        ("Vidal parapharmacie : fiche d'une gamme de solutions nasales à l'eau de mer", "https://www.vidal.fr/parapharmacie/physiomer-sol-nasal-adulte-enfant-49426.html"),
        ("Vidal parapharmacie : fiche d'un kit d'irrigation nasale", "https://www.vidal.fr/parapharmacie/respimer-netiflow-kit-d-irrigation-nasale-122571.html"),
    ],
},
{
    "slug": "quel-mouche-bebe-choisir",
    "title": "Quel mouche-bébé choisir ? Buccal, poire ou électrique",
    "h1": "Quel mouche-bébé choisir : buccal, poire ou électrique ?",
    "description": "Quel mouche-bébé choisir : buccal avec filtre, poire, électrique, ou simple lavage de nez au sérum ? Usages, limites, entretien et quand consulter.",
    "date": "2026-12-04",
    "read": 6,
    "image": "/img/og/quel-mouche-bebe-choisir.jpg",
    "intro": """<p>Rhume, rhinopharyngite, bronchiolite : en hiver, le nez des tout-petits se bouche souvent, et un bébé qui ne sait pas se moucher dort et boit moins bien. Au rayon puériculture, on trouve plusieurs <strong>mouche-bébés</strong> : à aspiration buccale avec filtre, en forme de poire, électriques. Lequel choisir, et en a-t-on vraiment besoin ?</p>
<p>Un point d'abord, rappelé par l'Assurance Maladie : le mouche-bébé est <strong>moins efficace que le lavage de nez</strong>, car il débouche moins bien le nez. Le geste de référence reste le lavage au sérum physiologique, détaillé dans notre article <a href="/journal/laver-le-nez-de-bebe.html">laver le nez de bébé, pas à pas</a>. Le mouche-bébé vient en complément, pour retirer les sécrétions une fois fluidifiées. Ce comparatif présente les types de produits, sans classement de marques, et ne remplace pas l'avis de votre médecin, de votre pédiatre ou de votre pharmacien.</p>""",
    "verdict": """<ul>
  <li><strong>Le geste de base, pour tous les bébés</strong> : le <strong>lavage de nez</strong> avec des dosettes de sérum physiologique, plusieurs fois par jour selon l'avis du médecin.</li>
  <li><strong>Pour compléter le lavage, à petit budget et en contrôlant la force</strong> : le <strong>mouche-bébé à aspiration buccale</strong> avec filtre jetable.</li>
  <li><strong>Pour un dépannage simple, sans filtre ni pile</strong> : la <strong>poire nasale</strong>, à condition de pouvoir bien la nettoyer.</li>
  <li><strong>Pour ne pas aspirer soi-même</strong> : le <strong>mouche-bébé électrique</strong>, à piles ou à batterie.</li>
  <li>Quel que soit le modèle : un usage ponctuel, en douceur, à l'entrée des narines, et un nettoyage après chaque utilisation.</li>
</ul>""",
    "options": [
        {"id": "lavage", "name": "Lavage de nez au sérum physiologique (dosettes)",
         "best_for": "Le geste de référence pour déboucher le nez de bébé",
         "watch": "Apprendre le bon geste auprès du médecin, du pédiatre ou du kinésithérapeute",
         "body": """<p>Ce n'est pas un mouche-bébé, mais c'est par là qu'il faut commencer. La fiche conseils aux parents de la Haute Autorité de santé (HAS) sur la bronchiolite décrit le geste : bébé allongé sur le dos ou sur le côté, tête maintenue sur le côté, on vide une dosette dans la narine du haut, le sérum ressort par l'autre narine avec les sécrétions, puis on recommence de l'autre côté avec une nouvelle dosette. L'Assurance Maladie conseille de demander au médecin, au pédiatre ou au kinésithérapeute comment procéder.</p>
<p>Les dosettes à usage unique de sérum physiologique s'achètent en pharmacie et en grande surface ; lisez la notice et demandez conseil au pharmacien sur le produit adapté à l'âge de votre enfant. {{lien:Amazon serum physiologique|voir des modèles}}</p>""",
         "pros": ["Geste recommandé par l'Assurance Maladie et la HAS", "Fluidifie et évacue les sécrétions", "Dosettes à usage unique, hygiéniques"],
         "cons": ["Geste à apprendre, parfois mal accepté par bébé", "Dosettes jetables : déchets", "Ne retire pas toujours tout à l'entrée des narines"]},
        {"id": "buccal", "name": "Mouche-bébé à aspiration buccale avec filtre",
         "best_for": "Compléter le lavage en dosant soi-même la force d'aspiration",
         "watch": "Changer le filtre à chaque utilisation ; petites pièces à garder hors de portée",
         "body": """<p>C'est le modèle le plus répandu : un embout souple se place à l'entrée de la narine de bébé, et l'adulte aspire doucement par un embout buccal relié par un tuyau. Un <strong>filtre jetable</strong>, logé dans l'appareil, retient les sécrétions. Sur la fiche Vidal d'un modèle de ce type, il est classé dispositif médical de classe I.</p>
<p>D'après cette fiche, on change le filtre à chaque utilisation, on rince l'appareil à l'eau chaude et on le sèche soigneusement avant le premier usage et après chaque utilisation. Elle signale aussi un risque d'étouffement lié aux petites pièces et conseille un avis médical en cas de malformation ou de lésion du nez, ou d'opération récente. Comme tout mouche-bébé, il peut irriter s'il est utilisé trop souvent. {{lien:Amazon mouche bebe|voir des modèles}}</p>""",
         "pros": ["Force d'aspiration contrôlée par l'adulte", "Simple, sans pile", "Filtre jetable entre l'enfant et l'adulte"],
         "cons": ["Achat régulier de filtres", "Moins efficace que le lavage de nez", "Pièces à rincer et sécher après chaque usage"]},
        {"id": "poire", "name": "Poire nasale (aspiration par pression)",
         "best_for": "Dépannage simple : on presse la poire, puis on relâche pour aspirer",
         "watch": "Nettoyage de l'intérieur : choisir un modèle qui s'ouvre ou se rince facilement",
         "body": """<p>La poire est une petite ampoule souple terminée par un embout. On la presse avant de placer l'embout à l'entrée de la narine, puis on relâche doucement : l'aspiration se fait sans souffler et sans pile. C'est l'accessoire le plus basique.</p>
<p>Sa limite tient à l'hygiène : les sécrétions entrent dans la poire, et l'intérieur se rince et se sèche moins facilement qu'un modèle démontable. Privilégiez un modèle que la notice permet d'ouvrir ou de nettoyer à fond, suivez les consignes d'entretien du fabricant et remplacez-la si elle se décolore ou se fissure. Comme pour les autres modèles, l'embout reste à l'entrée de la narine. {{lien:Amazon poire nasale bebe|voir des modèles}}</p>""",
         "pros": ["Aucun filtre ni pile à racheter", "Petit format, facile à emporter", "Utilisable d'une seule main"],
         "cons": ["Intérieur difficile à nettoyer et sécher sur certains modèles", "Force d'aspiration peu réglable", "Moins efficace que le lavage de nez"]},
        {"id": "electrique", "name": "Mouche-bébé électrique ou électronique",
         "best_for": "Parents qui ne veulent pas aspirer eux-mêmes",
         "watch": "Lire la notice : niveaux d'aspiration, âge minimal, embouts adaptés, nettoyage",
         "body": """<p>Fonctionnant à piles ou sur batterie selon les modèles, il aspire seul quand on appuie sur le bouton. Plusieurs références figurent dans la base parapharmacie du Vidal. Certains proposent plusieurs niveaux d'aspiration ou des embouts de tailles différentes : la notice indique comment les utiliser et à partir de quel âge.</p>
<p>Commencez au niveau le plus doux, gardez l'embout à l'entrée de la narine et arrêtez si bébé se débat. Démontez et nettoyez les pièces en contact avec les sécrétions après chaque usage, comme l'indique le fabricant, et ne laissez pas l'appareil ni ses embouts à portée de l'enfant. Il ne dispense pas du lavage de nez. {{lien:Amazon mouche bebe electrique|voir des modèles}} {{lien:Momcozy mouche-bébé électrique|voir ceux de Momcozy}}</p>""",
         "pros": ["Pas besoin d'aspirer soi-même", "Aspiration régulière, souvent réglable", "Embouts de rechange sur certains modèles"],
         "cons": ["Piles ou recharge nécessaires", "Bruit qui peut surprendre bébé", "Plus de pièces à démonter et nettoyer"]},
    ],
    "how_to_choose": """<h3>1. D'abord le lavage, ensuite le mouche-bébé</h3>
<p>L'Assurance Maladie présente le mouche-bébé comme moins efficace que le lavage de nez. L'ordre logique : lavage au sérum physiologique pour fluidifier, puis, si des sécrétions restent à l'entrée des narines, un passage de mouche-bébé. Pas besoin d'en avoir plusieurs.</p>
<h3>2. Critères de choix</h3>
<ul>
  <li><strong>Hygiène</strong> : un modèle démontable, avec filtre jetable ou pièces lavables, est plus simple à garder propre.</li>
  <li><strong>Contrôle de la force</strong> : l'aspiration buccale et les modèles électriques à plusieurs niveaux permettent d'aller en douceur.</li>
  <li><strong>Notice en français</strong>, mention de dispositif médical et âge d'utilisation indiqués clairement.</li>
  <li><strong>Consommables</strong> : filtres ou embouts de rechange disponibles, piles ou câble de recharge.</li>
</ul>
<h3>3. Les règles communes</h3>
<ul>
  <li>Se laver les mains avant et après.</li>
  <li>Un usage ponctuel : utilisé trop souvent, le mouche-bébé peut irriter le nez.</li>
  <li>Toujours à l'entrée de la narine, sans forcer.</li>
  <li>Nettoyer et sécher après chaque utilisation, ranger hors de portée des enfants.</li>
  <li>Pièce de la maison à environ 19 °C et personne qui fume à côté de bébé, comme le rappelle la HAS.</li>
</ul>
<p>Ces produits figurent aussi dans notre rayon <a href="/rayon/nez-bouche-rhume/">nez bouché et rhume</a>.</p>
<h3>4. Quand consulter ?</h3>
<p>Appelez le <strong>15</strong> (ou le <strong>112</strong>) si votre bébé fait un malaise ou des pauses respiratoires, devient bleu autour de la bouche, ne réagit plus, est très fatigué ou dort tout le temps, respire lentement en restant très gêné, ou refuse de boire ses biberons ou le sein : ce sont les signes d'alerte listés par la HAS.</p>
<p>Reconsultez votre médecin si, malgré le lavage de nez, il est fatigué, moins réactif ou très agité, respire plus vite, creuse son thorax pour respirer ou boit moins bien sur plusieurs repas de suite. En cas de fièvre chez un bébé de moins de 3 mois, appelez aussi le 15 (voir notre guide <a href="/guides/quel-thermometre-choisir.html">quel thermomètre choisir</a>). Pour une question rapide, vous pouvez <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>, une IA qui ne remplace pas une consultation.</p>""",
    "faq": [
        ("Le mouche-bébé est-il utile ?", "<p>Il peut retirer des sécrétions à l'entrée des narines, mais l'Assurance Maladie le juge moins efficace que le lavage de nez, qui reste le geste de référence. Utilisez-le en complément, après le lavage.</p>"),
        ("Mouche-bébé buccal : risque-t-on d'attraper le rhume de bébé ?", "<p>Les modèles à aspiration buccale comportent un filtre jetable qui retient les sécrétions. Changez-le à chaque utilisation, comme l'indique la notice, et lavez-vous les mains avant et après.</p>"),
        ("Combien de fois par jour utiliser un mouche-bébé ?", "<p>Le moins possible : utilisé trop souvent, il peut irriter le nez. Le rythme des soins de nez dépend de l'état de votre bébé ; demandez conseil à votre médecin, à votre pédiatre ou à votre pharmacien.</p>"),
        ("Comment nettoyer un mouche-bébé ?", "<p>Suivez la notice du fabricant. Pour un modèle buccal, la fiche Vidal d'un produit de ce type indique de rincer à l'eau chaude et de sécher soigneusement après chaque usage, et de jeter le filtre usagé.</p>"),
        ("À partir de quand faut-il s'inquiéter d'un nez bouché chez bébé ?", "<p>Si bébé boit moins bien sur plusieurs repas, respire plus vite ou creuse son thorax, reconsultez. Appelez le 15 ou le 112 en cas de pauses respiratoires, de lèvres bleues, de malaise ou s'il ne réagit plus.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : comment pratiquer un lavage de nez chez un enfant ?", "https://www.ameli.fr/assure/sante/bons-gestes/soins/pratiquer-lavage-nez-enfant"),
        ("HAS : 1er épisode de bronchiolite aiguë, conseils aux parents (fiche outil)", "https://www.has-sante.fr/upload/docs/application/pdf/2019-11/hascnpp_bronchiolite_fiche_outil_conseils_surveillance_parents_2019.pdf"),
        ("Vidal parapharmacie : fiche d'un mouche-bébé à aspiration buccale avec filtres", "https://www.vidal.fr/parapharmacie/respimer-mouche-bebe-5-filtres-225171.html"),
    ],
},
{
    "slug": "bouillotte-coussin-chauffant-poche-chaud-froid",
    "title": "Bouillotte, coussin chauffant ou poche chaud-froid ?",
    "h1": "Bouillotte, coussin chauffant ou poche chaud-froid : que choisir ?",
    "description": "Bouillotte ou coussin chauffant ? Eau chaude, graines, gel chaud-froid, électrique ou patch : usages, précautions contre les brûlures et quand consulter.",
    "date": "2026-12-02",
    "read": 7,
    "image": "/img/og/bouillotte-coussin-chauffant-poche-chaud-froid.jpg",
    "intro": """<p>Dos raide, nuque tendue, ventre douloureux pendant les règles, pieds glacés le soir, ou au contraire une bosse après un choc : <strong>bouillotte ou coussin chauffant</strong>, poche chaud-froid, coussin électrique, patch chauffant… Ces accessoires ne remplissent pas tous le même rôle. Le Vidal cite la chaleur (bains, sachets chauffants) pour détendre des muscles du dos raidis, et l'ANSM mentionne la bouillotte pour les douleurs de règles légères à modérées. Le froid, lui, se réserve plutôt aux coups et aux entorses, selon le Vidal et Santé.fr.</p>
<p>Ce comparatif présente les types de produits, leurs usages et leurs limites. Point commun à tous : la <strong>brûlure</strong> est le principal risque. La DGCCRF (répression des fraudes) a relevé lors de ses contrôles des bouillottes dangereuses et de nombreux incidents avec les modèles à chauffer au micro-ondes. Lisez toujours la notice du fabricant.</p>""",
    "verdict": """<ul>
  <li><strong>Pour se réchauffer le lit ou le ventre, sans électricité</strong> : la <strong>bouillotte à eau</strong> classique, en bon état et avec sa housse.</li>
  <li><strong>Pour une chaleur douce qui épouse la nuque ou les épaules</strong> : le <strong>coussin à graines</strong> (bouillotte sèche), en respectant strictement le temps et la puissance de chauffe.</li>
  <li><strong>Pour avoir du chaud et du froid avec un seul produit</strong> : la <strong>poche chaud-froid en gel</strong>, utile dans la trousse familiale pour les bosses et les petits chocs.</li>
  <li><strong>Pour une chaleur réglable et longue à la maison</strong> : le <strong>coussin chauffant électrique</strong>, avec arrêt automatique.</li>
  <li><strong>Pour bouger avec une chaleur discrète</strong> : le <strong>patch chauffant</strong> autoadhésif, en suivant la durée maximale indiquée.</li>
  <li>Enfants, personnes âgées, diabétiques ou ayant une sensibilité diminuée : prudence renforcée, jamais de source chaude ou froide laissée sans surveillance.</li>
</ul>""",
    "options": [
        {"id": "bouillotte-eau", "name": "Bouillotte à eau (caoutchouc ou PVC)",
         "best_for": "Réchauffer le lit, les pieds ou le ventre ; chaleur sans électricité",
         "watch": "Risque de brûlure si l'enveloppe se déchire ou si le bouchon fuit",
         "body": """<p>C'est la bouillotte traditionnelle : une poche souple qu'on remplit d'eau chaude du robinet ou de la bouilloire, selon les consignes de la notice. Elle garde la chaleur un bon moment et ne demande ni prise ni micro-ondes. L'ANSM cite l'application d'un objet chaud comme une bouillotte parmi les solutions envisageables pour des douleurs de règles légères à modérées.</p>
<p>Lors de ses contrôles, la DGCCRF a relevé un <strong>réel risque de brûlure</strong> avec ce type de produit, lié à des enveloppes qui se déchirent ou à des soudures trop faibles. Respectez la température d'eau et le niveau de remplissage indiqués par le fabricant, vérifiez l'absence de fuite et l'état du caoutchouc avant chaque usage, et remplacez une bouillotte craquelée ou ancienne. Utilisez-la dans sa housse, jamais directement sur la peau. {{lien:Amazon bouillotte housse|voir des modèles}}</p>""",
         "pros": ["Sans électricité ni micro-ondes", "Chaleur qui dure un moment", "Simple et facile à ranger"],
         "cons": ["Risque de brûlure en cas de déchirure ou de fuite", "Caoutchouc qui vieillit : à surveiller et à remplacer", "Peu adaptée aux zones courbes comme la nuque"]},
        {"id": "graines", "name": "Coussin à graines ou bouillotte sèche (micro-ondes)",
         "best_for": "Nuque, épaules, bas du dos : chaleur douce qui épouse la forme du corps",
         "watch": "Surchauffe possible : respecter le temps et la puissance de chauffe de la notice",
         "body": """<p>Garni de graines (blé, épeautre, noyaux de cerise, lin…) ou de billes de silicone, ce coussin se chauffe au micro-ondes ou au four selon les modèles. Il se moule bien sur la nuque et les épaules, ce qui en fait un choix pratique pour un dos raidi : le Vidal indique que la chaleur aide à détendre une musculature raidie et endolorie.</p>
<p>La DGCCRF signale de <strong>nombreux incidents de brûlure</strong> avec les bouillottes micro-ondables, et des notices qui manquaient d'informations sur le temps de chauffe, la puissance et la conduite à tenir en cas de surchauffe. Choisissez un modèle avec une notice complète en français, suivez-la à la lettre, ne réchauffez pas plusieurs fois de suite sans laisser refroidir, et testez la chaleur sur l'avant-bras avant de l'appliquer. Certains modèles peuvent aussi se placer au congélateur : vérifiez-le sur la notice. {{lien:Amazon coussin chauffant graines|voir des modèles}}</p>""",
         "pros": ["Épouse la nuque et les épaules", "Sans eau, donc sans risque de fuite", "Chaleur douce, souvent une housse lavable"],
         "cons": ["Risque de surchauffe et de brûlure au micro-ondes", "Garde la chaleur moins longtemps qu'une bouillotte à eau", "Garnissage qui peut vieillir ou sentir le brûlé"]},
        {"id": "gel-chaud-froid", "name": "Poche chaud-froid en gel réutilisable",
         "best_for": "Froid après un coup ou une petite entorse, chaud sur un muscle tendu",
         "watch": "Ne jamais appliquer le froid ou le chaud directement sur la peau",
         "body": """<p>Cette poche contient un gel qui se place au congélateur ou au réfrigérateur pour le froid, ou se réchauffe (bain d'eau chaude ou micro-ondes, selon la notice) pour le chaud. C'est l'accessoire polyvalent de la trousse familiale. Le Vidal indique qu'on peut appliquer de la glace sur un hématome, et Santé.fr rappelle la règle « GREC » en cas d'entorse : Glace, Repos, Élévation du membre, Compression.</p>
<p>Le froid aussi peut abîmer la peau : enveloppez toujours la poche dans un linge fin ou une housse, appliquez-la par périodes courtes et surveillez la peau. Une poche percée ou qui fuit se jette. Elle ne remplace pas un avis médical si la douleur est forte ou si l'on ne peut plus marcher. {{lien:Amazon poche chaud froid|voir des modèles}}</p>""",
         "pros": ["Chaud ou froid avec un seul produit", "Réutilisable, se garde au congélateur", "Pratique pour les bosses et les petits chocs"],
         "cons": ["Brûlure possible par le chaud comme par le froid", "Chaleur et froid de courte durée", "Gel à surveiller : jeter la poche si elle fuit"]},
        {"id": "electrique", "name": "Coussin chauffant électrique",
         "best_for": "Chaleur réglable et prolongée à la maison, assis ou allongé",
         "watch": "Ne pas s'endormir dessus ; vérifier le câble et l'arrêt automatique",
         "body": """<p>Branché sur secteur, ce coussin (ou cette ceinture chauffante pour le dos ou le ventre) offre plusieurs niveaux de température et chauffe aussi longtemps qu'on le souhaite. C'est le plus confortable pour une séance de chaleur dans le canapé.</p>
<p>Lors de ses contrôles, la DGCCRF a aussi trouvé une bouillotte électrique non conforme présentant un risque de choc électrique. Choisissez un appareil portant le <strong>marquage CE</strong>, avec une notice en français et, de préférence, un <strong>arrêt automatique</strong>. Commencez par le niveau le plus bas, ne vous endormez pas dessus, n'utilisez pas un appareil dont le câble ou la housse est abîmé, et ne le laissez jamais sur un enfant ou une personne qui ne peut pas le retirer seule. {{lien:Amazon coussin chauffant electrique|voir des modèles}}</p>""",
         "pros": ["Température réglable", "Chaleur constante, sans recharge", "Formes adaptées : dos, ventre, nuque"],
         "cons": ["Nécessite une prise : peu mobile", "Brûlure possible en cas d'usage prolongé ou d'endormissement", "Câble et housse à surveiller"]},
        {"id": "patch", "name": "Patch ou ceinture chauffante autoadhésive (jetable)",
         "best_for": "Chaleur discrète pendant plusieurs heures en restant mobile",
         "watch": "Respecter la durée maximale et ne pas le porter la nuit sauf mention contraire",
         "body": """<p>Ces patchs à usage unique chauffent au contact de l'air, sans électricité ni micro-ondes, et se collent sur les vêtements ou la peau selon les modèles, au niveau du dos, de la nuque ou du ventre. Ils permettent de garder une chaleur douce en se déplaçant.</p>
<p>La DGCCRF range les patchs et compresses chauffants parmi les produits à surveiller pour le risque de brûlure : la chaleur s'applique longtemps au même endroit. Suivez précisément la notice (durée maximale, contact avec la peau ou non, usage nocturne), retirez le patch au moindre inconfort et ne l'utilisez pas sur une peau abîmée, avec une crème ou sous un vêtement serré. Ils produisent aussi plus de déchets qu'une solution réutilisable. {{lien:Amazon patch chauffant|voir des modèles}}</p>""",
         "pros": ["Discret, on peut bouger et sortir", "Chaleur longue sans recharge", "Aucune préparation"],
         "cons": ["Jetable : coût et déchets", "Risque de brûlure en cas de port prolongé", "Pas d'usage chez l'enfant sans avis"]},
    ],
    "how_to_choose": """<h3>1. Chaud ou froid ?</h3>
<p>La <strong>chaleur</strong> sert à détendre un muscle raidi (dos, nuque) et peut soulager des règles douloureuses, selon le Vidal et l'ANSM. Le <strong>froid</strong> s'applique plutôt juste après un coup, une bosse ou une entorse (règle GREC). Ne mettez pas de chaleur sur une zone gonflée, rouge et chaude après un choc. Une poche chaud-froid permet d'avoir les deux à la maison.</p>
<h3>2. Où et comment l'utiliser</h3>
<ul>
  <li>Dans le lit ou sur le ventre : bouillotte à eau ou coussin à graines.</li>
  <li>Sur la nuque ou les épaules : coussin à graines, qui épouse la forme.</li>
  <li>Longtemps à la maison : coussin électrique à arrêt automatique.</li>
  <li>En bougeant : patch chauffant.</li>
</ul>
<h3>3. Les règles de sécurité communes</h3>
<ul>
  <li>Une <strong>notice complète en français</strong> est indispensable ; la DGCCRF conseille de s'en méfier dans le cas contraire, ainsi que des allégations thérapeutiques non justifiées.</li>
  <li>Jamais directement sur la peau : housse ou linge entre la peau et la source chaude ou froide.</li>
  <li>Testez la température sur l'avant-bras ; ne vous endormez pas avec une source de chaleur.</li>
  <li>Vigilance renforcée pour les enfants, les personnes âgées, les personnes diabétiques ou qui sentent moins bien le chaud et le froid.</li>
  <li>Remplacez tout produit abîmé (caoutchouc craquelé, fuite, câble endommagé).</li>
</ul>
<p>En cas de brûlure, refroidissez immédiatement la zone sous l'eau froide courante : voir notre article <a href="/journal/brulure-legere-que-faire.html">brûlure légère : que faire</a>. Ces accessoires sont aussi présentés dans notre rayon <a href="/rayon/mal-de-dos-courbatures/">mal de dos et courbatures</a>.</p>
<h3>4. Quand consulter ?</h3>
<p>Selon le Vidal, consultez dans la journée en cas de douleur de dos violente, accompagnée de fièvre, de frissons, de fourmillements ou de faiblesse dans un bras ou une jambe, ou de troubles urinaires ; et dans les jours qui viennent si la douleur dure plus de 4 semaines ou ne s'améliore pas après 2 semaines. Après une entorse, Santé.fr conseille de consulter dans la journée si l'on ne peut plus marcher, si la douleur est violente ou l'articulation très gonflée. Parlez de règles douloureuses à votre médecin ou à votre sage-femme. Une douleur dans la poitrine, le bras gauche ou la mâchoire, avec sueurs ou malaise, n'est pas un mal de dos : appelez le <strong>15</strong> ou le <strong>112</strong>. Pour une question rapide, vous pouvez aussi <a href="/#lea">poser votre question à notre pharmacienne virtuelle</a>.</p>""",
    "faq": [
        ("Bouillotte ou coussin chauffant : lequel est le plus sûr ?", "<p>Aucun n'est sans risque : la DGCCRF a relevé des risques de brûlure avec les bouillottes à eau (déchirure, soudures) comme avec les modèles à chauffer au micro-ondes. Le plus sûr est celui qui a une notice complète en français, que l'on respecte, et que l'on utilise toujours dans sa housse.</p>"),
        ("Chaud ou froid pour le mal de dos ?", "<p>Le Vidal cite la chaleur (bains, sachets chauffants) pour détendre une musculature du dos raidie. Le froid se réserve plutôt aux suites immédiates d'un coup ou d'une entorse.</p>"),
        ("Peut-on dormir avec une bouillotte ?", "<p>Mieux vaut l'utiliser pour réchauffer le lit puis la retirer avant de s'endormir : pendant le sommeil, on ne sent pas forcément qu'elle devient trop chaude. C'est encore plus important pour un enfant ou une personne âgée.</p>"),
        ("Peut-on mettre une poche de froid directement sur la peau ?", "<p>Non : enveloppez-la dans un linge fin ou une housse et appliquez-la par périodes courtes, en surveillant la peau. Le froid peut lui aussi abîmer la peau.</p>"),
        ("Une bouillotte soulage-t-elle les règles douloureuses ?", "<p>L'ANSM indique que l'application d'un objet chaud comme une bouillotte peut être envisagée pour des douleurs de règles légères à modérées. Si les douleurs sont fortes ou vous empêchent d'avoir vos activités, parlez-en à votre médecin ou à votre sage-femme.</p>"),
    ],
    "sources": [
        ("DGCCRF : contrôle de la sécurité des bouillottes", "https://www.economie.gouv.fr/dgccrf/controle-de-la-securite-des-bouillottes"),
        ("Vidal : que faire en cas de mal de dos ?", "https://vidal.fr/maladies/appareil-locomoteur/mal-dos-lombalgie/que-faire.html"),
        ("ANSM : douleurs menstruelles (dysménorrhées)", "https://ansm.sante.fr/dossiers-thematiques/types-de-douleurs/douleurs-menstruelles-dysmenorrhees"),
        ("Vidal : que faire en cas d'hématome ou d'ecchymose ?", "https://www.vidal.fr/maladies/appareil-locomoteur/hematome-ecchymose/que-faire.html"),
        ("Santé.fr : que faire en cas d'entorse ?", "https://www.sante.fr/entorse"),
    ],
},
{
    "slug": "quel-pansement-choisir",
    "title": "Quel pansement choisir ? Classique, hydrocolloïde, strips",
    "h1": "Quel pansement choisir pour une coupure, une écorchure ou une ampoule ?",
    "description": "Quel pansement choisir : adhésif classique, compresse stérile, hydrocolloïde « seconde peau » ou sutures adhésives. Usages et limites selon l'Assurance Maladie.",
    "date": "2026-11-29",
    "read": 7,
    "image": "/img/og/quel-pansement-choisir.jpg",
    "intro": """<p>Coupure en cuisinant, genou écorché, ampoule après une longue marche : <strong>quel pansement choisir</strong> ? Les rayons proposent des pansements adhésifs prêts à l'emploi, des compresses stériles, des pansements hydrocolloïdes dits « seconde peau » et des bandelettes de suture adhésives. Ils ne servent pas à la même chose. Ce comparatif s'appuie sur les conseils de l'Assurance Maladie et de Santé.fr pour vous aider à faire le bon choix et à garnir la trousse de la maison.</p>
<p>Le pansement ne vient qu'en dernier : le geste le plus important reste de <strong>se laver les mains puis nettoyer la plaie</strong> (eau et savon pour une plaie superficielle peu étendue). Il concerne uniquement les plaies superficielles ; une plaie profonde, étendue ou qui saigne beaucoup doit être vue par un médecin.</p>""",
    "verdict": """<ul>
  <li><strong>Pour les petites coupures et écorchures du quotidien</strong> : des <strong>pansements adhésifs prêts à l'emploi</strong>, en plusieurs tailles.</li>
  <li><strong>Pour une plaie plus large ou à nettoyer soigneusement</strong> : des <strong>compresses stériles</strong> et du sparadrap (ou une bande). L'Assurance Maladie déconseille le coton, qui peut laisser des fibres.</li>
  <li><strong>Pour une ampoule ouverte ou un frottement</strong> : un <strong>pansement hydrocolloïde</strong> (« seconde peau »).</li>
  <li><strong>Pour une coupure peu profonde, propre, aux bords qui s'écartent un peu</strong> : des <strong>sutures cutanées adhésives</strong> (strips), à poser dans les 6 heures.</li>
  <li>Personne diabétique ou immunodéprimée : demandez un avis médical avant de soigner seul une plaie ou une ampoule.</li>
</ul>""",
    "options": [
        {"id": "adhesif", "name": "Pansement adhésif prêt à l'emploi",
         "best_for": "Petites coupures, éraflures et écorchures superficielles",
         "watch": "À changer s'il est mouillé ou sale ; ne convient pas à une plaie profonde",
         "body": """<p>C'est le pansement le plus courant : une petite compresse absorbante fixée sur un support adhésif. L'Assurance Maladie le cite comme première solution pour protéger une plaie superficielle une fois nettoyée : couvrir la plaie favorise la cicatrisation en maintenant la peau humide et forme une barrière contre les salissures.</p>
<p>Prenez une boîte assortie (bandes à découper, formes pour les doigts et les articulations) pour vous adapter à la taille de la plaie : la partie absorbante doit la couvrir entièrement, sans que l'adhésif touche la blessure. Pour le suivi, l'Assurance Maladie conseille de changer un pansement fait soi-même tous les jours pendant 2 à 3 jours, puis tous les 2 jours si la plaie est propre, et dès qu'il est mouillé ou souillé. {{lien:Amazon pansements assortis|voir des modèles}}</p>""",
         "pros": ["Simple et rapide à poser", "Formats variés pour doigts, genoux, coudes", "Indispensable dans toute trousse de secours"],
         "cons": ["Trop petit pour une plaie étendue", "Adhésif parfois mal toléré par les peaux sensibles", "Pas adapté à une plaie qui saigne beaucoup ou qui suinte"]},
        {"id": "compresse", "name": "Compresses stériles et sparadrap (ou bande)",
         "best_for": "Nettoyer, désinfecter et couvrir une plaie plus large",
         "watch": "Choisir des compresses stériles en sachet individuel ; ne pas utiliser de coton",
         "body": """<p>La compresse stérile sert à la fois à <strong>nettoyer</strong> la plaie (imbibée de sérum physiologique ou d'eau), à appliquer un antiseptique « du centre vers l'extérieur » si nécessaire, et à la <strong>couvrir</strong>, fixée par du sparadrap ou une bande. L'Assurance Maladie rappelle qu'il vaut mieux <strong>ne pas utiliser de coton</strong>, dont les fibres peuvent rester dans la plaie.</p>
<p>Ce duo permet d'adapter la taille du pansement à la plaie, ce qu'un pansement prêt à l'emploi ne fait pas toujours. Une compresse sèche maintenue appuyée sert aussi à arrêter un saignement par compression. Si le saignement est abondant et ne s'arrête pas malgré la pression, appelez le 15 ou le 112. {{lien:Amazon compresses steriles|voir des modèles}}</p>""",
         "pros": ["S'adapte à toutes les tailles de plaie", "Sert à nettoyer, désinfecter et couvrir", "Ne laisse pas de fibres, contrairement au coton"],
         "cons": ["Demande un moyen de fixation (sparadrap, bande)", "Pose un peu moins pratique sur les doigts", "Une compresse ouverte n'est plus stérile : un sachet par usage"]},
        {"id": "hydrocolloide", "name": "Pansement hydrocolloïde (« seconde peau »)",
         "best_for": "Ampoules ouvertes ou fermées, zones de frottement",
         "watch": "Sur une plaie propre ; consulter si la zone devient rouge, chaude, gonflée ou si elle suinte du pus",
         "body": """<p>Ces pansements épais et souples contiennent, selon l'Assurance Maladie, des fibres de cellulose qui se transforment en <strong>gel</strong> au contact des liquides de la plaie. Ce gel absorbe les écoulements et maintient un milieu humide et chaud favorable à la cicatrisation. Les pansements vendus « pour les ampoules » sont souvent de ce type.</p>
<p>Pour une ampoule déjà ouverte, Santé.fr indique qu'après nettoyage, un pansement hydrocolloïde remplace la peau tombée et facilite la cicatrisation ; ne retirez pas la peau restante, elle protège. L'Assurance Maladie conseille aussi un pansement « deuxième peau » sur une simple rougeur de frottement, avant que l'ampoule n'apparaisse. Suivez la notice du fabricant pour la durée de pose. {{lien:Amazon pansement ampoule hydrocolloide|voir des modèles}}</p>""",
         "pros": ["Protège l'ampoule et la zone du frottement", "Maintient un milieu humide favorable à la cicatrisation", "Peut se poser en prévention sur une rougeur de frottement"],
         "cons": ["Moins utile sur une petite coupure du quotidien", "Ne remplace pas un avis médical en cas de signes d'infection", "Les personnes diabétiques ou immunodéprimées doivent d'abord consulter"]},
        {"id": "sutures-adhesives", "name": "Sutures cutanées adhésives (strips)",
         "best_for": "Coupure peu profonde, peu étendue et bien propre, dont les bords s'écartent",
         "watch": "À poser dans les 6 heures ; jamais sur une plaie profonde, souillée ou au visage sans avis médical",
         "body": """<p>Ces fines bandelettes adhésives servent à <strong>rapprocher les bords</strong> d'une coupure pour qu'elle cicatrise mieux. Selon l'Assurance Maladie, elles conviennent à une coupure <strong>peu profonde, peu étendue et bien propre</strong>, et se posent dans les 6 heures, sur une peau nettoyée, désinfectée et séchée : perpendiculairement à la coupure, une au centre puis les autres à intervalles réguliers. Un pansement stérile vient ensuite les protéger.</p>
<p>Elles se retirent au bout de 7 jours environ, en les humidifiant. Elles ne remplacent pas une suture par un médecin : une plaie profonde, longue, aux bords déchiquetés, au visage, au cou, près d'une articulation ou sous le pied doit être vue rapidement (idéalement dans les 6 heures). {{lien:Amazon sutures cutanees adhesives|voir des modèles}}</p>""",
         "pros": ["Rapprochent les bords d'une coupure nette", "Se posent soi-même, après nettoyage", "Légères, peu visibles"],
         "cons": ["Réservées aux coupures superficielles et propres", "À poser rapidement (dans les 6 heures)", "À poser sur une peau nettoyée, désinfectée et bien séchée"]},
    ],
    "how_to_choose": """<h3>1. Partez du type de plaie</h3>
<ul>
  <li><strong>Éraflure, petite coupure</strong> : pansement adhésif prêt à l'emploi.</li>
  <li><strong>Plaie plus large, genou écorché</strong> : compresse stérile et sparadrap.</li>
  <li><strong>Ampoule ou frottement</strong> : pansement hydrocolloïde « seconde peau ».</li>
  <li><strong>Coupure nette dont les bords s'écartent</strong> : sutures cutanées adhésives, si elle est peu profonde et propre.</li>
  <li><strong>Petite brûlure</strong> : refroidissez d'abord à l'eau ; pour une brûlure du 2<sup>e</sup> degré peu étendue, l'Assurance Maladie conseille un pansement gras de type « interface » plutôt qu'un tulle gras. Demandez conseil au pharmacien : certaines brûlures nécessitent une consultation en urgence, et en cas de doute, demandez un avis médical.</li>
</ul>
<h3>2. Les bons gestes, dans l'ordre</h3>
<ul>
  <li>Lavez-vous les mains à l'eau et au savon.</li>
  <li>Nettoyez la plaie à l'eau tiède et au savon (ou au sérum physiologique), avec une compresse stérile, pas de coton.</li>
  <li>Pour une plaie profonde ou étendue, demandez au pharmacien quel antiseptique utiliser. Les réactions allergiques à la chlorhexidine sont rares mais peuvent être graves : en cas de malaise dans l'heure, appelez le 15.</li>
  <li>Couvrez avec le pansement adapté, changez-le s'il est mouillé ou sale, et surveillez la cicatrisation.</li>
</ul>
<h3>3. Vérifiez votre vaccin contre le tétanos</h3>
<p>Toute plaie, même petite, est une porte d'entrée pour le tétanos. Si votre vaccination n'est pas à jour, consultez votre médecin (dans les 48 heures selon l'Assurance Maladie).</p>
<h3>4. Quand consulter ?</h3>
<p>Appelez le <strong>15</strong> (ou le 112) en cas de saignement abondant qui ne s'arrête pas malgré la compression, de plaie profonde ou de grande taille, de malaise ou de perte de connaissance. Consultez rapidement (dans les 6 heures) pour une plaie profonde, longue ou aux bords déchiquetés, une plaie au visage, au cou, près d'une articulation ou sous la plante du pied, une perte de sensibilité, un corps étranger, une morsure ou un objet souillé. Consultez dans la journée en cas de diabète ou d'immunodépression, ou si la plaie s'infecte (rougeur, gonflement, douleur, pus, fièvre). Une plaie qui ne cicatrise pas au bout de deux semaines doit aussi être montrée à un médecin. Pour les gestes de base, voir notre rayon <a href="/rayon/petites-plaies-coupures/">petites plaies, coupures et écorchures</a> ; pour compléter la trousse de la maison, notre guide <a href="/guides/quel-thermometre-choisir.html">quel thermomètre choisir</a>.</p>""",
    "faq": [
        ("Faut-il utiliser du coton pour nettoyer une plaie ?", "<p>Non. L'Assurance Maladie conseille de préférer des compresses stériles : des fibres de coton peuvent rester dans la plaie.</p>"),
        ("Faut-il percer une ampoule ?", "<p>En général, non : une petite ampoule fermée se protège simplement. Si elle est déjà ouverte, ne retirez pas la peau, nettoyez-la et couvrez-la, par exemple avec un pansement hydrocolloïde. Les personnes diabétiques, immunodéprimées ou souffrant d'artérite doivent demander un avis médical.</p>"),
        ("Tous les combien changer un pansement ?", "<p>Pour une plaie simple soignée à la maison, l'Assurance Maladie conseille de le changer tous les jours pendant 2 à 3 jours, puis tous les 2 jours si la plaie est propre, et à chaque fois qu'il est mouillé ou sale. Pour un hydrocolloïde, suivez la notice du fabricant.</p>"),
        ("Quand utiliser des strips plutôt qu'un pansement ?", "<p>Quand la coupure est peu profonde, peu étendue et bien propre, mais que ses bords s'écartent un peu. Les sutures adhésives se posent dans les 6 heures. Une coupure profonde, longue ou au visage doit être vue par un médecin.</p>"),
        ("Une petite plaie peut-elle donner le tétanos ?", "<p>Oui, toute plaie est une porte d'entrée possible. Vérifiez votre carnet de vaccination et, si votre rappel n'est pas à jour, consultez votre médecin.</p>"),
    ],
    "sources": [
        ("Assurance Maladie : comment bien soigner une plaie ?", "https://www.ameli.fr/assure/sante/bons-gestes/soins/soigner-plaie"),
        ("Assurance Maladie : coupure cutanée", "https://www.ameli.fr/assure/sante/urgence/accidents-domestiques/coupure-cutanee"),
        ("Assurance Maladie : ampoules, que faire et quand consulter ?", "https://www.ameli.fr/assure/sante/themes/ampoules-cloques/que-faire-quand-consulter"),
        ("Assurance Maladie : pansements complexes", "https://www.ameli.fr/assure/sante/bons-gestes/soins/pansements-complexes"),
        ("Santé.fr : ampoule", "https://www.sante.fr/ampoule"),
    ],
},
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
