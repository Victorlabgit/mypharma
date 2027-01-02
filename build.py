#!/usr/bin/env python3
"""Générateur du site (site statique publié par GitHub Pages depuis docs/, branche main).

Usage : python3 build.py   (puis rm -rf __pycache__)

- Marque, domaine : BRAND / SITE / EMAIL ci-dessous (le nom définitif n'est pas encore choisi :
  tout le site suit ces constantes).
- Accueil = l'officine interactive (pharmacienne virtuelle, une IA sans prénom) + guides, Journal, newsletter.
  Code de l'officine : docs/css/officine.css et docs/js/officine.js. API : API_URL (Worker Cloudflare).
- Rayon conseil (produits proposés après une réponse) : catalogue.py. JAMAIS de médicament.
- Guides comparatifs : content.py (GUIDES) → /guides/. Journal : blog.py (POSTS) → /journal/.
- Liens sortants / affiliés : LINKS ci-dessous. Dans les textes : {{lien:Clé}} ou {{lien:Clé|texte}}.
  Amazon : {"amazon": "mots-clés"} ou {"asin": "B0..."} → affilié dès que AMAZON_TAG est rempli.
  Awin : {"awin": <id marchand>, "url": "<page produit>"} → lien cread.php dès que AWIN_ID est rempli.
  Les liens affiliés reçoivent rel="sponsored nofollow noopener", la mention « Contient des liens
  affiliés » et le suivi Umami data-umami-event="affiliate-click" (propriété "product").

Règles : aucun nom de personne ; jamais de prix / avis / tests / chiffres inventés ; sources
officielles (ameli.fr, ansm.sante.fr, santepubliquefrance.fr, service-public.gouv.fr, has-sante.fr) ;
aucune publicité pour un médicament ; la pharmacienne virtuelle est une IA (sans prénom), jamais présentée comme pharmacienne diplômée.
Ne jamais supprimer docs/google*.html (vérification Search Console) ni docs/CNAME.
"""
import hashlib, html, json, os, re
from datetime import date
from urllib.parse import quote_plus

from content import GUIDES
from blog import POSTS
from catalogue import RAYONS
from rayons_pages import PAGES_RAYON
import bons_usages as BU
import photos as PH
from boutique import UNIVERS, UNIV_OF, UNIV_T, promos_actives, produits, rayon_pour_texte, norm

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")

# ---------------------------------------------------------------- configuration
BRAND = "My Pharma IA"                       # nom provisoire
TAGLINE = "Votre pharmacienne virtuelle"
SITE = "https://mypharmaia.com"
BASE = ""                                  # préfixe des chemins si le site est servi dans un sous-dossier
EMAIL = "contact@mypharmaia.com"            # redirigée vers Gmail (Forward Email, DNS IONOS)
API_URL = "https://mypharma.victor-andre-wagner.workers.dev"
POSTAL = "257 Rue du Faubourg Saint-Honoré, 75008 Paris, France"

UMAMI_ID = ""                                # Umami Cloud (EU) : id du site, vide = pas de script
UMAMI_SRC = "https://cloud.umami.is/script.js"
# Newsletter : formulaire Brevo (compte dédié My Pharma IA, liste « My Pharma IA — La Lettre »,
# double opt-in). URL d'envoi = attribut action du code « HTML » du formulaire Brevo
# (https://xxxx.sibforms.com/serve/...). Vide = bloc newsletter masqué.
NEWSLETTER_BREVO_URL = "https://52070db1.sibforms.com/serve/MUIFAPD0TFGW_zB1qDGP_Q4uM0TPQgP7km8R3u5B2upmAPak1chwDxDhrxClxSxhwjWIcJE7Xi_kPJpHh8KD72cjjtGlzb24vaamado6vwpcKh7PL0fKS0g4bEtRMOf0BV41LB44lPFZWH62sLukqeLfUUQ1PAac84f0wMXRrmH7dAthJ4zV9-vEVmfk76AiXx3ho9EOxPKrcOf7Eg=="
NEWSLETTER_NAME = "La Lettre de My Pharma IA"
NEWSLETTER_ACTIVE = False                    # la Lettre n'est pas envoyée (0 abonné) : bloc d'inscription masqué ; True = le réafficher

SOCIAL = {"instagram": "https://www.instagram.com/mypharmaia/", "facebook": "https://www.facebook.com/profile.php?id=61597195102167", "linkedin": "https://www.linkedin.com/company/mypharmaia/"}

AMAZON_TAG = "mypharmaia-21"                            # ex. "xxxxx-21" (Amazon Partenaires, amazon.fr)
AWIN_ID = "3169293"                               # identifiant éditeur Awin
AMAZON_MENTION = f"En tant que Partenaire Amazon, {BRAND} réalise un bénéfice sur les achats remplissant les conditions requises."

LINKS = {
    # Officiel (non affilié)
    "Ameli": {"url": "https://www.ameli.fr/", "aff": False},
    "ANSM": {"url": "https://ansm.sante.fr/", "aff": False},
    "Santé publique France": {"url": "https://www.santepubliquefrance.fr/", "aff": False},
    "3237 pharmacie de garde": {"url": "https://www.3237.fr/", "aff": False},
    # Awin (annonceurs approuvés)
    "Optical Center entretien lentilles": {"awin": 13327, "url": "https://www.optical-center.fr/produits_entretien_lentilles", "marchand": "Optical Center"},
    "Optical Center lunettes lecture": {"awin": 13327, "url": "https://www.optical-center.fr/lunettes-de-vue/?var47=47", "marchand": "Optical Center"},
    "Optical Center lunettes de vue": {"awin": 13327, "url": "https://www.optical-center.fr/lunettes-de-vue", "marchand": "Optical Center"},
    "Optical Center lentilles": {"awin": 13327, "url": "https://www.optical-center.fr/lentilles-de-contact", "marchand": "Optical Center"},
    "Optical Center lunettes de soleil": {"awin": 13327, "url": "https://www.optical-center.fr/lunettes-de-soleil", "marchand": "Optical Center"},
    # Momcozy FR (Awin 82543, accepté le 29/12/2026) : puériculture et maternité, jamais de médicament
    "Momcozy mouche-bébé électrique": {"awin": 82543, "url": "https://fr.momcozy.com/collections/nasal-aspirator", "marchand": "Momcozy"},
    "Momcozy coussin de grossesse": {"awin": 82543, "url": "https://fr.momcozy.com/collections/momcozy-pregnancy-pillows", "marchand": "Momcozy"},
    # Flaconi FR (Awin 87361, accepté le 01/12/2026) : soins visage, corps, cheveux, solaires, homme — jamais de médicament
    "Flaconi soin anti-âge": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/soin-anti-age/", "marchand": "Flaconi"},
    "Flaconi sérum visage": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/serum-pour-le-visage/", "marchand": "Flaconi"},
    "Flaconi crème de nuit": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/creme-de-nuit/", "marchand": "Flaconi"},
    "Flaconi contour des yeux": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/creme-contour-des-yeux/", "marchand": "Flaconi"},
    "Flaconi huile visage": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/huile-visage/", "marchand": "Flaconi"},
    "Flaconi masque tissu": {"awin": 87361, "url": "https://www.flaconi.fr/trend/masque-visage-tissu/", "marchand": "Flaconi"},
    "Flaconi gommage visage": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/gommage-visage/", "marchand": "Flaconi"},
    "Flaconi crème solaire visage": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/creme-solaire-visage/", "marchand": "Flaconi"},
    "Flaconi gel nettoyant": {"awin": 87361, "url": "https://www.flaconi.fr/trend/gel-nettoyant/", "marchand": "Flaconi"},
    "Flaconi peau à imperfections": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/soin-peau-a-imperfections/", "marchand": "Flaconi"},
    "Flaconi crème solaire": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/creme-solaire/", "marchand": "Flaconi"},
    "Flaconi après-soleil": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/apres-soleil/", "marchand": "Flaconi"},
    "Flaconi shampoing antipelliculaire": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/shampoing-anti-pelliculaire/", "marchand": "Flaconi"},
    "Flaconi shampoing": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/shampoing/", "marchand": "Flaconi"},
    "Flaconi sérum cheveux": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/serum-cheveux/", "marchand": "Flaconi"},
    "Flaconi huile cheveux": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/huile-cheveux/", "marchand": "Flaconi"},
    "Flaconi brosse démêlante": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/brosse-tangle/", "marchand": "Flaconi"},
    "Flaconi crème mains": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/creme-pour-les-mains/", "marchand": "Flaconi"},
    "Flaconi soin lèvres": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/soin-levres/", "marchand": "Flaconi"},
    "Flaconi soin des pieds": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/soin-des-pieds/", "marchand": "Flaconi"},
    "Flaconi déodorant": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/deodorant/", "marchand": "Flaconi"},
    "Flaconi gel de rasage": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/gel-de-rasage/", "marchand": "Flaconi"},
    "Flaconi baume après-rasage": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/baume-apres-rasage/", "marchand": "Flaconi"},
    "Flaconi huile à barbe": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/huile-barbe/", "marchand": "Flaconi"},
    "Flaconi anti-cellulite": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/soins-anti-cellulite/", "marchand": "Flaconi"},
    "Flaconi crème hydratante": {"awin": 87361, "url": "https://www.flaconi.fr/categorie/creme-hydratante/", "marchand": "Flaconi"},
}
# Produits du rayon conseil (catalogue.py) : une entrée Amazon par recherche.
_SEARCH = {
    "Amazon spray eau de mer": "spray eau de mer nasal", "Amazon serum physiologique": "serum physiologique unidoses",
    "Amazon mouchoirs doux": "mouchoirs extra doux", "Amazon miel de thym": "miel de thym",
    "Amazon tisane thym": "tisane thym citron", "Amazon humidificateur air chambre": "humidificateur air chambre",
    "Amazon creme solaire spf 50": "creme solaire spf 50", "Amazon apres soleil": "lait apres soleil",
    "Amazon brumisateur eau thermale": "brumisateur eau thermale", "Amazon creme emolliente peau seche": "creme emolliente peau seche",
    "Amazon huile lavante surgras": "huile lavante surgras", "Amazon creme mains reparatrice": "creme mains reparatrice",
    "Amazon baume levres": "baume levres nourrissant", "Amazon stick levres spf 50": "stick levres spf 50",
    "Amazon liniment oleo calcaire": "liniment oleo calcaire", "Amazon creme change bebe": "creme change bebe",
    "Amazon mouche bebe": "mouche bebe", "Amazon thermometre digital": "thermometre digital",
    "Amazon gourde isotherme": "gourde isotherme", "Amazon coussin chauffant graines": "coussin chauffant graines",
    "Amazon poche chaud froid": "poche chaud froid reutilisable", "Amazon pansements assortis": "pansements assortis",
    "Amazon pansement ampoule": "pansement ampoule pied", "Amazon compresses steriles": "compresses steriles",
    "Amazon bouchons oreilles mousse": "bouchons oreilles mousse", "Amazon masque de nuit": "masque de nuit occultant",
    "Amazon tisane tilleul verveine": "tisane tilleul verveine", "Amazon brosse a dents extra souple": "brosse a dents extra souple",
    "Amazon brossettes interdentaires": "brossettes interdentaires", "Amazon lingettes paupieres": "lingettes nettoyantes paupieres",
    "Amazon tire tique": "tire tique", "Amazon moustiquaire lit": "moustiquaire lit", "Amazon peigne anti poux metal": "peigne anti poux metal",
    "Amazon thermometre auriculaire": "thermometre auriculaire infrarouge", "Amazon thermometre frontal infrarouge": "thermometre frontal infrarouge",
    "Amazon thermometre gallium": "thermometre sans mercure gallium",
    "Amazon gants menage doublure coton": "gants menage doublure coton",
    "Amazon pansement ampoule hydrocolloide": "pansement hydrocolloide ampoule",
    "Amazon sutures cutanees adhesives": "sutures cutanees adhesives",
    "Amazon pansement hydrocolloide brulure": "pansement hydrocolloide brulure",
    "Amazon boite rangement medicaments": "boite rangement medicaments couvercle",
    "Amazon trousse isotherme medicaments": "trousse isotherme medicaments",
    "Amazon bouillotte housse": "bouillotte eau housse",
    "Amazon coussin chauffant electrique": "coussin chauffant electrique arret automatique",
    "Amazon patch chauffant": "patch chauffant dos",
    "Amazon poire nasale bebe": "poire nasale bebe",
    "Amazon mouche bebe electrique": "mouche bebe electrique",
    "Amazon spray eau de mer hypertonique": "spray nasal eau de mer hypertonique",
    "Amazon kit lavage nasal": "kit lavage nasal irrigation sachets",
    "Amazon brosse a dents electrique": "brosse a dents electrique tete souple",
    "Amazon fil dentaire": "fil dentaire",
    "Amazon hydropulseur": "hydropulseur dentaire",
    "Amazon brosse bebe poils doux": "brosse bebe poils naturels doux",
    "Amazon shampooing doux bebe": "shampooing doux bebe",
    "Amazon hygrometre interieur": "thermometre hygrometre interieur",
    "Amazon deshumidificateur": "deshumidificateur",
    "Amazon bouchons oreilles cire": "bouchons oreilles cire",
    "Amazon bouchons oreilles silicone": "bouchons oreilles silicone modelable",
    "Amazon bouchons oreilles musique filtre": "bouchons oreilles musique filtre reutilisables",
    "Amazon casque antibruit": "casque antibruit protection auditive",
    "Amazon chevillere elastique": "chevillere elastique maintien",
    "Amazon creme mains texture legere": "creme mains texture legere non grasse",
    "Amazon baume mains tres seches": "baume mains tres seches",
    "Amazon stick crevasses mains": "stick reparateur crevasses mains",
    "Amazon tensiometre bras": "tensiometre bras electronique",
    "Amazon tensiometre poignet": "tensiometre poignet electronique",
    "Amazon tensiometre bras memoire": "tensiometre bras memoire",
    "Amazon brassard tensiometre": "brassard tensiometre bras",
    "Amazon lait solaire spf 50": "lait solaire spf 50",
    "Amazon spray solaire spf 50": "spray solaire spf 50",
    "Amazon stick solaire spf 50": "stick solaire spf 50",
    "Amazon vetement anti uv enfant": "t-shirt anti uv enfant upf 50",
    "Amazon savon liquide mains doux": "savon liquide mains doux",
    "Amazon savon solide doux": "savon solide doux sans parfum",
    "Amazon pain surgras peau seche": "pain surgras peau seche",
    "Amazon gel hydroalcoolique poche": "gel hydroalcoolique format poche",
    "Amazon pilulier semainier": "pilulier semainier",
    "Amazon pilulier journalier": "pilulier journalier",
    "Amazon pilulier electronique alarme": "pilulier electronique alarme",
    "Amazon anneau de dentition": "anneau de dentition silicone bebe",
    "Amazon trousse pharmacie vide voyage": "trousse pharmacie vide voyage compartiments",
    "Amazon pochette transparente cabine": "trousse transparente voyage avion",
    "Amazon serviettes hygieniques": "serviettes hygieniques",
    "Amazon serviettes lavables": "serviettes hygieniques lavables",
    "Amazon tampons": "tampons hygieniques",
}
for _k, _q in _SEARCH.items():
    LINKS.setdefault(_k, {"amazon": _q, "marchand": "Amazon"})

