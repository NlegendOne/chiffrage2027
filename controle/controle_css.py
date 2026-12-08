"""Contrôle de syntaxe des feuilles de style (07/12/2026) : équilibre des accolades.
Une accolade fermante en trop fait sauter la règle qui la suit, sans erreur visible (cas de le-budget.css, ligne 247, relevé le 07/12/2026).
Usage : python3 -I controle_css.py <fichier.css ou dossier> [...]   (code 1 en cas d'écart)
"""
import os, re, sys

def fichiers(args):
    for a in args:
        if os.path.isdir(a):
            for d, _, fs in sorted(os.walk(a)):
                for f in sorted(fs):
                    if f.endswith(".css"):
                        yield os.path.join(d, f)
        else:
            yield a

err, n = [], 0
for p in fichiers(sys.argv[1:]):
    n += 1
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), t, flags=re.S)
    t = re.sub(r"\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'", "", t)
    prof = 0
    for i, ligne in enumerate(t.split("\n"), 1):
        for c in ligne:
            if c == "{":
                prof += 1
            elif c == "}":
                prof -= 1
                if prof < 0:
                    err.append(f"{p}, ligne {i} : accolade fermante en trop")
                    prof = 0
    if prof:
        err.append(f"{p} : {prof} accolade(s) non fermée(s)")
for e in err:
    print("  ERREUR", e)
print(f"contrôle des feuilles de style : {n} fichier(s), {len(err)} erreur(s)")
sys.exit(1 if err else 0)
