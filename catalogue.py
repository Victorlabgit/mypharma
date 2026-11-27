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
     "mots": ["yeux", "oeil", "paupiere", "ecran"],
     "produits": [
         {"nom": "Sérum physiologique unidoses", "pour": "Rincer l'œil", "forme": "boite", "c1": "#3c7fb1", "c2": "#ffffff", "photo": "https://images.unsplash.com/photo-1648712789651-67268f1bb4bd", "lien": "Amazon serum physiologique"},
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
]
