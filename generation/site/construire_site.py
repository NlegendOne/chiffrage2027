# -*- coding: utf-8 -*-
"""Site statique chiffrage2027.fr, v1 (décision de Nicolas du 26/11/2026 : site d'abord, tables ensuite).

Le site est généré depuis les sorties contrôlées de la chaîne actuelle, sans rien recalculer :
 - « Le budget » et « Et pour moi ? » : pages publiées (out_maj_2026-11/pages_v3/), blocs de données inchangés
   à l'octet près (contrôlé ici) ; seuls changent les adresses (bloc config), les polices (auto-hébergées),
   l'en-tête du document (titre, description, adresse canonique) et le lien « fiche détaillée », qui mène
   désormais à la page du candidat ;
 - le rapport, la méthode (annexes B et C), les corrections et les pages candidats : texte du rapport publié
   (rapport_maj/rapport_2026-11-26.md), converti en HTML sans réécriture ;
 - l'accueil : liste des candidats, puis la fiche « Qui est candidat » du rapport.
Aucun nombre n'est écrit ici : tous viennent du rapport ou des pages contrôlés.

Usage : python3 -I site_gen/construire_site.py <dossier de sortie> [--version AAAA-MM-JJ]   (depuis travail/)"""
import html, json, os, re, shutil, sys, unicodedata
import markdown

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, "generation", "pages"))
sys.path.insert(0, os.path.join(RACINE, "controle"))
from build_pages_v3 import prefixe, bloc, POLICES  # noqa: E402
from controle_textes_travail import chercher_html, chercher  # noqa: E402  (contrôle 7, renforcé le 27/11/2026)
from moteur import tables as TB  # noqa: E402
sys.path.insert(0, os.path.join(RACINE, "generation"))
from donnees_ouvertes import construire as _donnees_ouvertes  # noqa: E402
import fiche_mesures as FM  # noqa: E402
DONNEES_OUVERTES = set(_donnees_ouvertes()[0])   # fichiers servis à /donnees/ (pour le contrôle des liens)

# « Les mesures, une par une » (choix de l'auteur du 09/12/2026) : liste unique de la page d'un candidat de la grille.
MESURES = json.load(open(FM.SORTIE, encoding="utf-8"))


def annexe_sans_tableaux(annexe):
    """Annexe A d'un candidat de la grille, pour sa page : les tableaux des parties 4 et 6 y sont remplacés par la liste
    « Les mesures, une par une » ; titres, ancres, phrase de solde, choix de calcul et remarques restent. Le rapport garde tout."""
    out, partie = [], None
    for l in annexe.split("\n"):
        m = re.match(r"#### (\d)\. ", l)
        if m:
            partie = m.group(1)
            out.append(l)
            if partie == "4":
                out += ["", "Les lignes vérifiées sont dans « Les mesures, une par une », plus haut sur cette page, avec leur repère et leur verdict ; les tableaux complets sont dans le rapport.", ""]
            continue
        if partie == "4":
            continue
        if partie == "6":
            if l.startswith("|") or l == "Lignes annoncées avec un montant et non comptées dans le solde :":
                continue
            fin = " Calcul de l'auteur, poste par poste :"
            if l.endswith(fin):
                l = l[:-len(fin)] + " Calcul de l'auteur ; chaque poste est dans « Les mesures, une par une », plus haut sur cette page, et le tableau complet dans le rapport."
        out.append(l)
    t = re.sub(r"\n{3,}", "\n\n", "\n".join(out))
    assert t.count("« Les mesures, une par une », plus haut sur cette page") == 2, "annexe A de forme inattendue"
    return t


def annexe_liste_a_part(annexe):
    """Annexe A d'un candidat de la liste à part, pour sa page (choix de l'auteur du 09/12/2026) : sans la partie 6 (solde, jamais
    calculé sur la liste à part), sans les parties dont le texte commence par « Sans objet », et sans le tableau des sept critères
    quand aucun n'est rempli (sa phrase reste). Le rapport garde tout."""
    blocs, tete = [], []
    for l in annexe.split("\n"):
        if re.match(r"#### \d\. ", l):
            blocs.append([l])
        elif blocs:
            blocs[-1].append(l)
        else:
            tete.append(l)
    out = list(tete)
    for b in blocs:
        n, corps = b[0][5], "\n".join(b[1:]).strip()
        if n == "6" or corps.startswith("Sans objet"):
            continue
        if n == "7" and corps.startswith("0 critère sur 7"):
            b = [l for l in b if not l.startswith("|")]
        out += b
    assert len(blocs) == 8, "annexe A de forme inattendue"
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


OUVERTURES = {r["candidat_id"]: r["ouverture"] for r in TB.lire("fiches_liste_a_part")}
_SANS_OBJET = re.compile(r"(?:(?<=^)|(?<=\. ))[^.]*\bsans objet\b[^.]*\.(?: |$)")


CANDIDATES = {"polony"}   # accord du titre de rubrique de la fiche de la liste à part


def fiche_liste_a_part(fiche, cid, niv):
    """Fiche d'un candidat de la liste à part, pour sa page (choix de l'auteur du 09/12/2026) : les paragraphes de la fiche du rapport,
    rangés en trois rubriques sous une phrase d'ouverture. Ni la phrase « En une phrase » ni le tableau des résultats, sans objet
    (le statut en tête de page les dit) ; une phrase qui ne dit que « sans objet » n'est pas recopiée. Le rapport garde sa fiche."""
    par, statut = {}, None
    for l in fiche.split("\n"):
        m = re.match(r"\*\*([^*]+?)\.\*\* (.*)$", l)
        if m:
            par[m.group(1)] = _SANS_OBJET.sub("", m.group(2)).strip()
        elif l.startswith("*") and not l.startswith("**") and statut is None:
            statut = l
    attendus = ["En une phrase", "Ce que dit le programme", "Ce que disent les repères", "Ce que nous en tirons (calcul de l'auteur)", "À savoir", "Pour vérifier"]
    assert list(par) == attendus and statut and all(par[k] for k in attendus[1:]), ("fiche de la liste à part de forme inattendue", cid, list(par))
    h = "#" * (niv + 1) + " "
    return "\n\n".join(["**" + OUVERTURES[cid] + "**",
                         h + ("Ce qu'elle propose" if cid in CANDIDATES else "Ce qu'il propose"), par["Ce que dit le programme"],
                         h + "Pourquoi nous ne pouvons pas chiffrer", par["Ce que nous en tirons (calcul de l'auteur)"],
                         "**Ce qu'il faudrait.** Au moins trois mesures chiffrées ou chiffrables : c'est le seuil à partir duquel un solde est calculé (méthode, § 1).",
                         h + "Ce que nous avons vérifié", par["Ce que disent les repères"], par["À savoir"],
                         h + "Ce que nous avons lu", statut, par["Pour vérifier"]])


DOMAINE = "https://chiffrage2027.fr"
NOM = "Nicolas Langlois d'Estaintot"
CONTACT = "contact@chiffrage2027.fr"
DATAGOUV = "https://www.data.gouv.fr/datasets/6b22b19bb9d482561688febd"  # fiche data.gouv.fr des données, citée par son identifiant
# Depuis la migration en tables (06/12/2026) : le site se génère depuis les sorties de la chaîne (sorties/), elles-mêmes générées
# depuis les tables ; la date du site est celle des données (champ date_mise_a_jour du jeu). Aucune liste de versions ici.
SORTIES = os.path.join(RACINE, "sorties")
RAPPORT_MD = os.path.join(SORTIES, "rapport", "rapport.md")
PAGES = os.path.join(SORTIES, "pages")
JEU = os.path.join(SORTIES, "presidentielle2027_simulateur.json")
CSS = os.path.join(RACINE, "gabarits", "css")
GAB_SITE = os.path.join(RACINE, "gabarits", "site")
POLICES_DIR = os.path.join(GAB_SITE, "polices")
VERSION = json.load(open(JEU, encoding="utf-8"))["meta"]["date_mise_a_jour"]
DATE_SITE = VERSION
ETAT_AU = json.load(open(JEU, encoding="utf-8"))["meta"]["date_recherche"]
META_DATES = ('<meta name="date" content="' + DATE_SITE + '">\n<meta property="article:modified_time" content="' + DATE_SITE + '">\n'
              '<meta name="etat-au" content="' + ETAT_AU + '">\n')
_MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
_a, _m, _j = (int(x) for x in VERSION.split("-"))
DATE_SITE_LONG = "%s %s %d" % ("1er" if _j == 1 else str(_j), _MOIS[_m - 1], _a)

# Les gabarits écrivent les liens entre pages en adresses complètes du site ; le site les sert en adresses relatives.
ARTEFACTS = {
    "https://chiffrage2027.fr/le-budget/": "/le-budget/",
    "https://chiffrage2027.fr/et-pour-moi/": "/et-pour-moi/",
    "https://chiffrage2027.fr/rapport/": "/rapport/",
}

# Candidats qui ont une fiche dans le rapport : table candidats (identifiant, titre de la fiche dans le rapport, nom, groupe).
# Adresse : colonne slug, prénom-nom sans accents (architecture.md, § 11), fixée une fois pour toutes. Ordre : grille, liste à part, retirés.
_GROUPE = {"grille": "grille", "liste à part": "a_part", "retiré": "retire"}
_C = [c for c in TB.lire("candidats") if c["grille_statut"] in _GROUPE and c["titre_fiche"]]
def _nom_de_famille(c):      # ordre alphabétique du nom de famille (« Le Pen » avant « Lisnard », « de Villepin » à V), sans accents
    n = c["nom"].split(" ", 1)[1]
    n = n[3:] if n.startswith("de ") else n
    return "".join(x for x in unicodedata.normalize("NFD", n) if unicodedata.category(x) != "Mn").lower()


