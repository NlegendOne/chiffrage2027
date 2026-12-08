# -*- coding: utf-8 -*-
"""Second calcul de contrôle R28 (27/11/2026, nuit), écrit sans voir le premier.

Point de départ : controle/r28/entree/grille_r27.json (grille R27, avant R28).
Consignes : controle/r28/entree/consignes_second_calcul.md (réponses de Nicolas, 23 h 04).
Sources lues : sources/archives/2026-11-27/ (copies archivées), methode.md (§ 2, § 4).

Lancer depuis travail/ :  python3 -I controle/r28/second/second_calcul_r28.py
Sorties : controle/r28/second/second_calcul_r28.json (et contrôles affichés à l'écran).
Le script vérifie que chaque nombre lu dans une source figure bien dans la copie archivée
(texte extrait par pdftotext, ou HTML), sauf les valeurs du graphique 1 de l'Unédic,
lues à l'image (page 3 rendue par pdftoppm), qui sont écrites en dur et signalées.
"""
import copy
import html
import json
import math
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = os.path.abspath(os.path.join(ICI, "..", "..", ".."))
ARCH = os.path.join(TRAVAIL, "sources", "archives", "2026-11-27")
ENTREE = os.path.join(TRAVAIL, "controle", "r28", "entree", "grille_r27.json")
SORTIE = os.path.join(ICI, "second_calcul_r28.json")

A, B = 72.48, 36.24  # méthode § 1 : 2,4 points de PIB ; moitié du chemin
POINT_PIB = 30.2
COUT_POSTE = 59_700  # méthode § 2, règle 9 (Insee, 2025)


def lettre(s):
    if s >= A - 1e-9:
        return "A"
    if s >= B - 1e-9:
        return "B"
    if s >= 0:
        return "C"
    return "D"


def texte_pdf(nom):
    return subprocess.run(["pdftotext", "-layout", os.path.join(ARCH, nom), "-"],
                          capture_output=True, text=True, check=True).stdout


def texte_html(nom):
    t = open(os.path.join(ARCH, nom), encoding="utf-8", errors="replace").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t)


def exige(texte, extrait, quoi):
    norm = lambda s: re.sub(r"\s+", " ", s.replace(" ", " ").replace("\xa0", " "))
    if norm(extrait) not in norm(texte):
        sys.exit(f"ARRÊT : « {extrait} » introuvable dans {quoi}")


# ---------------------------------------------------------------------------
# 1. Philippe, assurance chômage : douze mois au plus avant 50 ans (P-chomage)
# ---------------------------------------------------------------------------
ps = texte_html("publicsenat_unedic_12mois.html")
exige(ps, "une réduction à 12 mois de la durée d’indemnisation (qui est aujourd’hui de 18 mois pour les moins de 53 ans)", "Public Sénat")
exige(ps, "des dépenses réduites de près de 6 milliards pour l’Unédic", "Public Sénat")
exige(ps, "21/05/2024", "Public Sénat")
ECO_UNEDIC_53 = 6.0  # « près de 6 milliards », scénario interne de l'Unédic, mai 2024, moins de 53 ans

un = texte_pdf("unedic_durees_indemnisation_2025-06.pdf")
exige(un, "12 mois indemnisés sur 19 pour les allocataires de 50 à 52 ans", "Unédic, juin 2025")
exige(un, "représentent 37 % des sorties comptabilisées en 2023", "Unédic, juin 2025")
# Graphique 1, p. 3 (lu à l'image, page rendue par pdftoppm à 150 points par pouce) :
# tranche : (part des allocataires sortant de droit en 2023, en %, mois indemnisés, droit potentiel en mois)
G1 = {
    "moins de 20 ans": (4, 6, 15),
    "20 à 29 ans": (37, 9, 17),
    "30 à 39 ans": (25, 11, 18),
    "40 à 49 ans": (18, 11, 18),
    "50 à 52 ans": (5, 12, 19),
    "53 à 56 ans": (5, 15, 24),
    "57 à 59 ans": (4, 17, 28),
    "60 ans et plus": (2, 15, 29),
}
assert sum(v[0] for v in G1.values()) == 100
MOINS_53 = ["moins de 20 ans", "20 à 29 ans", "30 à 39 ans", "40 à 49 ans", "50 à 52 ans"]
MOINS_50 = MOINS_53[:-1]


