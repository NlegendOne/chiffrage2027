"""Contrôle 4 : effet nul quand une mesure ne s'applique pas ; impôt croissant avec le revenu ; discontinuités aux seuils documentés."""
import sys, json, collections
import os; _SIM = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, _SIM); sys.path.insert(0, os.path.join(_SIM, "valid"))
import moteur as M
from grille import situations
S = situations()
nul_ko, nul_n = [], 0
for s in S:
    r = M.simulate(s); m = r["mesures"]; sal = s["situation"].startswith("salarie"); ret = s["situation"] == "retraite"
    revs = [x for x in (s["revenu1"], s["revenu2"] if s["couple"] else 0) if x > 0]
    conds = [
        ("melenchon.smic", not sal or min(revs) >= 1700), ("ruffin.smic", not sal or min(revs) >= 1600), ("glucksmann.smic", not sal or min(revs) >= 1700),
        ("melenchon.pensions10", not ret), ("zemmour.csg", ret), ("retailleau.revenu_familial", s["enfants"] == 0),
        ("philippe.ir_jeunes_parents", not s["moins3"]), ("lisnard.salaire", not sal), ("polony.salaire", not sal),
        ("melenchon.af10", s["enfants"] < 2), ("attal.af", s["enfants"] < 2), ("attal.pensions", not ret),
        ("melenchon.cantine", s["enfants"] - (1 if s["moins3"] else 0) == 0), ("zemmour.carburants", s["litres"] == 0),
        ("le-pen.tva_carburants", s["litres"] == 0), ("le-pen.tva_elec_gaz", s["facture"] == 0),
        ("le-pen.part_entiere", s["enfants"] < 2),
        ("dupont-aignan.smic", not sal or min(revs) >= 1600), ("dupont-aignan.carburants", s["litres"] == 0), ("dupont-aignan.energie", s["facture"] == 0), ("melenchon.carburant", s["litres"] == 0), ("dupont-aignan.qf_af", s["enfants"] == 0),
        ("le-pen.ir_moins30", ret or not any(y and r > 0 for y, r in zip((s.get("moins30_1"), s.get("moins30_2") and s["couple"]), (s["revenu1"], s["revenu2"] if s["couple"] else 0))))]
    for key, applies_not in conds:
        if applies_not:
            nul_n += 1
            cid, k = key.split(".")
            if abs(m[cid][k]["min"]) > 1e-9 or abs(m[cid][k]["max"]) > 1e-9: nul_ko.append((key, s))
print(f"Effet nul : {nul_n} cas où la mesure ne s'applique pas, {len(nul_ko)} effets non nuls")
# Impôt croissant et discontinuités : balayage fin du revenu pour 36 configurations de foyer
STEP = {"salarie_non_cadre": 1.0, "salarie_cadre": 1.0, "retraite": 1.0, "independant": 20.0}
RANGE = {"salarie_non_cadre": (1501.94, 6000), "salarie_cadre": (1501.94, 6000), "retraite": (800, 4000), "independant": (15000, 150000)}
ir_ko, sauts = [], collections.defaultdict(list)
nconf = npts = 0
for sit in STEP:
    for couple, enf in [(False, 0), (True, 0), (True, 1), (True, 2), (True, 3)]:
        for r2 in ([0] if not couple else [0, RANGE[sit][0] * 1.5]):
            for age in ([False, True] if sit == "retraite" else [False]):
                nconf += 1
                lo, hi = RANGE[sit]; x = lo; prev = None
                while x <= hi:
                    f = M.normalise(dict(situation=sit, couple=couple, enfants=enf, revenu1=x, revenu2=r2, age65=age))
                    b = M.foyer(f); npts += 1
                    if prev:
                        px, pb = prev
                        if b["ir"] < pb["ir"] - 1e-6:
                            ir_ko.append((sit, couple, enf, r2, age, round(px, 2), round(pb["ir"], 2), round(b["ir"], 2)))
                        drop = b["dispo"] - pb["dispo"]
                        if drop < -0.5:
                            if pb["pa"] > 0 and b["pa"] == 0: cause = "prime d'activité : montant mensuel sous le minimum de 15 €"
                            elif b["af"] < pb["af"]: cause = "allocations familiales : bande du complément dégressif (chaque euro de ressources en plus retire environ un euro d'allocation)"
                            elif pb["ir"] == 0 and b["ir"] >= 61: cause = "impôt : seuil de mise en recouvrement de 61 €"
                            elif sit == "retraite" and (b["net"] - pb["net"]) < 0: cause = "CSG des retraités : changement de taux au seuil de RFR"
                            elif sit == "retraite": cause = "abattement des 65 ans et plus : seuil de revenu"
                            elif sit == "independant": cause = "indépendants : cotisation d'indemnités journalières dès 40 % du PASS"
                            else: cause = "salariés : CET au-delà du PSS"
                            sauts[cause].append((sit, couple, enf, r2, age, round(px, 2), round(drop, 2)))
                    prev = (x, b); x += STEP[sit]
print(f"Balayage : {nconf} configurations de foyer, {npts} points")
print(f"Impôt décroissant quand le revenu augmente : {len(ir_ko)} cas")
for c in collections.Counter(("retraite" if k[0] == "retraite" else k[0]) for k in ir_ko).items(): print("   ", c)
print("Discontinuités (baisse du revenu disponible de plus de 0,50 € quand le revenu augmente) :")
for cause, lst in sauts.items():
    print(f"  - {cause} : {len(lst)} sauts ; exemples {lst[:2]} ; baisse max {min(l[-1] for l in lst)} €")
json.dump({"ir_ko": ir_ko[:50], "sauts": {k: v[:20] for k, v in sauts.items()}}, open("/tmp/coherence.json", "w"))
# v5.2 : bornes des mesures RN du 06/10/2026
b_ko = []
for s in S:
    r = M.simulate(s); m = r["mesures"]["le-pen"]; ir0 = r["base"]["ir"]
    plaf = 1807 + 1e-6 if s["situation"] != "retraite" else float("inf")  # retraités : la demi-part relève aussi le seuil de CSG
    if not (-1e-9 <= m["part_entiere"]["min"] <= m["part_entiere"]["max"] <= plaf): b_ko.append(("part_entiere", s))
    if not (-1e-9 <= m["ir_moins30"]["min"] <= m["ir_moins30"]["max"] <= ir0 + 1e-6): b_ko.append(("ir_moins30", s))
print(f"Bornes RN (part pleine entre 0 et 1 807 € hors retraités, positive pour les retraités car le seuil de CSG suit les parts ; exonération des moins de 30 ans entre 0 et l'impôt initial) : {len(S)} situations, {len(b_ko)} anomalies")
