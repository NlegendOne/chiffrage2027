"""Étape 5 des pages : rend « Le budget » lisible sans JavaScript.

Usage : python3 statique_budget.py <jeu.json> <le-budget.html>   (réécrit la page sur place)
Ajoute, dans un bloc <noscript>, la grille en tableau (une ligne par candidat de la grille, ordre alphabétique,
règle d'affichage 1) et la liste à part, et écrit la date « État au » dans le HTML servi. Aucune valeur n'est saisie :
tout vient du jeu publié. Le contrôle controle/pages/controle_statique.py relit le résultat contre le jeu.
"""
import math
import html, json, os, sys

# Axe « Et le déficit ? » (08/12/2026) : le libellé est lu tel quel dans sorties/axe_deficit.json, plus aucune lettre affichée.
AXE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sorties", "axe_deficit.json"), encoding="utf-8"))["candidats"]

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
MOTS = {"A": "fiables", "B": "plutôt fiables", "C": "enjolivés", "D": "très enjolivés"}
DEBUT, FIN = "<!--grille-statique-->", "<!--/grille-statique-->"


def date_longue(iso):
    a, m, j = iso.split("-")
    return ("1er" if int(j) == 1 else str(int(j))) + " " + MOIS[int(m) - 1] + " " + a


def md(v):
    if v is None:
        return None
    s = ("+" if v > 0 else "-" if v < 0 else "") + ("%.1f" % (math.floor(abs(v) * 10 + 0.5) / 10)).replace(".", ",")
    return s + " Md€"


def cle_nom(c):
    return {"le-pen": "Le Pen", "villepin": "Villepin"}.get(c["id"], c["nom"].split()[-1]).replace("é", "e").replace("É", "E")


def lignes(jeu):
    """Les valeurs statiques, dans l'ordre d'affichage : c'est aussi ce que le contrôle recalcule."""
    G = sorted([c for c in jeu["candidats"] if c.get("grille") and c["grille"].get("liste_a_part") is False], key=cle_nom)
    out = []
    for c in G:
        ct, iv = c["grille"]["ca_tient"], c["grille"]["il_dit_vrai"]
        an = ct.get("annonce") or {}
        annonce = md(an.get("solde_md")) or (an.get("mention") or "non trouvé")
        fiab = "trop peu de chiffres vérifiables" if iv.get("rien_a_verifier") else MOTS[iv["lettre"]]
        out.append([c["nom"], annonce, md(ct["solde_2032_md"]), AXE[c["id"]]["libelle"], fiab])
    apart = sorted([c for c in jeu["candidats"] if c.get("grille") and c["grille"].get("liste_a_part") is True], key=cle_nom)
    return out, [c["nom"] for c in apart]


def bloc(jeu):
    e = html.escape
    L, A = lignes(jeu)
    d = date_longue(jeu["meta"]["date_recherche"])
    t = [DEBUT, "<noscript>", '<section class="bloc" id="grille-statique">',
         "<h2>La grille, en tableau</h2>",
         "<p>Cette page est interactive. Sans JavaScript, voici ses résultats principaux, dans l'ordre alphabétique. "
         "Soldes des mesures en 2032, en milliards d'euros : un solde positif réduit le déficit. État au " + e(d) + ".</p>",
         "<table><thead><tr><th>Candidat</th><th>Ce que le programme annonce</th><th>Ce que nous avons pu vérifier</th>"
         "<th>Et le déficit ?</th><th>Chiffres fiables ?</th></tr></thead><tbody>"]
    for nom, an, ve, le, fi in L:
        t.append('<tr data-statique="grille"><td>' + e(nom) + "</td><td>" + e(an) + "</td><td>" + e(ve) + "</td><td>" + e(le) + "</td><td>" + e(fi) + "</td></tr>")
    t.append("</tbody></table>")
    t.append('<p data-statique="apart">Liste à part (programmes dont on ne peut pas reconstituer le solde) : ' + e(", ".join(A)) + ".</p>")
    t += ["</section>", "</noscript>", FIN]
    return "\n".join(t)


def appliquer(jeu, page):
    d = html.escape(date_longue(jeu["meta"]["date_recherche"]))
    if DEBUT in page:
        page = page[:page.index(DEBUT)] + page[page.index(FIN) + len(FIN):].lstrip("\n")
    ancre = '<main class="wrap" id="main">'
    assert page.count(ancre) == 1, "ancre <main> introuvable"
    page = page.replace(ancre, ancre + "\n" + bloc(jeu), 1)
    vide = '<span class="js-etat"></span>'
    assert page.count(vide) >= 1 or 'class="js-etat">' + d in page, "aucun emplacement « État au »"
    page = page.replace(vide, '<span class="js-etat">' + d + "</span>")
    meta = '<p class="meta-line" id="metaLine"></p>'
    if meta in page:
        page = page.replace(meta, '<p class="meta-line" id="metaLine"><span>État au ' + d + "</span></p>", 1)
    return page


if __name__ == "__main__":
    jeu = json.load(open(sys.argv[1], encoding="utf-8"))
    p = open(sys.argv[2], encoding="utf-8").read()
    open(sys.argv[2], "w", encoding="utf-8").write(appliquer(jeu, p))
