"""Outil « Bons usages » (/bons-usages/) — décision de Victor du 17/12/2026.

Principe : l'internaute choisit une situation, puis un médicament courant sans ordonnance.
La page affiche les rubriques 1 et 2 de la notice officielle TELLES QU'ÉCRITES (base de
données publique des médicaments), avec le lien source et la date de mise à jour.

Règles (ne jamais les assouplir) :
- AUCUN lien affilié, aucune pub, aucun bouton d'achat sur cette page (règle absolue de la
  marque : jamais de lien affilié vers un médicament). L'en-tête de la page n'a pas le
  bandeau promo.
- Aucune posologie : la rubrique 3 des notices n'est jamais extraite.
- Aucun avis personnalisé, aucun calcul. Chaque résultat finit par « Demandez conseil à votre
  pharmacien » ; les signes d'alerte (sources ameli) finissent par « Appelez le 15 ».
- Interactions entre deux médicaments : affichées seulement si la notice de l'un des deux
  les mentionne (recherche des mots de TERMES dans la rubrique 2) ; sinon « information non
  disponible, demandez à votre pharmacien ».
- Avant publication : `python3 tools/bdpm_notices.py --verifier` (relit chaque ligne contre
  la notice en ligne) puis relecture humaine des signes d'alerte contre les pages ameli.
- Ajouter un médicament : vérifier qu'il est sans ordonnance (absent de CIS_CPD), ajouter son
  CIS dans PRODUITS, relancer `python3 tools/bdpm_notices.py`, puis vérifier.
"""
import json
import os
import re

ICI = os.path.dirname(os.path.abspath(__file__))

# substance : clé de TERMES ; tous sans ordonnance (vérifié dans CIS_CPD_bdpm.txt le 17/12/2026)
PRODUITS = [
    {"cis": "63368332", "court": "Doliprane 500 mg, comprimé", "substance": "paracetamol"},
    {"cis": "60234100", "court": "Doliprane 1000 mg, comprimé", "substance": "paracetamol"},
    {"cis": "66477582", "court": "Doliprane 2,4 %, suspension buvable (enfant)", "substance": "paracetamol"},
    {"cis": "68634000", "court": "Advil 200 mg, comprimé enrobé", "substance": "ibuprofene"},
    {"cis": "61902232", "court": "Advilmed enfants et nourrissons 20 mg/ml", "substance": "ibuprofene"},
    {"cis": "68799614", "court": "Aspirine du Rhône 500 mg, comprimé", "substance": "aspirine"},
    {"cis": "69835020", "court": "Humex allergie cétirizine 10 mg", "substance": "cetirizine"},
    {"cis": "68728738", "court": "Humex allergie loratadine 10 mg", "substance": "loratadine"},
]

SUBSTANCES = {"paracetamol": "paracétamol", "ibuprofene": "ibuprofène", "aspirine": "aspirine (acide acétylsalicylique)",
              "cetirizine": "cétirizine", "loratadine": "loratadine"}

# mots cherchés dans la notice de l'AUTRE médicament
TERMES = {
    "paracetamol": ["paracétamol"],
    "ibuprofene": ["ibuprofène", "anti-inflammatoires non stéroïdiens", "anti-inflammatoire non stéroïdien", "AINS", "antipyrétique"],
    "aspirine": ["aspirine", "acide acétylsalicylique", "antipyrétique"],
    "cetirizine": ["cétirizine", "antihistaminique"],
    "loratadine": ["loratadine", "antihistaminique"],
}

URG = "Appelez le 15 (ou le 112)."

