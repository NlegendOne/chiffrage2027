# -*- coding: utf-8 -*-
"""Porte de contrôle, partie jeu de données : le jeu régénéré depuis les tables contre le jeu publié.
Comparaison de toutes les valeurs, champ par champ, dans l'ordre publié ; un entier et un décimal de même valeur (0 et 0.0) sont égaux.
Usage : python3 -I migration/porte_jeu.py <jeu publié> [<jeu régénéré>]"""
import json, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from moteur import jeu as JE

pub = json.load(open(sys.argv[1], encoding="utf-8"))
if len(sys.argv) > 2:
    new = json.load(open(sys.argv[2], encoding="utf-8"))
else:
    new = JE.construire()
ecarts, n, typage = [], [0], [0]


def cmp(a, b, chemin):
    if isinstance(b, dict) and isinstance(a, dict):
        if list(a) != list(b):
            ecarts.append(f"{chemin} : clés {list(a)} au lieu de {list(b)}")
        for k in b:
            if k in a:
                cmp(a[k], b[k], f"{chemin}.{k}")
    elif isinstance(b, list) and isinstance(a, list):
        if len(a) != len(b):
            ecarts.append(f"{chemin} : {len(a)} éléments au lieu de {len(b)}")
        for i, (x, y) in enumerate(zip(a, b)):
            cmp(x, y, f"{chemin}[{y.get('id', i) if isinstance(y, dict) else i}]")
    else:
        n[0] += 1
        num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
        if num(a) and num(b):
            if abs(a - b) > 1e-9:
                ecarts.append(f"{chemin} : publié {b!r}, régénéré {a!r}")
            elif type(a) is not type(b):
                typage[0] += 1
        elif a != b or type(a) is not type(b):
            ecarts.append(f"{chemin} : publié {str(b)[:90]!r}, régénéré {str(a)[:90]!r}")


cmp(new, pub, "jeu")
print(f"porte de contrôle, jeu de données : {n[0]} valeurs comparées, {len(ecarts)} écart(s) ; {typage[0]} nombre(s) égaux écrits sous une autre forme (0 et 0.0)")
for e in ecarts[:50]:
    print("  ", e)
sys.exit(1 if ecarts else 0)
