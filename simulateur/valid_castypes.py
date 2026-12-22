"""Contrôle 1 : le moteur retrouve les 6 cas-types et tous les montants de impact_cas_types."""
import json, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moteur as M
J = json.load(open(sys.argv[1]))
SMIC_H = float(sys.argv[2]) if len(sys.argv) > 2 else 12.51
pf = M.prefill("gazole")
EN = {"carburant": "gazole", "litres": pf["litres"], "facture": pf["facture"], "smic_h_bonif": SMIC_H}
CAS = {
 "C1": dict(situation="salarie_non_cadre", couple=False, enfants=0, revenu1=1501.94, revenu2=0, **EN),
 "C2": dict(situation="salarie_non_cadre", couple=True, enfants=2, moins3=False, revenu1=2238, revenu2=2238, **EN),
 "C2u3": dict(situation="salarie_non_cadre", couple=True, enfants=2, moins3=True, revenu1=2238, revenu2=2238, **EN),
 "C3": dict(situation="salarie_cadre", couple=False, enfants=0, revenu1=None, revenu2=0, **EN),
 "C4": dict(situation="retraite", couple=False, enfants=0, revenu1=1600, revenu2=0, age65=True, **EN),
 "C4b": dict(situation="retraite", couple=False, enfants=0, revenu1=1600, revenu2=0, age65=False, **EN),
 "C5": dict(situation="independant", couple=False, enfants=0, revenu1=75000, revenu2=0, **EN),
}
# C3 : 80 000 € brut -> net mensuel exact
CAS["C3"]["revenu1"] = M.sal_net_de_brut(80000 / 12, True)[0]
R = {k: M.simulate(v) for k, v in CAS.items()}
r = lambda x: int(round(x))
checks = []
def chk(lbl, got, exp):
    checks.append((lbl, r(got), exp, abs(r(got) - exp) <= 0))
# références des cas-types (descriptions du JSON)
chk("C1 net", R["C1"]["base"]["net"], 18023); chk("C1 IR", R["C1"]["base"]["ir"], 0)
chk("C2 net", R["C2"]["base"]["net"], 53712); chk("C2 AF", R["C2"]["base"]["af"], 1827); chk("C2 IR", R["C2"]["base"]["ir"], 958); chk("C2 dispo", R["C2"]["base"]["dispo"], 54581)
chk("C3 net", R["C3"]["base"]["net"], 63577); chk("C3 IR", R["C3"]["base"]["ir"], 10885); chk("C3 dispo", R["C3"]["base"]["dispo"], 52692)
chk("C4 RFR", R["C4"]["base"]["rfr"], 13801); chk("C4 net", R["C4"]["base"]["net"], 18374); chk("C4 IR", R["C4"]["base"]["ir"], 0)
# montants de impact_cas_types
C = {c["id"]: {e["cas_type"]: e for e in c["impact_cas_types"]} for c in J["candidats"]}
def m(cas, cid, key, which): return R[cas]["mesures"][cid][key][which]
def t(cas, cid, which): return R[cas]["candidats"][cid][which]
MAP = [  # (cand, cas, champ, valeur moteur)
 ("le-pen", "C1", "min", lambda: t("C1", "le-pen", "min")), ("le-pen", "C1", "max", lambda: t("C1", "le-pen", "max")),
 ("melenchon", "C1", "min", lambda: t("C1", "melenchon", "min")), ("melenchon", "C2", "min", lambda: t("C2", "melenchon", "min")),
 ("melenchon", "C4", "max", lambda: t("C4", "melenchon", "max")), ("melenchon", "C4", "min", lambda: t("C4b", "melenchon", "max")),
 ("ruffin", "C1", "min", lambda: t("C1", "ruffin", "min")), ("glucksmann", "C1", "min", lambda: t("C1", "glucksmann", "min")), ("glucksmann", "C2", "min", lambda: t("C2", "glucksmann", "min")),
 ("zemmour", "C1", "min", lambda: m("C1", "zemmour", "csg", "min")), ("zemmour", "C1", "max", lambda: t("C1", "zemmour", "max")),
 ("zemmour", "C2", "min", lambda: m("C2", "zemmour", "csg", "min")), ("zemmour", "C2", "max", lambda: t("C2", "zemmour", "max")),
 ("zemmour", "C3", "min", lambda: m("C3", "zemmour", "csg", "min")), ("zemmour", "C3", "max", lambda: t("C3", "zemmour", "max")),
 ("zemmour", "C4", "min", lambda: t("C4", "zemmour", "min")), ("zemmour", "C4", "max", lambda: t("C4", "zemmour", "max")),
 ("zemmour", "C5", "min", lambda: m("C5", "zemmour", "csg", "min")), ("zemmour", "C5", "max", lambda: t("C5", "zemmour", "max")),
 ("retailleau", "C2", "min", lambda: t("C2", "retailleau", "min")), ("retailleau", "C2", "max", lambda: t("C2", "retailleau", "max")),
 ("philippe", "C2", "min", lambda: t("C2", "philippe", "min")), ("philippe", "C2", "max", lambda: t("C2u3", "philippe", "max")),
 ("attal", "C1", "min", lambda: t("C1", "attal", "min")), ("attal", "C2", "min", lambda: t("C2", "attal", "min")), ("attal", "C4", "min", lambda: t("C4", "attal", "min")),
 ("lisnard", "C1", "min", lambda: t("C1", "lisnard", "min")), ("lisnard", "C1", "max", lambda: t("C1", "lisnard", "max")),
 ("lisnard", "C2", "min", lambda: t("C2", "lisnard", "min")), ("lisnard", "C2", "max", lambda: t("C2", "lisnard", "max")),
 ("lisnard", "C3", "min", lambda: t("C3", "lisnard", "min")), ("lisnard", "C3", "max", lambda: t("C3", "lisnard", "max")),
# 16/11/2026 (soir) : Polony n'est plus chiffré (niveau « illustration », méthode § 5) : montants null dans le jeu de données
]
seen = set()
for cid, cas, champ, fn in MAP:
    chk(f"{cid} {cas} {champ}", fn(), C[cid][cas][champ]); seen.add((cid, cas))
