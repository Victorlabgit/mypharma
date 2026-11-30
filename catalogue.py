"""Rayon conseil de la pharmacienne virtuelle : produits de PARAPHARMACIE proposés après une réponse.

RÈGLES (ne pas enfreindre) :
- JAMAIS de médicament (la publicité grand public pour un médicament exige un visa ANSM).
  Uniquement : soins et hygiène (cosmétiques), dispositifs médicaux simples de classe I
  (eau de mer, sérum physiologique, thermomètre, pansements…), accessoires, aliments (miel, tisane).
- Pas d'allégation santé inventée : « pour » décrit l'usage, pas un effet thérapeutique.
- Pas de marque citée tant qu'on n'a pas la fiche officielle du produit chez un marchand affilié.
- Photo (facultatif) : URL images.unsplash.com d'une photo d'illustration sous licence Unsplash (usage commercial
  autorisé) ; dès qu'un programme fournit des images produits (flux Awin, Amazon SiteStripe/API), les utiliser
  à la place. Ne jamais copier une photo d'un site marchand ou d'une marque sans licence. Sans photo : boîte 3D.
- Lien : clé de LINKS (build.py). Les liens deviennent affiliés automatiquement quand
  AMAZON_TAG / AWIN_ID sont remplis dans build.py.

RAYONS : chaque rayon a des mots-clés (sans accents, minuscules) cherchés dans la question
de l'utilisateur et dans la réponse de la pharmacienne. Le premier rayon trouvé est affiché (3 produits max).
"""

