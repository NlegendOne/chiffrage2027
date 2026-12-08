"""Contrôle 2 : exemples et barèmes officiels."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import moteur as M
R = []
def chk(lbl, got, exp, tol=0.5, src=""):
    R.append((lbl, round(got, 2), exp, abs(got - exp) <= tol, src))
P = dict(M.P)
avril = dict(P); avril["smic_h"] = 12.02
pa = lambda n, p: M.prime_activite([n], False, 0, 0.0, p)
# Prime d'activité
chk("PA seul 1 660 € net (barème avril 2026)", round(pa(1660, avril)), 212, 0, "Dossier de presse du ministère du Travail, février 2026 (1,15 SMIC)")
chk("PA seul 1 732 € net (barème avril 2026)", round(pa(1732, avril)), 184, 0, "idem (1,2 SMIC)")
chk("PA seul 1 732 € net (barème depuis juin 2026)", round(pa(1732, P)), 184, 0, "même cas, seuils 726,29 et 1 698,78 €")
chk("PA seul 2 020 € net (barème avril 2026)", round(pa(2020, avril)), 70, 0, "idem (1,4 SMIC)")
for c, k, e in [(True, 0, 957.42), (True, 1, 1148.90), (True, 2, 1340.39)]:
    chk(f"forfait PA couple, {k} enfant(s)", P["pa_mf"] * M.coef_pa(c, k), e, 0.01, "service-public F2882")
chk("forfait PA par personne supplémentaire", P["pa_mf"] * 0.4, 255.31, 0.01, "service-public F2882")
chk("bonification : seuil bas", 59 * P["smic_h"], 726.29, 0.005, "service-public F2882"); chk("bonification : seuil haut", 138 * P["smic_h"], 1698.78, 0.005, "service-public F2882")
chk("bonification : seuils avril", 59 * 12.02 + 138 * 12.02, 709.18 + 1658.76, 0.01, "Caf IT 2026-080")
# Impôt sur le revenu
brut = lambda rni, parts, couple: max(M.bareme(rni / parts, P["tranches"]) * parts, M.bareme(rni / (2 if couple else 1), P["tranches"]) * (2 if couple else 1) - 1807 * 2 * (parts - (2 if couple else 1)))
chk("IR brut couple 2 enfants, RNI 54 000 €", brut(54000, 3, True), 2112, 0.5, "Brochure pratique IR 2026, tableau de calcul")
d = 1483 - 0.4525 * 2140
chk("décote couple, impôt brut 2 140 €", d, 515, 0.5, "Brochure pratique IR 2026"); chk("impôt après décote", 2140 - d, 1625, 0.5, "idem")
chk("couple 1 enfant, RNI 60 000 € (2,5 parts)", M.impot(60000, 2.5, True), 3410, 0.5, "service-public F1419")
for lbl, rni, parts, c, lim in [("seul", 17596, 1, False, 17596), ("couple", 32869, 2, True, 32869)]:
    lo = next(x for x in range(lim - 400, lim + 400) if M.impot(x, parts, c) > 0)
    chk(f"limite d'imposition {lbl} (premier RNI imposé)", lo, lim, 2, "Brochure pratique IR 2026, tableau 7")
# CSG des retraités : seuils par nombre de parts
tab = {1: (13048, 17057, 26472), 1.5: (16532, 21612, 33538), 2: (20016, 26167, 40604), 2.5: (23500, 30722, 47670), 3: (26984, 35277, 54736)}
for parts, seuils in tab.items():
    for i, s in enumerate(seuils):
        ok = M.taux_pension(s, parts) == P["csg_pens_taux"][i] and M.taux_pension(s + 1, parts) == P["csg_pens_taux"][i + 1]
        chk(f"CSG retraités {parts} part(s), seuil {s} €", 1 if ok else 0, 1, 0, "service-public A15466")
# Droits de donation
chk("donation cumulée 150 000 + 100 000 € (abattement épuisé)", M.dmtg(150000) - M.dmtg(50000), 20000, 0.5, "impots.gouv.fr, calcul et paiement des droits")
chk("tranche 5 % (8 071 €)", 8071 * 0.05, 404, 0.5, "idem"); chk("donation de 100 000 € taxable", M.dmtg(100000), 18194, 0.5, "barème CGI art. 777")
# Allocations familiales
# montants de tranche, hors bande du complément dégressif (largeur 12 x montant de la tranche)
for k, rni, e in [(2, 79980, 152.25), (2, 85000, 76.13), (2, 106604, 76.13), (2, 110000, 38.06), (3, 86644, 347.32), (3, 95000, 173.66), (3, 113268, 173.66), (3, 120000, 86.83)]:
    chk(f"AF {k} enfants, ressources {rni} €", M.alloc_fam(k, rni), e, 0.001, "caf.fr, barème au 1er avril 2026")
# complément dégressif : exemple officiel, 3 enfants, 87 000 € de ressources (plafond 86 644 €) : (86 644 + 12 x 347,32 - 87 000) / 12 = 317,65 €
chk("AF 3 enfants, 87 000 € : montant avec complément dégressif", M.alloc_fam(3, 87000), 317.65, 0.01, "service-public via justice.fr (S192), exemple du complément dégressif")
chk("AF 2 enfants, 79 981 € : continuité au plafond", M.alloc_fam(2, 79981), 152.18, 0.01, "formule du complément dégressif (S192)")
# SMIC brut -> net
chk("SMIC brut 1 897,35 € -> net", M.sal_net_de_brut(1897.35, False)[0], 1501.94, 0.01, "service-public A17008, décret n° 2026-1082")
ok = [r for r in R if r[3]]; ko = [r for r in R if not r[3]]
print(f"{len(R)} contrôles officiels, {len(ok)} conformes, {len(ko)} écarts")
for r in ko: print("  ECART", r)