TODAY = date.today().isoformat()


# ---------------------------------------------------------------- utilitaires
def esc(s):
    return html.escape(str(s), quote=True)


def u(path):
    """URL interne avec le préfixe BASE (sous-dossier GitHub Pages avant domaine)."""
    return BASE + path


def file_version(rel):
    with open(os.path.join(OUT, rel), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


def is_amazon(l):
    return "amazon" in l or "asin" in l


def is_aff(l):
    if is_amazon(l):
        return bool(AMAZON_TAG)
    if "awin" in l:
        return bool(AWIN_ID)
    return bool(l.get("aff"))


def link_url(l):
    if "asin" in l:
        return f"https://www.amazon.fr/dp/{l['asin']}" + (f"?tag={AMAZON_TAG}" if AMAZON_TAG else "")
    if "amazon" in l:
        return f"https://www.amazon.fr/s?k={quote_plus(l['amazon'])}" + (f"&tag={AMAZON_TAG}" if AMAZON_TAG else "")
    if "awin" in l and AWIN_ID:
        return f"https://www.awin1.com/cread.php?awinmid={l['awin']}&awinaffid={AWIN_ID}&ued={quote_plus(l['url'])}"
    return l["url"]


def rel_attrs(key):
    l = LINKS[key]
    if is_aff(l):
        return ('rel="sponsored nofollow noopener" target="_blank" data-umami-event="affiliate-click" '
                f'data-umami-event-product="{esc(key)}"')
    return f'rel="nofollow noopener" target="_blank" data-umami-event="outbound-click" data-umami-event-product="{esc(key)}"'


def link_html(key, text=None):
    return f'<a href="{esc(link_url(LINKS[key]))}" {rel_attrs(key)}>{text or esc(key)}</a>'


def expand(s):
    def rep(m):
        key, _, text = m.group(1).partition("|")
        return link_html(key.strip(), text.strip() or None)
    s = re.sub(r"\{\{lien:([^}]+)\}\}", rep, s)
    return s.replace('href="/', f'href="{BASE}/') if BASE else s


def _keys(texts):
    return [m.group(1).strip() for m in re.finditer(r"\{\{lien:([^}|]+)", " ".join(texts))]


def has_aff(*texts):
    return any(is_aff(LINKS[k]) for k in _keys(texts))


def has_amazon(*texts):
    return any(is_amazon(LINKS[k]) and AMAZON_TAG for k in _keys(texts))


def fr_date(iso):
    mois = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
            "septembre", "octobre", "novembre", "décembre"]
    y, m, d = iso.split("-")
    return f"{int(d)} {mois[int(m) - 1]} {y}"


ICONS = {
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.4" cy="6.6" r="1.2" fill="currentColor"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.6V21h3z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M5 8.5h3V19H5zM6.5 4a1.7 1.7 0 110 3.4 1.7 1.7 0 010-3.4zM10 8.5h2.9v1.4h.1c.4-.8 1.4-1.6 2.9-1.6 3.1 0 3.6 2 3.6 4.6V19h-3v-5.3c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V19h-3z"/></svg>',
}
SOCIAL_LABEL = {"instagram": "Instagram", "facebook": "Facebook", "linkedin": "LinkedIn"}


def social_icons(cls):
    items = [f'<a href="{esc(v)}" rel="noopener" target="_blank" aria-label="{BRAND} sur {SOCIAL_LABEL[k]}" '
             f'data-umami-event="social-click" data-umami-event-network="{k}">{ICONS[k]}</a>'
             for k, v in SOCIAL.items() if v]
    return f'<div class="{cls}">{"".join(items)}</div>' if items else ""


CROSS = ('<svg class="croix" viewBox="0 0 60 60" aria-hidden="true"><path d="M21 3h18v18h18v18H39v18H21V39H3V21h18z"/></svg>')


# ---------------------------------------------------------------- JSON-LD
def org_jsonld():
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE + "/#org", "name": BRAND, "url": SITE + "/",
         "logo": SITE + "/img/logo.png", "email": EMAIL,
         "description": "Conseils santé du quotidien avec une pharmacienne virtuelle (IA), guides de parapharmacie et Journal sourcé.",
         "sameAs": [v for v in SOCIAL.values() if v]},
        {"@type": "WebSite", "@id": SITE + "/#website", "name": BRAND, "url": SITE + "/",
         "inLanguage": "fr-FR", "publisher": {"@id": SITE + "/#org"}},
    ]}


def breadcrumb(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p}
                                for i, (n, p) in enumerate(items)]}


def faq_jsonld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", expand(a))}}
        for q, a in faq]}


# ---------------------------------------------------------------- gabarit
NAV = [("/#lea", "Parler à la pharmacienne"), ("/rayon/", "Le rayon"), ("/guides/", "Guides"), ("/journal/", "Journal"), ("/notre-methode.html", "Notre méthode")]