CANDIDATS = [(c["candidat_id"], c["titre_fiche"], c["nom"], _GROUPE[c["grille_statut"]])
             for g in ("grille", "a_part", "retire") for c in sorted((c for c in _C if _GROUPE[c["grille_statut"]] == g), key=_nom_de_famille)]
SLUGS = {c["candidat_id"]: c["slug"] for c in _C}
GROUPES = [("grille", "Dans la grille"), ("a_part", "Liste à part (signe du solde non établi)"), ("retire", "Hors du dossier")]
_TABLE = {c["candidat_id"]: c for c in _C}


def statut_hors(cid, court=False):
    """Statut d'un candidat hors du dossier, lu dans la table candidats (10/12/2026) : retrait daté, ou critère du dossier qui n'est plus rempli."""
    c = _TABLE[cid]
    if c["statut"] == "retire":
        d = c["statut_date"]
        assert d, cid + " : candidature retirée sans date (statut_date)"
        quand = "%s %s %s" % (("1er" if int(d[8:]) == 1 else str(int(d[8:]))), _MOIS[int(d[5:7]) - 1], d[:4])
        return "Candidature retirée : fiche gardée, hors grille" if court else "Candidature retirée le %s ; fiche gardée, hors grille." % quand
    assert c["grille_motif"], cid + " : hors du dossier sans motif (grille_motif)"
    return "Hors du dossier : fiche gardée, hors grille" if court else "Hors du dossier : %s ; fiche gardée, hors grille." % c["grille_motif"]


def sans_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def slug_adresse(nom):
    return re.sub(r"[^a-z0-9]+", "-", sans_accents(nom).lower()).strip("-")


def slug_gfm(titre):
    """Ancre des titres, même règle que celle des liens du rapport (forme GitHub)."""
    t = re.sub(r"<[^>]+>", "", titre)
    t = html.unescape(t).lower()
    t = "".join(c for c in t if c.isalnum() or c in " -_")
    return t.replace(" ", "-")


def e(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- feuilles et gabarit commun
def feuille_polices():
    return ('@font-face{font-family:"Archivo";src:url("/polices/archivo.woff2") format("woff2");font-weight:100 900;font-stretch:62% 125%;font-style:normal;font-display:swap}\n'
            '@font-face{font-family:"Libre Franklin";src:url("/polices/libre-franklin.woff2") format("woff2");font-weight:100 900;font-style:normal;font-display:swap}\n'
            '@font-face{font-family:"Libre Franklin";src:url("/polices/libre-franklin-italique.woff2") format("woff2");font-weight:100 900;font-style:italic;font-display:swap}\n')


def feuille_site():
    lire = lambda n: open(os.path.join(CSS, n), encoding="utf-8").read()
    hors = "html{-webkit-text-size-adjust:100%}\nbody{margin:0}\n"
    return (feuille_polices() + hors + prefixe(lire("tokens.css")) + prefixe(lire("commun.css"))
            + prefixe(open(os.path.join(GAB_SITE, "site.css"), encoding="utf-8").read()))


GRILLE = json.load(open(os.path.join(SORTIES, "grille.json"), encoding="utf-8"))["candidats"]
GRAND_PUBLIC_MD = os.path.join(SORTIES, "rapport", "grand_public.md")
NIVEAUX = {"A": "Fiables", "B": "Plutôt fiables", "C": "Enjolivés", "D": "Très enjolivés"}     # correspondance du 16/11/2026 (annexe B)
# Axe « Et le déficit ? » (choix de l'auteur du 08/12/2026) : les libellés sont lus tels quels dans sorties/axe_deficit.json,
# jamais recomposés ici ; les lettres de l'axe ne sont plus affichées (elles restent des noms de calcul dans les données).
AXE = json.load(open(os.path.join(SORTIES, "axe_deficit.json"), encoding="utf-8"))
ETAT_AU_LONG = "%s %s %s" % (("1er" if int(ETAT_AU[8:]) == 1 else str(int(ETAT_AU[8:]))), _MOIS[int(ETAT_AU[5:7]) - 1], ETAT_AU[:4])


def nb(x, d=1):
    return ("%.*f" % (d, abs(x))).replace(".", ",")


def pc(x):
    # taux de « Chiffres fiables ? » : décimale tronquée, jamais arrondie (règle d'affichage du 21/12/2026)
    return nb((int(round(x * 100000)) // 100) / 10) + " %"


def _effet(s):
    return "inchangé" if s == 0 else ("creusé de %s Md€" if s < 0 else "réduit de %s Md€") % nb(abs(s))


def effet_verifie(cid):
    """Effet vérifié du programme sur le déficit, en mots : le libellé de l'axe « Et le déficit ? », lu tel quel.
    Quand aucun montant n'est confronté à un repère, la phrase dit « selon le calcul de l'auteur » (choix P1)."""
    g = GRILLE[cid]
    suite = "" if (g.get("il_dit_vrai") or {}).get("lignes_confrontees") else ", selon le calcul de l'auteur"
    return AXE["candidats"][cid]["libelle"] + suite


def reserves_axe(cid):
    """Les phrases de réserve de l'axe (résultat serré, mesures juridiquement fragiles), lues telles quelles."""
    return "".join(" " + e(r["texte"]) for r in AXE["candidats"][cid]["reserves"])


def effet_annonce(cid, complet):
    """Ce que le programme annonce (méthode, § 9, règle 14) : total des annonces chiffrées, avec sa mention sur le chiffre lui-même."""
    a = GRILLE[cid].get("solde_annonce") or {}
    if a.get("solde_md") is None:
        return "Trop peu d'annonces chiffrées pour un total"
    if not complet:      # accueil : la mention est dite une fois au-dessus des cartes (choix de l'auteur du 07/12/2026)
        return "En 2032 : déficit " + _effet(a["solde_md"])
    return "En 2032 : déficit %s (total des %d annonces chiffrées du candidat, calcul de l'auteur)" % (_effet(a["solde_md"]), a["annonces_chiffrees"])


def niveau_fiable(cid):
    return NIVEAUX.get((GRILLE[cid].get("il_dit_vrai") or {}).get("lettre"), "Trop peu de chiffres vérifiables")


def phrase_fiable(cid):
    """« Les montants vérifiés sont enjolivés de X % (Y % à l'autre bout de nos fourchettes) » : forme arrêtée le 07/12/2026 (20 h 15) ; nombres lus dans la grille."""
    v = GRILLE[cid].get("il_dit_vrai") or {}
    if v.get("lettre") not in NIVEAUX:
        m = v.get("mention") or "moins de 3 montants confrontés à un repère"
        return e(m[:1].upper() + m[1:]) + "."
    pire = " (%s à l'autre bout de nos fourchettes)" % pc(v["taux_max"]) if v.get("taux_max") is not None and round(v["taux_max"], 3) != round(v["taux"], 3) else ""
    return "Les montants vérifiés sont enjolivés de %s%s, sur %d montants confrontés à un repère." % (pc(v["taux"]), pire, v["lignes_confrontees"])


def tete_verdicts(cid):
    """Tête de fiche : ce que le programme annonce, puis les deux axes en mots, chacun avec sa phrase complète."""
    return ('<div class="verdicts" id="verdicts">'
            '<p><b>Ce que le programme annonce.</b> ' + e(effet_annonce(cid, True)) + '.</p>'
            '<p><b>Et le déficit ? ' + e(AXE["candidats"][cid]["libelle"]) + '.</b> C\'est ce que nous avons pu vérifier pour 2032'
            + ("" if (GRILLE[cid].get("il_dit_vrai") or {}).get("lignes_confrontees") else ", selon le calcul de l'auteur") + '.' + reserves_axe(cid) + '</p>'
            '<p><b>Chiffres fiables ? ' + e(niveau_fiable(cid)) + '.</b> ' + phrase_fiable(cid) + '</p>'
            '<p class="fil">État au ' + ETAT_AU_LONG + '. Les mots de la grille sont définis sur <a href="/le-budget/">Le budget</a> et dans la <a href="/methode/">méthode</a>.</p></div>')


LIENS_NAV = [("/", "Les candidats"), ("/le-budget/", "Le budget"), ("/et-pour-moi/", "Et pour moi ?"),
             ("/rapport/", "Le rapport"), ("/methode/", "Méthode")]


def nav(courant):
    li = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == courant else "", e(t)) for h, t in LIENS_NAV[1:])
    return ('<nav class="site-nav" aria-label="Navigation du site"><div class="wrap">'
            '<a class="site-marque" href="/">chiffrage2027.fr</a><ul>' + li + '</ul></div></nav>')


def pied():
    return ('<footer class="site-pied wrap">'
            '<p>Présidentielle 2027, par ' + e(NOM) + '. Outil d\'information, pas une consigne de vote. Projet personnel et citoyen, sans financement ni commanditaire. Ni compte, ni cookie, ni traceur publicitaire. '
            'Réalisé avec l\'assistance d\'une IA (lecture des documents, calculs, rédaction) ; l\'auteur a fixé la méthode, tranche ce qui engage son nom et répond des chiffres et des verdicts.</p>'
            '<ul><li><a href="/en-bref/">L\'essentiel en une page</a></li><li><a href="/incoherences/">Incohérences</a></li><li><a href="/corrections/">Corrections</a></li><li><a href="/annonces-modifiees/">Annonces modifiées</a></li><li><a href="/methode/">Méthode</a></li>'
            '<li><a href="/qui-sommes-nous/">Qui sommes-nous</a></li><li><a href="/donnees-et-code/">Données et code</a></li>'
            '<li><a href="/mentions-legales/">Mentions légales</a></li><li><a href="/signaler/">Signaler une erreur</a></li><li><a href="mailto:' + CONTACT + '">' + CONTACT + '</a></li></ul>'
            '</footer>')


TYPO = [(re.compile(r"(\d) (?=\d{3}(?!\d))"), "\\1\u202f"),
        (re.compile(r" (?=[;:?!»%€]|Md€|M€)"), "\u00a0"),
        (re.compile(r"« "), "«\u00a0"),
        (re.compile(r"(\d) (?=(?:postes|emplois|ans|points?|milliards?|millions?|enfants?)(?![a-zà-ÿ]))"), "\\1\u00a0")]


def typo(h):
    """Espaces insécables du texte (mêmes règles que les deux pages), hors balises."""
    def t(seg):
        for r, v in TYPO:
            seg = r.sub(v, seg)
        return seg
    return "".join(x if x.startswith("<") else t(x) for x in re.split(r"(<[^>]*>)", h))


# ---------------------------------------------------------------- renvois en liens (choix P15, fenêtre de présentation du 07/12/2026)
# Codes de source « S… » vers leur ligne de la bibliographie, « annexe X » vers l'annexe, « méthode, § 1 à 3 » vers la section
# correspondante de la page Méthode. Hors liens, titres, scripts et code ; les deux pages interactives ne passent pas ici.
RENVOIS = {"sources": set(), "annexes": {}}
_PARAGRAPHES = {"1": "ce-que-juge-la-grille--deux-axes", "2": "règles-de-calcul-les-mêmes-pour-tous", "3": "le-fact-check--verdicts-et-repères"}


def lier_renvois(h, chemin):
    if not RENVOIS["sources"]:
        return h
    ici_rapport = chemin == "/rapport/"
    base = "" if ici_rapport else "/rapport/"
    morceaux, profondeur = re.split(r"(<[^>]+>)", h), 0
    for i, m in enumerate(morceaux):
        if m.startswith("<"):
            nom = re.match(r"</?([a-zA-Z0-9]+)", m)
            if nom and nom.group(1).lower() in ("a", "h1", "h2", "h3", "h4", "h5", "h6", "script", "style", "code", "title", "summary"):
                profondeur += -1 if m.startswith("</") else (0 if m.endswith("/>") else 1)
            continue
        if profondeur > 0 or not m.strip() or re.fullmatch(r"\s*S\d{1,3}\s*", m):
            continue
        m = re.sub(r"\bS\d{1,3}\b", lambda x: '<a class="ref" href="%s#src-%s">%s</a>' % (base, x.group(0).lower(), x.group(0)) if x.group(0) in RENVOIS["sources"] else x.group(0), m)
        m = re.sub(r"\b([Aa]nnexe) ([A-G])\b(?! ·)", lambda x: '<a class="ref" href="%s#%s">%s</a>' % (base, RENVOIS["annexes"][x.group(2)], x.group(0)) if x.group(2) in RENVOIS["annexes"] else x.group(0), m)
        m = re.sub(r"\bméthode, § ([1-3])\b", lambda x: '<a class="ref" href="/methode/#%s">%s</a>' % (_PARAGRAPHES[x.group(1)], x.group(0)), m)
        morceaux[i] = m
    return "".join(morceaux)


def page(chemin, titre, description, corps, courant=None, titre_court=None, ld=None):
    corps = typo(lier_renvois(corps, chemin))
    return ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>' + e(titre) + '</title>\n'
            '<meta name="description" content="' + e(description) + '">\n'
            '<link rel="canonical" href="' + DOMAINE + chemin + '">\n'
            '<meta property="og:type" content="website">\n<meta property="og:locale" content="fr_FR">\n'
            '<meta property="og:title" content="' + e(titre_court or titre) + '">\n'
            '<meta property="og:description" content="' + e(description) + '">\n'
            '<meta property="og:url" content="' + DOMAINE + chemin + '">\n'
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n' + META_DATES +
            '<link rel="preload" href="/polices/archivo.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="preload" href="/polices/libre-franklin.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="stylesheet" href="/site.css">\n'
            + ('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n' if ld else '') +
            '</head>\n<body>\n<div class="p27" id="p27">\n'
            '<a class="skip" href="#contenu">Aller au contenu</a>\n'
            + nav(courant) + '\n<main id="contenu">\n' + corps + '\n</main>\n' + pied() + '\n</div>\n</body>\n</html>\n')