def part(poids):
    return sum(poids(k) for k in MOINS_50) / sum(poids(k) for k in MOINS_53)


lectures_chomage = {
    "effectifs (part des sortants)": part(lambda k: G1[k][0]),
    "mois indemnisés (part x mois indemnisés)": part(lambda k: G1[k][0] * G1[k][1]),
    "mois de droit au-delà du 12e (part x (droit potentiel - 12))": part(lambda k: G1[k][0] * max(G1[k][2] - 12, 0)),
}
eco_chomage = {k: ECO_UNEDIC_53 * v for k, v in lectures_chomage.items()}
CHOM_FAV = round(max(eco_chomage.values()), 3)   # règle 6 : valeur sourcée la plus favorable
CHOM_DEF = round(min(eco_chomage.values()), 3)   # autre bout publié

# ---------------------------------------------------------------------------
# 3. Mélenchon, classes de 19 au second degré public (D-classes)
# ---------------------------------------------------------------------------
dt = texte_pdf("depp_dt_2026_e08_projections.pdf")
# Tableau 1 (variation 2025-2035, scénario intermédiaire)
for extrait in ["Collège             2 636 789     2 228 368                      -408 421",
                "GT                   1 254 794      1 116 514                    -138 280",
                "Collège             3 359 294      2 845 481                     -513 813",
                "GT                      1 599 060     1 425 593                     -173 467"]:
    exige(dt, extrait, "DEPP, DT 2026-E08, tableau 1")
PUB_COL_2025, PUB_COL_BAISSE_10 = 2_636_789, 408_421
PUB_GT_2025, PUB_GT_BAISSE_10 = 1_254_794, 138_280
NAT_COL_2025, NAT_COL_BAISSE_10 = 3_359_294, 513_813
NAT_GT_2025, NAT_GT_BAISSE_10 = 1_599_060, 173_467
# Baisses annuelles nationales du texte, rentrées 2026 à 2032 (public + privé sous contrat)
for extrait in ["perte de 37 400 élèves\nen 2026, 52 200 en 2027 et 56 800 en 2028",
                "- 64 200 élèves en 2029, puis de l’ordre de - 50 000 élèves en 2030 et 2031 et enfin - 30 000 élèves en\n2032",
                "(respectivement - 4 700 et - 2 300 élèves) avant une baisse plus forte en 2028\n(- 13 300 élèves)",
                "diminution des effectifs de 10 800\nélèves en 2029, puis de 20 800 en 2030, de 24 700 en 2031, de 30 900 en 2032"]:
    exige(dt, extrait, "DEPP, DT 2026-E08, § 2.2")
BAISSES_COL = {2026: 37_400, 2027: 52_200, 2028: 56_800, 2029: 64_200, 2030: 50_000, 2031: 50_000, 2032: 30_000}
BAISSES_GT = {2026: 4_700, 2027: 2_300, 2028: 13_300, 2029: 10_800, 2030: 20_800, 2031: 24_700, 2032: 30_900}

ch4 = texte_pdf("depp_rers2026_ch4_second_degre.pdf")
exige(ch4, "Formations en collège                                                                          2 557 116", "RERS 2026, 4")
exige(ch4, "Segpa                                                                                             79 673", "RERS 2026, 4")
PUB_COL_HORS_SEGPA_2025 = 2_557_116  # sixième à troisième et ULIS en collège, public, rentrée 2025
ch2 = texte_pdf("depp_rers2026_ch2_etablissements.pdf")
exige(ch2, "Lecture : en 2025, il y a 100 994 classes de niveau collège dans le secteur public", "RERS 2026, 2.05")
exige(ch2, "41 206        41 102", "RERS 2026, 2.05")
exige(ch2, "177 152       176 673", "RERS 2026, 2.05")
CL_COL_2025, CL_GT_2025, CL_PUB_2025 = 100_994, 41_102, 176_673
ch9 = texte_pdf("depp_rers2026_ch9_personnels.pdf")
exige(ch9, "353 774                 0,0            343 496", "RERS 2026, 9.01")
ETP_CLASSES_ATTITREES = 343_496
POSTES_DEJA_COMPTES = 10_000  # ligne D-ens

