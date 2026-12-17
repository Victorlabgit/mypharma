"""Télécharge les notices officielles (base de données publique des médicaments) et
garde, TELLES QU'ÉCRITES, les rubriques 1 (« dans quels cas ») et 2 (« informations à
connaître avant de prendre ») : contre-indications, précautions, interactions, grossesse.

La rubrique 3 (posologie, « comment prendre ») n'est JAMAIS extraite.

    python3 tools/bdpm_notices.py            # télécharge, extrait, écrit bons_usages_notices.json
    python3 tools/bdpm_notices.py --verifier # relit chaque ligne contre la notice en ligne

Liste des médicaments : CIS dans bons_usages.py (PRODUITS).
"""
import json, os, re, sys, urllib.request
from datetime import date
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from bons_usages import PRODUITS  # noqa: E402

SORTIE = os.path.join(ROOT, "bons_usages_notices.json")
URL = "https://base-donnees-publique.medicaments.gouv.fr/medicament/{}/extrait"


def page(cis):
    req = urllib.request.Request(URL.format(cis), headers={"User-Agent": "Mozilla/5.0 (mypharmaia.com)"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8")


def clean(t):
    t = t.replace("Redirection vers le haut de page", "")
    t = re.sub(r"\s+", " ", t).strip()
    return re.sub(r"^[·§]\s*", "", t)


def genre(titre):
    h = titre.lower().replace("’", "'")
    if re.match(r"(ne prenez jamais|n'utilisez jamais|ne donnez jamais)", h):
        return "contre"
    if "autres médicaments" in h:
        return "inter"
    if "grossesse" in h or "allaitement" in h:
        return "grossesse"
    return "precau"


def extraire(html, cis):
    s = BeautifulSoup(html, "html.parser")
    n = s.find(id="tabpanel-notice-panel")
    maj = clean(n.find("p", class_="DateNotif").get_text(" "))
    nom = clean(s.find("h3").get_text(" "))
    rub, pour, parties = None, [], []
    for p in n.find_all("p"):
        cls = (p.get("class") or [""])[0]
        x = clean(p.get_text(" "))
        if not x:
            continue
        if cls == "AmmAnnexeTitre1":
            rub = x[:2]
            continue
        if rub == "1.":
            if not x.startswith("Classe pharmacothérapeutique") and "Posologie" not in x:
                pour.append(x)
        elif rub == "2.":
            titre = cls in ("AmmCorpsTexteGras", "AmmAnnexeTitre2", "AmmAnnexeTitre3") and len(x) < 140 and not x.endswith(".")
            if titre:
                parties.append({"titre": x, "type": genre(x), "lignes": []})
                continue
            if not parties:
                parties.append({"titre": "", "type": "alerte", "lignes": []})
            parties[-1]["lignes"].append({"t": x, "puce": cls.startswith("AmmListePuces")})
    parties = [p for p in parties if p["lignes"]]
    return {"cis": cis, "nom": nom, "maj": maj.replace("ANSM - Mis à jour le :", "").strip(),
            "url": URL.format(cis) + "#tab-notice", "pour": pour, "parties": parties,
            "lu_le": date.today().isoformat()}


def verifier():
    """Chaque ligne affichée doit se retrouver mot pour mot dans la notice en ligne."""
    data = json.load(open(SORTIE, encoding="utf-8"))
    erreurs = 0
    for cis, d in data.items():
        s = BeautifulSoup(page(cis), "html.parser")
        n = s.find(id="tabpanel-notice-panel")
        txt = clean(n.get_text(" "))
        lignes = d["pour"] + [l["t"] for p in d["parties"] for l in p["lignes"]] + [p["titre"] for p in d["parties"] if p["titre"]]
        ko = [l for l in lignes if l not in txt]
        date_ok = d["maj"] in txt
        erreurs += len(ko) + (not date_ok)
        print(f"{cis} {d['nom']} : {len(lignes) - len(ko)}/{len(lignes)} lignes identiques, date {'ok' if date_ok else 'CHANGÉE'}")
        for l in ko:
            print("   ÉCART :", l[:120])
    print("RELECTURE OK" if not erreurs else f"RELECTURE : {erreurs} écart(s)")
    return erreurs


if __name__ == "__main__":
    if "--verifier" in sys.argv:
        sys.exit(1 if verifier() else 0)
    out = {}
    for p in PRODUITS:
        out[p["cis"]] = extraire(page(p["cis"]), p["cis"])
        print(p["cis"], out[p["cis"]]["nom"], out[p["cis"]]["maj"], len(out[p["cis"]]["parties"]), "parties")
    json.dump(out, open(SORTIE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
