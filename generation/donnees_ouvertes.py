# -*- coding: utf-8 -*-
"""Données ouvertes du site : les tables de donnees/ et les deux sorties que les pages affichent, servies telles quelles à
l'adresse stable /donnees/ (choix de l'auteur du 07/12/2026, appliqué le 08/12/2026 ; licence CC BY 4.0).

Rien n'est calculé ni réécrit ici : chaque fichier servi est la copie d'un fichier du dépôt. Seuls l'index (index.json), le
mode d'emploi (LISEZ-MOI.md) et la page d'accueil du dossier (index.html, qui renvoie vers eux : l'adresse /donnees/ doit répondre) sont générés, sans aucun résultat : noms de fichiers, descriptions du schéma, tailles, empreintes, dates.

Trois usages, appelés par chaine.sh hors de l'étape du site (generation/site/publier.py n'est pas modifié) :
  python3 generation/donnees_ouvertes.py                    contrôles seuls, aucune écriture
  python3 generation/donnees_ouvertes.py --retirer site     avant l'étape du site : vérifie qu'aucun fichier de données déjà publié
                                                            ne disparaîtrait, puis retire site/donnees/ (l'étape du site vide et
                                                            réécrit site/ ; son contrôle 8 verrait sinon ces adresses disparaître)
  python3 generation/donnees_ouvertes.py --publier site     après l'étape du site : écrit site/donnees/
Contrôles bloquants : toutes les tables du schéma présentes et lisibles ; aucune adresse de session, de conversation ou d'artefact
de l'assistant ; dates de l'index égales à celles du jeu publié ; aucune adresse de données publiée ne disparaît."""
import csv, hashlib, io, json, os, re, shutil, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAINE = "https://chiffrage2027.fr"
AUTEUR = "Nicolas Langlois d'Estaintot"
DOSSIER = "donnees"   # adresse stable : /donnees/
DATAGOUV = "https://www.data.gouv.fr/datasets/6b22b19bb9d482561688febd"  # fiche data.gouv.fr des données, citée par son identifiant
# Adresses stables pointées par les fiches data.gouv.fr (17/12/2026) : elles ne se déplacent, ne se renomment ni ne disparaissent
# sans le dire à Nicolas ; le LISEZ-MOI répond aussi à tables/LISEZ-MOI.md. Contrôle bloquant ci-dessous.
STABLES = ["LISEZ-MOI.md", "index.json", "tables/schema.json", "tables/candidats.csv", "tables/mesures.csv", "tables/reperes.csv",
           "tables/sources.csv", "grille.json", "tables/LISEZ-MOI.md"]
SORTIES = [
    ("grille.json", "sorties/grille.json",
     "La grille calculée : pour chaque candidat, les deux soldes, les lettres (noms de calcul), les variantes de calcul et le détail ligne par ligne."),
    ("axe_deficit.json", "sorties/axe_deficit.json",
     "L'axe « Et le déficit ? » tel qu'il s'affiche : pour chaque candidat de la grille, le libellé (mot, montant, part du chemin vers 3 %), "
     "ses phrases de réserve, et le libellé des autres soldes publiés (avec les mesures fragiles, choix de calcul)."),
    ("presidentielle2027_simulateur.json", "sorties/presidentielle2027_simulateur.json",
     "Le jeu publié, celui que les pages « Le budget » et « Et pour moi ? » embarquent : candidats, mesures, budget, ménages, textes de méthode."),
]
INTERDITS = [r"claude\.ai/", r"Claude-Session", r"\bsession_[0-9A-Za-z]{6,}"]


def lire(rel):
    return open(os.path.join(RACINE, rel), "rb").read()