part_pub_col = PUB_COL_BAISSE_10 / NAT_COL_BAISSE_10
part_pub_gt = PUB_GT_BAISSE_10 / NAT_GT_BAISSE_10
baisse_pub_col = part_pub_col * sum(BAISSES_COL.values())
baisse_pub_gt = part_pub_gt * sum(BAISSES_GT.values())
taux_pub_col = baisse_pub_col / PUB_COL_2025
taux_pub_gt = baisse_pub_gt / PUB_GT_2025
el_col_2032 = PUB_COL_HORS_SEGPA_2025 * (1 - taux_pub_col)
el_gt_2032 = PUB_GT_2025 * (1 - taux_pub_gt)
cl_col_19 = math.ceil(el_col_2032 / 19)
cl_gt_19 = math.ceil(el_gt_2032 / 19)
classes_a_creer = (cl_col_19 - CL_COL_2025) + (cl_gt_19 - CL_GT_2025)
ratio_postes = ETP_CLASSES_ATTITREES / CL_PUB_2025
postes = round(classes_a_creer * ratio_postes)
cout_classes = (postes - POSTES_DEJA_COMPTES) * COUT_POSTE / 1e9

# Lectures voisines (cas sans règle, publiées à côté, non retenues)
# a) baisse publique en effectif retranchée en entier aux élèves hors Segpa (au lieu d'un taux)
cl_col_abs = math.ceil((PUB_COL_HORS_SEGPA_2025 - baisse_pub_col) / 19)
cl_a = (cl_col_abs - CL_COL_2025) + (cl_gt_19 - CL_GT_2025)
cout_a = (round(cl_a * ratio_postes) - POSTES_DEJA_COMPTES) * COUT_POSTE / 1e9
# b) taux national (lecture R27, pour mémoire)
taux_nat_col = sum(BAISSES_COL.values()) / NAT_COL_2025
taux_nat_gt = sum(BAISSES_GT.values()) / NAT_GT_2025
cl_b = (math.ceil(PUB_COL_HORS_SEGPA_2025 * (1 - taux_nat_col) / 19) - CL_COL_2025) + \
       (math.ceil(PUB_GT_2025 * (1 - taux_nat_gt) / 19) - CL_GT_2025)
cout_b = (round(cl_b * ratio_postes) - POSTES_DEJA_COMPTES) * COUT_POSTE / 1e9
# c) élèves d'ULIS retirés du collège (49 643)
exige(ch4, "ULIS en collège (2)                                                                               49 643", "RERS 2026, 4")
cl_col_c = math.ceil((PUB_COL_HORS_SEGPA_2025 - 49_643) * (1 - taux_pub_col) / 19)
cl_c = (cl_col_c - CL_COL_2025) + (cl_gt_19 - CL_GT_2025)
cout_c = (round(cl_c * ratio_postes) - POSTES_DEJA_COMPTES) * COUT_POSTE / 1e9

# Premier degré public : vérification qu'aucune classe n'est à créer avec un taux public
exige(dt, "Total                5 315 627    4 508 872                     -806 755", "DEPP, tableau 1")
exige(dt, "Total                   6 149 447     5 216 439                    -933 008", "DEPP, tableau 1")
exige(dt, "ULIS                                           53 422", "DEPP, tableau 4")
BAISSES_1D = {2026: 125_400, 2027: 124_200, 2028: 123_800,
              2029: 34_600 + 79_300, 2030: 18_500 + 92_200, 2031: 4_000 + 90_300, 2032: 3_200 + 97_100}
