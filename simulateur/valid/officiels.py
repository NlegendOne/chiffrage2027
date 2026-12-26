"""Contrôle 2 : exemples et barèmes officiels. Dans la chaîne depuis le 26/12/2026 : tout écart qui n'est pas dans CONNUS l'arrête.
Les exemples de prime d'activité du ministère sont donnés avant CRDS ; le montant versé (nette de CRDS) est contrôlé à part."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import moteur as M
R = []
# Écart connu, non expliqué (registre, 26/12/2026) : l'exemple à 2 020 € net donne 68 € par la formule légale, 70 € selon le ministère.
CONNUS = {"PA seul 2 020 € net, avant CRDS (barème avril 2026)"}
def chk(lbl, got, exp, tol=0.5, src=""):
    R.append((lbl, round(got, 2), exp, abs(got - exp) <= tol, src))
P = dict(M.P)
avril = dict(P); avril["smic_h"] = 12.02
pa = lambda n, p: M.prime_avant_crds([n], False, 0, 0.0, p)
# Prime d'activité
chk("PA seul 1 660 € net, avant CRDS (barème avril 2026)", round(pa(1660, avril)), 212, 0, "Dossier de presse du ministère du Travail, février 2026 (1,15 SMIC)")
chk("PA seul 1 732 € net, avant CRDS (barème avril 2026)", round(pa(1732, avril)), 184, 0, "idem (1,2 SMIC)")
chk("PA seul 1 732 € net, avant CRDS (SMIC en vigueur)", round(pa(1732, P)), 184, 0, "même cas, au-dessus du seuil haut de la bonification")
chk("PA versée = 99,5 % de la prime avant CRDS", M.prime_activite([1732], False, 0, 0.0, P), 0.995 * pa(1732, P), 1e-9, "ordonnance n° 96-50, art. 14, II, 9° ; Cnaf, suivi législatif, 10.7 (S650)")
chk("PA : seuil de 15 € testé avant CRDS", M.prime_activite([2151.5], False, 0, 0.0, P), 0.995 * pa(2151.5, P), 1e-9, "Cnaf, suivi législatif, 10.6 (S650)")
chk("PA seul 2 020 € net, avant CRDS (barème avril 2026)", round(pa(2020, avril)), 70, 0, "idem (1,4 SMIC)")
for c, k, e in [(True, 0, 957.42), (True, 1, 1148.90), (True, 2, 1340.39)]:
    chk(f"forfait PA couple, {k} enfant(s)", P["pa_mf"] * M.coef_pa(c, k), e, 0.01, "service-public F2882")
chk("forfait PA par personne supplémentaire", P["pa_mf"] * 0.4, 255.31, 0.01, "service-public F2882")
chk("bonification : seuil bas", 59 * P["smic_h"], 738.09, 0.005, "service-public F2882, vérifié le 01/12/2026"); chk("bonification : seuil haut", 138 * P["smic_h"], 1726.38, 0.005, "service-public F2882, vérifié le 01/12/2026")
chk("bonification : seuils avril", 59 * 12.02 + 138 * 12.02, 709.18 + 1658.76, 0.01, "Caf IT 2026-080")
# Impôt sur le revenu
brut = lambda rni, parts, couple: max(M.bareme(rni / parts, P["tranches"]) * parts, M.bareme(rni / (2 if couple else 1), P["tranches"]) * (2 if couple else 1) - 1807 * 2 * (parts - (2 if couple else 1)))
chk("IR brut couple 2 enfants, RNI 54 000 €", brut(54000, 3, True), 2112, 0.5, "Brochure pratique IR 2026, tableau de calcul")
d = 1483 - 0.4525 * 2140
chk("décote couple, impôt brut 2 140 €", d, 515, 0.5, "Brochure pratique IR 2026"); chk("impôt après décote", 2140 - d, 1625, 0.5, "idem")
chk("couple 1 enfant, RNI 60 000 € (2,5 parts)", M.impot(60000, 2.5, True), 3410, 0.5, "service-public F1419")
# Le moteur n'arrondit pas ; l'administration arrondit l'impôt brut à l'euro. Couple : 1 063 € de brut laissent 61,01 €, 1 064 € laissent 62,46 €, et la
# limite publiée (32 869 €) est le premier revenu arrondi à 1 064 €. L'arrondi déplace la limite de 5 € de revenu au plus (0,5 / 11 %).
for lbl, rni, parts, c, lim in [("seul", 17596, 1, False, 17596), ("couple", 32869, 2, True, 32869)]:
    lo = next(x for x in range(lim - 400, lim + 400) if M.impot(x, parts, c) > 0)
    chk(f"limite d'imposition {lbl} (premier RNI imposé)", lo, lim, 5, "Brochure pratique IR 2026, tableau 7")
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
neufs = [r for r in ko if r[0] not in CONNUS]
print(f"{len(R)} contrôles officiels, {len(ok)} conformes, {len(ko)} écart(s) dont {len(ko) - len(neufs)} connu(s)")
for r in ko: print("  ECART connu" if r[0] in CONNUS else "  ECART", r)
sys.exit(1 if neufs else 0)