RAYONS = [
    {"id": "nez", "titre": "Nez bouché, rhume",
     "mots": ["nez", "rhume", "rhinite", "sinus", "enrhum", "nasal", "eternu", "moucher", "mouche"],
     "produits": [
         {"nom": "Spray d'eau de mer", "pour": "Laver le nez au quotidien", "forme": "spray", "c1": "#5fa8d3", "c2": "#e8f3fa", "photo": "https://images.unsplash.com/photo-1576157401730-e73772de4796", "lien": "Amazon spray eau de mer"},
         {"nom": "Sérum physiologique unidoses", "pour": "Nez, yeux, petits soins", "forme": "boite", "c1": "#3c7fb1", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1648712789651-67268f1bb4bd", "lien": "Amazon serum physiologique"},
         {"nom": "Mouchoirs extra-doux", "pour": "Nez irrité à force de se moucher", "forme": "boite", "c1": "#9bc4b0", "c2": "#f7f3ec", "photo": "https://images.unsplash.com/photo-1609840112990-4265448268d1", "lien": "Amazon mouchoirs doux"},
     ]},
    {"id": "gorge", "titre": "Gorge et voix",
     "mots": ["gorge", "angine", "pharyng", "toux", "tousse", "enrou", "voix", "aphone"],
     "produits": [
         {"nom": "Miel de thym", "pour": "Une cuillère dans une boisson chaude", "forme": "pot", "c1": "#d9a23b", "c2": "#fbecd6", "photo": "https://images.unsplash.com/photo-1587049352851-8d4e89133924", "lien": "Amazon miel de thym"},
         {"nom": "Tisane thym-citron", "pour": "Boire chaud et souvent", "forme": "boite", "c1": "#7aa36b", "c2": "#f1ecd2", "photo": "https://images.unsplash.com/photo-1599336299664-a8c1eed19ca9", "lien": "Amazon tisane thym"},
         {"nom": "Humidificateur d'air", "pour": "Air trop sec dans la chambre", "forme": "spray", "c1": "#8fb8c9", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1672925216623-f32a54d732e0", "lien": "Amazon humidificateur air chambre"},
     ]},
    {"id": "soleil", "titre": "Soleil",
     "mots": ["soleil", "solaire", "uv", "bronz", "plage", "rougeur apres", "insolation"],
     "produits": [
         {"nom": "Crème solaire SPF 50+", "pour": "Protéger la peau exposée", "forme": "tube", "c1": "#f0a64a", "c2": "#fff6e8", "photo": "https://images.unsplash.com/photo-1689414480286-aae7c21fe1e2", "lien": "Amazon creme solaire spf 50"},
         {"nom": "Lait après-soleil", "pour": "Hydrater après l'exposition", "forme": "tube", "c1": "#e98a6b", "c2": "#fff1ea", "photo": "https://images.unsplash.com/photo-1718857256152-137bce5bd17a", "lien": "Amazon apres soleil"},
         {"nom": "Lunettes de soleil", "mots": ["lunettes de soleil", "lunette de soleil", "lunettes solaires", "verres solaires"], "pour": "Protéger ses yeux des UV", "forme": "boite", "c1": "#2b3a55", "c2": "#fff6e8", "lien": "Optical Center lunettes de soleil"},
         {"nom": "Brumisateur d'eau thermale", "pour": "Rafraîchir la peau", "forme": "spray", "c1": "#7fb9c9", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1601065874033-aa9138d9f155", "lien": "Amazon brumisateur eau thermale"},
     ]},
    {"id": "peau", "titre": "Peau sèche",
     "mots": ["peau seche", "secheresse", "eczema", "demange", "tiraille", "gercure", "crevasse", "mains seches", "squame", "atopi"],
     "produits": [
         {"nom": "Crème émolliente corps", "pour": "Peaux très sèches, toute la famille", "forme": "pot", "c1": "#6aa7a0", "c2": "#f2faf8", "photo": "https://images.unsplash.com/photo-1763503839418-2b45c3d7a3c3", "lien": "Amazon creme emolliente peau seche"},
         {"nom": "Huile lavante surgras", "pour": "Se laver sans dessécher", "forme": "flacon", "c1": "#8fb39a", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1608571423539-e951b9b3871e", "lien": "Amazon huile lavante surgras"},
         {"nom": "Crème mains réparatrice", "pour": "Mains abîmées par le froid", "forme": "tube", "c1": "#c98f7a", "c2": "#fff4ef", "photo": "https://images.unsplash.com/photo-1601049541289-9b1b7bbbfe19", "lien": "Amazon creme mains reparatrice"},
     ]},
    {"id": "levres", "titre": "Lèvres",
     "mots": ["levre", "levres"],
     "produits": [
         {"nom": "Baume à lèvres nourrissant", "pour": "Lèvres sèches ou gercées", "forme": "stick", "c1": "#d77a8a", "c2": "#fff0f3", "photo": "https://images.unsplash.com/photo-1759526997116-c8f4f2431869", "lien": "Amazon baume levres"},
         {"nom": "Stick lèvres SPF 50", "pour": "Ski, plage, grand air", "forme": "stick", "c1": "#f0a64a", "c2": "#fff6e8", "lien": "Amazon stick levres spf 50"},
     ]},
    {"id": "bebe", "titre": "Bébé",
     "mots": ["bebe", "nourrisson", "fesses rouges", "erytheme", "siege", "croutes de lait", "change", "couche"],
     "produits": [
         {"nom": "Liniment oléo-calcaire", "pour": "Nettoyer le siège au change", "forme": "flacon", "c1": "#f2c6a0", "c2": "#fffaf3", "photo": "https://images.unsplash.com/photo-1559743344-950d2d9458cc", "lien": "Amazon liniment oleo calcaire"},
         {"nom": "Crème pour le change", "pour": "Protéger les fesses de bébé", "forme": "tube", "c1": "#9cc7e0", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1537673156864-5d2c72de7824", "lien": "Amazon creme change bebe"},
         {"nom": "Mouche-bébé", "pour": "Dégager le nez des tout-petits", "forme": "spray", "c1": "#7fb48f", "c2": "#f2faf4", "photo": "https://images.unsplash.com/photo-1768657889886-a45d0caf267d", "lien": "Amazon mouche bebe"},
     ]},
    {"id": "fievre", "titre": "Fièvre",
     "mots": ["fievre", "temperature", "thermometre", "frisson"],
     "produits": [
         {"nom": "Thermomètre digital", "pour": "Prendre la température", "forme": "boite", "c1": "#4d8fc2", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1594790628624-9e563bea851d", "lien": "Amazon thermometre digital"},
         {"nom": "Gourde isotherme", "pour": "Penser à bien s'hydrater", "forme": "flacon", "c1": "#6aa39a", "c2": "#eef7f5", "photo": "https://images.unsplash.com/photo-1605714312496-01e90cb509cc", "lien": "Amazon gourde isotherme"},
     ]},
    {"id": "muscles", "titre": "Dos et muscles",
     "mots": ["dos", "muscle", "courbature", "torticolis", "crampe", "lombaire", "nuque", "contracture", "entorse", "cheville"],
     "produits": [
         {"nom": "Coussin chauffant aux graines", "pour": "Chaleur douce sur la nuque ou le dos", "forme": "boite", "c1": "#b98a5e", "c2": "#f7efe5", "lien": "Amazon coussin chauffant graines"},
         {"nom": "Poche chaud-froid réutilisable", "pour": "Froid après un choc, chaud sur un muscle tendu", "forme": "boite", "c1": "#5b9bd5", "c2": "#eef5fc", "lien": "Amazon poche chaud froid"},
     ]},
    {"id": "plaie", "titre": "Petites plaies",
     "mots": ["coupure", "plaie", "egratign", "ecorch", "ampoule", "pansement", "brulure", "griffure"],
     "produits": [
         {"nom": "Pansements assortis", "pour": "La trousse de secours de la maison", "forme": "boite", "c1": "#d46a5c", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1609840534277-88833ef3ddeb", "lien": "Amazon pansements assortis"},
         {"nom": "Pansements ampoules", "pour": "Ampoules aux pieds", "forme": "boite", "c1": "#c88a6a", "c2": "#fff6f0", "lien": "Amazon pansement ampoule"},
         {"nom": "Compresses stériles", "pour": "Nettoyer et couvrir", "forme": "boite", "c1": "#7fa7c4", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1776047129568-4b0b0a8acfb7", "lien": "Amazon compresses steriles"},
     ]},
    {"id": "sommeil", "titre": "Sommeil",
     "mots": ["sommeil", "dormir", "insomnie", "endormir", "reveil nocturne", "nuit blanche"],
     "produits": [
         {"nom": "Bouchons d'oreilles mousse", "pour": "Bruit, ronflements", "forme": "boite", "c1": "#e0b04a", "c2": "#fff8e6", "photo": "https://images.unsplash.com/photo-1603336540413-009bd9dc5133", "lien": "Amazon bouchons oreilles mousse"},
         {"nom": "Masque de nuit occultant", "pour": "Dormir dans le noir complet", "forme": "boite", "c1": "#46506b", "c2": "#eef0f6", "photo": "https://images.unsplash.com/photo-1631310709791-1b3701c7a335", "lien": "Amazon masque de nuit"},
         {"nom": "Tisane tilleul-verveine", "pour": "Un rituel calme le soir", "forme": "boite", "c1": "#8fb07a", "c2": "#f3f7ec", "photo": "https://images.unsplash.com/photo-1782192496620-866d7f1a6fda", "lien": "Amazon tisane tilleul verveine"},
     ]},
    {"id": "bouche", "titre": "Dents et gencives",
     "mots": ["dent", "gencive", "bouche", "aphte", "haleine"],
     "produits": [
         {"nom": "Brosse à dents extra-souple", "pour": "Gencives sensibles", "forme": "stick", "c1": "#5fb2a6", "c2": "#effaf8", "photo": "https://images.unsplash.com/photo-1520013573795-38516d2661e4", "lien": "Amazon brosse a dents extra souple"},
         {"nom": "Brossettes interdentaires", "pour": "Nettoyer entre les dents", "forme": "boite", "c1": "#6c8fd1", "c2": "#f0f4fc", "photo": "https://images.unsplash.com/photo-1604478373465-f91d73fb2e97", "lien": "Amazon brossettes interdentaires"},
     ]},
    {"id": "yeux", "titre": "Yeux",
     "mots": ["yeux", "oeil", "paupiere", "ecran", "lunette", "lentille", "ma vue", "la vue", "vision", "voir de pres", "lire", "presbyt", "myop"],
     "produits": [
         {"nom": "Lunettes de lecture prémontées", "mots": ["lunettes loupe", "lunette loupe", "loupe", "lunettes de lecture", "lunette de lecture", "presbyt", "voir de pres", "lire de pres"], "pour": "Voir de près (presbytie légère)", "forme": "boite", "c1": "#2b3a55", "c2": "#eef2f8", "lien": "Optical Center lunettes lecture"},
         {"nom": "Lunettes de vue", "mots": ["lunettes de vue", "lunette de vue", "monture", "myop", "verres correcteurs", "lunettes", "lunette"], "pour": "Avec votre ordonnance", "forme": "boite", "c1": "#1f4e6e", "c2": "#eef5fb", "lien": "Optical Center lunettes de vue"},
         {"nom": "Sérum physiologique unidoses", "pour": "Rincer l'œil", "forme": "boite", "c1": "#3c7fb1", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1648712789651-67268f1bb4bd", "lien": "Amazon serum physiologique"},
         {"nom": "Lentilles de contact", "mots": ["lentilles de contact", "lentille de contact", "lentilles", "lentille"], "pour": "Avec votre ordonnance", "forme": "boite", "c1": "#3c7fb1", "c2": "#eef5fb", "lien": "Optical Center lentilles"},
         {"nom": "Solution d'entretien pour lentilles", "mots": ["solution pour lentilles", "solution lentilles", "entretien des lentilles", "produit lentille", "etui a lentilles"], "pour": "Nettoyer et conserver ses lentilles", "forme": "flacon", "c1": "#3c7fb1", "c2": "#eef5fb", "lien": "Optical Center entretien lentilles"},
         {"nom": "Lingettes nettoyantes paupières", "pour": "Hygiène douce des paupières", "forme": "boite", "c1": "#8bb3cf", "c2": "#f2f7fb", "photo": "https://images.unsplash.com/photo-1588959396534-db4a48af6b04", "lien": "Amazon lingettes paupieres"},
     ]},
    {"id": "piqures", "titre": "Piqûres et tiques",
     "mots": ["moustique", "piqure", "insecte", "tique", "guepe"],
     "produits": [
         {"nom": "Tire-tique", "pour": "Retirer une tique sans l'écraser", "forme": "boite", "c1": "#6b9a5b", "c2": "#f1f7ee", "lien": "Amazon tire tique"},
         {"nom": "Moustiquaire de lit", "pour": "Dormir sans piqûres", "forme": "boite", "c1": "#9aa7b5", "c2": "#ffffff", "lien": "Amazon moustiquaire lit"},
     ]},
    {"id": "poux", "titre": "Poux",
     "mots": ["poux", "lente"],
     "produits": [
         {"nom": "Peigne anti-poux métal", "pour": "Retirer poux et lentes", "forme": "stick", "c1": "#8a8f99", "c2": "#f4f5f7", "photo": "https://images.unsplash.com/photo-1664789169132-68b88cea9ecf", "lien": "Amazon peigne anti poux metal"},
     ]},
    {"id": "rides", "titre": 'Anti-âge et rides', "fallback": False,
     "mots": ['rides', 'ridule', 'antiride', 'anti-ride', 'anti ride', 'anti-age', 'antiage', 'anti age', 'vieilliss', 'fermete', 'relache', 'rajeun', 'collagene', 'retinol', 'hyaluron', 'contour des yeux', 'rides du lion', "patte d'oie", "pattes d'oie"],
     "produits": [
         {"nom": "Crème anti-rides jour SPF 30", "pour": "Hydrater et protéger chaque matin", "forme": "pot", "c1": "#b07aa1", "c2": "#fbf1f7", "lien": "Amazon creme anti rides jour spf 30"},
         {'nom': "Sérum à l'acide hyaluronique", 'pour': 'Repulper, sous la crème', 'forme': 'flacon', 'c1': '#7d9fc9', 'c2': '#eef4fb', 'lien': 'Amazon serum acide hyaluronique visage'},
         {"nom": "Sérum au rétinol", "pour": "Le soir, en commençant doucement", "forme": "flacon", "c1": "#c9895d", "c2": "#fdf2ea", "lien": "Amazon serum retinol visage"},
         {"nom": "Crème de nuit anti-âge", "pour": "Soin du soir", "forme": "pot", "c1": "#6f6aa8", "c2": "#f0effa", "lien": "Amazon creme de nuit anti age"},
         {'nom': 'Contour des yeux anti-rides', 'pour': "Ridules et pattes d'oie", 'forme': 'tube', 'c1': '#a3889e', 'c2': '#f8f1f6', 'lien': 'Amazon contour des yeux anti rides'},
         {"nom": "Huile élixir visage", "pour": "Nutrition et éclat", "forme": "flacon", "c1": "#c9a23b", "c2": "#fbf3dc", "lien": "Amazon huile elixir visage"},
         {'nom': 'Masque tissu repulpant', 'pour': "Coup d'éclat ponctuel", 'forme': 'boite', 'c1': '#e0a3b3', 'c2': '#fff2f5', 'lien': 'Amazon masque tissu acide hyaluronique'},
     ]},
    {"id": "taches", "titre": 'Taches et éclat du teint', "fallback": False,
     "mots": ['taches', 'tache brune', 'pigment', 'melasma', 'masque de grossesse', 'teint terne', 'eclat', 'teint brouille'],
     "produits": [
         {"nom": "Sérum vitamine C", "pour": "Éclat du teint, le matin", "forme": "flacon", "c1": "#e09b2d", "c2": "#fff4e0", "lien": "Amazon serum vitamine c visage"},
         {"nom": "Crème anti-taches SPF 50", "pour": "Protéger les taches du soleil", "forme": "tube", "c1": "#d9a23b", "c2": "#fbf3dc", "lien": "Amazon creme anti taches spf 50"},
         {"nom": "Exfoliant doux visage", "pour": "1 à 2 fois par semaine", "forme": "tube", "c1": "#8fb3a0", "c2": "#eef7f2", "lien": "Amazon exfoliant doux visage"},
         {"nom": "Crème solaire visage teintée SPF 50", "pour": "Protection quotidienne", "forme": "tube", "c1": "#c98f7a", "c2": "#fff4ef", "lien": "Amazon creme solaire visage teintee spf 50"},
     ]},
    {"id": "acne", "titre": 'Boutons et peau grasse', "fallback": False,
     "mots": ['acne', 'bouton', 'points noirs', 'point noir', 'peau grasse', 'imperfection', 'pores', 'comedon', 'brillance'],
     "produits": [
         {"nom": "Gel nettoyant peau grasse", "pour": "Nettoyer matin et soir sans décaper", "forme": "tube", "c1": "#5f9f8a", "c2": "#edf7f3", "lien": "Amazon gel nettoyant peau grasse"},
         {"nom": "Soin anti-imperfections", "pour": "Sur les zones à boutons", "forme": "tube", "c1": "#4f8bb0", "c2": "#ebf4fa", "lien": "Amazon soin anti imperfections acide salicylique"},
         {"nom": "Crème hydratante matifiante", "pour": "Hydrater sans briller", "forme": "pot", "c1": "#7aa36b", "c2": "#f1f7ec", "lien": "Amazon creme hydratante matifiante peau grasse"},
         {"nom": "Patchs anti-boutons", "pour": "Protéger un bouton, ne pas y toucher", "forme": "boite", "c1": "#e0a3b3", "c2": "#fff2f5", "lien": "Amazon patch anti bouton hydrocolloide"},
         {"nom": "Eau micellaire peau grasse", "pour": "Démaquiller en douceur", "forme": "flacon", "c1": "#8ec5d6", "c2": "#eef8fb", "lien": "Amazon eau micellaire peau grasse"},
     ]},
    {"id": "rougeurs", "titre": 'Peau sensible et rougeurs', "fallback": False,
     "mots": ['rougeur', 'couperose', 'peau sensible', 'peau reactive', 'rosacee', 'tiraill', 'echauff'],
     "produits": [
         {"nom": "Crème apaisante anti-rougeurs", "pour": "Peau sensible qui chauffe", "forme": "tube", "c1": "#d97a7a", "c2": "#fdf0f0", "lien": "Amazon creme apaisante anti rougeurs"},
         {"nom": "Eau micellaire peau sensible", "pour": "Démaquiller sans frotter", "forme": "flacon", "c1": "#8ec5d6", "c2": "#eef8fb", "lien": "Amazon eau micellaire peau sensible"},
         {'nom': "Brume d'eau thermale", 'pour': 'Apaiser en cours de journée', 'forme': 'spray', 'c1': '#5fa8d3', 'c2': '#e8f3fa', 'lien': 'Amazon brumisateur eau thermale'},
     ]},
    {"id": "cheveux", "titre": 'Cheveux et cuir chevelu', "fallback": False,
     "mots": ['cheveu', 'chute de cheveux', 'perte de cheveux', 'pellicule', 'cuir chevelu', 'calvitie', 'alopecie', 'fourche', 'frisott', 'demel', 'shampo'],
     "produits": [
         {"nom": "Shampoing antipelliculaire", "pour": "Pellicules et démangeaisons", "forme": "flacon", "c1": "#4f8bb0", "c2": "#ebf4fa", "lien": "Amazon shampoing antipelliculaire"},
         {"nom": "Shampoing doux usage fréquent", "pour": "Cuir chevelu sensible", "forme": "flacon", "c1": "#8fb3a0", "c2": "#eef7f2", "lien": "Amazon shampoing doux usage frequent"},
         {"nom": "Sérum fortifiant cuir chevelu", "pour": "Cheveux fins, en massage", "forme": "flacon", "c1": "#8b6f4e", "c2": "#f6efe6", "lien": "Amazon serum fortifiant cuir chevelu"},
         {"nom": "Complément cheveux et ongles", "pour": "Complément alimentaire", "forme": "boite", "c1": "#c9a23b", "c2": "#fbf3dc", "lien": "Amazon complement alimentaire cheveux ongles"},
         {"nom": "Huile capillaire nourrissante", "pour": "Pointes sèches", "forme": "flacon", "c1": "#d9a23b", "c2": "#fbecd6", "lien": "Amazon huile capillaire nourrissante"},
         {"nom": "Brosse démêlante", "pour": "Démêler sans casser", "forme": "stick", "c1": "#6f6aa8", "c2": "#f0effa", "lien": "Amazon brosse demelante"},
     ]},
    {"id": "grossesse", "titre": 'Grossesse, vergetures, cicatrices', "fallback": False,
     "mots": ['vergeture', 'grossesse', 'enceinte', 'cicatrice', 'post-partum', 'allait'],
     "produits": [
         {"nom": "Huile anti-vergetures", "pour": "Masser ventre, seins, hanches", "forme": "flacon", "c1": "#c98f7a", "c2": "#fff4ef", "lien": "Amazon huile anti vergetures"},
         {'nom': 'Crème vergetures', 'pour': "Hydrater la peau qui s'étire", 'forme': 'tube', 'c1': '#e0a3b3', 'c2': '#fff2f5', 'lien': 'Amazon creme vergetures grossesse'},
         {"nom": "Gel de silicone cicatrices", "pour": "Sur cicatrice fermée", "forme": "tube", "c1": "#9aa7b5", "c2": "#f4f6f9", "lien": "Amazon gel silicone cicatrice"},
         {"nom": "Crème mamelons à la lanoline", "pour": "Allaitement", "forme": "tube", "c1": "#d9a23b", "c2": "#fbf3dc", "lien": "Amazon creme lanoline allaitement"},
         {"nom": "Coussin de grossesse", "pour": "Dormir sur le côté", "forme": "boite", "c1": "#7aa36b", "c2": "#f1f7ec", "lien": "Amazon coussin de grossesse allaitement"},
     ]},
    {"id": "pieds", "titre": 'Pieds et mains', "fallback": False,
     "mots": ['pieds', 'pied ', 'talon', 'crevasse', 'corne', 'durillon', 'ampoule', 'mains seches', 'main seche', 'mains abim', 'gerçure', 'gercure', 'ongle', 'cuticule'],
     "produits": [
         {"nom": "Crème pieds talons secs", "pour": "Talons rugueux, crevasses", "forme": "tube", "c1": "#6aa7a0", "c2": "#f2faf8", "lien": "Amazon creme pieds talons secs"},
         {"nom": "Râpe et lime pieds", "pour": "Retirer la corne en douceur", "forme": "stick", "c1": "#8a8f99", "c2": "#f4f5f7", "lien": "Amazon rape pieds corne"},
         {"nom": "Pansements ampoules", "pour": "Seconde peau pour les ampoules", "forme": "boite", "c1": "#e09b5d", "c2": "#fff4ea", "lien": "Amazon pansement ampoule hydrocolloide"},
         {"nom": "Crème mains réparatrice", "pour": "Mains sèches et abîmées", "forme": "tube", "c1": "#b07aa1", "c2": "#fbf1f7", "lien": "Amazon creme mains reparatrice"},
         {"nom": "Huile cuticules et ongles", "pour": "Ongles cassants", "forme": "flacon", "c1": "#d9a23b", "c2": "#fbecd6", "lien": "Amazon huile cuticules ongles"},
         {"nom": "Durcisseur ongles", "pour": "Ongles mous qui se dédoublent", "forme": "flacon", "c1": "#e0a3b3", "c2": "#fff2f5", "lien": "Amazon durcisseur ongles"},
     ]},
    {"id": "transpi", "titre": 'Transpiration et odeurs', "fallback": False,
     "mots": ['transpir', 'sueur', 'odeur', 'deodorant', 'aisselle'],
     "produits": [
         {"nom": "Déodorant peau sensible 48 h", "pour": "Sans alcool", "forme": "stick", "c1": "#5fa8d3", "c2": "#e8f3fa", "lien": "Amazon deodorant peau sensible 48h"},
         {"nom": "Anti-transpirant", "pour": "Transpiration forte", "forme": "stick", "c1": "#3c7fb1", "c2": "#ffffff", "lien": "Amazon anti transpirant forte transpiration"},
         {"nom": "Poudre pour les pieds", "pour": "Pieds qui transpirent", "forme": "boite", "c1": "#8fb3a0", "c2": "#eef7f2", "lien": "Amazon poudre pieds transpiration"},
     ]},
    {"id": "intime", "titre": 'Hygiène intime', "fallback": False,
     "mots": ['intime', 'secheresse vaginale', 'vulv', 'vagin', 'demangeaison intime', 'irritation intime'],
     "produits": [
         {"nom": "Gel lavant intime doux", "pour": "Toilette quotidienne, pH adapté", "forme": "flacon", "c1": "#b07aa1", "c2": "#fbf1f7", "lien": "Amazon gel hygiene intime doux"},
         {"nom": "Gel hydratant intime", "pour": "Sécheresse intime", "forme": "tube", "c1": "#7d9fc9", "c2": "#eef4fb", "lien": "Amazon gel hydratant intime"},
         {"nom": "Culottes en coton", "pour": "Laisser respirer la peau", "forme": "boite", "c1": "#9bc4b0", "c2": "#f7f3ec", "lien": "Amazon culotte coton femme"},
     ]},
    {"id": "rasage", "titre": 'Rasage et barbe', "fallback": False,
     "mots": ['rasage', 'raser', 'barbe', 'feu du rasoir', 'poil incarne', 'poils incarnes'],
     "produits": [
         {"nom": "Gel de rasage peau sensible", "pour": "Limiter le feu du rasoir", "forme": "flacon", "c1": "#2f6f5e", "c2": "#e9f4f0", "lien": "Amazon gel rasage peau sensible"},
         {"nom": "Baume après-rasage apaisant", "pour": "Sans alcool", "forme": "tube", "c1": "#4f8bb0", "c2": "#ebf4fa", "lien": "Amazon baume apres rasage apaisant"},
         {"nom": "Huile à barbe", "pour": "Barbe qui gratte", "forme": "flacon", "c1": "#8b6f4e", "c2": "#f6efe6", "lien": "Amazon huile a barbe"},
     ]},
    {"id": "digestion", "titre": 'Ventre et digestion', "fallback": False,
     "mots": ['digest', 'ballon', 'constip', 'transit', 'estomac', 'ventre', 'gastro', 'diarrh', 'nausee', 'reflux', 'bruleur'],
     "produits": [
         {"nom": "Tisane digestive", "pour": "Après le repas", "forme": "boite", "c1": "#7aa36b", "c2": "#f1f7ec", "lien": "Amazon tisane digestive"},
         {"nom": "Bouillotte", "pour": "Chaleur sur le ventre", "forme": "boite", "c1": "#c95d5d", "c2": "#fdf0f0", "lien": "Amazon bouillotte"},
         {"nom": "Probiotiques", "pour": "Complément alimentaire", "forme": "boite", "c1": "#6aa7a0", "c2": "#f2faf8", "lien": "Amazon probiotiques complement alimentaire"},
     ]},
    {"id": "forme", "titre": 'Fatigue et stress', "fallback": False,
     "mots": ['fatigue', 'fatigu', 'stress', 'anxi', 'energie', 'vitamine', 'magnesium', 'immunit', 'coup de mou', 'surmenage'],
     "produits": [
         {"nom": "Magnésium", "pour": "Complément alimentaire", "forme": "boite", "c1": "#5fa8d3", "c2": "#e8f3fa", "lien": "Amazon magnesium complement alimentaire"},
         {"nom": "Multivitamines", "pour": "Complément alimentaire", "forme": "boite", "c1": "#e09b2d", "c2": "#fff4e0", "lien": "Amazon multivitamines complement alimentaire"},
         {"nom": "Infusion relaxante", "pour": "Le soir, sans caféine", "forme": "boite", "c1": "#8b7fc9", "c2": "#f1effb", "lien": "Amazon infusion relaxante tilleul"},
         {"nom": "Gelée royale", "pour": "Complément alimentaire", "forme": "pot", "c1": "#d9a23b", "c2": "#fbecd6", "lien": "Amazon gelee royale"},
     ]},
    {"id": "jambes", "titre": 'Jambes lourdes et cellulite', "fallback": False,
     "mots": ['jambes lourdes', 'cellulite', "peau d'orange", 'minceur', 'retention', 'chevilles gonfl'],
     "produits": [
         {"nom": "Gel jambes légères", "pour": "Effet fraîcheur, en massage", "forme": "tube", "c1": "#5f9fc9", "c2": "#ecf5fb", "lien": "Amazon gel jambes legeres"},
         {"nom": "Chaussettes de contention", "pour": "Voyages, station debout", "forme": "boite", "c1": "#6f6aa8", "c2": "#f0effa", "lien": "Amazon chaussettes de contention"},
         {"nom": "Crème anti-cellulite", "pour": "En massage quotidien", "forme": "tube", "c1": "#e0a3b3", "c2": "#fff2f5", "lien": "Amazon creme anti cellulite"},
         {"nom": "Gant de massage", "pour": "Activer la circulation", "forme": "boite", "c1": "#8a8f99", "c2": "#f4f5f7", "lien": "Amazon gant de massage cellulite"},
     ]},
    {"id": "allergie", "titre": 'Allergies et pollen', "fallback": False,
     "mots": ['allerg', 'pollen', 'rhume des foins', 'acarien', 'poussiere'],
     "produits": [
         {'nom': "Spray d'eau de mer", 'pour': 'Rincer le pollen du nez', 'forme': 'spray', 'c1': '#5fa8d3', 'c2': '#e8f3fa', 'lien': 'Amazon spray eau de mer nasal'},
         {"nom": "Housse anti-acariens", "pour": "Oreiller et matelas", "forme": "boite", "c1": "#9aa7b5", "c2": "#f4f6f9", "lien": "Amazon housse anti acariens"},
         {'nom': "Purificateur d'air", 'pour': 'Chambre', 'forme': 'boite', 'c1': '#6aa7a0', 'c2': '#f2faf8', 'lien': 'Amazon purificateur air chambre'},
     ]},
    {"id": "intimite", "titre": 'Préservatifs et lubrifiants', "fallback": False,
     "mots": ['preservatif', 'contracep', 'rapport', 'lubrifi', 'ist'],
     "produits": [
         {"nom": "Préservatifs", "pour": "Protection IST et grossesse", "forme": "boite", "c1": "#c95d7a", "c2": "#fdf0f4", "lien": "Amazon preservatifs"},
         {'nom': "Gel lubrifiant à base d'eau", 'pour': 'Compatible préservatifs', 'forme': 'tube', 'c1': '#7d9fc9', 'c2': '#eef4fb', 'lien': 'Amazon gel lubrifiant base eau'},
     ]},
    {"id": "essentiels", "titre": "Les essentiels de l'armoire à pharmacie", "fallback": True,
     "mots": [],
     "produits": [
         {"nom": "Trousse de premiers secours", "pour": "Pansements, compresses, ciseaux", "forme": "boite", "c1": "#c95d5d", "c2": "#fdf0f0", "lien": "Amazon trousse premiers secours"},
         {"nom": "Thermomètre digital", "pour": "Prendre la température", "forme": "stick", "c1": "#5fa8d3", "c2": "#e8f3fa", "lien": "Amazon thermometre digital"},
         {"nom": "Sérum physiologique unidoses", "pour": "Nez, yeux, petits soins", "forme": "boite", "c1": "#3c7fb1", "c2": "#ffffff", "lien": "Amazon serum physiologique unidoses"},
         {"nom": "Crème hydratante visage", "pour": "Peau qui tiraille", "forme": "pot", "c1": "#9bc4b0", "c2": "#f7f3ec", "lien": "Amazon creme hydratante visage peau sensible"},
         {'nom': 'Crème solaire SPF 50', 'pour': "Toute l'année dehors", 'forme': 'tube', 'c1': '#e09b2d', 'c2': '#fff4e0', 'lien': 'Amazon creme solaire spf 50'},
         {"nom": "Gel hydroalcoolique", "pour": "Mains propres partout", "forme": "flacon", "c1": "#6aa7a0", "c2": "#f2faf8", "lien": "Amazon gel hydroalcoolique"},
     ]},
]