taux_pub_1d = (806_755 / 933_008) * sum(BAISSES_1D.values()) / 5_315_627
cl_1d_max = math.ceil(5_315_627 * (1 - taux_pub_1d) / 19)  # ULIS et UEEA compris : borne haute
assert cl_1d_max < 252_144, "premier degré : des classes seraient à créer"

# ---------------------------------------------------------------------------
# 4. Lisnard, peines planchers : source primaire
# ---------------------------------------------------------------------------
li = texte_html("lisnard_nouvelle_energie_securite.html")
exige(li, "peines planchers pour les récidivistes", "Nouvelle Énergie, page « Sécurité »")

# ---------------------------------------------------------------------------
# Moteur de solde et de variantes (reproduit d'abord la grille R27)
# ---------------------------------------------------------------------------
g27 = json.load(open(ENTREE, encoding="utf-8"))


def val(x, cle="retenu"):
    v = x.get(cle)
    return 0.0 if v is None else v


def somme(comps, f, fragiles):
    return sum(f(x) for x in comps if fragiles or not x["fragile"])


def solde(comps, fragiles=False):
    return somme(comps, lambda x: val(x), fragiles)


def strict(comps, fragiles=False):
    return solde(comps, fragiles) - somme(comps, lambda x: x.get("strict_sortie", 0.0), fragiles)


def avec(comps, regle):
    """regle(x) -> nouvelle valeur ou None (inchangée)."""
    out = []
    for x in comps:
        y = dict(x)
        r = regle(x)
        if r is not None:
            y["retenu"] = r
        out.append(y)
    return out


R_FLOUES = lambda x: (x.get("si_floues_creditees", None) if "si_floues_creditees" in x
                      else (val(x, "favorable") if x["categorie"] == "non vérifiable floue" else None))
R_TOTAUX = lambda x: val(x, "favorable") if x["categorie"] == "non rattaché" else None
R_MILIEU = lambda x: val(x, "milieu") if x["categorie"] == "confrontée" else None
R_MAX = lambda x: x.get("ecart_max_applique") if x["categorie"] == "confrontée" and "ecart_max_applique" in x else None
R_AUTEUR = lambda x: val(x, "defavorable") if x["categorie"] == "chiffrage de l'auteur" else None


def specifiques(cid):
    if cid == "philippe":
        return {
            "Retraites à 30 Md€ (année pleine, après 2032)": lambda x: 30.0 if x["id"] == "A1" else None,
            "150 Md€ lus comme un cumul sur cinq ans : rien ne reste hors croissance, retraites, postes et chômage (0)":
                lambda x: 0.0 if x["id"] == "P-total" else None,
        }
    if cid == "melenchon":
        return {
            "Taxe Zucman comptée sans être classée fragile": "zucman",
            "Rénovations financées hors budget par le pôle public bancaire (0)": lambda x: 0.0 if x["id"] == "M-renov" else None,
            "Point d'indice gelé jusqu'en 2032 en l'absence de mesure (27,2)": lambda x: val(x, "defavorable") if x["id"] == "M-indexation" else None,
        }
    return {}


