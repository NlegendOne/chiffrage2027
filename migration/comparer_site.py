# -*- coding: utf-8 -*-
"""Compare le site régénéré au site publié, fichier par fichier, et classe chaque différence.
Un fichier est : identique à l'octet ; ou identique hors blocs de données JSON, ces blocs étant égaux en valeur (un nombre égal écrit
sous une autre forme, 0 et 0.0, est compté) ; ou différent (listé, code de sortie 1) ; ou nouveau ; ou disparu (code de sortie 1).
Usage : python3 migration/comparer_site.py <site publié> <site régénéré>"""
import json, os, re, sys

pub, new = sys.argv[1], sys.argv[2]


def fichiers(d):
    return sorted(os.path.relpath(os.path.join(b, f), d) for b, _, fs in os.walk(d) for f in fs)


def formes(a, b):
    """nombre de nombres égaux écrits autrement ; None si les valeurs diffèrent"""
    if isinstance(a, dict) and isinstance(b, dict):
        if list(a) != list(b):
            return None
        r = [formes(a[k], b[k]) for k in a]
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return None
        r = [formes(x, y) for x, y in zip(a, b)]
    else:
        num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
        if num(a) and num(b):
            return (0 if type(a) is type(b) else 1) if a == b else None
        return 0 if (a == b and type(a) is type(b)) else None
    return None if any(x is None for x in r) else sum(r)


BLOC = re.compile(r'(<script type="application/json" id="[a-z]+">)(.*?)(</script>)', re.S)
fp, fn = set(fichiers(pub)), set(fichiers(new))
ident, forme, diff = 0, [], []
for f in sorted(fp & fn):
    a, b = open(os.path.join(pub, f), "rb").read(), open(os.path.join(new, f), "rb").read()
    if a == b:
        ident += 1
        continue
    if f.endswith(".html"):
        ta, tb = a.decode("utf-8"), b.decode("utf-8")
        ba, bb = BLOC.findall(ta), BLOC.findall(tb)
        if BLOC.sub(r"\1\3", ta) == BLOC.sub(r"\1\3", tb) and len(ba) == len(bb):
            n = [formes(json.loads(x[1]), json.loads(y[1])) for x, y in zip(ba, bb)]
            if all(x is not None for x in n):
                forme.append((f, sum(n)))
                continue
    diff.append(f)
nouveaux, disparus = sorted(fn - fp), sorted(fp - fn)
print(f"site publié : {len(fp)} fichiers ; site régénéré : {len(fn)} fichiers")
print(f"  identiques à l'octet : {ident}")
print(f"  identiques hors forme d'écriture de nombres égaux dans le bloc de données : {len(forme)}")
for f, n in forme:
    print(f"    {f} : {n} nombre(s) (0 et 0.0, 15 et 15.0, 20 et 20.0)")
print(f"  différents : {len(diff)}")
for f in diff:
    print("    " + f)
hors = [f for f in nouveaux if not f.startswith("versions/")]
print(f"  nouveaux : {len(nouveaux)}, dont {len(nouveaux) - len(hors)} sous versions/ (adresse datée) et {len(hors)} ailleurs")
for f in hors:
    print("    " + f)
print(f"  disparus : {len(disparus)}")
for f in disparus:
    print("    " + f)
sys.exit(1 if diff or disparus or hors else 0)