def head(title, description, path, jsonld=(), og_type="website", image="/img/og/default.jpg", extra="", body_cls=""):
    lds = "".join(f'\n<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in jsonld)
    umami = f'\n<script defer src="{UMAMI_SRC}" data-website-id="{UMAMI_ID}"></script>' if UMAMI_ID else ""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="{u('/favicon.ico')}" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="{u('/favicon.svg')}">
<link rel="apple-touch-icon" href="{u('/apple-touch-icon.png')}">
<meta name="theme-color" content="#083d2c">
<meta property="og:site_name" content="{esc(BRAND)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fr_FR">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Gabarito:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{u('/css/style.css')}?v={file_version('css/style.css')}">{extra}{lds}{umami}
<script defer src="{u('/js/consent-ga.js')}" data-ga="G-02GC0KRJZ6" data-lang="fr" data-bg="#ffffff" data-fg="#0d2a1f" data-border="#d5e3db" data-shadow="0 10px 30px rgba(8,61,44,.16)" data-radius="12px" data-font="Figtree,system-ui,sans-serif" data-btn-radius="8px" data-yes-bg="#0e5a41" data-yes-fg="#ffffff" data-no-fg="#0e5a41" data-no-border="#0e5a41" data-link="#0e5a41" data-privacy="{u('/confidentialite.html')}"></script>
</head>
<body class="{body_cls}">
"""


def header(over=False, promo=True):
    links = "".join(f'<a href="{u(p)}">{t}</a>' for p, t in NAV[1:])
    cta = (f'<a class="btn btn--parler" href="{u("/#lea")}" data-umami-event="lea-click" data-umami-event-place="entete" '
           f'aria-label="Parler à la pharmacienne">Parler<span> à la pharmacienne</span></a>') if not over else ""
    return (promo_barre() if promo else "") + f"""<div class="bandeau-ok" role="status" hidden>C'est confirmé : vous êtes inscrit(e) à {NEWSLETTER_NAME}. À très vite !</div>
<header class="entete{' entete--over' if over else ''}">
  <div class="wrap entete__in">
    <a class="logo" href="{u('/')}">{CROSS}<span>{esc(BRAND)}</span></a>
    <nav class="nav-haut" aria-label="Navigation principale">{links}</nav>
    {cta}
    <details class="menu"><summary aria-label="Ouvrir le menu"><i></i><i></i></summary>
      <nav class="menu__pan" aria-label="Menu"><a href="{u('/#lea')}">{NAV[0][1]}</a>{links}<p>Urgence : <a href="tel:15">15</a> ou <a href="tel:112">112</a></p></nav></details>
  </div>
</header>
"""


def newsletter_block(place):
    """Bloc d'inscription à la newsletter (formulaire Brevo, double opt-in).

    Formulaire HTML natif envoyé à NEWSLETTER_BREVO_URL par docs/js/main.js (fetch, sans
    rechargement) ; sans JavaScript, l'envoi classique vers Brevo fonctionne aussi.
    Champ « email_address_check » = piège à robots exigé par Brevo (doit rester vide).
    Après le clic dans l'e-mail de confirmation, Brevo redirige vers /?subscribed=1 (bandeau).
    """
    if not NEWSLETTER_BREVO_URL or not NEWSLETTER_ACTIVE:
        return ""
    return f"""
<section class="newsletter" aria-labelledby="nl-{place}">
  <div class="wrap newsletter__grille">
    <div>
      <p class="kicker">Newsletter gratuite</p>
      <h2 id="nl-{place}">{NEWSLETTER_NAME}</h2>
      <p>Une fois par semaine : un conseil santé du quotidien sourcé, les nouveaux guides et ce qu'il faut savoir avant de passer à la pharmacie. Désinscription en un clic.</p>
    </div>
    <form class="newsletter__form" action="{esc(NEWSLETTER_BREVO_URL)}" method="post" data-nl-form data-umami-event="newsletter-view" data-umami-event-place="{place}">
      <label class="newsletter__label" for="nl-email-{place}">Votre adresse e-mail</label>
      <div class="newsletter__champ">
        <input type="email" id="nl-email-{place}" name="EMAIL" required autocomplete="email" placeholder="vous@exemple.fr">
        <button class="btn" type="submit">Je m'inscris</button>
      </div>
      <input class="newsletter__piege" type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true">
      <input type="hidden" name="locale" value="fr">
      <p class="newsletter__ok" role="status" hidden>Merci ! Un e-mail de confirmation vient de vous être envoyé : cliquez sur le lien qu'il contient pour valider votre inscription.</p>
      <p class="newsletter__err" role="alert" hidden>L'inscription n'a pas abouti. Vérifiez votre adresse et réessayez.</p>
      <p class="newsletter__mention">Double validation par e-mail. Voir notre <a href="{u('/confidentialite.html')}">politique de confidentialité</a>.</p>
    </form>
  </div>
</section>"""


def footer(extra_js=""):
    expl = "".join(f'<a href="{u(p)}">{t}</a>' for p, t in NAV) + f'<a href="{u("/bons-usages/")}">Bons usages des médicaments</a>'
    return f"""
<footer class="pied">
  <div class="wrap">
    <div class="pied__haut">
      <div>
        <a class="logo logo--pied" href="{u('/')}">{CROSS}<span>{esc(BRAND)}</span></a>
        <p class="pied__tag">{TAGLINE}. Conseils généraux, jamais un diagnostic.</p>
        {social_icons("reseaux reseaux--pied")}
      </div>
      <div class="pied__col"><h3>Explorer</h3>{expl}</div>
      <div class="pied__col"><h3>Urgences</h3><p>SAMU : <strong>15</strong> · Europe : <strong>112</strong></p>
        <p>Pharmacie de garde : {link_html("3237 pharmacie de garde", "3237")}</p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    </div>
    <div class="pied__bas">
      <nav class="pied__legal" aria-label="Informations légales">
        <a href="{u('/mentions-legales.html')}">Mentions légales</a>
        <a href="{u('/confidentialite.html')}">Confidentialité</a>
        <a href="#" data-cookie-settings>Cookies</a>
        <a href="{u('/liens-affilies.html')}">Liens affiliés (disclosure)</a>
        <a href="{u('/avertissement-sante.html')}">Avertissement santé</a>
      </nav>
      <p>© {date.today().year} {esc(BRAND)} · Contient des liens affiliés · La pharmacienne virtuelle est une intelligence artificielle.</p>
      {f'<p class="pied__amazon">{AMAZON_MENTION}</p>' if AMAZON_TAG else ''}
    </div>
  </div>
</footer>
<script src="{u('/js/main.js')}?v={file_version('js/main.js')}"></script>
<script src="{u('/js/boutique.js')}?v={file_version('js/boutique.js')}" defer></script>{extra_js}
</body>
</html>
"""


def write(path, content):
    full = os.path.join(OUT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


PAGES = []


def page(path, title, description, body, jsonld=(), lastmod=TODAY, priority="0.6", promo=True, extra_js="", **kw):
    write(path, head(title, description, path, jsonld, **kw) + header(promo=promo) + body + footer(extra_js))
    PAGES.append((path, lastmod, priority))


def aff_notice(texts):
    if not has_aff(*texts):
        return ""
    amz = f" {AMAZON_MENTION}" if has_amazon(*texts) else ""
    return f'<p class="mention-aff">Contient des liens affiliés.{amz} <a href="{u("/liens-affilies.html")}">Disclosure</a></p>'


def cta_lea(place):
    return f"""
<aside class="cta-lea">{CROSS}
  <p><strong>Une question précise ?</strong> Décrivez ce que vous ressentez à notre pharmacienne virtuelle (IA) : elle vous oriente et vous dit quand consulter.</p>
  <a class="btn" href="{u('/#lea')}" data-umami-event="lea-click" data-umami-event-place="{place}">Parler à la pharmacienne</a>
</aside>"""


def bandeau(h1, crumbs, kicker="", meta="", photo=""):
    fil = " › ".join(f'<a href="{u(p)}">{esc(t)}</a>' if p else esc(t) for t, p in crumbs)
    k = f'<p class="kicker">{esc(kicker)}</p>' if kicker else ""
    img = (f'<img class="bandeau-page__img" src="{PH.url(photo, 1000, 700)}" srcset="{PH.url(photo, 600, 420)} 600w, {PH.url(photo, 1000, 700)} 1000w" '
           f'sizes="(max-width:860px) 92vw, 440px" alt="" width="500" height="350" fetchpriority="high">') if photo else ""
    m = f'<p class="bandeau-page__meta">{meta}</p>' if meta else ""
    return f"""
<section class="bandeau-page{' bandeau-page--photo' if photo else ''}">
  <div class="wrap">
    <div class="bandeau-page__txt"><nav class="fil" aria-label="Fil d'Ariane">{fil}</nav>
    {k}<h1>{typo(h1)}</h1>{m}</div>{img}
  </div>
</section>"""


def typo(s):
    """Espaces insécables avant ? ! : ; (évite un « ? » seul en début de ligne)."""
    return re.sub(r" ([?!:;])", "\u00a0\\1", s)


def vignette(d, w=640, h=420):
    return f'<img class="carte__img" src="{PH.url(PH.article(d), w, h)}" alt="" loading="lazy" width="{w // 2}" height="{h // 2}">'


def carte_post(p, tag="h3", grande=False):
    return (f'<a class="carte{" carte--une" if grande else ""}" data-cat="{esc(p["category"])}" href="{u("/journal/" + p["slug"] + ".html")}">{vignette(p, *((1100, 760) if grande else (640, 420)))}'
            f'<span class="carte__txt"><span class="carte__cat">{esc(p["category"])}</span><{tag}>{typo(esc(p["h1"]))}</{tag}><span class="carte__desc">{esc(p["description"])}</span>'
            f'<span class="carte__date">{fr_date(p["date"])}, {p["read"]} min de lecture</span></span></a>')


def carte_guide(g, tag="h3"):
    return (f'<a class="carte carte--guide" href="{u("/guides/" + g["slug"] + ".html")}">{vignette(g)}'
            f'<span class="carte__txt"><{tag}>{typo(esc(g["h1"]))}</{tag}><span class="carte__desc">{esc(g["description"])}</span>'
            f'<span class="carte__date">{len(g["options"])} options comparées, {g["read"]} min de lecture</span></span></a>')


def sommaire(contenu):
    """Pose un id sur chaque <h2> du texte et renvoie (contenu, liens du sommaire)."""
    liens, vus = [], set()

    def pose(m):
        titre = re.sub(r"<[^>]+>", "", m.group(2)).strip()
        ident = re.sub(r"[^a-z0-9]+", "-", norm(html.unescape(titre))).strip("-")[:60] or "partie"
        while ident in vus:
            ident += "-2"
        vus.add(ident)
        liens.append((ident, titre))
        return f'<h2 id="{ident}"{m.group(1)}>{m.group(2)}</h2>'
    contenu = re.sub(r"<h2()>(.*?)</h2>", pose, contenu, flags=re.S)
    return contenu, liens


def cote(liens, place):
    """Colonne de droite des articles et guides : sommaire + question à la pharmacienne."""
    som = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in liens)
    return f"""<aside class="cote"><nav aria-label="Dans cette page"><p class="cote__titre">Dans cette page</p><ol>{som}</ol></nav>
  <div class="cote__lea">{CROSS}<p><strong>Votre cas est différent ?</strong> Décrivez-le à la pharmacienne virtuelle (IA), gratuitement.</p>
  <a class="btn" href="{u('/#lea')}" data-umami-event="lea-click" data-umami-event-place="{place}">Parler à la pharmacienne</a></div></aside>"""


# ---------------------------------------------------------------- bannières et boutique (boutique.py)
def promo_key(pr):
    key = pr.get("lien") or f"Promo {pr['id']}"
    if key not in LINKS:
        LINKS[key] = {"amazon": pr["q"], "marchand": "Amazon"}
    return key


def promo_attrs(pr, place):
    key = promo_key(pr)
    return (f'href="{esc(link_url(LINKS[key]))}" rel="sponsored nofollow noopener" target="_blank" '
            f'data-umami-event="affiliate-click" data-umami-event-product="{esc(key)}" data-umami-event-place="{esc(place)}"')


LUNETTES_SVG = ('<svg class="dessin" viewBox="0 0 240 120" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round">'
                '<circle cx="62" cy="66" r="38"/><circle cx="178" cy="66" r="38"/><path d="M100 60q20-16 40 0"/><path d="M24 58 6 40"/><path d="M216 58l18-18"/></g>'
                '<circle cx="50" cy="54" r="9" fill="#fff" opacity=".35"/><circle cx="166" cy="54" r="9" fill="#fff" opacity=".35"/></svg>')


def promo_visuel(p, w, h):
    if p.get("photo"):
        return f'<img src="{esc(p["photo"])}?w={w}&h={h}&fit=crop&q=70&auto=format" alt="" loading="lazy" width="{w // 2}" height="{h // 2}">'
    return LUNETTES_SVG if p.get("dessin") == "lunettes" else ""


PUB = f'<a class="pub" href="{u("/liens-affilies.html")}">Publicité · lien affilié</a>'


def promo_barre():
    """Bandeau fin tout en haut de chaque page (messages qui défilent)."""
    ps = promos_actives()
    if not ps:
        return ""
    items = "".join(f'<a class="promo-barre__item{" actif" if i == 0 else ""}" {promo_attrs(p, "barre")}>'
                    f'<strong>{esc(p["barre"])}</strong><span>{esc(p["cta"])} ›</span></a>' for i, p in enumerate(ps))
    return f'<div class="promo-barre" data-rotation>{items}<span class="promo-barre__pub">Pub</span></div>'


def carrousel(place, compact=False):
    """Grande bannière publicitaire (carrousel) : accueil, rayon, guides, journal."""
    ps = promos_actives()
    if not ps:
        return ""
    slides = "".join(f"""
<a class="banniere__slide{' actif' if i == 0 else ''}" {promo_attrs(p, place)} style="--c1:{p['c1']};--c2:{p['c2']}">
  <span class="banniere__txt"><strong>{esc(p['titre'])}</strong><span>{esc(p['texte'])}</span><span class="banniere__cta">{esc(p['cta'])}{' sur Amazon' if LINKS[promo_key(p)].get('marchand') == 'Amazon' else ''} ›</span></span>
  <span class="banniere__img">{promo_visuel(p, 640, 480)}</span>
</a>""" for i, p in enumerate(ps))
    dots = "".join(f'<button type="button" class="banniere__dot{" actif" if i == 0 else ""}" aria-label="Bannière {i + 1}"></button>' for i in range(len(ps))) if len(ps) > 1 else ""
    fleches = ('<button type="button" class="banniere__fleche banniere__fleche--prec" aria-label="Bannière précédente">‹</button>'
               '<button type="button" class="banniere__fleche banniere__fleche--suiv" aria-label="Bannière suivante">›</button>') if len(ps) > 1 else ""
    return f'<div class="banniere{" banniere--compact" if compact else ""}" data-rotation>{slides}{fleches}<div class="banniere__bas">{PUB}<span class="banniere__dots">{dots}</span></div></div>'


def visuel(p, w=360):
    if not p.get("photo"):
        p = {**p, "photo": PH.produit(p["nom"])}
    if p.get("photo"):
        return f'<img src="{esc(p["photo"])}?w={w}&h={w}&fit=crop&crop=entropy&q=70&auto=format" alt="{esc(p["nom"])} (photo d\'illustration)" loading="lazy" width="{w // 2}" height="{w // 2}">'
    return (f'<span class="pack pack--{esc(p["forme"] or "boite")}" style="--c1:{p["c1"] or "#1f5c44"};--c2:{p["c2"] or "#e9f4f0"}">'
            f'<span class="pack__obj"><span class="pack__croix"></span><span class="pack__nom">{esc(p["nom"])}</span></span></span>')


def carte_produit(p, place):
    l = LINKS[p["lien"]]
    m = l.get("marchand", "le site marchand")
    cherche = norm(" ".join([p["nom"], p["pour"], UNIV_T.get(p["univ"], "")] + [RAY_T.get(r, "") for r in p["rayons"]]))
    return (f'<a class="fiche" data-u="{p["univ"]}" data-s="{esc(cherche)}" href="{esc(link_url(l))}" {rel_attrs(p["lien"])} data-umami-event-place="{esc(place)}">'
            f'<span class="fiche__img">{visuel(p)}</span><span class="fiche__txt"><strong class="fiche__nom">{esc(p["nom"])}</strong>'
            f'<span class="fiche__pour">{esc(p["pour"])}</span></span>'
            f'<span class="fiche__btn">Voir les prix<small>sur {esc(m)}</small></span></a>')


def grille(prods, place):
    return '<div class="grille-prod">' + "".join(carte_produit(p, place) for p in prods) + "</div>"


def selection(rid, n=4, place="selection"):
    """Produits d'un rayon, complétés par son univers."""
    tous = produits()
    a = [p for p in tous if rid in p["rayons"]]
    if len(a) < n:  # compléter avec les essentiels de l'armoire (jamais avec un produit d'un autre rayon, hors sujet)
        a += [p for p in tous if "essentiels" in p["rayons"] and p not in a]
    if len(a) < n:
        a += [p for p in tous if p["univ"] == UNIV_OF.get(rid, "soins") and p not in a]
    return a[:n]


def vitrine_article(titre, texte, place):
    rid = rayon_pour_texte(texte, titre)
    prods = selection(rid, 4)
    return f"""
<section class="vitrine">
  <div class="vitrine__tete"><h2 class="sans-sommaire">Au rayon : {esc(RAY_T.get(rid, ''))}</h2>{PUB}</div>
  {grille(prods, place)}
  <p class="petit">Parapharmacie uniquement, jamais de médicament. Photos d'illustration. <a href="{u('/rayon/')}">Tout le rayon →</a></p>
</section>"""


def affiche_scene():
    """Affiche publicitaire posée sur l'étagère de gauche de l'officine (grands écrans)."""
    ps = [p for p in promos_actives() if p["id"] == "noel"] or promos_actives()[:1]  # accueil : la bannière de Noël
    if not ps:
        return ""
    slides = "".join(f'<a class="affiche__slide{" actif" if i == 0 else ""}" {promo_attrs(p, "affiche-officine")} style="--c1:{p['c1']};--c2:{p['c2']}">'
                     f'<span class="affiche__img">{promo_visuel(p, 420, 260)}</span>'
                     f'<strong>{esc(p["titre"])}</strong><span>{esc(p["cta"])} ›</span></a>' for i, p in enumerate(ps))
    return f'<aside class="affiche" data-rotation aria-label="Publicité">{slides}<a class="affiche__pub" href="{u("/liens-affilies.html")}">Publicité · lien affilié</a></aside>'


def vitrine_accueil():
    tous = [p for p in produits() if p["photo"] or PH.produit(p["nom"])]
    choix = [p for p in tous if p["univ"] == "hiver"][:4] + [p for p in tous if p["univ"] == "soins"][:2] + [p for p in tous if p["univ"] == "corps"][:2] + [p for p in tous if p["univ"] == "bebe"][:2]
    besoins = "".join(f'<a class="besoin" href="{u("/rayon/")}#{uid}"><img src="{PH.url(PH.UNIVERS[uid], 480, 480)}" alt="" loading="lazy" width="240" height="240"><strong>{esc(t)}</strong></a>'
                      for uid, t, _ in UNIVERS)
    return f"""
<section class="section vitrine-accueil" id="vitrine">
  <div class="wrap">
    <div class="vitrine__tete"><h2>Le rayon de saison</h2><a class="lien-fleche" href="{u('/rayon/')}">Voir les {len(produits())} produits</a></div>
    {grille(choix, "accueil")}
    <p class="petit">Parapharmacie uniquement, jamais de médicament. Contient des liens affiliés (<a href="{u('/liens-affilies.html')}">en savoir plus</a>). Photos d'illustration.</p>
    {carrousel("accueil")}
    <h2>Chercher par besoin</h2>
    <div class="besoins">{besoins}</div>
  </div>
</section>"""


# ---------------------------------------------------------------- accueil (officine)
def rayon_json():
    data = []
    for r in RAYONS:
        prods = []
        for p in r["produits"]:
            l = LINKS.get(p["lien"]) or {"amazon": p["lien"].removeprefix("Amazon "), "marchand": "Amazon"}
            prods.append({**{k: p[k] for k in ("nom", "pour", "forme", "c1", "c2")}, "photo": p.get("photo") or PH.produit(p["nom"]),
                          "url": link_url(l), "aff": is_aff(l), "key": p["lien"],
                          "marchand": l.get("marchand", "le site marchand"), "mots": p.get("mots", [])})
        data.append({"id": r["id"], "titre": r["titre"], "mots": r["mots"], "fallback": bool(r.get("fallback")), "produits": prods})
    return json.dumps(data, ensure_ascii=False)


LEA_SVG = """<svg id="lea" viewBox="0 0 400 520" role="img" aria-label="Pharmacienne virtuelle (IA)">
 <defs>
  <linearGradient id="peau" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4d6c1"/><stop offset="1" stop-color="#e3b597"/></linearGradient>
  <radialGradient id="joue" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ea9a8a" stop-opacity=".45"/><stop offset="1" stop-color="#ea9a8a" stop-opacity="0"/></radialGradient>
  <linearGradient id="blouse" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e6ebe8"/><stop offset=".5" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe5e1"/></linearGradient>
  <linearGradient id="chev" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a2f1f"/><stop offset=".6" stop-color="#2c1a10"/><stop offset="1" stop-color="#1e110a"/></linearGradient>
  <linearGradient id="reflet" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a5038" stop-opacity="0"/><stop offset=".5" stop-color="#8a5a3e" stop-opacity=".55"/><stop offset="1" stop-color="#7a5038" stop-opacity="0"/></linearGradient>
 </defs>
 <path d="M92 214 Q76 86 200 66 Q324 86 308 214 L322 372 Q200 340 78 372Z" fill="url(#chev)"/>
 <path d="M36 520 Q42 382 200 350 Q358 382 364 520Z" fill="url(#blouse)"/>
 <path d="M160 352 L200 428 L240 352 Q200 366 160 352Z" fill="#1f5c44"/>
 <path d="M168 356 Q200 372 232 356" stroke="#2fd47c" stroke-width="3" fill="none" opacity=".7"/>
 <path d="M148 360 L200 442 L126 474Z M252 360 L200 442 L274 474Z" fill="#f6f8f6" stroke="#dbe1dd"/>
 <path d="M200 442 L200 520" stroke="#d5dbd7" stroke-width="2"/>
 <circle cx="200" cy="470" r="3" fill="#cfd6d1"/><circle cx="200" cy="500" r="3" fill="#cfd6d1"/>
 <path d="M84 440 Q90 470 110 488" stroke="#dbe1dd" stroke-width="2" fill="none"/>
 <rect x="104" y="455" width="40" height="5" rx="2" fill="#1f5c44" transform="rotate(-8 124 457)"/>
 <g transform="translate(258 438)"><rect width="72" height="26" rx="6" fill="#fff" stroke="#cdd5cf"/>
  <rect x="6" y="7" width="12" height="12" rx="2" fill="#2fd47c"/><text x="44" y="17.5" font-size="10" font-weight="600" text-anchor="middle" fill="#1f5c44" font-family="Inter,sans-serif">IA</text></g>
 <path d="M174 298 L174 360 Q200 374 226 360 L226 298Z" fill="url(#peau)"/>
 <ellipse cx="200" cy="214" rx="78" ry="97" fill="url(#peau)"/>
 <ellipse cx="122" cy="222" rx="10" ry="16" fill="#e8bd9f"/><ellipse cx="278" cy="222" rx="10" ry="16" fill="#e8bd9f"/>
 <circle cx="122" cy="242" r="3.5" fill="#d8c08a"/><circle cx="278" cy="242" r="3.5" fill="#d8c08a"/>
 <path d="M116 192 Q122 92 200 88 Q274 92 286 178 Q246 120 176 136 Q140 148 116 192Z" fill="url(#chev)"/>
 <path d="M150 112 Q200 92 250 110" stroke="url(#reflet)" stroke-width="10" fill="none" stroke-linecap="round"/>
 <g id="yeux">
  <path d="M154 212 Q170 200 186 212 Q170 222 154 212Z" fill="#fff"/><path d="M214 212 Q230 200 246 212 Q230 222 214 212Z" fill="#fff"/>
  <circle cx="170" cy="211" r="6.5" fill="#5a3b28"/><circle cx="230" cy="211" r="6.5" fill="#5a3b28"/>
  <circle cx="170" cy="211" r="3" fill="#1d120b"/><circle cx="230" cy="211" r="3" fill="#1d120b"/>
  <circle cx="172.5" cy="208.5" r="2" fill="#fff"/><circle cx="232.5" cy="208.5" r="2" fill="#fff"/>
  <path d="M152 210 Q170 197 188 209 M212 209 Q230 197 248 210" stroke="#2b1a10" stroke-width="2.4" fill="none" stroke-linecap="round"/>
 </g>
 <path id="sourcils" d="M150 190 Q170 181 189 189 M211 189 Q230 181 250 190" stroke="#3b2619" stroke-width="3.6" fill="none" stroke-linecap="round"/>
 <path d="M200 222 Q195 244 200 250 Q206 252 210 248" stroke="#c99478" stroke-width="2" fill="none" stroke-linecap="round"/>
 <ellipse cx="148" cy="248" rx="18" ry="11" fill="url(#joue)"/><ellipse cx="252" cy="248" rx="18" ry="11" fill="url(#joue)"/>
 <path id="sourire" d="M180 272 Q200 284 220 272" stroke="#b5605a" stroke-width="3.2" fill="none" stroke-linecap="round"/>
 <ellipse id="bouche" cx="200" cy="276" rx="11" ry="0" fill="#8e3b35"/>
</svg>"""


def build_home():
    chips = ["J'ai le nez bouché", "Mal de gorge depuis hier", "Peau très sèche", "Coup de soleil", "Bébé a les fesses rouges", "Je dors mal"]
    chips_html = "".join(f'<button type="button" class="puce" data-q="{esc(c)}">{esc(c)}</button>' for c in chips)
    guides = "".join(carte_guide(g) for g in GUIDES[:3])
    posts = "".join(carte_post(p, grande=i == 0) for i, p in enumerate(POSTS[:5]))
    contenu = ""
    if guides or posts:
        contenu = f"""
<section class="section conseils" id="conseils">
  <div class="wrap">
    <div class="vitrine__tete"><h2>Le Journal</h2><a class="lien-fleche" href="{u('/journal/')}">Tous les articles</a></div>
    <div class="cartes cartes--journal">{posts}</div>
    <div class="vitrine__tete"><h2>Bien choisir : les guides</h2><a class="lien-fleche" href="{u('/guides/')}">Tous les guides</a></div>
    <div class="cartes">{guides}</div>
  </div>
</section>"""
    faq = [
        ("La pharmacienne est-elle une vraie pharmacienne ?", "Non. C'est une intelligence artificielle, pas une pharmacienne diplômée. Elle donne des conseils généraux sur les petits maux du quotidien et vous oriente, mais elle ne pose pas de diagnostic et ne remplace ni votre pharmacien ni votre médecin."),
        ("Que faire en cas d'urgence ?", "Appelez le 15 (SAMU) ou le 112. Elle vous le rappelle dès qu'un signe de gravité apparaît dans votre description."),
        ("Les produits du rayon sont-ils des médicaments ?", "Non. Le rayon conseil ne propose que des produits de parapharmacie, d'hygiène et du petit matériel. Pour un médicament, demandez conseil à votre pharmacien et lisez la notice."),
        ("Comment le site est-il financé ?", "Certains liens du rayon sont des liens affiliés : si vous achetez, le site peut toucher une commission, sans surcoût pour vous. Cela ne change jamais les conseils de la pharmacienne virtuelle."),
        ("Mes messages sont-ils conservés ?", "La conversation sert uniquement à générer la réponse ; ne donnez ni votre nom ni d'information qui permette de vous identifier. Détails dans la politique de confidentialité."),
    ]
    faq_items = "".join(f"<details><summary>{esc(q)}</summary><div><p>{esc(a)}</p></div></details>" for q, a in faq)
    body = f"""
<section id="lea" class="officine" aria-label="L'officine virtuelle">
  <div class="officine__mur">
    <div class="etageres" aria-hidden="true"><div class="meuble" id="m1"></div><div class="meuble" id="m2"></div></div>
    <canvas class="enseigne" id="enseigne" width="260" height="260" aria-hidden="true"></canvas>
    <div class="faisceau" aria-hidden="true"></div>
  </div>
  <div class="lea-wrap">{LEA_SVG}</div>
  <div class="accroche"><h1>Une question santé&nbsp;? Demandez à la pharmacienne.</h1>
    <p>Une IA vous répond tout de suite, à l'écrit ou à la voix. Gratuit, sans inscription.</p></div>
  {affiche_scene()}
  <button type="button" class="son" id="son" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z" fill="currentColor"/><path class="ondes" d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path class="barre" d="M16 9l5 6M21 9l-5 6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><span>Voix activée</span></button>
  <div class="comptoir" aria-hidden="true"><div class="comptoir__plateau"></div></div>
  <div class="deco deco--1" aria-hidden="true"></div><div class="deco deco--2" aria-hidden="true"></div><div class="deco deco--plante" aria-hidden="true"></div>

  <div id="bulle" class="bulle cache" aria-live="polite"></div>

  <section id="rayon" class="rayon" aria-label="Le rayon conseil" hidden>
    <div class="rayon__tete">
      <p class="rayon__titre">Le rayon conseil : <span id="rayon-nom"></span></p>
      <p class="rayon__aff">Liens affiliés · <a href="{u('/liens-affilies.html')}">En savoir plus</a></p>
      <button type="button" class="rayon__fermer" aria-label="Fermer le rayon">✕</button>
    </div>
    <div class="rayon__planche"><div class="rayon__produits" id="rayon-produits"></div><div class="rayon__verre"></div></div>
    <button type="button" class="rayon__tout" id="rayon-tout" hidden></button>
    <p class="rayon__note">Parapharmacie uniquement, jamais de médicament. Produits et photos : <a href="https://world.openbeautyfacts.org" target="_blank" rel="noopener">Open Beauty Facts</a> (ODbL, CC BY-SA). Lisez l'étiquette ; en cas de doute, demandez à votre pharmacien.</p>
  </section>

  <div class="ctrl">
    <div id="vous" class="vous"></div>
    <div class="puces" id="puces">{chips_html}</div>
    <form id="f" class="saisie" autocomplete="off">
      <button id="micro" type="button" class="micro" data-etat="attente" aria-live="polite" hidden>
        <span class="micro__ico"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path class="micro__barre" d="M4 4l16 16" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></span>
        <span class="micro__ondes" aria-hidden="true"><i></i><i></i><i></i><i></i></span>
        <span class="micro__txt">Parler</span></button>
      <label class="sr" for="q">Décrivez ce que vous ressentez</label>
      <input id="q" placeholder="Décrivez ce que vous ressentez…" enterkeyhint="send" maxlength="600">
      <button id="envoi" type="submit" class="envoi" aria-label="Envoyer">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12l16-8-6 16-2.5-6.5z" fill="currentColor"/></svg></button>
    </form>
    <div class="ctrl__bas">
      <button type="button" class="lien-mini" id="reset">↺ Nouvelle visite</button>
      <button type="button" class="lien-mini" id="ouvrir">Pharmacies proches ›</button>
    </div>
  </div>
  <p class="legal-scene">Pharmacienne virtuelle (IA) : conseils généraux, pas un avis médical. Urgence : <strong>15</strong> ou <strong>112</strong>.</p>
  <a class="descendre" href="#vitrine" aria-label="Découvrir le site">⌄</a>
</section>

<aside id="tiroir" class="tiroir" aria-label="Pharmacies proches">
  <button type="button" class="lien-mini" id="fermer">✕ Fermer</button>
  <h2>Pharmacies proches</h2>
  <button type="button" class="btn btn--petit" id="geo">Me localiser</button> <small id="geoinfo"></small>
  <div id="carte"></div>
  <a class="btn btn--ligne" href="https://www.3237.fr/" target="_blank" rel="nofollow noopener" data-umami-event="outbound-click" data-umami-event-product="3237">🌙 Pharmacie de garde (3237)</a>
  <h2>Le rayon conseil</h2>
  <div id="tiroir-produits"><p class="petit">Parlez d'abord à la pharmacienne : elle vous proposera quelques produits de parapharmacie adaptés.</p></div>
  <p class="petit">Contient des liens affiliés (<a href="{u('/liens-affilies.html')}">disclosure</a>). Les médicaments ne sont jamais proposés en ligne ici.</p>
</aside>

<section class="preuves" aria-label="Nos engagements"><div class="wrap">
  <p><strong>Gratuite</strong>Sans compte, 24 h/24</p>
  <p><strong>Sources officielles</strong>ameli, ANSM, HAS, Vidal</p>
  <p><strong>Zéro médicament vendu</strong>Seulement de la parapharmacie</p>
  <p><strong>Prudente</strong>Elle dit quand consulter</p>
</div></section>
{vitrine_accueil()}
<section class="section comment" id="comment">
  <div class="wrap comment__grille">
    <div>
      <h2>Comme au comptoir, depuis votre canapé</h2>
      <ol class="etapes">
        <li><strong>Vous décrivez</strong>Depuis quand, où, ce qui vous gêne. À l'écrit ou à la voix.</li>
        <li><strong>Elle vous oriente</strong>Situation courante, conseil à demander ou médecin à consulter, avec des gestes simples.</li>
        <li><strong>Vous repartez équipé</strong>Quelques produits de parapharmacie adaptés et les pharmacies proches de chez vous.</li>
      </ol>
      <a class="btn btn--jaune" href="#lea" data-umami-event="lea-click" data-umami-event-place="comment">Poser ma question</a>
    </div>
    <div class="echange" role="img" aria-label="Exemple d'échange avec la pharmacienne virtuelle">
      <p class="echange__vous">J'ai le nez bouché depuis hier, que faire ?</p>
      <div class="echange__elle"><span class="niv niv--vert">Situation courante</span>
        <p>C'est souvent un simple rhume. Lavez-vous le nez à l'eau de mer ou au sérum physiologique, buvez régulièrement et aérez la chambre.</p>
        <p>Fièvre élevée, forte douleur ou gêne pour respirer : consultez rapidement.</p></div>
      <p class="echange__note">Exemple de réponse. Conseil général, pas un avis médical.</p>
    </div>
  </div>
</section>
{contenu}
{newsletter_block("accueil")}
<section class="section faq-accueil">
  <div class="wrap faq-accueil__grille"><div><h2>Questions fréquentes</h2><p>Une autre question ? <a href="mailto:{EMAIL}">Écrivez-nous</a>.</p></div><div class="faq">{faq_items}</div></div>
</section>
<section class="pro-bande"><div class="wrap"><div><h2>Vous êtes pharmacien ?</h2><p>Installez la pharmacienne virtuelle au nom de votre officine. Essayez-la avec votre propre enseigne, en quelques secondes.</p></div>
  <a class="btn btn--jaune" href="https://pro.mypharmaia.com/essayer/?utm_source=mypharmaia&amp;utm_medium=site&amp;utm_campaign=accueil" data-umami-event="pro-click">Essayer avec ma pharmacie</a></div></section>"""
    extra = (f'\n<link rel="stylesheet" href="{u("/css/officine.css")}?v={file_version("css/officine.css")}">'
             '\n<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" crossorigin>')
    js = (f'\n<script>window.OFFICINE={{api:{json.dumps(API_URL)},amazonTag:{json.dumps(AMAZON_TAG)},rayons:{rayon_json()},disclosure:{json.dumps(u("/liens-affilies.html"))}}};</script>'
          '\n<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" crossorigin defer></script>'
          f'\n<script src="{u("/js/officine.js")}?v={file_version("js/officine.js")}" defer></script>')
    ld = [org_jsonld(), faq_jsonld(faq)]
    title = f"{BRAND} : votre pharmacienne virtuelle (IA), 24 h/24"
    desc = "Décrivez vos petits maux à une pharmacienne virtuelle (IA) : niveau de gravité, gestes simples, quand consulter, rayon parapharmacie et pharmacies proches."
    write("/", head(title, desc, "/", ld, extra=extra, body_cls="accueil") + header(over=True) + body + footer(js))
    PAGES.append(("/", TODAY, "1.0"))



# ---------------------------------------------------------------- pages rayon (SEO)
def lien_q(q):
    return u("/?q=" + quote_plus(q) + "#lea")


def photo_rayon(rid):
    """Photo d'un rayon conseil : celle de son premier produit qui en a une."""
    for p in next(r for r in RAYONS if r["id"] == rid)["produits"]:
        ph = p.get("photo") or PH.produit(p["nom"])
        if ph:
            return ph.removeprefix(PH.BASE)
    return PH.UNIVERS.get(UNIV_OF.get(rid, "soins"))


def build_rayons():
    by_id = {r["id"]: r for r in RAYONS}
    cartes = []
    for rid, d in PAGES_RAYON.items():
        r = by_id[rid]
        path = f"/rayon/{d['slug']}/"
        qs = "".join(f'<a class="puce-q" href="{lien_q(q)}" data-umami-event="lea-click" data-umami-event-place="rayon-{rid}">« {esc(q)} »</a>' for q in d["questions"])
        autres = [x for x in PAGES_RAYON.items() if x[0] != rid]
        i = list(PAGES_RAYON).index(rid)
        voisins = [autres[(i + k) % len(autres)] for k in range(0, 6)]
        lies = "".join(f'<li><a href="{u("/rayon/" + v["slug"] + "/")}">{esc(by_id[k]["titre"])}</a></li>' for k, v in voisins)
        body = f"""
{bandeau(esc(d['h1']), [("Accueil", "/"), ("Le rayon", "/rayon/"), (by_id[rid]["titre"], "")], "", f"Mis à jour le {fr_date(TODAY)}", photo_rayon(rid))}
<main class="section page-texte"><article class="wrap texte">
  {aff_notice([f"{{{{lien:{p['lien']}|x}}}}" for p in r["produits"]])}{DISCLAIMER}
  <p class="chapeau">{esc(d['intro'])}</p>
  <aside class="demande"><p><strong>Posez directement votre question à la pharmacienne virtuelle (IA) :</strong></p><div class="puces-q">{qs}</div></aside>
  <h2>Les bons gestes</h2><ul>{''.join(f'<li>{esc(g)}</li>' for g in d['gestes'])}</ul>
  <div class="verdict"><h2>Quand consulter ?</h2><ul>{''.join(f'<li>{esc(c)}</li>' for c in d['consulter'])}</ul><p class="petit">Urgence : <strong>15</strong> ou <strong>112</strong>.</p></div>
  <section><h2>Produits utiles en parapharmacie</h2>
  <p class="petit">Parapharmacie et petit matériel uniquement, jamais de médicament. Lisez l'étiquette ; en cas de doute, demandez à votre pharmacien.</p>
  {grille(selection(rid, 8), "page-rayon-" + rid)}</section>
  {carrousel("rayon-" + rid, compact=True)}
  {faq_html(d['faq'])}{cta_lea("rayon-" + rid)}
  <section class='lies'><h2>Autres rayons</h2><ul>{lies}</ul></section>
  {sources_html(d.get('sources'))}
</article></main>"""
        ld = [breadcrumb([("Accueil", "/"), ("Le rayon", "/rayon/"), (by_id[rid]["titre"], path)]), faq_jsonld(d["faq"]),
              {"@context": "https://schema.org", "@type": "ItemList", "name": f"Produits utiles : {by_id[rid]['titre']}",
               "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": p["nom"]} for n, p in enumerate(r["produits"])]}]
        page(path, f"{d['title']} | {BRAND}", d["description"], body, ld, priority="0.8")
        cartes.append(f'<a class="rc" href="{u(path)}"><img src="{PH.url(photo_rayon(rid), 200, 200)}" alt="" loading="lazy" width="72" height="72"><span><strong>{esc(by_id[rid]["titre"])}</strong><span>Bons gestes, quand consulter</span></span></a>')
    tous = sorted(produits(), key=lambda p: not (p["photo"] or PH.produit(p["nom"])))  # avec photo d'abord
    chips = '<button type="button" class="filtre actif" data-u="">Tout <small>' + str(len(tous)) + '</small></button>' + "".join(
        f'<button type="button" class="filtre" data-u="{uid}">{esc(t)} <small>{sum(1 for p in tous if p["univ"] == uid)}</small></button>'
        for uid, t, _ in UNIVERS)
    body = f"""
<section class="boutique-tete">
  <div class="wrap">
    <nav class="fil" aria-label="Fil d'Ariane"><a href="{u('/')}">Accueil</a> › Le rayon</nav>
    <h1>Le rayon parapharmacie</h1>
    <p class="boutique-tete__sous">{len(tous)} produits du quotidien : soins, hygiène, bébé, premiers soins. Jamais de médicament.</p>
    {carrousel("rayon-index")}
  </div>
</section>
<main class="section boutique" id="boutique">
  <div class="wrap">
    <div class="boutique__barre"><div class="boutique__outils">
      <label class="sr" for="cherche">Rechercher un produit</label>
      <input id="cherche" class="boutique__cherche" type="search" placeholder="Rechercher : crème mains, thermomètre, bébé…" autocomplete="off">
      <p class="boutique__compte" aria-live="polite"><span id="nb">{len(tous)}</span> produits</p>
    </div>
    <div class="filtres" role="toolbar" aria-label="Univers">{chips}</div></div>
    <p class="mention-aff">Contient des liens affiliés : si vous achetez, le site peut toucher une commission, sans surcoût pour vous. {AMAZON_MENTION} <a href="{u('/liens-affilies.html')}">Disclosure</a> · Photos d'illustration · Prix affichés sur le site du marchand.</p>
    {grille(tous, "boutique")}
    <p class="boutique__vide" hidden>Aucun produit ne correspond. Essayez un autre mot, ou <a href="{u('/#lea')}">décrivez votre besoin à la pharmacienne virtuelle</a>.</p>
    {cta_lea("boutique")}
    <section class="rayons-conseil">
      <h2>Avant d'acheter : les 30 fiches conseil</h2>
      <div class="rc-liste">{''.join(cartes)}</div>
    </section>
  </div>
</main>"""
    page("/rayon/", f"Le rayon parapharmacie : {len(tous)} produits du quotidien | {BRAND}",
         "Crème mains, spray d'eau de mer, thermomètre, soins bébé, trousse de secours : le rayon parapharmacie de la pharmacienne virtuelle, jamais de médicament.",
         body, [breadcrumb([("Accueil", "/"), ("Le rayon", "/rayon/")])], priority="0.9")


