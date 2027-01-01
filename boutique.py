"""Boutique (rayon en mode « site de vente ») et bannières publicitaires affiliées.

RÈGLES (ne pas enfreindre) :
- JAMAIS de médicament, ni dans les bannières ni dans la boutique (visa ANSM). Pas de pastilles pour la gorge,
  de baumes pectoraux, d'antiseptiques ni de lotions anti-poux : beaucoup sont des médicaments.
- Jamais de prix, de pourcentage de remise, de « promo » ou d'avis inventés : une bannière ne parle d'une
  opération commerciale (Black Friday, soldes…) que si elle est vérifiée sur le site du marchand, avec des
  dates de début et de fin. Bouton honnête : « Voir les prix sur Amazon ».
- Compléments alimentaires : jamais en bannière, jamais d'allégation santé.
- Visuel d'une bannière : TOUJOURS une vraie photo (Unsplash sous licence, sans marque visible) ou la création
  officielle du marchand fournie par Awin (logo, bannière). Jamais de dessin ni de pictogramme.
- Chaque bannière porte la mention « Publicité · lien affilié » et renvoie vers /liens-affilies.html.

PROMOS : bannières (bandeau du haut sur toutes les pages + carrousel). Champs : id, titre, texte, cta, q (recherche
Amazon) ou lien (clé de LINKS, ex. un programme Awin validé), photo (Unsplash sous licence), c1/c2 (couleurs),
debut/fin (ISO, inclus ; fin None = permanente). Une bannière expirée disparaît au build suivant (le site est
reconstruit chaque jour par la tâche « contenu du jour »). Dès qu'un programme Awin est validé, on peut ajouter
sa bannière officielle (créations fournies par Awin) via « lien ».

EXTRA : produits de la boutique en plus de ceux du rayon conseil (catalogue.py). Même règles que catalogue.py.
"""
import re
import unicodedata
from datetime import date

from catalogue import RAYONS

TODAY = date.today().isoformat()
UNS = "https://images.unsplash.com/"

UNIVERS = [
    ("hiver", "Rhume & hiver", ["nez", "gorge", "fievre", "allergie", "levres"]),
    ("visage", "Visage & beauté", ["rides", "taches", "acne", "rougeurs"]),
    ("corps", "Corps & peau", ["peau", "pieds", "transpi", "jambes", "rasage"]),
    ("bebe", "Bébé & maman", ["bebe", "grossesse"]),
    ("cheveux", "Cheveux", ["cheveux", "poux"]),
    ("soins", "Premiers soins", ["plaie", "piqures", "muscles", "essentiels"]),
    ("soleil", "Soleil", ["soleil"]),
    ("bouche", "Dents & yeux", ["bouche", "yeux"]),
    ("bienetre", "Sommeil & bien-être", ["sommeil", "forme", "digestion"]),
    ("intime", "Hygiène intime", ["intime", "intimite"]),
]
UNIV_OF = {rid: uid for uid, _, rids in UNIVERS for rid in rids}
UNIV_T = {uid: t for uid, t, _ in UNIVERS}

