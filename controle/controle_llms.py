# -*- coding: utf-8 -*-
"""Contrôle bloquant de llms.txt (08/12/2026) : le fichier que lisent les outils d'IA ne porte aucun résultat et aucun nombre
qui ne soit pas dans le rapport publié.
 1. Tout nombre du fichier (hors adresses et dates) figure, écrit de la même façon, dans le glossaire, la section de méthode
    « Le fact-check : verdicts et repères » ou la section « Deux soldes » du rapport : ce sont des seuils de méthode, pas des résultats.
 2. Aucun nom de candidat hors de la liste des fiches, et dans cette liste une ligne ne porte que le nom et l'adresse :
    aucune lettre, aucun solde, aucun niveau n'est attaché à un candidat.
 3. Les mentions attendues y sont : citation mot pour mot, absence de classement, « calcul de l'auteur », deux soldes, adresses datées,
    données ouvertes, licence.
Usage : python3 controle/controle_llms.py <llms.txt> <rapport.md>"""
import csv, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOMBRE = re.compile(r"(?<![\w/.-])\d+(?:[  ]\d{3})*(?:,\d+)?")


def section(md, titre):
    return md.split("\n" + titre + "\n", 1)[1].split("\n## ", 1)[0] if ("\n" + titre + "\n") in md else ""


def controler(llms, rapport):
    t = open(llms, encoding="utf-8").read()
    md = open(rapport, encoding="utf-8").read()
    ref = section(md, "## Glossaire") + section(md, "## Annexe B. Méthode") + section(md, "## Annexe A. Détail des calculs par candidat").split("\n### Deux soldes", 1)[-1][:3000]
    ecarts = []
    corps, fiches = t.split("\n## Fiches des candidats\n", 1)[0], ""
    if "\n## Fiches des candidats\n" in t:
        reste = t.split("\n## Fiches des candidats\n", 1)[1]
        fiches, suite = (reste.split("\n## ", 1) + [""])[:2]
        corps += "\n## " + suite
    nu = re.sub(r"https?://\S+|\d{4}-\d{2}-\d{2}|AAAA-MM-JJ|\b2027\b|CC BY 4\.0", " ", corps)
    ref_nombres = set(NOMBRE.findall(ref))
    for n in NOMBRE.findall(nu):
        if n not in ref_nombres:
            ecarts.append("nombre absent du glossaire et de la méthode du rapport : " + n)
    noms = [c["nom"] for c in csv.DictReader(open(os.path.join(RACINE, "donnees", "candidats.csv"), encoding="utf-8")) if c.get("nom")]
    for nom in noms:
        famille = nom.split(" ", 1)[-1]
        if len(famille) > 3 and re.search(r"\b" + re.escape(famille) + r"\b", corps):
            ecarts.append("nom de candidat hors de la liste des fiches : " + nom)
    for l in fiches.strip().split("\n"):
        if l.strip() and not re.match(r"^- \[[^\]\d]+\]\(https://chiffrage2027\.fr/[a-z-]+/\)$", l):
            ecarts.append("ligne de la liste des fiches qui porte autre chose qu'un nom et une adresse : " + l[:80])
    for attendu in ("mot pour mot", "ni note unique ni classement", "calcul de l'auteur", "ce que le programme annonce", "ce que nous avons pu vérifier",
                    "/versions/", "/donnees/index.json", "CC BY 4.0", "pas une consigne de vote", "jamais zéro"):
        if attendu not in t:
            ecarts.append("mention attendue absente : " + attendu)
    return len(NOMBRE.findall(nu)), ecarts


if __name__ == "__main__":
    n, e = controler(sys.argv[1], sys.argv[2])
    for x in e:
        print("ECART llms.txt :", x)
    print(f"contrôle de llms.txt : {n} nombre(s) lus, {len(e)} écart(s)")
    sys.exit(1 if e else 0)
