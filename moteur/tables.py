# -*- coding: utf-8 -*-
"""Lecture, écriture et vérification des tables du dossier (donnees/*.csv, schéma dans donnees/schema.json).

Conventions des cellules :
- cellule vide = null (donnée absente ou introuvable) ; jamais zéro pour dire « absent » ;
- nombre : écrit comme en JSON (« 25 » est un entier, « 25.0 » un décimal) pour que les sorties soient reproduites à l'identique ;
- booléen : oui / non ; liste : éléments séparés par « ; » ; json : valeur JSON (objets et listes rares, paramètres structurés).
Aucun chemin en dur : tout part de la racine du dépôt (dossier parent de moteur/)."""
import csv, json, os, re

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DONNEES = os.path.join(RACINE, "donnees")
_ENTIER = re.compile(r"^-?\d+$")
_DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")


def schema():
    with open(os.path.join(DONNEES, "schema.json"), encoding="utf-8") as f:
        return json.load(f)


def _nombre(s):
    return int(s) if _ENTIER.match(s) else float(s)


def _lire_cellule(s, typ):
    if s == "":
        return None
    if typ in ("texte", "id", "date", "choix"):
        return s
    if typ == "entier":
        return int(s)
    if typ == "nombre":
        return _nombre(s)
    if typ == "booleen":
        if s not in ("oui", "non"):
            raise ValueError(f"booléen attendu (oui ou non) : {s!r}")
        return s == "oui"
    if typ == "liste":
        return s.split(" ; ")
    if typ == "json":
        return json.loads(s)
    raise ValueError(f"type inconnu : {typ}")


def _ecrire_cellule(v, typ):
    if v is None:
        return ""
    if typ == "booleen":
        return "oui" if v else "non"
    if typ in ("nombre", "entier"):
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise ValueError(f"nombre attendu : {v!r}")
        return json.dumps(v)
    if typ == "liste":
        return " ; ".join(v)
    if typ == "json":
        return json.dumps(v, ensure_ascii=False)
    return str(v)


def chemin(table):
    return os.path.join(DONNEES, table + ".csv")


def lire(table, sch=None):
    """Renvoie la liste des lignes (dict typés) de la table, dans l'ordre du fichier."""
    sch = sch or schema()
    cols = sch[table]["colonnes"]
    with open(chemin(table), encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        if r.fieldnames != list(cols):
            raise ValueError(f"{table} : colonnes {r.fieldnames} au lieu de {list(cols)}")
        out = []
        for n, row in enumerate(r, 2):
            try:
                out.append({c: _lire_cellule(row[c], cols[c]["type"]) for c in cols})
            except Exception as e:
                raise ValueError(f"{table}, ligne {n} : {e}")
        return out


def ecrire(table, lignes, sch=None):
    sch = sch or schema()
    cols = sch[table]["colonnes"]
    os.makedirs(DONNEES, exist_ok=True)
    with open(chemin(table), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(list(cols))
        for l in lignes:
            inconnues = set(l) - set(cols)
            if inconnues:
                raise ValueError(f"{table} : colonnes hors schéma {sorted(inconnues)}")
            w.writerow([_ecrire_cellule(l.get(c), cols[c]["type"]) for c in cols])


def tout(sch=None):
    sch = sch or schema()
    return {t: lire(t, sch) for t in sch}


def verifier(tables=None, sch=None):
    """Contrôle 1 de l'architecture (§ 3) : colonnes, types, valeurs permises, identifiants uniques, références existantes.
    Renvoie la liste des erreurs (vide si tout est conforme)."""
    sch = sch or schema()
    tables = tables or tout(sch)
    err = []
    cles = {}
    for t, d in sch.items():
        cle = d.get("cle")
        if cle:
            vus = set()
            for n, l in enumerate(tables[t], 2):
                k = tuple(l[c] for c in cle)
                if any(x is None for x in k):
                    err.append(f"{t}, ligne {n} : clé incomplète {k}")
                if k in vus:
                    err.append(f"{t}, ligne {n} : clé en double {k}")
                vus.add(k)
            if len(cle) == 1:
                cles[t] = {k[0] for k in vus}
    for t, d in sch.items():
        for n, l in enumerate(tables[t], 2):
            for c, s in d["colonnes"].items():
                v = l[c]
                if v is None:
                    if s.get("requis"):
                        err.append(f"{t}, ligne {n} : {c} est vide")
                    continue
                if s["type"] == "choix" and v not in s["valeurs"]:
                    err.append(f"{t}, ligne {n} : {c} = {v!r} hors des valeurs permises")
                if s["type"] == "date" and not _DATE.match(v):
                    err.append(f"{t}, ligne {n} : {c} = {v!r} n'est pas une date AAAA, AAAA-MM ou AAAA-MM-JJ")
                ref = s.get("ref")
                if ref:
                    for x in (v if isinstance(v, list) else [v]):
                        if x not in cles[ref]:
                            err.append(f"{t}, ligne {n} : {c} = {x!r} absent de {ref}")
    return err