SITUATIONS = [
    {"id": "rhume", "titre": "Rhume (adulte)", "produits": ["63368332", "60234100", "68634000", "68799614"],
     "alerte": {"intro": "Consultez rapidement un médecin en cas :",
                "items": ["de maux de tête intenses ;", "de vomissements ;", "de température élevée (> à 38.5° C) ;",
                          "de difficultés à respirer ou à avaler ;",
                          "d’aggravation brutale de vos symptômes ou si ceux-ci ne régressent pas en 15 à 20 jours."],
                "source": "ameli.fr — Rhinopharyngite ou rhume de l’adulte : que faire et quand consulter ?",
                "url": "https://www.ameli.fr/assure/sante/themes/rhinopharyngite-adulte/que-faire-quand-consulter",
                "date": "05 février 2026", "urgence": "Difficulté à respirer : " + URG}},
    {"id": "fievre-enfant", "titre": "Fièvre de l’enfant", "produits": ["66477582", "61902232"],
     "alerte": {"intro": "Consultez en urgence si la fièvre concerne votre nourrisson de moins de trois mois ou si votre enfant, quel que soit son âge, présente :",
                "items": ["une température élevée (supérieure à 40 °C) ;",
                          "un état général qui se dégrade (il ne mange plus, refuse de boire, il est somnolent, il réagit lorsque vous le stimulez, ses cris sont faibles, sa peau est marbrée) ;",
                          "des maux de tête importants, une raideur de la nuque, des vomissements ;",
                          "une déshydratation (muqueuses sèches, urines moins fréquentes...) ;",
                          "des maux de ventre et une diarrhée abondante ;",
                          "une respiration difficile (respiration rapide et plus courte, pauses respiratoires, respiration irrégulière, signes de lutte respiratoire avec battements des narines, espaces se creusant entre ses côtes et au-dessus de ses clavicules)."],
                "source": "ameli.fr — Votre enfant a de la fièvre : que faire et quand consulter ?",
                "url": "https://www.ameli.fr/assure/sante/themes/fievre-enfant/bons-reflexes-cas-faut-consulter",
                "date": "03 septembre 2024", "urgence": "Fièvre chez un bébé de moins de 3 mois, difficulté à respirer : " + URG}},
    {"id": "douleur", "titre": "Douleur (adulte)", "produits": ["63368332", "60234100", "68634000", "68799614"],
     "alerte": {"intro": "",
                "items": ["L'infarctus du myocarde ou crise cardiaque nécessite une prise en charge urgente. Devant une douleur thoracique en étau et diffusant dans les bras et mâchoires ou en présence de signes moins caractéristiques : douleur isolée d'un bras, malaise..., n'hésitez pas à appeler le 15 ou le 112."],
                "source": "ameli.fr — Reconnaître un infarctus (ou crise cardiaque) et agir au plus vite",
                "url": "https://www.ameli.fr/assure/sante/themes/infarctus-myocarde/reconnaitre-infarctus-agir",
                "date": "05 juin 2026", "urgence": "Douleur dans la poitrine, malaise : " + URG}},
    {"id": "allergie", "titre": "Allergie saisonnière", "produits": ["69835020", "68728738"],
     "alerte": {"intro": "",
                "items": ["Le choc anaphylactique touche les systèmes : cardio-vasculaire : troubles du rythme cardiaque ; respiratoire : crise d'asthme ; digestif : vomissements ; cutanéo-muqueux : œdème et urticaire.",
                          "En l'absence d'un traitement d'urgence adapté (injection d'adrénaline en intra-musculaire) et d'une hospitalisation, le choc anaphylactique comporte un risque vital."],
                "source": "ameli.fr — Allergie : symptômes et diagnostic",
                "url": "https://www.ameli.fr/assure/sante/themes/allergie/symptomes-diagnostic",
                "date": "15 juin 2026", "urgence": "Gonflement du visage, difficulté à respirer, malaise : " + URG}},
    {"id": "bebe", "titre": "Bébé de moins de 6 mois", "produits": ["66477582", "61902232"],
     "alerte": None, "meme_alerte": "fievre-enfant"},
    {"id": "grossesse", "titre": "Grossesse", "produits": ["63368332", "60234100", "68634000", "68799614", "69835020", "68728738"],
     "grossesse_dabord": True,
     "alerte": {"intro": "Si vous êtes enceinte, consultez en urgence si certains symptômes apparaissent après 20 semaines d'aménorrhée (18 semaines de grossesse) :",
                "items": ["saignements vaginaux ;", "maux de tête (céphalées) ;",
                          "troubles de la vision : sensibilité anormale à la lumière, tâches ou zones de brillance devant les yeux (phosphènes), vision trouble, diplopie (vision double), etc. ;",
                          "douleurs abdominales en barre, nausées, vomissements ;", "acouphènes ;", "diminution de la quantité des urines ;",
                          "œdèmes avec gonflement du visage et prise de poids rapide, en quelques jours."],
                "source": "ameli.fr — Symptômes, diagnostic et évolution de la pré-éclampsie",
                "url": "https://www.ameli.fr/assure/sante/devenir-parent/grossesse/difficultes-et-maladies-pendant-la-grossesse/preeclampsie/diagnostic-evolution",
                "date": "24 juillet 2025", "urgence": "Signe grave ou doute : " + URG}},
]

# hors de la sous-partie « Autres médicaments », une ligne ne compte que si elle parle de prise
# simultanée ; et jamais les lignes de présentation du médicament lui-même
_PRISE = re.compile(r"(en même temps|d.autres médicaments|association d.un autre médicament|traitement concomitant|prise d.un traitement|notices des autres médicaments)", re.I)
_PAS_INTER = re.compile(r"^(Ce médicament contient (un|du|de l)|Si vous envisagez une grossesse|En effet, les AINS)", re.I)


def notices():
    with open(os.path.join(ICI, "bons_usages_notices.json"), encoding="utf-8") as f:
        return json.load(f)


def _extraits(notice, termes):
    """Lignes de la rubrique 2 de `notice` qui citent l'un des `termes` (mot entier)."""
    pat = re.compile(r"(?<![\wÀ-ÿ])(" + "|".join(re.escape(t) for t in termes) + r")(?![\wÀ-ÿ])", re.I)
    out = []
    for p in notice["parties"]:
        for l in p["lignes"]:
            if pat.search(l["t"]) and not _PAS_INTER.match(l["t"]) and not l["t"].endswith(":") and (p["type"] == "inter" or _PRISE.search(l["t"])):
                out.append({"rubrique": p["titre"] or "Encadré de la rubrique 2", "t": l["t"], "_i": p["type"] != "inter"})
    out.sort(key=lambda e: e["_i"])  # la sous-partie « Autres médicaments » d'abord
    for e in out:
        del e["_i"]
    return out


def interactions():
    """Pour chaque paire, les extraits des deux notices qui citent l'autre médicament."""
    n = notices()
    sub = {p["cis"]: p["substance"] for p in PRODUITS}
    res = {}
    for a in PRODUITS:
        for b in PRODUITS:
            if a["cis"] >= b["cis"]:
                continue
            ex = []
            for x, y in ((a["cis"], b["cis"]), (b["cis"], a["cis"])):
                e = _extraits(n[x], TERMES[sub[y]])
                if e:
                    ex.append({"cis": x, "extraits": e})
            res[a["cis"] + "-" + b["cis"]] = ex
    return res
