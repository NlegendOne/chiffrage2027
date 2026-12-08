# -*- coding: utf-8 -*-
"""Table decisions : recopie du registre des arbitrages délégués (travail/registre_arbitrages.md), qui reste le texte de référence.
Rejoué au début de la chaîne pour que la table suive le registre. Usage : python3 controle/registre.py"""
import os, re, sys, unicodedata

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from moteur import tables as TB


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


reg = open(os.path.join(RACINE, "travail", "registre_arbitrages.md"), encoding="utf-8").read()
decisions, vus = [], set()
for m in re.finditer(r"^\| (A-(\d{4}-\d{2}-\d{2})-\d+[^|]*?) \|(.*)\|\s*$", reg, re.M):
    did, date, reste = m.group(1).strip(), m.group(2), m.group(3)
    cells = [c.strip() for c in reste.split(" | ")]
    ident = slug(did)
    if ident in vus:
        ident += "-" + str(sum(1 for v in vus if v.startswith(ident)) + 1)
    vus.add(ident)
    niveau = cells[-1] if re.match(r"^[123]\b", cells[-1]) else None
    decisions.append(dict(decision_id=ident, date=date, niveau=niveau, portee="cas", texte=cells[0],
                          decision=(cells[-3] if len(cells) >= 4 else cells[1] if len(cells) > 1 else None),
                          regle_ou_precedent=(cells[-2] if len(cells) >= 3 else None), paragraphe_methode=None, effet_connu_avant=None, tables_touchees=None))
TB.ecrire("decisions", decisions)
print(f"table decisions : {len(decisions)} entrées recopiées du registre")
