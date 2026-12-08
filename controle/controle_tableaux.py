# -*- coding: utf-8 -*-
"""Contrôle bloquant des tableaux Markdown : toute ligne d'un tableau a autant de colonnes que son en-tête.
Une barre verticale écrite dans une cellule (titre de page recopié, par exemple) coupe la ligne en une colonne de trop et
tronque l'affichage : elle doit être échappée (« \\| »). Ajouté le 08/12/2026 après l'erreur d'affichage de l'annexe G.
Usage : python3 controle/controle_tableaux.py <fichier.md> [<fichier.md> ...]"""
import re, sys

SEP = re.compile(r"^\|(\s*:?-{3,}:?\s*\|)+\s*$")


def colonnes(ligne):
    """Nombre de cellules d'une ligne « | a | b | » : barres non échappées, hors des passages de code."""
    l = re.sub(r"`[^`]*`", "", ligne.strip())
    l = l.replace("\\\\", "").replace("\\|", "")
    return l.count("|") - 1


def controler(chemin):
    L = open(chemin, encoding="utf-8").read().split("\n")
    ecarts, tableaux, i = [], 0, 0
    while i < len(L):
        if i + 1 < len(L) and L[i].lstrip().startswith("|") and SEP.match(L[i + 1].strip()):
            n = colonnes(L[i])
            tableaux += 1
            if colonnes(L[i + 1]) != n:
                ecarts.append((i + 2, n, colonnes(L[i + 1]), L[i + 1][:90]))
            j = i + 2
            while j < len(L) and L[j].lstrip().startswith("|"):
                if not L[j].rstrip().endswith("|"):
                    ecarts.append((j + 1, n, "ligne non fermée", L[j][:90]))
                elif colonnes(L[j]) != n:
                    ecarts.append((j + 1, n, colonnes(L[j]), L[j][:90]))
                j += 1
            i = j
        else:
            i += 1
    return tableaux, ecarts


if __name__ == "__main__":
    total = 0
    for f in sys.argv[1:]:
        t, e = controler(f)
        total += len(e)
        for ligne, attendu, vu, debut in e:
            print(f"ECART {f}, ligne {ligne} : {vu} colonne(s) pour {attendu} dans l'en-tête : {debut}")
        print(f"contrôle des tableaux : {f} : {t} tableau(x), {len(e)} ligne(s) en écart")
    sys.exit(1 if total else 0)
