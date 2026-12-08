# -*- coding: utf-8 -*-
"""Migration en tables, étape 3 : gabarits du rapport et de sa version grand public, et table de l'historique daté.

Part des textes publiés (rapport_2026-12-05.md, grand_public_2026-12-05.md) : chaque bloc de résultats y est remplacé par une ligne
« [[bloc]] » que generation/rapport.py remplit depuis les sorties ; les trois sections datées (annexe F, annonces modifiées,
corrections) passent dans la table historique. Outil joué une fois (06/12/2026).
Usage : python3 migration/exporter_rapport.py <dossier travail de référence>"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, RACINE)
from moteur import tables as TB

REF = sys.argv[1]
JEU = json.load(open(os.path.join(REF, "out_maj_2026-12-05", "presidentielle2027_simulateur.json"), encoding="utf-8"))
GRID = [c for c in JEU["candidats"] if c["grille"].get("liste_a_part") is False]
L = open(os.path.join(REF, "rapport_maj", "rapport_2026-12-05.md"), encoding="utf-8").read().split("\n")


def idx(pred, a=0, b=None):
    return next(i for i in range(a, len(L) if b is None else b) if pred(L[i]))


def fin_tableau(i):
    while i < len(L) and L[i].startswith("|"):
        i += 1
    return i


rempl = []      # (début, fin exclue, lignes de remplacement)
# deux soldes, « L'essentiel » : du titre du tableau à la phrase qui le suit
i = idx(lambda l: l.startswith("| Candidat | Ce que le programme annonce (Md€, 2032) |"))
j = idx(lambda l: l.startswith("Sur leurs propres chiffres,") and "annexe A" in l, i)
rempl.append((i, j + 1, ["[[deux-soldes:essentiel]]"]))
# deux soldes, annexe A : du tableau à la liste des bilans publiés
i = idx(lambda l: l.startswith("| Candidat | Annoncé | Annonces chiffrées |"))
j = idx(lambda l: l.startswith("**Bilans publiés dans les programmes.**"), i)
k = j + 2
while L[k].startswith("- "):
    k += 1
rempl.append((i, k, ["[[deux-soldes:annexe]]"]))
for entete, bloc in (("| Candidat | Solde 2032 vérifié | Ça tient |", "synthese"), ("| Candidat | Solde 2032 vérifié | Par ménage et par an |", "facture")):
    i = idx(lambda l: l.startswith(entete))
    rempl.append((i + 2, fin_tableau(i + 2), [f"[[{bloc}]]"]))
FICHE = (("**En une phrase.**", "phrase"), ("| Ça tient |", "ca_tient"), ("| Avec les mesures juridiquement fragiles |", "fragiles"),
         ("| Chiffres fiables ? |", "fiables"), ("| Transparence |", "transparence"))
for c in GRID:
    j = idx(lambda l: l.startswith("### " + c["nom"]) and "Annexe" not in l)
    for k in range(j + 1, j + 30):
        if L[k].startswith("### "):
            break
        for debut, quoi in FICHE:
            if L[k].startswith(debut):
                rempl.append((k, k + 1, [f"[[fiche:{c['id']}:{quoi}]]"]))
    i0 = idx(lambda l: l.startswith("### Annexe A · " + c["nom"]))
    i1 = idx(lambda l: l.startswith("### ") or l.startswith("## "), i0 + 1)
    for n in ("4", "6", "7"):
        a = idx(lambda l: l.startswith(f"#### {n}."), i0, i1)
        b = next(i for i in range(a + 1, i1 + 1) if i == i1 or L[i].startswith("#### "))
        rempl.append((a, b, [f"[[annexe-a:{c['id']}:{n}]]"]))
# sections datées
hist = []
MOIS = {"janvier": 1, "février": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7, "août": 8, "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12}
for titre, section in (("## Annexe F. Historique des versions", "annexe_f"), ("## Annonces modifiées par les candidats", "annonces_modifiees"), ("## Corrections", "corrections")):
    a = idx(lambda l: l == titre)
    b = idx(lambda l: l.startswith("## "), a + 1)
    date = None
    for n, l in enumerate(L[a + 1:b], 1):
        m = re.match(r"^### .*?(\d{1,2})(?:er)? (\w+) (\d{4})", l)
        if m and m.group(2) in MOIS:
            date = f"{m.group(3)}-{MOIS[m.group(2)]:02d}-{int(m.group(1)):02d}"
        d = date
        m = re.match(r"^\| (\d{2})/(\d{2})/(\d{4})", l)
        if m:
            d = f"{m.group(3)}-{m.group(2)}-{m.group(1)}"
        hist.append(dict(section=section, ordre=n, date=d if l.strip() else None, texte=l or None))
    rempl.append((a + 1, b, [f"[[historique:{section}]]"]))
rempl.sort()
for (a, b, _), (a2, _, _) in zip(rempl, rempl[1:]):
    assert b <= a2, (a, b, a2)
out, pos = [], 0
for a, b, new in rempl:
    out += L[pos:a] + new
    pos = b
out += L[pos:]
os.makedirs(os.path.join(RACINE, "gabarits", "rapport"), exist_ok=True)
open(os.path.join(RACINE, "gabarits", "rapport", "rapport.md"), "w", encoding="utf-8").write("\n".join(out))
TB.ecrire("historique", hist)
# version grand public : le tableau de la grille
Lg = open(os.path.join(REF, "rapport_maj", "grand_public_2026-12-05.md"), encoding="utf-8").read().split("\n")
i = next(i for i, l in enumerate(Lg) if l.startswith("| Candidat | Ce que le programme annonce | Ça tient |"))
j = i + 2
while j < len(Lg) and Lg[j].startswith("|"):
    j += 1
open(os.path.join(RACINE, "gabarits", "rapport", "grand_public.md"), "w", encoding="utf-8").write("\n".join(Lg[:i + 2] + ["[[grand-public]]"] + Lg[j:]))
print(f"gabarit du rapport : {len(out)} lignes, {len(rempl)} blocs ; historique : {len(hist)} lignes ; gabarit grand public : {len(Lg) - (j - i - 2) + 1} lignes")