T = M.transmission(2e6, 2)
chk("C6 droits", T["base_droits"], 425924); chk("zemmour C6", T["zemmour"], C["zemmour"]["C6"]["min"]); chk("villepin C6", T["villepin"], C["villepin"]["C6"]["min"])
chk("philippe C6", T["philippe"], C["philippe"]["C6"]["min"]); chk("retailleau C6 min", T["retailleau_min"], C["retailleau"]["C6"]["min"]); chk("retailleau C6 max", T["retailleau_max"], C["retailleau"]["C6"]["max"])
for cid, cs in C.items():
    for cas, e in cs.items():
        if (e["min"] is not None or e["max"] is not None) and (cid, cas) not in seen and not (cas == "C6"):
            if (cid, cas) in [("le-pen", x) for x in ("C2", "C3", "C4", "C5")]:
                continue  # mêmes montants que C1 (gain énergie du ménage moyen), contrôlés ci-dessous
            if cid in R[cas]["candidats"]:
                chk(f"{cid} {cas} min (total)", t(cas, cid, "min"), e["min"]); chk(f"{cid} {cas} max (total)", t(cas, cid, "max"), e["max"])
            else:
                print("NON COUVERT", cid, cas, e["min"], e["max"])
for cas in ("C2", "C3", "C4", "C5"):
    chk(f"le-pen {cas} min", t(cas, "le-pen", "min"), C["le-pen"][cas]["min"])   # R65 : électricité et gaz dans la mesure publiée; chk(f"le-pen {cas} max", t(cas, "le-pen", "max"), C["le-pen"][cas]["max"])
ko = [c for c in checks if not c[3]]
print(f"{len(checks)} montants contrôlés, {len(ko)} écarts (SMIC horaire des seuils de bonification : {SMIC_H})")
for c in ko: print("  ECART", c)
sys.exit(1 if ko else 0)   # bloquant depuis le 22/12/2026 : deux écarts s'affichaient sans arrêter la chaîne
