#!/usr/bin/env python3
"""Contrôle de la bibliographie (annexe G du rapport) : chaque source de la table `sources` y a sa ligne (bloquant) ; un identifiant
cité dans le rapport sans source dans la table est signalé sans bloquer (une ligne datée peut citer une source retirée). Ajouté le 09/12/2026 : le tableau, écrit à la main dans le gabarit, s'était
arrêté à S425 alors que la table allait jusqu'à S462.
Usage : python3 controle/controle_bibliographie.py <rapport.md> [<dossier des tables>]"""
import csv, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    rapport = sys.argv[1]
    tables = sys.argv[2] if len(sys.argv) > 2 else os.path.join(RACINE, "donnees")
    texte = open(rapport, encoding="utf-8").read()
    with open(os.path.join(tables, "sources.csv"), encoding="utf-8", newline="") as f:
        ids = [r["source_id"] for r in csv.DictReader(f)]
    lignes = set(re.findall(r"^\| (S\d+) \|", texte, flags=re.M))
    absentes = [i for i in ids if i not in lignes]
    connus = set(ids)
    # un identifiant cité (S suivi de deux chiffres au moins) doit exister ; les plages « S328 à S335 » citent leurs deux bouts
    inconnus = sorted({i for i in re.findall(r"\bS\d{2,3}\b", texte) if i not in connus and i not in lignes})
    for i in absentes:
        print("source sans ligne dans la bibliographie : %s" % i)
    for i in inconnus:
        print("à vérifier, identifiant cité sans source dans la table (source retirée, ligne datée) : %s" % i)
    print("contrôle de la bibliographie : %d source(s) dans la table, %d ligne(s) dans l'annexe G, %d absente(s), %d identifiant(s) inconnu(s)"
          % (len(ids), len(lignes), len(absentes), len(inconnus)))
    sys.exit(1 if absentes else 0)


if __name__ == "__main__":
    main()