PROMOS = [
    {"id": "noel", "titre": "Noël : offrez du soin", "texte": "Coffrets soins visage, mains et corps : des idées cadeaux utiles à glisser sous le sapin.",
     "cta": "Voir les coffrets", "q": "coffret cadeau soin cosmetique", "photo": UNS + "photo-1599336299664-a8c1eed19ca9",
     "c1": "#7d1f2b", "c2": "#1f5c44", "debut": "2026-11-30", "fin": "2026-12-24", "barre": "Idées cadeaux de Noël : coffrets soins"},
    {"id": "optical", "titre": "Lunettes et lentilles", "texte": "Lunettes de vue, de lecture, de soleil et lentilles de contact : voir le choix d'Optical Center.",
     "cta": "Voir chez Optical Center", "lien": "Optical Center lunettes de vue", "photo": UNS + "photo-1614715838608-dd527c46231d",
     "c1": "#1f3a5c", "c2": "#3c7fb1", "debut": "2026-11-30", "fin": None, "barre": "Lunettes et lentilles : voir chez Optical Center"},
    {"id": "flaconi", "titre": "Soins visage, corps et cheveux", "texte": "Sérums, crèmes, soins solaires et soins capillaires de grandes marques : voir le choix de Flaconi.",
     "cta": "Voir chez Flaconi", "lien": "Flaconi soin anti-âge", "photo": UNS + "photo-1748543668687-624e058c367c",
     "c1": "#2b2b3a", "c2": "#a3889e", "debut": "2026-12-02", "fin": None, "barre": "Soins visage, corps et cheveux : voir chez Flaconi"},
    {"id": "froid", "titre": "Spécial froid : lèvres et mains", "texte": "Baumes, crèmes réparatrices et soins nourrissants pour traverser l'hiver.",
     "cta": "Voir la sélection", "q": "creme mains reparatrice baume levres", "photo": UNS + "photo-1759526997116-c8f4f2431869",
     "c1": "#1f4e6e", "c2": "#3c7fb1", "debut": "2026-11-01", "fin": "2027-02-28", "barre": "Spécial froid : soins lèvres et mains"},
    {"id": "trousse", "titre": "Votre trousse de secours est-elle complète ?", "texte": "Pansements, compresses, thermomètre, tire-tique : l'essentiel pour toute la famille.",
     "cta": "Voir les trousses", "q": "trousse premiers secours", "photo": UNS + "photo-1609840534277-88833ef3ddeb",
     "c1": "#16482f", "c2": "#2fa36b", "debut": None, "fin": None, "barre": "Trousse de secours : l'essentiel de la famille"},
    {"id": "bebe", "titre": "La salle de bain de bébé", "texte": "Liniment, crème pour le change, mouche-bébé, thermomètre : les basiques des jeunes parents.",
     "cta": "Voir les soins bébé", "q": "soin bebe liniment creme change", "photo": UNS + "photo-1559743344-950d2d9458cc",
     "c1": "#8a5a2b", "c2": "#d9a23b", "debut": None, "fin": None, "barre": "Soins de bébé : les basiques"},
]