def variantes(cid, comps):
    base, base_f = solde(comps), solde(comps, True)
    res = []

    def ajoute(nom, s, sf):
        res.append({"variante": nom, "solde": round(s, 2), "lettre": lettre(s),
                    "solde_avec_fragiles": round(sf, 2), "lettre_avec_fragiles": lettre(sf),
                    "change_la_lettre": lettre(s) != lettre(base),
                    "change_la_lettre_avec_fragiles": lettre(sf) != lettre(base_f)})

    for nom, regles in [("floues créditées au montant du candidat", [R_FLOUES]),
                        ("totaux non détaillés crédités", [R_TOTAUX]),
                        ("solde strict", None),
                        ("floues et totaux non détaillés crédités", [R_FLOUES, R_TOTAUX]),
                        ("écarts confrontés au milieu", [R_MILIEU]),
                        ("écarts confrontés au maximum", [R_MAX]),
                        ("chiffrages de l'auteur à l'autre bout", [R_AUTEUR])]:
        if regles is None:
            ajoute("solde strict : économies et recettes créditées au seul chiffre du candidat retirées",
                   strict(comps), strict(comps, True))
            continue
        c = comps
        for r in regles:
            c = avec(c, r)
        ajoute(nom, solde(c), solde(c, True))
    for nom, r in specifiques(cid).items():
        if r == "zucman":
            c = [dict(x, fragile=False) if x["id"] == "R-zucman" else x for x in comps]
        else:
            c = avec(comps, r)
        ajoute(nom, solde(c), solde(c, True))
    return res


# Contrôle du moteur sur la grille R27 (Philippe et Mélenchon)
for cid in ("philippe", "melenchon"):
    c = g27["candidats"][cid]
    assert abs(solde(c["composantes"]) - c["solde_2032"]) < 0.006, cid
    assert abs(solde(c["composantes"], True) - c["solde_avec_fragiles"]) < 0.006, cid
    ref = {v["solde"] for v in c["variantes"]}
    for v in variantes(cid, c["composantes"]):
        if not v["variante"].startswith("150 Md€"):
            assert any(abs(v["solde"] - r) < 0.006 for r in ref), (cid, v)
for cid, c in g27["candidats"].items():
    if "composantes" in c:
        assert abs(solde(c["composantes"]) - c["solde_2032"]) < 0.006, cid

# ---------------------------------------------------------------------------
# Application des réponses du 27/11/2026, 23 h 04
# ---------------------------------------------------------------------------
g = copy.deepcopy(g27)
P = g["candidats"]["philippe"]["composantes"]
M = g["candidats"]["melenchon"]["composantes"]
L = g["candidats"]["lisnard"]["composantes"]
idx = lambda comps, i: next(x for x in comps if x["id"] == i)

# 1. P-chomage (nouvelle ligne)
p_chom = {
    "id": "P-chomage",
    "libelle": "Assurance chômage : douze mois d'indemnisation au plus avant 50 ans",
    "source": "Public Sénat, 21/05/2024 (scénario interne de l'Unédic, rapporté aussi par Le Monde et l'AFP) ; Unédic, « Le point sur les durées d'indemnisation et la consommation des droits », juin 2025, graphique 1",
    "nature": "économie",
    "montant_candidat": None,
    "categorie": "chiffrage de l'auteur",
    "retenu": CHOM_FAV, "favorable": CHOM_FAV, "defavorable": CHOM_DEF, "milieu": CHOM_FAV,
    "fragile": False, "annonce_2032": 0.0,
    "traitement": (
        "mesure précise non chiffrée par le candidat ; scénario de l'Unédic de mai 2024 : durée ramenée de 18 à 12 mois "
        "pour les moins de 53 ans, « près de 6 milliards » de dépenses en moins ; ramené aux moins de 50 ans par la part "
        "des 50 à 52 ans parmi les allocataires de moins de 53 ans sortant de droit en 2023 (Unédic, juin 2025, graphique 1 : "
        "4 + 37 + 25 + 18 = 84 %% sur 89 %%) : 6 x 84 / 89 = %.3f (calcul de l'auteur) ; autre bout %.3f, pondération par les "
        "mois de droit potentiel au-delà du douzième (455 sur 490) ; pondération par les mois indemnisés : %.3f (830 sur 890) ; "
        "R28 (réponses du 27/11/2026, 23 h 04)") % (
        eco_chomage["effectifs (part des sortants)"],
        eco_chomage["mois de droit au-delà du 12e (part x (droit potentiel - 12))"],
        eco_chomage["mois indemnisés (part x mois indemnisés)"]),
}
P.insert([x["id"] for x in P].index("P-postes") + 1, p_chom)