# ---------------------------------------------------------------- rapport : découpe et conversion
def lire_rapport():
    md = open(RAPPORT_MD, encoding="utf-8").read()
    md = md.replace("<?claude block asof?> · <?claude block me?>", NOM + " · version du " + DATE_SITE_LONG)
    assert "<?claude" not in md
    for a, b in ARTEFACTS.items():
        md = md.replace(a, b)
    assert "claude.ai/artifact" not in md, "lien d'artefact restant dans le rapport"
    return md


def sections(md):
    """Liste (niveau, titre, ligne de début, ligne de fin exclue) des titres du rapport."""
    lignes = md.split("\n")
    titres = [(len(m.group(1)), m.group(2).strip(), i) for i, l in enumerate(lignes) for m in [re.match(r"^(#{1,6}) (.*)$", l)] if m]
    out = []
    for k, (n, t, i) in enumerate(titres):
        fin = len(lignes)
        for n2, _, j in titres[k + 1:]:
            if n2 <= n:
                fin = j
                break
        out.append((n, t, i, fin))
    return lignes, out


def extrait(md, titre, niveau=None):
    lignes, secs = sections(md)
    m = [s for s in secs if s[1] == titre and (niveau is None or s[0] == niveau)]
    assert len(m) == 1, (titre, len(m))
    n, _, i, fin = m[0]
    return n, "\n".join(lignes[i:fin])


def decaler(md_bloc, de, vers):
    """Change le niveau des titres d'un extrait : le premier passe de « de » à « vers »."""
    d = vers - de
    return re.sub(r"^(#{1,6}) ", lambda m: "#" * max(1, min(6, len(m.group(1)) + d)) + " ", md_bloc, flags=re.M)



# ---- lisibilité (décisions de Nicolas du 07/12/2026, 20 h 52 ; registre) : parties du rapport et corrections repliées, sans changer le texte
PARTIES = {"Glossaire": "Les mots du rapport, définis une fois.",
           "Fiches candidats": "Une fiche par candidat : ce qu'il annonce, ce que nous avons pu vérifier, ce qui reste incertain.",
           "Fiches de contexte": "D'où l'on part, ce que les programmes ont en commun et ce qui les oppose.",
           "Annexe A.": "Le détail des calculs, ligne par ligne, candidat par candidat.",
           "Annexe B.": "La méthode, fixée avant le calcul des résultats.",
           "Annexe C.": "Les limites du travail et les choix faits en connaissant leur effet, datés.",
           "Annexe D.": "Des ménages types et l'effet de chaque programme sur leur revenu.",
           "Annexe E.": "Calendrier, candidatures, situation budgétaire de départ, accès aux documents des candidats.",
           "Annexe F.": "Les versions successives du rapport.",
           "Annonces modifiées": "Ce que chaque candidat disait, ce qu'il dit, avec les dates.",
           "Corrections": "Chaque correction, datée, rangée par rubrique, avec les résultats de la grille qui ont changé.",
           "Quand un programme se contredit": "Les endroits où les documents d'un candidat se contredisent, relevés avec la même grille pour tous.",
           "Annexe G.": "Toutes les sources, avec leur date de consultation."}
DEPLIEES = ("Sommaire", "L'essentiel")
CORR_RESUMES = {r["correction_id"]: r for r in __import__("csv").DictReader(open(os.path.join(RACINE, "donnees", "corrections.csv"), encoding="utf-8")) if r["ligne"] == "1"}
SCRIPT_PLIS = ('<script>(function(){function o(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var t=document.getElementById(h);'
               'for(var x=t;x;x=x.parentElement){if(x.tagName==="DETAILS")x.open=true;}if(t)t.scrollIntoView();}'
               'window.addEventListener("hashchange",o);o();window.addEventListener("beforeprint",function(){'
               'document.querySelectorAll("details").forEach(function(d){d.open=true;});});})();</script>')