# (univers, nom, pour, forme, c1, c2, recherche Amazon)
EXTRA = [
    ("hiver", "Bol inhalateur", "Inhalations de vapeur d'eau", "pot", "#5fa8d3", "#e8f3fa", "bol inhalateur"),
    ("hiver", "Mouchoirs en tissu lavables", "Alternative réutilisable", "boite", "#9bc4b0", "#f7f3ec", "mouchoirs tissu lavables"),
    ("hiver", "Infusion gingembre-citron", "Boisson chaude de l'hiver", "boite", "#d9a23b", "#fbf1dc", "infusion gingembre citron"),
    ("hiver", "Thermomètre frontal sans contact", "Prendre la température sans réveiller", "stick", "#3c7fb1", "#eef5fb", "thermometre frontal infrarouge"),
    ("hiver", "Gommage lèvres", "Lèvres desquamées", "pot", "#d77a8a", "#fff0f3", "gommage levres"),
    ("visage", "Démaquillant biphasé yeux", "Maquillage waterproof", "flacon", "#7d6bb0", "#f2effa", "demaquillant biphase yeux"),
    ("visage", "Cotons démaquillants lavables", "Démaquillage zéro déchet", "boite", "#c9a96e", "#fbf6ec", "cotons demaquillants lavables"),
    ("visage", "Crème hydratante peau sèche", "Visage qui tiraille", "pot", "#6aa7a0", "#f2faf8", "creme hydratante visage peau seche"),
    ("visage", "Masque à l'argile", "Peaux mixtes à grasses", "pot", "#8fa37a", "#f1f4ea", "masque argile visage"),
    ("visage", "Gel nettoyant peau sensible", "Toilette du visage en douceur", "tube", "#7fb9c9", "#f0f8fb", "gel nettoyant visage peau sensible"),
    ("corps", "Gel douche surgras", "Peaux sèches", "flacon", "#8fb39a", "#f3f8f4", "gel douche surgras peau seche"),
    ("corps", "Pain dermatologique surgras", "Se laver sans savon classique", "boite", "#a7c4b5", "#ffffff", "pain surgras dermatologique"),
    ("corps", "Lait corps hydratant", "Hydratation quotidienne", "flacon", "#6aa7a0", "#f2faf8", "lait corps hydratant peau sensible"),
    ("corps", "Gant exfoliant", "Gommage du corps", "boite", "#c98f7a", "#fff4ef", "gant exfoliant corps"),
    ("corps", "Coupe-ongles inox", "Ongles des mains et des pieds", "stick", "#7a8a82", "#f1f3f2", "coupe ongles inox"),
    ("bebe", "Gel lavant bébé", "Bain et toilette", "flacon", "#e9b44c", "#fff7e6", "gel lavant bebe peau sensible"),
    ("bebe", "Lingettes bébé à l'eau", "Change en déplacement", "boite", "#9cc7d9", "#f2f9fc", "lingettes bebe eau"),
    ("bebe", "Thermomètre de bain", "Vérifier l'eau du bain", "stick", "#5fa8d3", "#e8f3fa", "thermometre de bain bebe"),
    ("bebe", "Brosse à cheveux bébé", "Croûtes de lait, cheveux fins", "stick", "#d9a23b", "#fbecd6", "brosse cheveux bebe douce"),
    ("bebe", "Crème visage bébé", "Joues rougies par le froid", "pot", "#e98a6b", "#fff1ea", "creme visage bebe froid"),
    ("bebe", "Coussinets d'allaitement lavables", "Allaitement", "boite", "#c9a96e", "#fbf6ec", "coussinets allaitement lavables"),
    ("cheveux", "Shampoing sec", "Entre deux shampoings", "spray", "#a68bb8", "#f6f0fa", "shampoing sec"),
    ("cheveux", "Masque cheveux secs", "Cheveux secs ou abîmés", "pot", "#b07a5a", "#f8efe9", "masque cheveux secs"),
    ("cheveux", "Après-shampoing démêlant", "Cheveux longs ou bouclés", "flacon", "#8fb39a", "#f3f8f4", "apres shampoing demelant"),
    ("soins", "Sparadrap", "Maintenir une compresse", "boite", "#c9a96e", "#fbf6ec", "sparadrap rouleau"),
    ("soins", "Bande cohésive", "Maintien sans épingle", "boite", "#3c7fb1", "#eef5fb", "bande cohesive"),
    ("soins", "Pince à échardes", "Retirer une écharde", "stick", "#7a8a82", "#f1f3f2", "pince a echarde"),
    ("soins", "Gants nitrile jetables", "Soins et trousse de secours", "boite", "#5f8fc0", "#eef4fb", "gants nitrile jetables"),
    ("soins", "Couverture de survie", "Trousse de voiture ou de rando", "boite", "#c9a24b", "#fbf3df", "couverture de survie"),
    ("soins", "Pilulier semainier", "Organiser ses prises", "boite", "#2fa36b", "#eaf7f0", "pilulier semainier"),
    ("soins", "Ciseaux à pansements", "Couper bandes et compresses", "stick", "#7a8a82", "#f1f3f2", "ciseaux pansement"),
    ("soleil", "Crème solaire enfant SPF 50+", "Peau des enfants", "tube", "#f0a64a", "#fff6e8", "creme solaire enfant spf 50"),
    ("soleil", "Stick solaire SPF 50", "Nez, oreilles, cicatrices", "stick", "#e98a6b", "#fff1ea", "stick solaire spf 50"),
    ("soleil", "Lunettes de soleil enfant", "Filtre UV catégorie 3", "boite", "#3c7fb1", "#eef5fb", "lunettes soleil enfant uv 400"),
    ("bouche", "Dentifrice dents sensibles", "Sensibilité au froid", "tube", "#5fa8d3", "#e8f3fa", "dentifrice dents sensibles"),
    ("bouche", "Fil dentaire", "Nettoyage entre les dents", "boite", "#2fa36b", "#eaf7f0", "fil dentaire"),
    ("bouche", "Bain de bouche sans alcool", "Haleine fraîche", "flacon", "#7fb9c9", "#f0f8fb", "bain de bouche sans alcool"),
    ("bouche", "Brosse à dents électrique", "Brossage minuté", "stick", "#3c7fb1", "#eef5fb", "brosse a dents electrique"),
    ("bouche", "Hydropulseur", "Gencives et appareils dentaires", "boite", "#5fa8d3", "#e8f3fa", "hydropulseur dentaire"),
    ("bienetre", "Oreiller ergonomique", "Nuque et sommeil", "boite", "#8a9ec9", "#f0f3fa", "oreiller ergonomique"),
    ("bienetre", "Réveil lumineux", "Réveil en douceur", "boite", "#e9b44c", "#fff7e6", "reveil lumineux simulateur aube"),
    ("bienetre", "Coussin cervical de voyage", "Train, avion, voiture", "boite", "#7d6bb0", "#f2effa", "coussin cervical voyage"),
    ("intime", "Coupe menstruelle", "Règles, réutilisable", "boite", "#d77a8a", "#fff0f3", "coupe menstruelle"),
    ("intime", "Serviettes en coton bio", "Règles, peau sensible", "boite", "#9bc4b0", "#f7f3ec", "serviettes hygieniques coton bio"),
    ("intime", "Culottes menstruelles", "Règles, lavables", "boite", "#a68bb8", "#f6f0fa", "culotte menstruelle"),
]


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def promos_actives():
    return [p for p in PROMOS if (not p["debut"] or p["debut"] <= TODAY) and (not p["fin"] or TODAY <= p["fin"])]