# ---------------------------------------------------------------- pages simples
def simple(path, title, description, h1, content, crumb, priority="0.3"):
    body = f"""
{bandeau(h1, [("Accueil", "/"), (crumb, "")])}
<main class="section page-texte"><div class="wrap texte">{content}</div></main>"""
    page(path, title, description, body, [breadcrumb([("Accueil", "/"), (crumb, path)])], priority=priority)


def build_static_pages():
    simple("/notre-methode.html", f"Notre méthode | {BRAND}",
           f"Comment fonctionne la pharmacienne virtuelle de {BRAND}, comment nous écrivons nos guides et choisissons les produits du rayon conseil.",
           "Notre méthode", f"""
<p class="chapeau">{BRAND} aide à y voir clair sur les petits maux du quotidien : rhume, peau sèche, coup de soleil, soins de bébé, trousse de secours. Le site est édité par une marque, pas par un professionnel de santé.</p>
<h2>La pharmacienne virtuelle</h2>
<ul>
  <li>C'est une <strong>intelligence artificielle</strong>, sans prénom. Ce n'est pas une pharmacienne diplômée et elle ne pose pas de diagnostic.</li>
  <li>Elle classe chaque situation : <em>situation courante</em>, <em>demandez conseil</em>, <em>consultez un médecin</em> ou <em>urgence</em> (avec le rappel du 15 et du 112).</li>
  <li>Elle ne donne pas de posologie : pour un médicament, c'est la notice et votre pharmacien qui font foi.</li>
</ul>
<h2>Comment nous choisissons les produits du rayon</h2>
<ul>
  <li>Uniquement de la parapharmacie, de l'hygiène et du petit matériel (eau de mer, thermomètre, pansements…). <strong>Jamais de médicament.</strong></li>
  <li>Le produit doit correspondre à l'usage décrit, sans promesse d'effet thérapeutique.</li>
  <li>Une commission éventuelle ne décide jamais de ce qui est proposé. Voir <a href="{u('/liens-affilies.html')}">liens affiliés</a>.</li>
</ul>
<h2>Comment nous écrivons les guides et le Journal</h2>
<ul>
  <li>Nous répondons à de vraies questions, avec des sources officielles citées en bas de chaque page : Assurance Maladie (ameli.fr), ANSM, Santé publique France, Service-Public, HAS.</li>
  <li>Nous n'inventons ni prix, ni chiffres, ni avis, ni « tests ».</li>
  <li>Chaque article dit quand il faut consulter.</li>
</ul>
{cta_lea("methode")}""", "Notre méthode", priority="0.6")

    simple("/avertissement-sante.html", f"Avertissement santé | {BRAND}",
           f"Les contenus et les réponses de la pharmacienne virtuelle sur {BRAND} sont des informations générales : ils ne remplacent pas un professionnel de santé.",
           "Avertissement santé", f"""
<p>Les informations publiées sur {BRAND} et les réponses de la pharmacienne virtuelle, qui fonctionne par intelligence artificielle, sont <strong>générales</strong>. Elles ne constituent ni un diagnostic, ni une prescription, ni un avis médical personnalisé.</p>
<ul>
  <li><strong>Urgence :</strong> appelez le 15 (SAMU) ou le 112. Sourds et malentendants : 114 (SMS).</li>
  <li>Si les symptômes persistent, s'aggravent ou vous inquiètent, consultez un médecin.</li>
  <li>Femmes enceintes ou allaitantes, nourrissons, personnes âgées, maladies chroniques : demandez toujours conseil à un professionnel de santé.</li>
  <li>Pour tout médicament, lisez la notice et demandez conseil à votre pharmacien.</li>
</ul>
<p>Une IA peut se tromper. Ne partagez pas d'informations qui permettent de vous identifier.</p>""", "Avertissement santé")

    simple("/mentions-legales.html", f"Mentions légales | {BRAND}", f"Mentions légales du site {BRAND}.", "Mentions légales", f"""
<h2>Éditeur</h2>
<ul><li>Victor Wagner EI, nom commercial « W. », micro-entrepreneur. SIREN 832 267 801, SIRET 832 267 801 00013, immatriculé au Registre national des entreprises.</li>
<li>Site : {BRAND}, site d'information sur la santé du quotidien et la parapharmacie.</li>
<li>Adresse : 14 route de Cercy-la-Tour, 58300 Saint-Hilaire-Fontaine, France</li>
<li>Contact : <a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>TVA non applicable, article 293 B du Code général des impôts.</li>
<li>Directeur de la publication : Victor Wagner</li></ul>
<h2>Hébergement</h2>
<p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. Le service de conversation de la pharmacienne virtuelle est hébergé par Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, États-Unis.</p>
<h2>Nature du service</h2>
<p>{BRAND} n'est pas une pharmacie et ne vend aucun produit. La pharmacienne virtuelle est une intelligence artificielle ; voir l'<a href="{u('/avertissement-sante.html')}">avertissement santé</a>.</p>
<h2>Liens</h2>
<p>Le site contient des liens vers des sites tiers, dont des liens affiliés signalés (voir <a href="{u('/liens-affilies.html')}">liens affiliés</a>).</p>""", "Mentions légales")

    simple("/confidentialite.html", f"Politique de confidentialité | {BRAND}",
           f"Comment {BRAND} traite vos données : conversation avec la pharmacienne virtuelle, newsletter, mesure d'audience (Umami, et Google Analytics si vous l'acceptez), géolocalisation facultative.",
           "Politique de confidentialité", f"""
<p>Dernière mise à jour : {fr_date(TODAY)}.</p>
<h2>Responsable du traitement</h2><p>{BRAND} — <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Conversation avec la pharmacienne virtuelle</h2>
<p>Les messages que vous écrivez ou dictez sont envoyés à notre service (Cloudflare) puis à un fournisseur d'intelligence artificielle pour produire la réponse. Ils ne sont pas associés à un compte et ne sont pas utilisés à des fins publicitaires. Ne donnez ni votre nom, ni vos coordonnées, ni d'information permettant de vous identifier. La dictée vocale utilise la reconnaissance vocale de votre navigateur.</p>
<h2>Géolocalisation</h2>
<p>Le bouton « Me localiser » utilise la position de votre appareil, uniquement si vous l'acceptez, pour afficher les pharmacies proches (données OpenStreetMap). Votre position n'est pas enregistrée par {BRAND}.</p>
<h2>Newsletter</h2>
<p>Si vous vous inscrivez à {NEWSLETTER_NAME}, votre adresse e-mail est conservée par notre prestataire Brevo (Sendinblue SAS, France, données hébergées dans l'Union européenne) pour vous envoyer la lettre (base légale : votre consentement, art. 6.1.a RGPD). L'inscription se fait en double validation et chaque e-mail contient un lien de désinscription. Brevo peut mesurer l'ouverture des e-mails et les clics. Voir la <a href="https://www.brevo.com/fr/legal/privacypolicy/" rel="nofollow noopener" target="_blank">politique de confidentialité de Brevo</a>.</p>
<h2>Mesure d'audience</h2>
<p>Nous utilisons Umami Cloud (hébergé dans l'Union européenne) pour compter les visites et les clics de façon anonyme et agrégée, sans cookie ni donnée permettant de vous identifier.</p>
<p>Uniquement si vous l'acceptez (petite barre en bas de page), nous utilisons aussi Google Analytics 4 (Google Ireland Ltd / Google LLC) pour mieux comprendre la fréquentation du site. Nous n'envoyons jamais à Google les questions posées à la pharmacienne virtuelle : seule l'adresse de la page, sans ses paramètres, est transmise. Google Analytics dépose des cookies (« _ga… », durée maximale 13 mois) et reçoit l'adresse de la page consultée (sans les paramètres de recherche), des informations sur votre navigateur et une localisation approximative ; Google Analytics 4 ne conserve pas votre adresse IP. Des données peuvent être transférées aux États-Unis dans le cadre du Data Privacy Framework UE–États-Unis. Si vous refusez, rien n'est chargé depuis Google. Votre choix est conservé 13 mois (accord) ou 6 mois (refus) ; vous pouvez le modifier à tout moment avec le lien « Cookies » en bas de chaque page. Voir les <a href="https://policies.google.com/privacy?hl=fr" rel="nofollow noopener" target="_blank">règles de confidentialité de Google</a>.</p>
<h2>Liens affiliés</h2><p>En cliquant sur un lien affilié, le site partenaire peut déposer ses propres cookies, selon sa politique.</p>
<h2>Vos droits</h2>
<p>Accès, rectification, effacement, opposition, retrait du consentement : <a href="mailto:{EMAIL}">{EMAIL}</a>. Vous pouvez aussi saisir la CNIL (<a href="https://www.cnil.fr" rel="noopener">cnil.fr</a>).</p>""", "Confidentialité")

    simple("/liens-affilies.html", f"Liens affiliés (disclosure) | {BRAND}",
           f"Transparence : comment {BRAND} utilise les liens affiliés du rayon conseil, des guides et du Journal.",
           "Liens affiliés (disclosure)", f"""
<p>{BRAND} est financé en partie par des liens affiliés : si vous achetez un produit après avoir cliqué sur l'un de ces liens, le site peut percevoir une commission, <strong>sans surcoût pour vous</strong>.</p>
<ul>
  <li>Les pages et le rayon qui en contiennent portent la mention « Contient des liens affiliés ».</li>
  <li>Les bannières et affiches du site (bandeau du haut, carrousels, affiche de l'officine) sont des publicités : elles portent la mention « Publicité · lien affilié » et renvoient vers un marchand partenaire. Elles ne concernent jamais un médicament et n'annoncent aucun prix ni aucune remise que nous n'aurions pas vérifiés.</li>
  <li>Les liens affiliés ne concernent que des produits de parapharmacie, d'hygiène et du petit matériel. <strong>Aucun médicament</strong> n'est proposé.</li>
  <li>Une commission ne change jamais les conseils de la pharmacienne virtuelle ni le contenu de nos guides.</li>
  <li>Nous n'inventons ni prix, ni avis, ni tests.</li>
</ul>
<h2>Amazon</h2><p>{AMAZON_MENTION}</p>
<h2>Autres marchands (réseau Awin)</h2><p>Liens affiliés via le réseau Awin vers : {esc(", ".join(sorted({l["marchand"] for l in LINKS.values() if "awin" in l and l.get("marchand")})) or "aucun pour le moment")}.</p>""", "Liens affiliés")