# 2. P-postes : plus d'autre bout
pp = idx(P, "P-postes")
pp["defavorable"] = pp["retenu"]
pp["traitement"] += " ; R28 : autre bout 12,1 retiré, comme les autres lignes de postes chiffrées par l'auteur"

# 1 (suite). P-total : retirer le chômage compté à part
pt = idx(P, "P-total")
pt_fav_r27 = pt["favorable"]
pt["favorable"] = round(150.0 - 37.5 - idx(P, "A1")["retenu"] - pp["retenu"] - p_chom["retenu"], 3)
pt["traitement"] += " ; R28 : chômage (%.3f) compté à part, retiré comme les retraites et les postes : %.3f à l'autre bout" % (
    p_chom["retenu"], pt["favorable"])

# 3. D-classes
dc = idx(M, "D-classes")
dc_r27 = dc["retenu"]
dc["retenu"] = dc["favorable"] = dc["defavorable"] = dc["milieu"] = -round(cout_classes, 3)
dc["traitement"] = (
    "second degré public : part du public dans la baisse 2025-2035 (DEPP, DT 2026-E08, tableau 1 : collège %.4f, "
    "formations GT %.4f) appliquée aux baisses annuelles nationales 2026-2032 du texte (collège %d, GT %d) ; "
    "taux public : collège %.4f %%, GT %.4f %% ; collège public hors Segpa (ULIS comprises) %d -> %d classes de 19 "
    "pour %d ; GT %d -> %d pour %d ; %d classes x %.4f poste par classe = %d postes, moins 10 000 déjà comptés : "
    "%d x 59 700 € = %.3f (calcul de l'auteur) ; premier degré public : aucune classe à créer ; R28") % (
    part_pub_col, part_pub_gt, sum(BAISSES_COL.values()), sum(BAISSES_GT.values()),
    100 * taux_pub_col, 100 * taux_pub_gt, PUB_COL_HORS_SEGPA_2025, cl_col_19, CL_COL_2025,
    PUB_GT_2025, cl_gt_19, CL_GT_2025, classes_a_creer, ratio_postes, postes, postes - POSTES_DEJA_COMPTES, cout_classes)

# 4. L-planchers : source primaire
lp = idx(L, "L-planchers")
lp["source"] = "Nouvelle Énergie, programme, page « Sécurité », section 4 (copie du 27/11/2026, aucune date de mise à jour affichée)"
lp["traitement"] += " ; R28 : source primaire trouvée, montant inchangé"


# ---------------------------------------------------------------------------
# Résultats
# ---------------------------------------------------------------------------
def resultat(cid, ids):
    c = g["candidats"][cid]
    comps = c["composantes"]
    s, sf, st = solde(comps), solde(comps, True), strict(comps)
    vs = variantes(cid, comps)
    return {
        "lignes_modifiees": [{k: idx(comps, i)[k] for k in ("id", "libelle", "categorie", "retenu", "favorable", "defavorable", "traitement")} for i in ids],
        "solde_2032": round(s, 2), "solde_2032_points": round(s / POINT_PIB, 2),
        "solde_avec_fragiles": round(sf, 2), "solde_avec_fragiles_points": round(sf / POINT_PIB, 2),
        "solde_strict": round(st, 2),
        "lettre": lettre(s), "lettre_avec_fragiles": lettre(sf),
        "r27": {"solde_2032": g27["candidats"][cid]["solde_2032"], "solde_avec_fragiles": g27["candidats"][cid]["solde_avec_fragiles"],
                "lettre": g27["candidats"][cid]["ca_tient"], "lettre_avec_fragiles": g27["candidats"][cid]["ca_tient_avec_fragiles"]},
        "il_dit_vrai": {k: c["il_dit_vrai"].get(k) for k in ("lignes_confrontees", "lettre", "mention", "taux")},
        "variantes": vs,
        "variantes_qui_changent_la_lettre": [v["variante"] for v in vs if v["change_la_lettre"] or v["change_la_lettre_avec_fragiles"]],
    }