def _texte(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


def plier_corrections(h):
    """Chaque correction (repère <!--c:ID--> posé par generation/rapport.py) devient une ligne : son titre et son résumé ; le texte est replié dessous."""
    def un(m):
        cid, corps = m.group(1), m.group(2).strip()
        r = CORR_RESUMES[cid]
        t = re.match(r"<p>(?:<em>[^<]*</em></p>\s*<p>)?<strong>(.*?)</strong>", corps, re.S)
        if t:
            titre = re.sub(r"\.\s*$", "", _texte(t.group(1)))
        else:
            mots = _texte(corps).split()
            titre = " ".join(mots[:14]) + (" …" if len(mots) > 14 else "")
        res = '<span class="corr-resume">%s</span>' % e(r["resume"]) if r.get("resume") else ""
        cites = [cid_c for cid_c, motif in _NOMS_CORR if motif.search(_texte(corps))]
        for cid_c in cites:
            compte[cid_c] = compte.get(cid_c, 0) + 1
        return '<details class="corr" data-cands="%s"><summary><span class="corr-titre">%s</span> %s</summary>\n%s\n</details>\n' % (" ".join(cites), e(titre), res, corps)
    compte = {}
    n = h.count("<!--c:")
    h = re.sub(r"<!--c:(C-\d{4}-\d\d-\d\d-\d\d)-->(.*?)(?=<!--c:|<h[1-4][ >]|\Z)", un, h, flags=re.S)
    assert h.count('<details class="corr" ') == n and "<!--c:" not in h, "correction non repliée"
    return filtre_candidats(limiter_rubriques(h), compte)


# Filtre par candidat de la page des corrections (choix de l'auteur du 15/12/2026) : une correction est rattachée à chaque candidat
# que son texte nomme (nom de famille, mot entier). Le nombre de corrections de chaque bouton est porté par un attribut, pas par le texte : le contrôle des nombres du rapport compare le texte de la page à sa source. Les boutons sont écrits ici, dans l'ordre alphabétique des noms ; la page ne fait que masquer.
def _nom_famille(nom):
    return nom.split(" ", 1)[1].replace("de Villepin", "Villepin")


_NOMS_CORR = [(c[0], re.compile(r"(?<![\w-])" + re.escape(_nom_famille(c[2])) + r"(?![\w-])")) for c in CANDIDATS]


def filtre_candidats(h, compte):
    """Boutons sur grand écran, liste déroulante sur téléphone (choix de l'auteur du 15/12/2026, après avis d'ergonomie) : mêmes choix, même ordre alphabétique,
    jamais triés par nombre. Les corrections qui ne nomment aucun candidat ont leur propre choix, en dernier."""
    m = re.search(r"<h(\d)[^>]*>" + re.escape(e(RUBRIQUES_CORR[0])) + r"</h\1>", h)
    noms = sorted([(c[0], c[2]) for c in CANDIDATS if compte.get(c[0])], key=lambda x: sans_accents(_nom_famille(x[1])))
    total, sans = h.count('<details class="corr" '), h.count('<details class="corr" data-cands="">')
    assert m and noms and sans, "filtre des corrections : rubrique, candidats ou corrections sans candidat introuvables"
    choix = [("", "Tous les candidats", total)] + [(cid, nom, compte[cid]) for cid, nom in noms] + [("_aucun", "Sans candidat nommé", sans)]
    boutons = "".join('<button type="button" class="corr-puce" data-cand="%s" aria-pressed="%s">%s<span class="corr-nb" data-nb="%d"></span></button>'
                      % (cid, "false" if cid else "true", e(nom), nb) for cid, nom, nb in choix)
    options = "".join('<option value="%s" data-nb="%d">%s</option>' % (cid, nb, e(nom)) for cid, nom, nb in choix)
    barre = ('<div class="corr-filtre"><label class="corr-filtre-titre" for="corr-choix">Filtrer par candidat</label>'
             '<select id="corr-choix" class="corr-choix">%s</select>'
             '<div class="corr-puces" role="group" aria-label="Filtrer par candidat">%s</div>'
             '<p class="corr-filtre-note">Une correction apparaît pour chaque candidat que son texte nomme. Le tableau des résultats qui ont changé n\'est pas filtré.</p>'
             '<p class="corr-compte" aria-live="polite" data-un="correction affichée" data-plusieurs="corrections affichées"></p></div>\n' % (options, boutons))
    return h[:m.start()] + barre + h[m.start():]


RUBRIQUES_CORR = ("Annonces et programmes des candidats", "Méthode, choix de calcul et présentation", "Erreurs corrigées et données mises à jour")
CORR_VISIBLES = 10


def limiter_rubriques(h):
    """Chaque rubrique des corrections montre ses jours les plus récents, jusqu'à compter au moins dix corrections ; les jours plus anciens
    sont repliés dessous (choix de l'auteur du 14/12/2026). Aucun texte ne change ; une ancre vers un jour replié l'ouvre (TexteRepris)."""
    vues = 0
    for titre in RUBRIQUES_CORR:
        m = re.search(r"<h(\d)[^>]*>" + re.escape(e(titre)) + r"</h\1>", h)
        assert m, "rubrique des corrections introuvable : " + titre
        niv = int(m.group(1))
        suite = re.search(r"<h[1-%d][ >]" % niv, h[m.end():])
        fin = m.end() + suite.start() if suite else len(h)
        bloc = h[m.end():fin]
        jours = [x.start() for x in re.finditer(r"<h%d[ >]" % (niv + 1), bloc)]
        assert jours and not bloc[:jours[0]].strip(), "rubrique des corrections sans titre de jour : " + titre
        compte, coupe = 0, None
        for k, d in enumerate(jours):
            if compte >= CORR_VISIBLES:
                coupe = d
                break
            compte += bloc[d:jours[k + 1] if k + 1 < len(jours) else len(bloc)].count('<details class="corr">')
        vues += 1
        if coupe is None:
            continue
        reste = bloc[coupe:].count('<details class="corr">')
        bloc = (bloc[:coupe] + '<details class="sous-partie corr-anciennes"><summary><span class="corr-titre">Afficher les %d corrections précédentes</span></summary>\n'
                % reste + bloc[coupe:].rstrip() + "\n</details>\n")
        h = h[:m.end()] + bloc + h[fin:]
    assert vues == len(RUBRIQUES_CORR)
    return h


def plier_parties(h):
    """Rapport : chaque grande partie (titre de niveau 2) repliée sous son titre et sa phrase de présentation, sauf le sommaire et
    « L'essentiel » ; l'annexe A, en plus, candidat par candidat (titres de niveau 3)."""
    pos = [m for m in re.finditer(r'<h2 id="[^"]+"[^>]*>(.*?)</h2>', h, re.S)]
    out, fin = [h[:pos[0].start()]], len(h)
    for k, m in enumerate(pos):
        bloc = h[m.end():pos[k + 1].start() if k + 1 < len(pos) else fin]
        titre = _texte(m.group(1))
        if titre.startswith(DEPLIEES):
            out.append(m.group(0) + bloc)
            continue
        desc = next((v for c, v in PARTIES.items() if titre.startswith(c)), None)
        assert desc, "partie du rapport sans phrase de présentation : " + titre
        if titre.startswith("Annexe A."):
            sous = [x for x in re.finditer(r'<h3 id="[^"]+"[^>]*>.*?</h3>', bloc, re.S)]
            if sous:
                b = [bloc[:sous[0].start()]]
                for j, x in enumerate(sous):
                    b.append('<details class="sous-partie"><summary>' + x.group(0) + '</summary>' +
                             bloc[x.end():sous[j + 1].start() if j + 1 < len(sous) else len(bloc)] + '</details>\n')
                bloc = "".join(b)
        out.append('<details class="partie"><summary>' + m.group(0) + '<span class="partie-desc">' + e(desc) + '</span></summary>' + bloc + '</details>\n')
    return "".join(out)


def vers_html(md_bloc):
    md_bloc = re.sub(r"^( +)(?=(?:[-*+]|\d+\.) )", lambda m: " " * (len(m.group(1)) * 2), md_bloc, flags=re.M)
    h = markdown.markdown(md_bloc, extensions=["tables", "sane_lists"], output_format="html")
    vus = {}

    def ident(m):
        niv, attrs, contenu = m.group(1), m.group(2), m.group(3)
        base = slug_gfm(contenu)
        n = vus.get(base, 0)
        vus[base] = n + 1
        i = base if n == 0 else "%s-%d" % (base, n)
        return '<h%s id="%s"%s>%s</h%s>' % (niv, i, attrs, contenu, niv)

    h = re.sub(r"<h([1-6])([^>]*)>(.*?)</h\1>", ident, h, flags=re.S)
    # choix P16 (fenêtre de présentation du 07/12/2026) : sous 600 px, chaque ligne d'un tableau devient une carte ;
    # chaque cellule reçoit l'intitulé de sa colonne (data-label), affiché devant elle
    def etiqueter(m):
        tab = m.group(0)
        tete = re.search(r"<thead>(.*?)</thead>", tab, re.S)
        if not tete:
            return tab
        noms = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", tete.group(1), re.S)]
        def ligne(r):
            k = iter(range(10 ** 6))
            return re.sub(r"<td(?=[ >])", lambda _: '<td data-label="%s"' % e(noms[next(k)]), r.group(0)) if r.group(0).count("<td") <= len(noms) else r.group(0)
        tab = re.sub(r"<tr>.*?</tr>", ligne, tab, flags=re.S)
        return tab.replace("<table>", '<table class="en-cartes">', 1)
    h = re.sub(r"<table>.*?</table>", etiqueter, h, flags=re.S)
    h = re.sub(r"<table", '<div class="tableau"><table', h)
    h = re.sub(r"</table>", "</table></div>", h)
    # liens externes : nouvelle fenêtre non imposée ; on ajoute seulement rel
    h = re.sub(r'<a href="(https?://[^"]+)"', r'<a rel="noopener" href="\1"', h)
    return h


def ancres_rapport(md):
    """Ancre (forme GitHub, doublons numérotés) de chaque titre du rapport complet, avec le titre."""
    vus, out = {}, {}
    for l in md.split("\n"):
        m = re.match(r"^(#{1,6}) (.*)$", l)
        if not m:
            continue
        b = slug_gfm(markdown.markdown(m.group(2)).replace("<p>", "").replace("</p>", ""))
        n = vus.get(b, 0)
        vus[b] = n + 1
        out[b if n == 0 else "%s-%d" % (b, n)] = m.group(2).strip()
    return out


# ---------------------------------------------------------------- construction
def construire(sortie):
    if os.path.isdir(sortie):
        shutil.rmtree(sortie)
    os.makedirs(sortie)
    ecrits = {}

    def ecrire(chemin, contenu, binaire=False):
        f = os.path.join(sortie, chemin.lstrip("/"))
        if chemin.endswith("/"):
            f = os.path.join(f, "index.html")
        os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, "wb" if binaire else "w", **({} if binaire else {"encoding": "utf-8"})).write(contenu)
        ecrits[chemin] = contenu

    jeu = json.load(open(JEU, encoding="utf-8"))
    par_id = {c["id"]: c for c in jeu["candidats"]}
    md = lire_rapport()
    ancres = ancres_rapport(md)
    RENVOIS["sources"] = set(re.findall(r"^\| (S\d{1,3}) \|", md, re.M))
    RENVOIS["annexes"] = {t[7]: a for a, t in ancres.items() if re.match(r"^Annexe [A-G]\. ", t)}

    adresse = {}
    for cid, titre_fiche, nom, groupe in CANDIDATS:
        assert cid in par_id, cid
        lap = par_id[cid]["grille"].get("liste_a_part")   # le groupe affiché suit le jeu de données (contrôle ajouté le 29/11/2026)
        assert {"grille": lap is False, "a_part": lap is True, "retire": bool(par_id[cid]["grille"].get("retire"))}[groupe], (cid, groupe, lap)
        adresse[cid] = "/" + SLUGS[cid] + "/"
        assert SLUGS[cid] == slug_adresse(nom), cid      # une adresse publiée ne change jamais
    # ancre du rapport -> page du candidat (fiche courte et annexe A)
    vers_page = {}
    for cid, titre_fiche, nom, groupe in CANDIDATS:
        vers_page[slug_gfm(titre_fiche)] = adresse[cid] + "#fiche"
        vers_page[slug_gfm("Annexe A · " + nom)] = adresse[cid] + "#detail"

    def relier(h, ici):
        """Liens internes d'un extrait : vers la page du candidat quand l'ancre est une fiche, sinon vers le rapport."""
        def r(m):
            a = m.group(1)
            if a in vers_page:
                cible = vers_page[a]
                if cible.split("#")[0] == ici:
                    cible = "#" + cible.split("#")[1]
                return 'href="%s"' % cible
            assert a in ancres, "ancre introuvable : " + a
            return 'href="/rapport/#%s"' % a
        return re.sub(r'href="#([^"]+)"', r, h)

    # ---- polices, feuille, icône, fichiers de service
    for f in os.listdir(POLICES_DIR):
        ecrire("/polices/" + f, open(os.path.join(POLICES_DIR, f), "rb").read(), binaire=True)
    ecrire("/site.css", feuille_site())
    # image de partage des réseaux (generation/site/image_partage.py), sans chiffre : un aperçu gardé en cache ne se périme pas
    ecrire("/partage.png", open(os.path.join(GAB_SITE, "partage.png"), "rb").read(), binaire=True)
    ecrire("/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0b0b0c"/>'
           '<text x="32" y="44" text-anchor="middle" font-family="Arial Narrow,Arial,sans-serif" font-weight="700" font-size="34" fill="#ffffff">27</text></svg>\n')

    # ---- rapport complet
    corps_rapport = '<div class="wrap prose">' + plier_parties(plier_corrections(vers_html(md))) + "</div>" + SCRIPT_PLIS
    # ancre de chaque ligne de la bibliographie (choix P15)
    corps_rapport = re.sub(r"<tr>\n<td((?: [a-z-]+=\"[^\"]*\")*)>(S\d{1,3})</td>", lambda x: '<tr id="src-%s">\n<td%s>%s</td>' % (x.group(2).lower(), x.group(1), x.group(2)) if x.group(2) in RENVOIS["sources"] else x.group(0), corps_rapport)
    ids = set(re.findall(r'<h[1-6] id="([^"]+)"', corps_rapport))
    for a in re.findall(r'href="#([^"]+)"', corps_rapport):
        assert a in ids, "lien interne du rapport sans cible : " + a
    ecrire("/rapport/", page("/rapport/", "Présidentielle 2027 : le rapport complet, programmes économiques et budgétaires des candidats",
                             "Le chiffrage des programmes des candidats à la présidentielle 2027 : fiches, détail des calculs, méthode, limites, sources.",
                             corps_rapport, "/rapport/", "Présidentielle 2027 : le rapport complet"))

    # ---- méthode (annexes B et C) et corrections
    _, b = extrait(md, "Annexe B. Méthode", 2)
    _, c = extrait(md, "Annexe C. Limites et choix faits en connaissant leur effet", 2)
    _, corr = extrait(md, "Corrections", 2)
    _, incoh = extrait(md, "Quand un programme se contredit", 2)
    _, ann = extrait(md, "Annonces modifiées par les candidats", 2)
    tete = lambda t, chapo: '<header class="site-tete wrap"><h1>' + e(t) + '</h1>' + ('<p class="chapo">' + chapo + '</p>' if chapo else "") + "</header>"
    ecrire("/methode/", page("/methode/", "Méthode : comment les programmes de la présidentielle 2027 sont chiffrés et vérifiés",
                             "La méthode du chiffrage, fixée avant de voir les résultats, et les choix faits en connaissant leur effet, datés.",
                             tete("Méthode", "Annexes B et C du <a href=\"/rapport/\">rapport</a>, reprises telles quelles.")
                             + '<div class="wrap prose"><p>La méthode a été fixée le 15 novembre 2026, avant le calcul des résultats ; les règles ajoutées depuis sont datées et décidées avant leur effet, sauf mention contraire. Les limites de lecture sont dites fiche par fiche.</p>'
                               '<p>Les données, le code des calculs et les contrôles sont publics : '
                               '<a rel="noopener" href="https://github.com/NlegendOne/chiffrage2027">dépôt GitHub</a>, <a href="https://chiffrage2027.fr/donnees/index.json">données ouvertes</a>. '
                               'Réutilisation libre sous licence CC BY 4.0, en citant la source.</p>'
                             + relier(vers_html(decaler(b + "\n\n" + c, 2, 2)), "/methode/") + "</div>", "/methode/"))
    ecrire("/corrections/", page("/corrections/", "Corrections : chiffrage des programmes de la présidentielle 2027",
                                 "Chaque erreur corrigée, avec sa date et son effet.",
                                 tete("Corrections", "Section « Corrections » du <a href=\"/rapport/\">rapport</a>, reprise telle quelle.")
                                 + '<div class="wrap prose">' + relier(plier_corrections(vers_html(decaler(corr, 2, 2))).replace('<h2 id="corrections">Corrections</h2>', "", 1), "/corrections/") + "</div>" + SCRIPT_PLIS))

    ecrire("/incoherences/", page("/incoherences/", "Quand un programme se contredit : incohérences des programmes de la présidentielle 2027",
                                  "Les endroits où les documents d'un candidat se contredisent, relevés avec la même grille pour tous, avec leurs citations.",
                                  tete("Quand un programme se contredit", "Section du <a href=\"/rapport/\">rapport</a>, reprise telle quelle.")
                                  + '<div class="wrap prose">' + relier(vers_html(decaler(incoh, 2, 2)).replace('<h2 id="quand-un-programme-se-contredit">Quand un programme se contredit</h2>', "", 1), "/incoherences/") + "</div>"))

    ecrire("/annonces-modifiees/", page("/annonces-modifiees/", "Annonces modifiées par les candidats : présidentielle 2027",
                                        "Ce que chaque candidat disait, ce qu'il dit, avec les dates.",
                                        tete("Annonces modifiées", "Section « Annonces modifiées par les candidats » du <a href=\"/rapport/\">rapport</a>, reprise telle quelle.")
                                        + '<div class="wrap prose">' + relier(vers_html(decaler(ann, 2, 2)).replace('<h2 id="annonces-modifiées-par-les-candidats">Annonces modifiées par les candidats</h2>', "", 1), "/annonces-modifiees/") + "</div>"))

    # ---- pages candidats
    for cid, titre_fiche, nom, groupe in CANDIDATS:
        ici = adresse[cid]
        niv, fiche = extrait(md, titre_fiche)
        _, annexe = extrait(md, "Annexe A · " + nom, 3)
        fiche = "\n".join(fiche.split("\n")[1:])  # le titre devient le titre de la page
        annexe = "\n".join(annexe.split("\n")[1:])
        c = par_id[cid]
        statut = {"grille": "Dans la grille.", "a_part": "Liste à part : signe du solde non établi.",
                  "retire": None}[groupe] or statut_hors(cid)
        # Élision devant une voyelle (« d'Éric », « d'Édouard ») : correction du 06/12/2026, relecture du 28/11, point 2.8.
        de_nom = ("d'" if nom[:1] in "AEIOUYÉÈÊÀÂÎÔ" else "de ") + nom
        # Titre propre à la liste à part (choix P9) : rien n'y est chiffré, le titre ne promet pas un coût.
        titre_h1 = ("Programme %s 2027 : ce qu'il propose, pourquoi il n'est pas chiffré" if groupe == "a_part"
                    else "Programme %s 2027 : ce qu'il coûte, ce qui est vérifié") % de_nom
        en_grille = groupe == "grille" and GRILLE.get(cid, {}).get("ca_tient")
        mesures = FM.rendre(MESURES, cid, e) if en_grille else ""
        if mesures:
            annexe = annexe_sans_tableaux(annexe)
        if groupe == "a_part":
            annexe = annexe_liste_a_part(annexe)
            fiche = fiche_liste_a_part(fiche, cid, niv)
        corps = ('<header class="site-tete wrap"><p class="fil"><a href="/">Les candidats</a></p>'
                 '<h1>' + e(titre_h1) + '</h1>'
                 '<p class="chapo">' + e(c["parti"]) + ' · <span class="statut">' + e(statut) + '</span></p>'
                 + (tete_verdicts(cid) if en_grille else '' if groupe == "retire" else '<p class="fil">État au ' + ETAT_AU_LONG + '.</p>') +
                 '<ul class="acces"><li><a href="/le-budget/#fiches">Le budget : toutes les fiches</a></li>'
                 + ('<li><a href="/et-pour-moi/">Et pour moi ?</a></li>' if groupe != "retire" else "")
                 + '<li><a href="#detail">Le détail des calculs</a></li></ul></header>'
                 '<div class="wrap prose"><h2 id="fiche">La fiche</h2>'
                 # la tête de page dit déjà les deux axes : la phrase longue du rapport n'est pas répétée sur la page d'un candidat (08/12/2026)
                 + relier(vers_html(decaler("\n".join(l for l in fiche.split("\n") if not (en_grille and l.startswith("**En une phrase.**"))), niv + 1, 3)), ici)
                 + mesures
                 + '<h2 id="detail">Le détail des calculs</h2><p class="fil">Annexe A du <a href="/rapport/">rapport</a>'
                 + (", sans ses tableaux de lignes : ils sont dans « Les mesures, une par une », plus haut, et dans le rapport. " if mesures else ", sans ses parties sans objet pour un candidat de la liste à part (solde, tableau vide) : le texte complet est dans le rapport. " if groupe == "a_part" else ", reprise telle quelle. ")
                 + 'Le nombre de lignes dépend de ce que le candidat publie : il varie beaucoup d\'une fiche à l\'autre.</p>'
                 + relier(vers_html(decaler(annexe, 4, 3)), ici).replace("« Les mesures, une par une », plus haut sur cette page", '« <a href="#mesures">Les mesures, une par une</a> », plus haut sur cette page') + "</div>")
        desc = c["resume_neutre"].split(". ")[0].rstrip(".") + "."
        if len(desc) > 200:
            desc = desc[:197].rsplit(" ", 1)[0] + "…"
        ecrire(ici, page(ici, titre_h1, desc, corps, None,
                         "Programme %s 2027 : chiffrage" % de_nom))

    # ---- accueil
    _, qui = extrait(md, "Qui est candidat", 3)
    qui = "\n".join(qui.split("\n")[1:])
    def carte_donnees(cid, g):
        # Version sans lettre (choix de l'auteur du 07/12/2026) : effet vérifié sur le budget en mots, niveau de fiabilité en mots.
        if g == "grille" and GRILLE.get(cid, {}).get("ca_tient"):
            return ('<span class="donnee"><b>Ce que le programme annonce</b> ' + e(effet_annonce(cid, False)) + '</span>'
                    '<span class="donnee"><b>Et le déficit ?</b> ' + e(effet_verifie(cid)) + ('.' + reserves_axe(cid) if AXE["candidats"][cid]["reserves"] else '') + '</span>'
                    '<span class="donnee"><b>Chiffres fiables ?</b> ' + e(niveau_fiable(cid)) + '</span>')
        return '<span class="donnee hors">' + ("Programme non chiffrable à ce jour" if g == "a_part" else statut_hors(cid, court=True)) + '</span>'

    cartes = ""
    for g, libelle in GROUPES:
        items = sorted([x for x in CANDIDATS if x[3] == g], key=lambda x: sans_accents(x[2].split(" ", 1)[1] if not x[2].startswith("Dominique") else "Villepin"))
        cartes += '<h2 class="groupe">' + e(libelle) + '</h2><ul class="cartes">' + "".join(
            '<li><a href="%s"><span class="nom">%s</span><span class="parti">%s</span>%s</a></li>' % (adresse[x[0]], e(x[2]), e(par_id[x[0]]["parti"]), carte_donnees(x[0], g)) for x in items) + "</ul>"
    corps = ('<header class="site-tete wrap"><h1>Présidentielle 2027 : les candidats et leurs programmes, chiffrés</h1>'
             '<p class="chapo">Ce que chaque programme annonce, ce que nous avons pu vérifier mesure par mesure, et ce qu\'il change pour un ménage. '
             'Mêmes règles pour tous les candidats.</p>'
             '<p class="fil">État au ' + ETAT_AU_LONG + '. Ordre alphabétique : aucun classement.</p>'
             '<ul class="acces"><li><a href="/en-bref/">L\'essentiel en une page</a></li><li><a href="/le-budget/">Le budget : la grille</a></li><li><a href="/et-pour-moi/">Et pour moi ? Le simulateur</a></li>'
             '<li><a href="/rapport/">Le rapport complet</a></li></ul></header>'
             '<div class="wrap"><div class="encart contexte"><p><b>Comment lire les cartes.</b> « Ce que le programme annonce » est le total des annonces chiffrées de chaque candidat, calcul de l\'auteur. '
             '« Et le déficit ? » est ce que nous avons pu vérifier, mesure par mesure. ' + e(AXE["meta"]["phrase_de_sens"]) + ' L\'écart entre les deux ne dit pas qu\'un candidat se trompe sur tout : '
             'il vient d\'économies ou de recettes non détaillées, de mesures juridiquement fragiles, de chiffres corrigés par un repère, de mesures que le candidat ne chiffre pas, et de la hausse de la défense déjà votée, comptée à tous sauf à celui qui la gèle. '
             'Le détail de l\'écart est sur chaque fiche et sur <a href="/le-budget/">Le budget</a>.</p></div>' + cartes + '</div>'
             '<div class="wrap prose"><h2 id="qui-est-candidat">Qui est candidat</h2>' + relier(vers_html(decaler(qui, 4, 3)), "/") + "</div>")
    ecrire("/", page("/", "Présidentielle 2027 : les candidats et leurs programmes, chiffrés et vérifiés",
                     "Programmes des candidats à la présidentielle 2027 : ce qu'ils annoncent, ce qui est vérifié, ce qu'ils changent pour un ménage. Même méthode pour tous.",
                     corps, "/", "Présidentielle 2027 : les programmes chiffrés"))

    # ---- l'essentiel en une page (version grand public du rapport ; choix P28, fenêtre de présentation du 07/12/2026)
    gp = open(GRAND_PUBLIC_MD, encoding="utf-8").read()
    for a, b in ARTEFACTS.items():
        gp = gp.replace(a, b)
    gp = gp.replace("dans l'onglet « Rapport complet »", "dans le [rapport complet](/rapport/)").replace("de l'onglet « Rapport complet »", "du [rapport complet](/rapport/)")
    assert "onglet" not in gp and "claude.ai" not in gp, "version grand public : renvoi à un onglet ou à un artefact"
    gp = "\n".join(gp.split("\n")[1:])
    ecrire("/en-bref/", page("/en-bref/", "Présidentielle 2027 : l'essentiel des programmes chiffrés, en une page",
                               "Dix choses à retenir sur le chiffrage des programmes de la présidentielle 2027, la grille en un tableau, et ce qu'elle ne dit pas.",
                               tete("L'essentiel en une page", None) + '<div class="wrap prose">' + vers_html(gp) + "</div>"))

    # ---- mentions légales
    ml = open(os.path.join(GAB_SITE, "mentions_legales.html"), encoding="utf-8").read()
    ecrire("/mentions-legales/", page("/mentions-legales/", "Mentions légales : chiffrage2027.fr", "Éditeur, hébergeur, données personnelles et mesure d'audience du site chiffrage2027.fr.",
                                      tete("Mentions légales", None) + '<div class="wrap prose">' + ml + "</div>"))

    # ---- signaler une erreur (par courriel ; le ticket public s'ajoutera à l'ouverture du dépôt)
    sg = open(os.path.join(GAB_SITE, "signaler.html"), encoding="utf-8").read()
    ecrire("/signaler/", page("/signaler/", "Signaler une erreur : chiffrage2027.fr", "Comment signaler une erreur ou demander une rectification sur chiffrage2027.fr : ce qu'il faut envoyer, et ce qui se passe ensuite.",
                              tete("Signaler une erreur", None) + '<div class="wrap prose">' + sg + "</div>"))

    # ---- qui sommes-nous : la section « Qui a fait ce travail, et comment » du rapport, reprise telle quelle,
    # avec le lien vers le profil de l'auteur après le paragraphe « L'auteur » (choix L1 à L3 du 07/12/2026)
    qs = open(os.path.join(GAB_SITE, "qui_sommes_nous.html"), encoding="utf-8").read()
    m_qui = re.search(r"^### Qui a fait ce travail, et comment\n(.*?)(?=^#{1,3} )", md, flags=re.S | re.M)
    assert m_qui, "section « Qui a fait ce travail, et comment » introuvable dans le rapport"
    qui = vers_html(m_qui.group(1).strip())
    assert qui.startswith("<p><strong>L'auteur.</strong>") or qui.startswith("<p><strong>L’auteur.</strong>"), "le paragraphe « L'auteur » n'ouvre plus la section"
    fin_auteur = qui.index("</p>") + len("</p>")
    # liens de l'auteur (décisions de Nicolas du 16/12/2026, 23 h 20 à 23 h 24, et du 17/12/2026, 14 h 29 : dépôt public et fiche data.gouv.fr à côté de LinkedIn, sans destaintot.fr)
    profil = open(os.path.join(GAB_SITE, "profil_auteur.html"), encoding="utf-8").read().strip()
    qui = qui[:fin_auteur] + "\n" + profil + qui[fin_auteur:]
    assert qs.count("<!--qui-a-fait-ce-travail-->") == 1, "gabarit de « Qui sommes-nous » : marque de la section absente"
    ecrire("/qui-sommes-nous/", page("/qui-sommes-nous/", "Qui sommes-nous : chiffrage2027.fr",
                                     "L'auteur de chiffrage2027.fr, ses intérêts déclarés, le rôle de l'intelligence artificielle et les contrôles des chiffres.",
                                     tete("Qui sommes-nous", None) + '<div class="wrap prose">' + qs.replace("<!--qui-a-fait-ce-travail-->", qui) + "</div>"))

    # ---- données et code
    dc = open(os.path.join(GAB_SITE, "donnees_et_code.html"), encoding="utf-8").read()
    # balisage schema.org Dataset (décision de Nicolas du 16/12/2026, 23 h 20 à 23 h 24) : noms, adresses, identifiants, licence et date seulement,
    # jamais un montant, un solde, un niveau ni un verdict ; contrôle bloquant ci-dessous
    stables = [("donnees/LISEZ-MOI.md", "text/markdown"), ("donnees/index.json", "application/json"), ("donnees/tables/schema.json", "application/json"),
               ("donnees/tables/candidats.csv", "text/csv"), ("donnees/tables/mesures.csv", "text/csv"), ("donnees/tables/reperes.csv", "text/csv"),
               ("donnees/tables/sources.csv", "text/csv"), ("donnees/grille.json", "application/json")]
    ld = {"@context": "https://schema.org", "@type": "Dataset",
          "name": "Élection présidentielle 2027 : programmes des candidats, mesures, sources et chiffrage budgétaire",
          "description": "Tables utilisées par chiffrage2027.fr : candidats, sources lues, mesures types, repères de chiffrage, mesures par candidat et grille calculée, "
                         "selon une méthode commune à tous les candidats. Une cellule vide signifie « donnée introuvable », jamais zéro.",
          "url": DOMAINE + "/donnees-et-code/", "sameAs": DATAGOUV, "inLanguage": "fr", "isAccessibleForFree": True,
          "license": "https://creativecommons.org/licenses/by/4.0/",
          "creator": {"@type": "Person", "name": NOM, "url": DOMAINE + "/qui-sommes-nous/"},
          "dateModified": DATE_SITE,
          "distribution": [{"@type": "DataDownload", "contentUrl": DOMAINE + "/" + p, "encodingFormat": t} for p, t in stables]}
    def _textes_ld(o, cle=None):
        if isinstance(o, dict):
            for k, v in o.items():
                yield from _textes_ld(v, k)
        elif isinstance(o, list):
            for v in o:
                yield from _textes_ld(v, cle)
        elif isinstance(o, str):
            yield cle, o
    lu = json.loads(json.dumps(ld, ensure_ascii=False))
    assert lu["@type"] == "Dataset" and len(lu["distribution"]) == 8, "balisage Dataset : type ou nombre de fichiers"
    for cle, v in _textes_ld(lu):
        if cle in ("@context", "url", "sameAs", "license", "contentUrl"):
            assert v.startswith("https://"), "balisage Dataset : adresse attendue pour " + cle
        elif cle == "dateModified":
            assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", v), "balisage Dataset : date attendue"
        else:
            assert not re.search(r"\d", v.replace("2027", "")), "balisage Dataset : chiffre hors dates et identifiants dans " + str(cle)
    ecrire("/donnees-et-code/", page("/donnees-et-code/", "Données et code : chiffrage2027.fr",
                                     "Les données, la méthode et le code de chiffrage2027.fr : licences, fichiers à télécharger, dépôt public et façon de citer.",
                                     tete("Données et code", None) + '<div class="wrap prose">' + dc + "</div>", ld=ld))

    # ---- les deux pages interactives
    fiches = {cid: adresse[cid] for cid, *_ in CANDIDATS}
    cfg = {"url_rapport": "/rapport/", "url_et_pour_moi": "/et-pour-moi/", "url_budget": "/le-budget/", "date_generation": DATE_SITE, "fiches": fiches}
    meta = {"le-budget": ("/le-budget/", "Le budget : ce que les programmes de la présidentielle 2027 annoncent, ce que nous avons pu vérifier",
                          "La grille des programmes de la présidentielle 2027 : solde annoncé, solde vérifié mesure par mesure, qualité du chiffrage. Même méthode pour tous."),
            "et-pour-moi": ("/et-pour-moi/", "Et pour moi ? Effet des programmes de la présidentielle 2027 sur votre foyer",
                            "Simulateur : ce que chaque programme de la présidentielle 2027 change pour votre foyer, en euros par an, avec ses hypothèses.")}
    blocs = {"le-budget": ["donnees", "config"], "et-pour-moi": ["donnees", "mesures", "tsrc", "config", "bsrc"]}
    for nom_p, (chemin, titre, desc) in meta.items():
        src = open(os.path.join(PAGES, nom_p + ".html"), encoding="utf-8").read()
        avant = {b: bloc(src, b) for b in blocs[nom_p]}
        out = src
        assert out.count(POLICES) == 1
        out = out.replace(POLICES, '<link rel="preload" href="/polices/archivo.woff2" as="font" type="font/woff2" crossorigin>\n'
                                   '<link rel="preload" href="/polices/libre-franklin.woff2" as="font" type="font/woff2" crossorigin>\n'
                                   '<style>\n' + feuille_polices() + '.p27 .sig .sig-nom a{color:var(--sur-bandeau)}\n.p27 .sig .sig-nom a:hover{text-decoration-color:var(--signal)}\n</style>\n')
        t = re.findall(r"<title>.*?</title>", out)
        assert len(t) == 1
        out = out.replace(t[0], '<title>' + e(titre) + '</title>\n<meta name="description" content="' + e(desc) + '">\n'
                          '<link rel="canonical" href="' + DOMAINE + chemin + '">\n<meta property="og:type" content="website">\n'
                          '<meta property="og:locale" content="fr_FR">\n<meta property="og:title" content="' + e(titre) + '">\n'
                          '<meta property="og:description" content="' + e(desc) + '">\n<meta property="og:url" content="' + DOMAINE + chemin + '">\n'
                          '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n' + META_DATES.rstrip(), 1)
        out = out.replace('<script type="application/json" id="config">' + avant["config"] + '</script>',
                          '<script type="application/json" id="config">' + json.dumps(cfg, ensure_ascii=False) + '</script>', 1)
        sig = '<span class="sig-nom">' + NOM + '</span>'
        assert out.count(sig) == 1
        out = out.replace(sig, '<span class="sig-nom"><a href="/">chiffrage2027.fr</a> · ' + NOM + '</span>', 1)
        if nom_p == "le-budget":
            a = "<li><a href=\"' + esc(CFG.url_rapport) + '\">Fiche détaillée dans le rapport</a></li>"
            assert out.count(a) == 1
            out = out.replace(a, "<li><a href=\"' + esc((CFG.fiches && CFG.fiches[c.id]) || CFG.url_rapport) + '\">Fiche détaillée</a></li>", 1)
        m_ia = re.findall(r'<p class="ia">[^<]*</p>\n</footer>', out)
        assert len(m_ia) == 1, nom_p
        fin = m_ia[0][:-len("</footer>")] + "</footer>"
        out = out.replace(fin, m_ia[0][:-len("</footer>")] + '  <p class="mention"><a href="/">chiffrage2027.fr</a> · <a href="/corrections/">Corrections</a> · '
                               '<a href="/mentions-legales/">Mentions légales</a> · <a href="/signaler/">Signaler une erreur</a> · <a href="mailto:' + CONTACT + '">' + CONTACT + '</a></p>\n</footer>', 1)
        for b in blocs[nom_p]:
            if b != "config":
                assert bloc(out, b) == avant[b], "bloc de données modifié : " + b
        assert "claude.ai/artifact" not in out and "fonts.googleapis" not in out
        ecrire(chemin, out)

    # ---- service : 404, robots, plan du site, en-têtes
    ecrire("/404.html", page("/404.html", "Page introuvable : chiffrage2027.fr", "Cette adresse n'existe pas sur chiffrage2027.fr.",
                             tete("Page introuvable", 'Cette adresse n\'existe pas. <a href="/">Retour à la liste des candidats</a>.')))
    pages_html = sorted(p for p in ecrits if p.endswith("/"))
    ecrire("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join("  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (DOMAINE, p, DATE_SITE) for p in pages_html) + "</urlset>\n")
    # ---- llms.txt : plan de lecture pour les outils qui ne lancent pas de script (aucun résultat recopié : pages, dates et définitions du rapport ;
    #      contrôlé par controle/controle_llms.py)
    lignes = ["# chiffrage2027.fr", "",
              "> Chiffrage des programmes économiques et budgétaires des candidats à l'élection présidentielle française de 2027. "
              "Même méthode pour tous ; chaque chiffre est daté et sourcé. Auteur : " + NOM + ". "
              "État au " + ETAT_AU + " ; dernière publication le " + DATE_SITE + ". Contenu sous licence CC BY 4.0.", "",
              "## Pages principales", "",
              "- [Le budget](" + DOMAINE + "/le-budget/) : la grille (solde annoncé, solde vérifié, résultat « Et le déficit ? », niveau « Chiffres fiables ? »), en tableau dans le HTML",
              "- [Et pour moi ?](" + DOMAINE + "/et-pour-moi/) : effet de chaque programme sur un foyer, en euros par an",
              "- [Le rapport](" + DOMAINE + "/rapport/) : fiches, détail des calculs, sources",
              "- [Méthode](" + DOMAINE + "/methode/) : règles de calcul, limites, choix datés",
              "- [Corrections](" + DOMAINE + "/corrections/) : toutes les corrections, datées",
              "- [Annonces modifiées](" + DOMAINE + "/annonces-modifiees/) : ce que les candidats ont changé", "",
              "## Fiches des candidats", ""]
    lignes += ["- [" + nom_c + "](" + DOMAINE + adresse[cid] + ")" for cid, _t, nom_c, *_ in CANDIDATS]
    # Comment lire (08/12/2026) : les définitions sont recopiées mot pour mot du rapport publié (glossaire, annexe B, « Deux soldes »),
    # jamais récrites ici : les libellés et les seuils de llms.txt sont ceux que le site affiche, et suivent le rapport quand il change.
    md_rapport = open(RAPPORT_MD, encoding="utf-8").read()
    glossaire = dict(re.findall(r"^\| ([^|\n]+?) \| (.+) \|$", md_rapport.split("\n## Glossaire\n", 1)[1].split("\n## ", 1)[0], re.M))
    termes = ["Et le déficit ?", "Chiffres fiables ?", "calcul de l'auteur", "repère", "confronté", "non vérifiable", "enveloppe", "fragile",
              "autre bout", "solde strict", "trop peu de chiffres vérifiables", "liste à part", "chemin vers 3 %"]
    absents = [t for t in termes if t not in glossaire]
    assert not absents, "llms.txt : terme(s) absent(s) du glossaire du rapport : %s" % absents
    m_verdicts = re.search(r"^(Quatre verdicts, attribués par des règles : .+?sans ventilation\)\.)", md_rapport, re.M)
    m_annonce = re.search(r"^(« Annoncé » : .+?n'y entrent pas\.)", md_rapport, re.M)
    assert m_verdicts and m_annonce, "llms.txt : phrase des verdicts de ligne ou du solde annoncé introuvable dans le rapport"
    lignes += ["", "## Comment lire les verdicts", "",
               "Définitions recopiées mot pour mot du glossaire et de la méthode du rapport.", ""]
    lignes += ["- **" + t + "** : " + glossaire[t] for t in termes]
    lignes += ["- **Verdict d'une ligne** : " + m_verdicts.group(1),
               "", "## Deux soldes : annoncé et vérifié", "",
               "Chaque programme a deux soldes en 2032, affichés à égalité : « ce que le programme annonce » et « ce que nous avons pu vérifier ». "
               "Ne jamais donner l'un pour l'autre, ni l'un sans dire lequel.", "",
               "- " + m_annonce.group(1),
               "- « Vérifié » : le solde après confrontation de chaque montant à un repère, selon les règles de la méthode. Le résultat « Et le déficit ? » porte sur ce solde. "
               "Il décrit ce qui est documenté à ce jour, pas l'effet certain du programme : un candidat qui publie le détail de ses économies voit son solde vérifié évoluer.",
               "- Les postes de l'écart entre les deux soldes expliquent cet écart ; ils ne s'additionnent pas au solde vérifié. Pour créditer les annonces non détaillées d'un candidat, utiliser la variante « floues et totaux non détaillés crédités » du jeu de données.",
               "- La mention « calcul de l'auteur » doit rester attachée au chiffre qu'elle accompagne.",
               "", "## Dates et versions", "",
               "- « État au » (" + ETAT_AU + ") : jour de la dernière source lue dont les données tiennent compte.",
               "- Dernière publication (" + DATE_SITE + ") : jour de la dernière publication datée.",
               "- Chaque publication garde une copie à une adresse datée, jamais réécrite ensuite : le chemin « /versions/ » suivi de la date au format AAAA-MM-JJ (celle du jour : " + DOMAINE + "/versions/" + DATE_SITE + "/). Les pages sans date dans l'adresse sont toujours la version à jour.",
               "- Un chiffre peut changer d'une publication à l'autre : chaque changement est daté et expliqué sur la page Corrections.",
               "", "## Données ouvertes", "",
               "- [Index des fichiers](" + DOMAINE + "/donnees/index.json) : tables (CSV), schéma, grille calculée et jeu publié (JSON), avec tailles et empreintes.",
               "- [Mode d'emploi](" + DOMAINE + "/donnees/LISEZ-MOI.md)",
               "- [Fiche des données sur data.gouv.fr](" + DATAGOUV + ") : référencement public des mêmes fichiers.",
               "- Une cellule vide ou null veut dire « donnée introuvable », jamais zéro.",
               "", "## Pour citer", "",
               "- Citer un verdict mot pour mot, avec sa date (« État au ») et le lien vers la fiche du candidat. Ne pas le reformuler.",
               "- La grille juge le chiffrage, pas les mesures ni les candidats ; elle ne donne ni note unique ni classement. Ne pas en fabriquer un à partir des données, et ne pas additionner les deux axes.",
               "- Même grille et mêmes règles pour tous les candidats : une comparaison doit porter sur les mêmes champs pour chacun.",
               "- Ce site est un outil d'information, pas une consigne de vote.",
               "- Mention : « chiffrage2027.fr, " + NOM + ", données au " + ETAT_AU + ", CC BY 4.0 ».", ""]
    ecrire("/llms.txt", "\n".join(lignes))
    ecrire("/robots.txt", "User-agent: *\nAllow: /\n\nSitemap: " + DOMAINE + "/sitemap.xml\n")
    ecrire("/_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n\n"
           # jamais « immutable » ni durée longue : la règle vaut aussi pour les réponses 404, reçues pendant une mise en ligne (22/12/2026)
           "/polices/*\n  Cache-Control: public, max-age=86400\n\n"
           # fichiers texte : l'encodage est déclaré, sinon un navigateur affiche les lettres accentuées en caractères parasites (08/12/2026)
           "/*.txt\n  Content-Type: text/plain; charset=utf-8\n\n"
           "/*.md\n  Content-Type: text/markdown; charset=utf-8\n\n"
           "/*.csv\n  Content-Type: text/csv; charset=utf-8\n\n"
           # adresses techniques de Cloudflare (aperçus de branche, adresse workers.dev du site) : jamais proposées aux moteurs de recherche ;
           # seul chiffrage2027.fr fait foi (08/12/2026)
           "https://:hote.workers.dev/*\n  X-Robots-Tag: noindex\n\n"
           "https://:hote.:compte.workers.dev/*\n  X-Robots-Tag: noindex\n")

    # ---- contrôles
    # llms.txt est lu par des outils qui le citent : mêmes exigences de forme que les pages (contrôle 7, aucun tiret cadratin)
    assert "—" not in ecrits["/llms.txt"], "tiret cadratin : /llms.txt"
    t7 = chercher(ecrits["/llms.txt"])
    assert not t7, "contrôle 7, texte de travail dans /llms.txt : %s" % (t7[:3],)
    for p, contenu in ecrits.items():
        if not isinstance(contenu, str) or not p.endswith(("/", ".html")):
            continue
        assert "—" not in contenu, "tiret cadratin : " + p
        assert "A_REPRENDRE" not in contenu and "<?claude" not in contenu, p
        # contrôle 7 (architecture.md, § 3) : aucun texte de travail ni numéro de version à l'écran ; les deux pages interactives
        # sont contrôlées sur leur texte rendu par verif_budget_v3.py et test_pour_moi_v3.py
        if p not in ("/le-budget/", "/et-pour-moi/"):
            t7 = chercher_html(contenu)
            assert not t7, "contrôle 7, texte de travail à l'écran : %s : %s" % (p, t7[:3])
        # statuts de source (A1, 28/11/2026 ; contrôle branché le 29/11/2026) : aucun renvoi vers un agrégateur ou un comparateur de programmes
        agreg = re.search(r"votons-2027\.fr|france-vote\.fr/candidats|selectra\.info|ifrap\.org/comparateurs", contenu)
        assert not agreg, "statuts de source, agrégateur cité : %s : %s" % (p, agreg.group(0))
        for h in re.findall(r'href="(/[^"#]*)(?:#([^"]*))?"', contenu):
            cible = h[0] if h[0].endswith("/") or "." in h[0].rsplit("/", 1)[-1] else h[0] + "/"
            assert cible in ecrits, "lien interne mort : %s -> %s" % (p, h[0])
            if h[1] and cible.endswith("/") and cible not in ("/le-budget/", "/et-pour-moi/"):
                assert ('id="%s"' % h[1]) in ecrits[cible], "ancre morte : %s -> %s#%s" % (p, h[0], h[1])
        # Les données ouvertes sont écrites après le site (étape 8 de la chaîne) et n'ont pas de copie à l'adresse datée : les pages y
        # renvoient par leur adresse complète, vérifiée contre la liste du script qui les sert.
        for d in re.findall(r'href="' + re.escape(DOMAINE) + r'/donnees/([^"#]*)"', contenu):
            assert d in DONNEES_OUVERTES, "lien mort vers les données ouvertes : %s -> %s" % (p, d)
    print("site : %d fichiers, %d pages" % (len(ecrits), len(pages_html)))
    for p in pages_html:
        print("  " + p)


if __name__ == "__main__":
    construire(sys.argv[1])