# ---------------------------------------------------------------- guides & journal
def sources_html(src):
    if not src:
        return ""
    li = "".join(f'<li><a href="{esc(s)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, s in src)
    return f'<section class="sources"><h2>Sources</h2><ul>{li}</ul></section>'


def faq_html(faq):
    items = "".join(f"<details><summary>{esc(q)}</summary><div>{expand(a)}</div></details>" for q, a in faq)
    return f'<section class="faq"><h2>Questions fréquentes</h2>{items}</section>'


def article_ld(kind, d, path):
    return {"@context": "https://schema.org", "@type": kind, "headline": d["h1"], "description": d["description"],
            "datePublished": d["date"], "dateModified": d.get("updated", d["date"]), "inLanguage": "fr-FR",
            "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
            "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path,
            "image": SITE + d.get("image", "/img/og/default.jpg")}


DISCLAIMER = f'<p class="avert">Information générale, pas un avis médical. Urgence : 15 ou 112. <a href="{u("/avertissement-sante.html")}">En savoir plus</a></p>'


def build_guides():
    for g in GUIDES:
        texts = [g["intro"], g["verdict"], g["how_to_choose"]] + [o["body"] for o in g["options"]] + [a for _, a in g["faq"]]
        tableau = "".join(f'<tr><th scope="row">{esc(o["name"])}</th><td>{esc(o["best_for"])}</td><td>{esc(o["watch"])}</td></tr>' for o in g["options"])
        opts = "".join(f"""
<section class="option" id="{o['id']}">
  <h2>{esc(o['name'])}</h2>
  <p class="option__pour"><strong>Idéal pour :</strong> {esc(o['best_for'])}</p>
  {expand(o['body'])}
  <div class="pc"><div><h3>Points forts</h3><ul>{''.join(f'<li>{esc(x)}</li>' for x in o['pros'])}</ul></div>
  <div><h3>Points de vigilance</h3><ul>{''.join(f'<li>{esc(x)}</li>' for x in o['cons'])}</ul></div></div>
</section>""" for o in g["options"])
        related = [p for p in POSTS if p.get("guide") == g["slug"]]
        rel = (f'<section class="lies"><h2 class="sans-sommaire">À lire aussi</h2><div class="cartes">{"".join(carte_post(p) for p in related[:2])}</div></section>') if related else ""
        path = f"/guides/{g['slug']}.html"
        body = f"""
{bandeau(esc(g['h1']), [("Accueil", "/"), ("Guides", "/guides/")], "", f"Mis à jour le {fr_date(g.get('updated', g['date']))}, {g['read']} min de lecture", PH.article(g))}
<main class="section page-texte"><div class="wrap lecture"><article class="texte">
  {aff_notice(texts)}{DISCLAIMER}
  {expand(g['intro'])}
  <div class="verdict"><h2>En bref</h2>{expand(g['verdict'])}</div>
  <div class="tableau"><table><thead><tr><th>Option</th><th>Idéal pour</th><th>À surveiller</th></tr></thead><tbody>{tableau}</tbody></table></div>
  {opts}
  <section><h2>Comment choisir</h2>{expand(g['how_to_choose'])}</section>
  {vitrine_article(g["h1"], " ".join(texts), "vitrine-guide")}
  {carrousel("guide-" + g["slug"], compact=True)}
  {faq_html(g['faq'])}{cta_lea("guide-" + g['slug'])}{rel}{sources_html(g.get('sources'))}
</article>@@COTE@@</div></main>
{newsletter_block("guide")}"""
        body, liens = sommaire(body)
        body = body.replace("@@COTE@@", cote(liens, "cote-guide"))
        ld = [article_ld("Article", g, path), breadcrumb([("Accueil", "/"), ("Guides", "/guides/"), (g["h1"], path)]), faq_jsonld(g["faq"])]
        page(path, g["title"], g["description"], body, ld, lastmod=g.get("updated", g["date"]), priority="0.8",
             og_type="article", image=g.get("image", "/img/og/default.jpg"))
    cartes = "".join(carte_guide(g, "h2") for g in GUIDES) or '<p class="petit">Les premiers guides arrivent très bientôt. En attendant, <a href="' + u("/#lea") + '">posez votre question à la pharmacienne</a>.</p>'
    body = f"""
{bandeau("Guides comparatifs", [("Accueil", "/"), ("Guides", "")])}
<main class="section page-texte"><div class="wrap">
  <p class="chapeau">Crèmes, sprays, thermomètres, trousse de secours : nos comparatifs pour choisir selon l'usage, avec des sources officielles. Pour les questions pratiques, voir aussi <a href="{u('/journal/')}">le Journal</a>.</p>
  <div class="cartes">{cartes}</div>
  {carrousel("guides-index")}{cta_lea("guides-index")}
</div></main>
{newsletter_block("guides")}"""
    page("/guides/", f"Guides comparatifs parapharmacie | {BRAND}",
         "Comparatifs de produits de parapharmacie et de petit matériel de santé pour bien choisir selon l'usage, avec des sources officielles.",
         body, [breadcrumb([("Accueil", "/"), ("Guides", "/guides/")])], priority="0.7")


def build_blog():
    gs = {g["slug"]: g for g in GUIDES}
    for p in POSTS:
        texts = [p["answer"], p["body"]] + [a for _, a in p["faq"]]
        g = gs.get(p.get("guide"))
        guide_box = f'<aside class="encart-guide"><span>Guide lié</span><a href="{u("/guides/" + g["slug"] + ".html")}">{esc(g["h1"])} →</a></aside>' if g else ""
        autres = sorted((q for q in POSTS if q["slug"] != p["slug"]), key=lambda q: q["category"] != p["category"])[:2]
        lies = f'<section class="lies"><h2 class="sans-sommaire">À lire aussi</h2><div class="cartes">{"".join(carte_post(q) for q in autres)}</div></section>' if autres else ""
        path = f"/journal/{p['slug']}.html"
        body = f"""
{bandeau(esc(p['h1']), [("Accueil", "/"), ("Journal", "/journal/"), (p['category'], "")], "", f"{fr_date(p['date'])}, {p['read']} min de lecture", PH.article(p))}
<main class="section page-texte"><div class="wrap lecture"><article class="texte">
  {aff_notice(texts)}{DISCLAIMER}
  <div class="reponse"><span class="reponse__titre">La réponse courte</span>{expand(p['answer'])}</div>
  {expand(p['body'])}
  {vitrine_article(p["h1"], " ".join(texts), "vitrine-journal")}
  {guide_box}{carrousel("journal-" + p["slug"], compact=True)}{faq_html(p['faq'])}{cta_lea("journal-" + p['slug'])}{lies}{sources_html(p.get('sources'))}
</article>@@COTE@@</div></main>
{newsletter_block("journal")}"""
        body, liens = sommaire(body)
        body = body.replace("@@COTE@@", cote(liens, "cote-journal"))
        ld = [article_ld("BlogPosting", p, path), breadcrumb([("Accueil", "/"), ("Journal", "/journal/"), (p["h1"], path)]), faq_jsonld(p["faq"])]
        page(path, p["title"], p["description"], body, ld, lastmod=p.get("updated", p["date"]), priority="0.7",
             og_type="article", image=p.get("image", "/img/og/default.jpg"))
    cats = list(dict.fromkeys(p["category"] for p in POSTS))
    filtres = '<div class="filtres" data-filtre-cartes role="toolbar" aria-label="Thèmes"><button type="button" class="filtre actif" data-cat="">Tout</button>' + "".join(
        f'<button type="button" class="filtre" data-cat="{esc(c)}">{esc(c)}</button>' for c in cats) + "</div>"
    cartes = "".join(carte_post(p, "h2", i == 0) for i, p in enumerate(POSTS)) or '<p class="petit">Les premiers articles arrivent très bientôt.</p>'
    body = f"""
{bandeau("Le Journal", [("Accueil", "/"), ("Journal", "")])}
<main class="section page-texte"><div class="wrap">
  <p class="chapeau">Rhume, peau, bébé, soleil, trousse de secours, sommeil : des réponses claires et sourcées aux questions que l'on se pose avant de passer à la pharmacie. Pour comparer des produits, voir <a href="{u('/guides/')}">nos guides</a>.</p>
  {filtres}
  <div class="cartes cartes--journal">{cartes}</div>
  {carrousel("journal-index")}{cta_lea("journal-index")}
</div></main>
{newsletter_block("journal-index")}"""
    page("/journal/", f"Journal : santé du quotidien | {BRAND}",
         "Le Journal : réponses claires et sourcées sur les petits maux du quotidien, les soins de bébé, la peau, le soleil et la trousse de secours.",
         body, [breadcrumb([("Accueil", "/"), ("Journal", "/journal/")])], priority="0.8")


INDEXNOW_KEY = "3f6c1a9e7b2d4c58a0e1f9b7c6d5e4a3"
RAY_T = {r["id"]: r["titre"] for r in RAYONS}


def build_bons_usages():
    """Outil /bons-usages/ : notices officielles telles qu'écrites. Règles dans bons_usages.py.
    Aucun lien affilié, aucune pub (promo=False), aucune posologie."""
    N = BU.notices()
    court = {p["cis"]: p["court"] for p in BU.PRODUITS}
    ordre = {"alerte": 0, "contre": 1, "grossesse": 2, "precau": 3, "inter": 4}
    noms_parties = {"contre": "Contre-indications", "grossesse": "Grossesse et allaitement",
                    "precau": "Précautions", "inter": "Autres médicaments (interactions)", "alerte": "Encadré de la notice"}

    def lignes(ls):
        h, puces = "", []
        for l in ls:
            if l["puce"]:
                puces.append(f"<li>{esc(l['t'])}</li>")
                continue
            if puces:
                h += "<ul>" + "".join(puces) + "</ul>"; puces = []
            h += f"<p>{esc(l['t'])}</p>"
        if puces:
            h += "<ul>" + "".join(puces) + "</ul>"
        return h

    def fiche(cis):
        n = N[cis]
        groupes = {}
        for p in n["parties"]:
            groupes.setdefault(p["type"], []).append(p)
        blocs = ""
        for t in sorted(groupes, key=lambda x: ordre[x]):
            inner = "".join((f'<h4>{esc(p["titre"])}</h4>' if p["titre"] else "") + lignes(p["lignes"]) for p in groupes[t])
            ouvert = " open" if t in ("contre", "alerte") else ""
            blocs += (f'<details class="bu-bloc bu-bloc--{t}" data-type="{t}"{ouvert}><summary>{noms_parties[t]}</summary>'
                      f'<div class="bu-cite">{inner}</div></details>')
        pour = "".join(f"<p>{esc(x)}</p>" for x in n["pour"])
        return f"""
<article class="bu-fiche" id="m-{cis}" data-cis="{cis}">
  <h3>{esc(n['nom'])}</h3>
  <p class="bu-source">Texte recopié de la <strong>notice officielle</strong>, mise à jour le {esc(n['maj'])} (ANSM) ·
    <a href="{n['url']}" target="_blank" rel="noopener">voir la notice sur la base de données publique des médicaments</a></p>
  <details class="bu-bloc bu-bloc--pour" open><summary>Dans quels cas est-il utilisé ? (rubrique 1)</summary><div class="bu-cite">{pour}</div></details>
  {blocs}
  <p class="bu-poso">Cet outil n'indique <strong>aucune dose</strong> : la posologie est dans la rubrique 3 de la notice. <strong>Demandez conseil à votre pharmacien.</strong></p>
</article>"""

    def alerte(s):
        a = s["alerte"] or next(x for x in BU.SITUATIONS if x["id"] == s.get("meme_alerte"))["alerte"]
        intro = f"<p>{esc(a['intro'])}</p>" if a["intro"] else ""
        items = "".join(f"<li>{esc(i)}</li>" for i in a["items"])
        liste = f"<ul>{items}</ul>" if len(a["items"]) > 1 else f"<p>{esc(a['items'][0])}</p>"
        return f"""
<aside class="bu-alerte" data-sit="{s['id']}" hidden>
  <p class="bu-alerte__titre">Signes d'alerte</p>
  <div class="bu-cite">{intro}{liste}</div>
  <p class="bu-source">Source : <a href="{a['url']}" target="_blank" rel="noopener">{esc(a['source'])}</a> (page du {esc(a['date'])})</p>
  <p class="bu-15">{esc(a['urgence'])}</p>
</aside>"""

    sits = "".join(f'<button type="button" class="bu-choix" data-sit="{s["id"]}" data-produits="{" ".join(s["produits"])}"'
                   f'{" data-grossesse=1" if s.get("grossesse_dabord") else ""} aria-pressed="false">{esc(s["titre"])}</button>'
                   for s in BU.SITUATIONS)
    prods = "".join(f'<button type="button" class="bu-choix bu-prod" data-cis="{p["cis"]}" aria-pressed="false" hidden>{esc(p["court"])}</button>'
                    for p in BU.PRODUITS)
    autres = "".join(f'<option value="{p["cis"]}">{esc(p["court"])}</option>' for p in BU.PRODUITS)
    data = {"noms": court, "inter": BU.interactions(), "notices": {c: N[c]["url"] for c in N}, "maj": {c: N[c]["maj"] for c in N}}
    body = f"""
{bandeau("Bons usages : ce que dit la notice", [("Accueil", "/"), ("Bons usages", "")], kicker="Outil d'information")}
<main class="section bu">
  <div class="wrap">
    <p class="chapeau">Choisissez une situation et un médicament courant sans ordonnance : vous lisez ses contre-indications et précautions <strong>telles qu'elles sont écrites dans sa notice officielle</strong>, avec le lien vers la source.</p>
    <p class="bu-mention"><strong>Information générale, ne remplace pas un avis médical.</strong> Aucune dose, aucun conseil personnalisé : pour savoir si un médicament vous convient, demandez conseil à votre pharmacien. Urgence : 15 ou 112.</p>

    <section class="bu-etape"><h2><span>1</span> La situation</h2><div class="bu-choix-liste" id="bu-sits">{sits}</div></section>
    <section class="bu-etape" id="bu-etape2" hidden><h2><span>2</span> Le médicament</h2><div class="bu-choix-liste" id="bu-prods">{prods}</div></section>
    <section class="bu-fiches" id="bu-fiches">{''.join(fiche(p["cis"]) for p in BU.PRODUITS)}</section>
    {''.join(alerte(s) for s in BU.SITUATIONS)}

    <section class="bu-etape bu-inter" id="bu-inter" hidden>
      <h2><span>3</span> Vous prenez aussi un autre de ces médicaments ?</h2>
      <label for="bu-autre">Comparer avec :</label>
      <select id="bu-autre"><option value="">— choisir —</option>{autres}</select>
      <div id="bu-inter-res" class="bu-inter__res" aria-live="polite"></div>
    </section>

    <section class="bu-pied">
      <h2>Comment fonctionne cet outil</h2>
      <ul>
        <li>Les textes viennent de la <a href="https://base-donnees-publique.medicaments.gouv.fr/" target="_blank" rel="noopener">base de données publique des médicaments</a> (ANSM, HAS, Assurance Maladie). Ils sont recopiés sans modification, puis relus ligne par ligne contre la notice en ligne.</li>
        <li>Seules les rubriques 1 (dans quels cas) et 2 (avant de prendre) sont reprises. La rubrique 3 (posologie) ne l'est jamais.</li>
        <li>Une interaction n'est affichée que si la notice de l'un des deux médicaments la mentionne. Sinon : information non disponible, demandez à votre pharmacien.</li>
        <li>Aucun médicament n'est vendu ni recommandé ici, et cette page ne contient aucun lien affilié.</li>
      </ul>
      <p><strong>Demandez conseil à votre pharmacien.</strong> Pharmacie de garde : 3237. Urgence : <strong>15</strong> ou <strong>112</strong>.</p>
    </section>
  </div>
</main>
<script type="application/json" id="bu-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>"""
    js = f'\n<script src="{u("/js/bons-usages.js")}?v={file_version("js/bons-usages.js")}" defer></script>'
    page("/bons-usages/", f"Bons usages des médicaments sans ordonnance : ce que dit la notice | {BRAND}",
         "Contre-indications, précautions et interactions de médicaments courants sans ordonnance, telles qu'écrites dans la notice officielle. Sans dose ni avis personnalisé.",
         body, [breadcrumb([("Accueil", "/"), ("Bons usages", "/bons-usages/")])], priority="0.5", promo=False, extra_js=js)


def build_sitemap():
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority></url>\n" for p, lm, pr in PAGES)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write(f"/{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    rayons = "\n".join(f"- [{RAY_T[k]}]({SITE}/rayon/{v['slug']}/): {v['description']}" for k, v in PAGES_RAYON.items())
    write("/llms.txt", f"""# {BRAND}

> Site éditorial santé et parapharmacie en français. Une pharmacienne virtuelle (intelligence artificielle, sans prénom) répond aux questions de santé du quotidien, indique un niveau de gravité et quand consulter, et propose un rayon de produits de parapharmacie (jamais de médicaments). Informations générales, pas un avis médical. Urgence : 15 ou 112.

## Pages principales
- [Accueil : parler à la pharmacienne virtuelle]({SITE}/)
- [Le rayon conseil (30 rayons)]({SITE}/rayon/)
- [Notre méthode]({SITE}/notre-methode.html)
- [Avertissement santé]({SITE}/avertissement-sante.html)
- [Liens affiliés (disclosure)]({SITE}/liens-affilies.html)

## Rayons
{rayons}
""")
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


def build_404():
    body = f'<main class="section page-texte"><div class="wrap texte"><h1>Page introuvable</h1><p>Cette page n\'existe pas ou a été déplacée. <a href="{u("/")}">Retour à l\'officine</a> ou <a href="{u("/journal/")}">voir le Journal</a>.</p></div></main>'
    write("/404.html", head(f"Page introuvable | {BRAND}", "Page introuvable.", "/404.html") + header() + body + footer())


def main():
    slugs = [g["slug"] for g in GUIDES] + [p["slug"] for p in POSTS]
    assert len(slugs) == len(set(slugs)), "slug en double"
    for r in RAYONS:
        for p in r["produits"]:
            if p["lien"].startswith("Amazon "):
                LINKS.setdefault(p["lien"], {"amazon": p["lien"][7:], "marchand": "Amazon"})
            assert p["lien"] in LINKS, f"lien inconnu : {p['lien']}"
    for p in produits():
        if p["lien"].startswith("Amazon "):
            LINKS.setdefault(p["lien"], {"amazon": p["lien"][7:], "marchand": "Amazon"})
    build_home()
    build_static_pages()
    build_rayons()
    build_guides()
    build_blog()
    build_bons_usages()
    build_404()
    build_sitemap()
    print(f"OK : {len(PAGES)} pages, {len(GUIDES)} guides, {len(POSTS)} articles, {sum(len(r['produits']) for r in RAYONS)} produits au rayon")


if __name__ == "__main__":
    main()