out = {
    "meta": {
        "date": "2026-11-27",
        "objet": "second calcul de contrôle R28, écrit sans voir le premier",
        "point_de_depart": "controle/r28/entree/grille_r27.json",
        "regles": "solde 2032 = somme des retenus non fragiles ; avec fragiles = toutes ; strict = solde moins strict_sortie ; A >= 72,48 ; B >= 36,24 ; C >= 0 ; D < 0",
    },
    "philippe": resultat("philippe", ["P-chomage", "P-postes", "P-total"]),
    "melenchon": resultat("melenchon", ["D-classes"]),
    "lisnard": resultat("lisnard", ["L-planchers"]),
    "calculs": {
        "P-chomage": {
            "economie_unedic_moins_53_ans": ECO_UNEDIC_53,
            "graphique_1_unedic": {k: {"part_sortants_pct": v[0], "mois_indemnises": v[1], "droit_potentiel_mois": v[2]} for k, v in G1.items()},
            "parts_moins_50_dans_moins_53": {k: round(v, 5) for k, v in lectures_chomage.items()},
            "economies": {k: round(v, 3) for k, v in eco_chomage.items()},
            "retenu": CHOM_FAV, "autre_bout": CHOM_DEF,
        },
        "P-total": {"favorable_r27": pt_fav_r27, "favorable_r28": pt["favorable"], "retrait": round(pt_fav_r27 - pt["favorable"], 3),
                    "favorable_si_carence_aussi_retiree": round(pt["favorable"] - idx(P, "P-carence")["retenu"], 3)},
        "D-classes": {
            "part_public_baisse_college_2025_2035": round(part_pub_col, 5),
            "part_public_baisse_gt_2025_2035": round(part_pub_gt, 5),
            "baisses_nationales_college_2026_2032": BAISSES_COL, "baisses_nationales_gt_2026_2032": BAISSES_GT,
            "baisse_publique_college": round(baisse_pub_col), "baisse_publique_gt": round(baisse_pub_gt),
            "taux_public_college": round(taux_pub_col, 6), "taux_public_gt": round(taux_pub_gt, 6),
            "eleves_college_public_hors_segpa_2032": round(el_col_2032), "eleves_gt_public_2032": round(el_gt_2032),
            "classes_college_19": cl_col_19, "classes_gt_19": cl_gt_19,
            "classes_a_creer": classes_a_creer, "postes_par_classe": round(ratio_postes, 5), "postes": postes,
            "postes_nets": postes - POSTES_DEJA_COMPTES, "cout_md": round(cout_classes, 3), "r27_md": dc_r27,
            "lecture_a_baisse_en_effectif_retranchee_hors_segpa": {"classes": cl_a, "cout_md": round(cout_a, 3)},
            "lecture_b_taux_national_pour_memoire": {"classes": cl_b, "cout_md": round(cout_b, 3)},
            "lecture_c_ulis_hors_classes": {"classes": cl_c, "cout_md": round(cout_c, 3)},
            "premier_degre_public_classes_19_max": cl_1d_max, "premier_degre_classes_2025": 252_144,
        },
    },
    "autres_candidats_inchanges": {cid: {"solde_2032": c["solde_2032"], "lettre": c["ca_tient"]}
                                   for cid, c in g27["candidats"].items()
                                   if "composantes" in c and cid not in ("philippe", "melenchon")},
}
with open(SORTIE, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

for cid in ("philippe", "melenchon", "lisnard"):
    r = out[cid]
    print(f"{cid}: solde {r['solde_2032']} ({r['lettre']}), avec fragiles {r['solde_avec_fragiles']} ({r['lettre_avec_fragiles']}), "
          f"strict {r['solde_strict']} ; R27 {r['r27']['solde_2032']} ({r['r27']['lettre']}) ; variantes qui changent la lettre : {r['variantes_qui_changent_la_lettre']}")
print(json.dumps(out["calculs"], ensure_ascii=False, indent=1))
