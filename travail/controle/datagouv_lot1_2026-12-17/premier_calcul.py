# -*- coding: utf-8 -*-
"""Premier calcul de la production, lot 1 des données de data.gouv.fr (registre, A-2026-12-17-17 à 20).
Usage : python3 -I premier_calcul.py <dmto_attrib.csv du 17/12/2026>"""
import csv, sys
from collections import defaultdict

# 1. Droits de mutation, 2024 (A-2026-12-17-17 et 18), fichier de la DGFiP, cinq taxes
s = defaultdict(float)
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"), delimiter=";"):
    if r["Date"].startswith("2024"):
        s[r["Acronyme de la taxe"]] += float(r["Montant"] or 0)
local = sum(s.values()) / 1e9
dep = (s["DDE"] + s["TDPF"]) / 1e9
bas, haut = local + 0.0214 * dep, local + 0.0237 * dep  # règle 20 : 2,14 % retenu, 2,37 % autre hypothèse
print("DMTO 2024 par taxe (Md€) :", {k: round(v / 1e9, 4) for k, v in sorted(s.items())})
print("DMTO locaux %.4f ; droit départemental (DDE + TDPF) %.4f" % (local, dep))
print("r.dmto_suppression : bas %.3f ; haut %.3f" % (bas, haut))

# 2. CFE, frais de gestion de l'État, 3 % (A-2026-12-17-20)
cfe = 8.381
print("r.cfe_suppression : %.3f" % (cfe * 1.03))
print("r.impots_production_baisse, bas : %.3f (haut 23,8 inchangé)" % (cfe * 1.03 + 5.364))

# 3. Mélenchon, pensions, allocations familiales et APL +10 % (A-2026-12-17-19)
pensions, af, apl, als, alf = 401.0, 13.8, 7.1, 5.5, 3.3
print("prestations, retenu : %.3f ; autre hypothèse : %.3f" % (0.1 * (pensions + af + apl), 0.1 * (pensions + af + apl + als + alf)))