def produits():
    """Tous les produits de la boutique, dédoublonnés par lien : dict(nom, pour, forme, c1, c2, photo, lien, univ, rayons)."""
    out, seen = [], {}
    for r in RAYONS:
        for p in r["produits"]:
            if p["lien"] in seen:
                seen[p["lien"]]["rayons"].append(r["id"])
                continue
            d = {**{k: p.get(k, "") for k in ("nom", "pour", "forme", "c1", "c2", "photo", "lien")},
                 "univ": UNIV_OF.get(r["id"], "soins"), "rayons": [r["id"]]}
            seen[p["lien"]] = d
            out.append(d)
    for uid, nom, pour, forme, c1, c2, q in EXTRA:
        key = "Amazon " + q
        if key in seen:
            continue
        d = {"nom": nom, "pour": pour, "forme": forme, "c1": c1, "c2": c2, "photo": "", "lien": key, "univ": uid, "rayons": []}
        seen[key] = d
        out.append(d)
    return out


RAYON_FORCE = [("bouton de fievre", "levres"), ("bouchons d'oreilles", "sommeil"), ("bouchon de cerumen", "essentiels"), ("anneau de dentition", "bebe"), ("ampoule au pied", "plaie"),
               ("trousse a pharmacie de voyage", "essentiels"),
               ("fatigue", "sommeil"),
               ("automedication", "essentiels"), ("protection periodique", "intime")]


def rayon_pour_texte(texte, titre=""):
    """Rayon dont les mots-clés reviennent le plus dans un article ou un guide. Le titre pèse très lourd, et un mot
    croisé une seule fois en passant ne suffit pas ; défaut : les essentiels de l'armoire à pharmacie."""
    t, h = norm(texte), norm(titre)
    for expression, rayon in RAYON_FORCE:  # titres où un mot-clé trompe
        if expression in h:
            return rayon
    best, score = "essentiels", 9
    for r in RAYONS:
        s = 0
        for m in r["mots"]:
            pat = re.compile(r"(?<![a-z])" + re.escape(m))  # début de mot : « uv » ne doit pas trouver « couvrir »
            s += len(pat.findall(t)) + 25 * len(pat.findall(h))
        if s > score:
            best, score = r["id"], s
    return best