def construire():
    """{chemin servi: octets} et l'index. Aucune écriture."""
    schema = json.loads(lire("donnees/schema.json"))
    jeu = json.loads(lire("sorties/presidentielle2027_simulateur.json"))
    etat_au, publie = jeu["meta"]["date_recherche"], jeu["meta"]["date_mise_a_jour"]
    fichiers, entrees, erreurs = {}, [], []
    for table, sch in schema.items():
        rel = "donnees/%s.csv" % table
        if not os.path.isfile(os.path.join(RACINE, rel)):
            erreurs.append("table du schéma absente : " + rel)
            continue
        brut = lire(rel)
        lignes = list(csv.reader(io.StringIO(brut.decode("utf-8"))))
        if not lignes or lignes[0] != list(sch["colonnes"]):
            erreurs.append("en-tête différent du schéma : " + rel)
        if any(len(l) != len(lignes[0]) for l in lignes):
            erreurs.append("ligne de largeur différente de l'en-tête : " + rel)
        fichiers["tables/%s.csv" % table] = brut
        entrees.append({"fichier": "tables/%s.csv" % table, "format": "CSV (UTF-8, virgule, première ligne : noms des colonnes)",
                        "description": sch["description"], "lignes": len(lignes) - 1, "depot": rel})
    hors_schema = sorted(f[:-4] for f in os.listdir(os.path.join(RACINE, "donnees")) if f.endswith(".csv") and f[:-4] not in schema)
    if hors_schema:
        erreurs.append("table(s) de donnees/ hors du schéma : %s" % hors_schema)
    for nom, rel, desc in (("tables/schema.json", "donnees/schema.json", "Schéma des tables : colonnes, types, clés, références, description de chaque table."),
                           ("tables/LISEZ-MOI.md", "donnees/LISEZ-MOI.md", "Mode d'emploi des tables et règles de calcul.")):
        fichiers[nom] = lire(rel)
        entrees.append({"fichier": nom, "format": "JSON" if nom.endswith(".json") else "Markdown", "description": desc, "depot": rel})
    for nom, rel, desc in SORTIES:
        fichiers[nom] = lire(rel)
        entrees.append({"fichier": nom, "format": "JSON", "description": desc, "depot": rel})
    for e in entrees:
        b = fichiers[e["fichier"]]
        e["octets"], e["sha256"], e["adresse"] = len(b), hashlib.sha256(b).hexdigest(), "%s/%s/%s" % (DOMAINE, DOSSIER, e["fichier"])
    citer = "chiffrage2027.fr, %s, données au %s, CC BY 4.0" % (AUTEUR, etat_au)
    index = {
        "titre": "chiffrage2027.fr : données ouvertes",
        "description": "Tables de données et sorties calculées de l'analyse des programmes économiques et budgétaires des candidats à "
                       "l'élection présidentielle française de 2027. Même méthode pour tous les candidats ; chaque chiffre est daté et sourcé.",
        "auteur": AUTEUR,
        "licence": {"nom": "Creative Commons Attribution 4.0 International (CC BY 4.0)", "adresse": "https://creativecommons.org/licenses/by/4.0/deed.fr"},
        "citer": citer,
        "etat_au": etat_au,
        "derniere_publication": publie,
        "a_lire_avant": [DOMAINE + "/llms.txt", DOMAINE + "/methode/", DOMAINE + "/corrections/"],
        "conventions": "Montants en milliards d'euros (budget) ou en euros par an (ménages). Cellule vide ou null : donnée introuvable, "
                       "jamais zéro. « calcul de l'auteur » : chiffre calculé par l'auteur, et non repris d'un candidat ou d'un tiers. "
                       "Ces données ne constituent ni un classement, ni une note d'ensemble, ni une recommandation de vote.",
        "fichiers": entrees,
    }
    fichiers["index.json"] = (json.dumps(index, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    md = ["# chiffrage2027.fr : données ouvertes", "",
          "Les tables de données et les sorties calculées du site %s, servies telles quelles. État au %s ; dernière publication le %s." % (DOMAINE, etat_au, publie), "",
          "Licence : Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/deed.fr", "",
          "Citer : « %s », avec un lien vers %s et l'indication des modifications éventuelles." % (citer, DOMAINE), "",
          "Les mêmes fichiers sont référencés sur data.gouv.fr : %s" % DATAGOUV, "",
          "## À lire avant de réutiliser", "",
          "- %s/llms.txt : comment lire les verdicts, les deux soldes et les dates." % DOMAINE,
          "- %s/methode/ : les règles de calcul et de lecture, les mêmes pour tous les candidats." % DOMAINE,
          "- %s/corrections/ : toutes les corrections, datées." % DOMAINE,
          "- Une cellule vide (ou null) veut dire « donnée introuvable », jamais zéro.",
          "- « calcul de l'auteur » : chiffre calculé par l'auteur, et non repris d'un candidat ou d'un tiers.",
          "- Ces données ne constituent ni un classement, ni une note d'ensemble, ni une recommandation de vote. Citez un verdict mot pour mot, avec sa date et le lien vers la fiche du candidat.", "",
          "## Fichiers", "",
          "L'index complet (taille, empreinte SHA-256, nombre de lignes) est dans [index.json](index.json).", "",
          "| Fichier | Contenu |", "| --- | --- |"]
    md += ["| [%s](%s) | %s |" % (e["fichier"], e["fichier"], e["description"].replace("|", "\\|")) for e in entrees]
    fichiers["LISEZ-MOI.md"] = ("\n".join(md) + "\n").encode("utf-8")
    # Page d'accueil du dossier : l'adresse /donnees/, donnée comme adresse stable, doit répondre (16/12/2026). Elle n'est pas
    # dans l'index : ce n'est pas une donnée. Elle renvoie à la page « Données et code » et ne demande pas à être indexée.
    fichiers["index.html"] = ("""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="%(d)s/donnees-et-code/">
<title>Données ouvertes · chiffrage2027.fr</title>
<style>body{font:1rem/1.6 system-ui,sans-serif;max-width:40rem;margin:3rem auto;padding:0 1.25rem;color:#1f2a44}a{color:#1d4ed8}</style>
</head>
<body>
<h1>Données ouvertes de chiffrage2027.fr</h1>
<p>Les tables de données et les sorties calculées du site sont servies ici telles quelles, sous licence CC BY 4.0.</p>
<ul>
<li><a href="/donnees-et-code/">Données et code</a> : la présentation des données, du code et de la licence.</li>
<li><a href="LISEZ-MOI.md">LISEZ-MOI.md</a> : la liste des fichiers et ce qu'il faut lire avant de les réutiliser.</li>
<li><a href="index.json">index.json</a> : l'index complet (taille, empreinte, nombre de lignes).</li>
</ul>
</body>
</html>
""" % {"d": DOMAINE}).encode("utf-8")
    for nom, b in sorted(fichiers.items()):
        t = b.decode("utf-8")
        for motif in INTERDITS:
            m = re.search(motif, t)
            if m:
                erreurs.append("adresse ou identifiant de session de l'assistant dans %s : %s" % (nom, t[max(0, m.start() - 30):m.end() + 20].replace("\n", " ")))
    for nom in ("index.json", "LISEZ-MOI.md", "index.html"):
        if "—" in fichiers[nom].decode("utf-8"):
            erreurs.append("tiret cadratin dans " + nom)
    manquants = [a for a in STABLES if a not in fichiers]
    if manquants:
        erreurs.append("adresses stables pointées par data.gouv.fr absentes : %s" % manquants)
    if (index["etat_au"], index["derniere_publication"]) != (jeu["meta"]["date_recherche"], jeu["meta"]["date_mise_a_jour"]):
        erreurs.append("dates de l'index différentes de celles du jeu publié")
    return fichiers, erreurs


def publies(site):
    d = os.path.join(site, DOSSIER)
    return sorted(os.path.relpath(os.path.join(b, f), d).replace(os.sep, "/") for b, _, fs in os.walk(d) for f in fs) if os.path.isdir(d) else []


if __name__ == "__main__":
    args = sys.argv[1:]
    fichiers, erreurs = construire()
    site = os.path.join(RACINE, args[1]) if len(args) > 1 and not os.path.isabs(args[1]) else (args[1] if len(args) > 1 else None)
    if args and args[0] in ("--retirer", "--publier") and site:
        disparus = [f for f in publies(site) if f not in fichiers]
        if disparus:
            erreurs.append("adresses de données déjà publiées qui disparaîtraient : %s" % disparus[:10])
    for e in erreurs:
        print("ECART données ouvertes :", e)
    if erreurs:
        sys.exit(1)
    octets = sum(len(b) for b in fichiers.values())
    if not args:
        print("données ouvertes : %d fichiers prêts (%d Ko), 0 écart ; rien n'est écrit" % (len(fichiers), octets // 1024))
    elif args[0] == "--retirer":
        shutil.rmtree(os.path.join(site, DOSSIER), ignore_errors=True)
        print("données ouvertes : /%s/ retiré de %s le temps de l'étape du site (aucune adresse publiée ne disparaît)" % (DOSSIER, args[1]))
    elif args[0] == "--publier":
        cible = os.path.join(site, DOSSIER)
        shutil.rmtree(cible, ignore_errors=True)
        for nom, b in fichiers.items():
            p = os.path.join(cible, nom)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "wb").write(b)
        print("données ouvertes : %d fichiers écrits dans %s/%s/ (%d Ko), 0 écart" % (len(fichiers), args[1], DOSSIER, octets // 1024))
    else:
        sys.exit("usage : python3 generation/donnees_ouvertes.py [--retirer <site> | --publier <site>]")
