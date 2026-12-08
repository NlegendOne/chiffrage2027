# -*- coding: utf-8 -*-
"""Second calcul de contrôle R27 (arbitrages de Nicolas du 27/11/2026, 22 h 04), écrit sans voir le premier.

Lectures : controle/r27/entree/ (grille R26, consignes), methode.md, controle/r23/second_calcul_annonce.md,
controle/r26/second/ (script précédent), sources/archives/2026-11-27/ (copies). Rien d'autre.

Lancer :  python3 -I second_calcul_r27.py
Sorties (dans le dossier du script) : second_calcul_r27.json, detail_r27.json, verification_avant_r27.txt.
"""
import copy
import json
import math
import os
import warnings

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = os.path.abspath(os.path.join(ICI, "..", "..", ".."))
GRILLE = os.path.join(TRAVAIL, "controle", "r27", "entree", "grille_r26.json")
ARCH = os.path.join(TRAVAIL, "sources", "archives", "2026-11-27")

A, B = 72.48, 36.24  # seuils « Ça tient » (methode.md § 1)


def r3(x):
    return None if x is None else round(x + 0.0, 3)


def lettre(s):
    return "A" if s >= A else "B" if s >= B else "C" if s >= 0 else "D"


def lettre_idv(t):
    return "A" if t < 0.10 else "B" if t < 0.25 else "C" if t < 0.50 else "D"


def v(x):
    return 0.0 if x is None else x


# ---------------------------------------------------------------------------
# 1. Valeurs de référence
# ---------------------------------------------------------------------------
def division_insee():
    """Rémunération des salariés des APU (7.301, D1) / emploi intérieur EQTP des APU (1.109, S13)."""
    import openpyxl
    warnings.filterwarnings("ignore")
    out = {}
    for f, code in (("T_7301_fr.xlsx", "D1"), ("T_1109_fr.xlsx", "S13")):
        wb = openpyxl.load_workbook(os.path.join(ARCH, f), data_only=True, read_only=True)
        ws = wb.worksheets[1]
        rows = list(ws.iter_rows(values_only=True))
        hdr = rows[3]
        for row in rows:
            if row and row[0] == code:
                out[code] = {str(hdr[j]): row[j] for j in range(2, len(row)) if hdr[j] is not None}
                out[code + "_libelle"] = row[1]
                break
    res = {}
    for an in ("2024", "2025"):
        rem = out["D1"][an]          # Md€
        eqtp = out["S13"][an]        # milliers d'EQTP
        res[an] = {"remuneration_md": rem, "eqtp_milliers": eqtp,
                   "cout_par_eqtp": rem * 1e9 / (eqtp * 1e3)}
    return res


INSEE = division_insee()
COUT_POSTE = 59700.0                 # arbitrage 1 (methode.md § 2, règle 9, année 2025)
COUT_POSTE_R26 = 58700.0
assert abs(INSEE["2025"]["remuneration_md"] - 370.012) < 1e-6 and abs(INSEE["2025"]["eqtp_milliers"] - 6201.1) < 1e-6
assert round(INSEE["2025"]["cout_par_eqtp"], -2) == COUT_POSTE, INSEE
assert round(INSEE["2024"]["cout_par_eqtp"], -2) == COUT_POSTE_R26, INSEE
COUT_JOUR = 129.33                   # arbitrage 2 (règle 13), inchangé


def postes(n, c=COUT_POSTE):
    return n * c / 1e9


def detention(jours_par_an_x_places, c=COUT_JOUR):
    return jours_par_an_x_places * 365 * c / 1e9


# --- Arbitrage 4 : effectifs du premier degré public projetés à la rentrée 2032 (DEPP) ---------------
# DEPP, document de travail n° 2026-E08, tableau 1 (constat 2025, public et public + privé, hors ULIS
# dans les lignes préélémentaire et élémentaire) et variations annuelles des pages 13 à 15
# (public + privé sous contrat, scénario intermédiaire).
PRE_PP_2025, ELEM_PP_2025 = 2228703, 3862089
PRE_PUB_2025, ELEM_PUB_2025 = 1943611, 3316991
TOTAL_PUB_2025_AVEC_ULIS = 5315627
VAR_PRE = {2026: -57300, 2027: -(218200 - 57300 - 80000), 2028: -80000, 2029: -34600,
           2030: -18500, 2031: -4000, 2032: -3200}
VAR_ELEM = {2026: -68500, "2027-2028": -(157000 - 68500), 2029: -79300, 2030: -92200,
            2031: -90300, 2032: -97100}
assert sum(VAR_PRE[a] for a in (2026, 2027, 2028)) == -218200
PRE_PP_2032 = PRE_PP_2025 + sum(VAR_PRE.values())
ELEM_PP_2032 = ELEM_PP_2025 + sum(VAR_ELEM.values())
# contrôle de cohérence avec le tableau 1 (2035) : préélémentaire 2033 à 2035 : -2 300, +2 300, +6 700
assert abs((PRE_PP_2032 - 2300 + 2300 + 6700) - 1956860) < 100
PRE_PP_2035, ELEM_PP_2035, PRE_PUB_2035, ELEM_PUB_2035 = 1956860, 3204115, 1706069, 2750705   # tableau 1
# même méthode qu'au second degré : interpolation du public sur la trajectoire public + privé
PRE_PUB_2032 = PRE_PUB_2025 + (PRE_PUB_2035 - PRE_PUB_2025) * (PRE_PP_2032 - PRE_PP_2025) / (PRE_PP_2035 - PRE_PP_2025)
ELEM_PUB_2032 = ELEM_PUB_2025 + (ELEM_PUB_2035 - ELEM_PUB_2025) * (ELEM_PP_2032 - ELEM_PP_2025) / (ELEM_PP_2035 - ELEM_PP_2025)
ELEVES_PUB_2032_RATIO = PRE_PUB_2025 * PRE_PP_2032 / PRE_PP_2025 + ELEM_PUB_2025 * ELEM_PP_2032 / ELEM_PP_2025
ELEVES_PUB_2032 = PRE_PUB_2032 + ELEM_PUB_2032                     # hors ULIS
ULIS_PUB_2025 = TOTAL_PUB_2025_AVEC_ULIS - (PRE_PUB_2025 + ELEM_PUB_2025)   # 55 025, gardé constant (autre bout)
ELEVES_PUB_2025 = PRE_PUB_2025 + ELEM_PUB_2025                     # 5 260 602
assert ELEVES_PUB_2025 == 5260602
CLASSES_2025 = 252144                                               # RERS 2026, fiche 2.02 (classes de référence)


def classes_nouvelles(eleves, cible, strict=False, ref=CLASSES_2025):
    n = math.floor(eleves / cible) + 1 if strict else math.ceil(eleves / cible)
    return max(0, n - ref)                                          # une baisse ne donne pas d'économie


PRIM = {
    "19_hors_ulis": classes_nouvelles(ELEVES_PUB_2032, 19),
    "19_avec_ulis": classes_nouvelles(ELEVES_PUB_2032 + ULIS_PUB_2025, 19),
    "20_hors_ulis": classes_nouvelles(ELEVES_PUB_2032, 20, strict=True),
    "20_avec_ulis": classes_nouvelles(ELEVES_PUB_2032 + ULIS_PUB_2025, 20, strict=True),
    "moyenne_2032_classes_2025": ELEVES_PUB_2032 / CLASSES_2025,
    "moyenne_2025": ELEVES_PUB_2025 / CLASSES_2025,
    "eleves_2032_methode_ratio": ELEVES_PUB_2032_RATIO,
    "19_avec_ulis_methode_ratio": classes_nouvelles(ELEVES_PUB_2032_RATIO + ULIS_PUB_2025, 19),
}
# contrôle : les valeurs R26 (rentrée 2025) sont retrouvées par la même fonction
assert classes_nouvelles(ELEVES_PUB_2025, 19) == 24730
assert classes_nouvelles(ELEVES_PUB_2025 + ULIS_PUB_2025, 19) == 27626
assert classes_nouvelles(ELEVES_PUB_2025, 20, strict=True) == 10887

# --- Arbitrage 5 : second degré public (Mélenchon), classes de 19 ------------------------------------
# Divisions et élèves par division, rentrée 2025, public (RERS 2026, fiche 2.05)
DIV_2025 = {"college": 100994, "segpa": 5953, "pro": 28624, "gt": 41102}
EPD_2025 = {"college": 25.3, "segpa": 13.4, "pro": 18.7, "gt": 30.5}
assert sum(DIV_2025.values()) == 176673
# Élèves du public en 2025 (DEPP DT 2026-E08, tableau 1 : collège y compris Segpa, GT, pro)
E_PUB_2025 = {"college_et_segpa": 2636789, "gt": 1254794, "pro": 539700}
E_SEGPA_2025 = DIV_2025["segpa"] * EPD_2025["segpa"]               # 79 770 (fiche 2.05)
# Variations annuelles public + privé (DT, p. 14 et 15 ; « de l'ordre de » pour le collège en 2030-2032)
VAR_COL = [-37400, -52200, -56800, -64200, -50000, -50000, -30000]  # 2026 à 2032
VAR_GT = [-4700, -2300, -13300, -10800, -20800, -24700, -30900]
VAR_PRO = [5800, 0, -4100, -4200, -7800, -10000, -11400]
PP_2025 = {"college": 3359294, "gt": 1599060, "pro": 661328}
PP_2035 = {"college": 2845481, "gt": 1425593, "pro": 604806}          # tableau 1, public + privé
PUB_2035 = {"college": 2228368, "gt": 1116514, "pro": 494101}         # tableau 1, public
PP_2032 = {"college": PP_2025["college"] + sum(VAR_COL), "gt": PP_2025["gt"] + sum(VAR_GT),
           "pro": PP_2025["pro"] + sum(VAR_PRO)}
# contrôle : les variations du texte prolongées jusqu'en 2035 retrouvent le tableau 1 à 0,5 % près
assert abs(PP_2032["college"] - 30000 - 72000 - 73500 - PP_2035["college"]) / PP_2035["college"] < 0.005
assert abs(PP_2032["gt"] - 26400 - 19300 - 20200 - PP_2035["gt"]) / PP_2035["gt"] < 0.005
RATIO = {t: PP_2032[t] / PP_2025[t] for t in PP_2025}                 # méthode 1 (ratio public + privé)
PART = {t: (PP_2032[t] - PP_2025[t]) / (PP_2035[t] - PP_2025[t]) for t in PP_2025}   # méthode 2 (interpolation)
PUB_2025 = {"college": E_PUB_2025["college_et_segpa"], "gt": E_PUB_2025["gt"], "pro": E_PUB_2025["pro"]}
PUB_2032_RATIO = {t: PUB_2025[t] * RATIO[t] for t in PUB_2025}
PUB_2032 = {t: PUB_2025[t] + (PUB_2035[t] - PUB_2025[t]) * PART[t] for t in PUB_2025}
# retenu : méthode 2, qui suit la projection du public (baisse un peu plus forte que dans le privé, DEPP p. 12)
# et donne moins d'élèves (règle 6) ; méthode 1 gardée dans le détail
E_2032 = {"college": PUB_2032["college"] * (1 - E_SEGPA_2025 / PUB_2025["college"]),
          "segpa": PUB_2032["college"] * E_SEGPA_2025 / PUB_2025["college"],
          "pro": PUB_2032["pro"], "gt": PUB_2032["gt"]}
E_2032_RATIO = {"college": PUB_2032_RATIO["college"] * (1 - E_SEGPA_2025 / PUB_2025["college"]),
                "segpa": PUB_2032_RATIO["college"] * E_SEGPA_2025 / PUB_2025["college"],
                "pro": PUB_2032_RATIO["pro"], "gt": PUB_2032_RATIO["gt"]}
DIV_NOUV_TYPE = {t: max(0, math.ceil(E_2032[t] / 19) - DIV_2025[t]) for t in DIV_2025}
DIV_NOUV_PAR_TYPE = sum(DIV_NOUV_TYPE.values())
E_2032_TOTAL = sum(E_2032.values())
DIV_NOUV_ENSEMBLE = max(0, math.ceil(E_2032_TOTAL / 19) - sum(DIV_2025.values()))
DIV_NOUV_TYPE_RATIO = {t: max(0, math.ceil(E_2032_RATIO[t] / 19) - DIV_2025[t]) for t in DIV_2025}
assert DIV_NOUV_PAR_TYPE <= sum(DIV_NOUV_TYPE_RATIO.values())   # la méthode retenue donne moins de divisions (règle 6)
# Enseignants du second degré public, ETP consacrés à la mission, 2025-2026 (RERS 2026, fiche 9.01)
ETP_CLASSES = 343496
ETP_REMPL = 20708
ETP_PAR_DIV = ETP_CLASSES / sum(DIV_2025.values())
ETP_PAR_DIV_REMPL = (ETP_CLASSES + ETP_REMPL) / sum(DIV_2025.values())
DEJA_D_ENS = 10000            # postes de D-ens, « première étape » (décision du 23/11/2026), déduits
POSTES_2D = {
    "retenu": DIV_NOUV_PAR_TYPE * ETP_PAR_DIV - DEJA_D_ENS,
    "favorable": DIV_NOUV_ENSEMBLE * ETP_PAR_DIV - DEJA_D_ENS,
    "defavorable": DIV_NOUV_PAR_TYPE * ETP_PAR_DIV_REMPL - DEJA_D_ENS,
    "sans_deduction_retenu": DIV_NOUV_PAR_TYPE * ETP_PAR_DIV,
}

# --- Arbitrage 3 : Zemmour, assurance chômage (chiffrage partiel de l'auteur) --------------------------
RC_2024 = 9.4                 # Unédic, panorama des ruptures conventionnelles (26/02/2026) : dépenses 2024
RC_PART = 0.26                # même copie : 26 % des dépenses d'allocation
DUREE_12_MOIS = 6.0           # Unédic, scénario interne de mai 2024 (Le Monde, AFP, repris par Public Sénat)
CHOMAGE_PARTIEL_SOMME = RC_2024 + DUREE_12_MOIS
CHOMAGE_PARTIEL = RC_2024 + DUREE_12_MOIS * (1 - RC_PART)   # sans double compte des ruptures conventionnelles

# --- Arbitrage 6 : crèches de Mélenchon ---------------------------------------------------------------
PLACES = 500000
M22 = {"cout_place": 15381.0, "part_publique": 0.56, "cmg_economie": 2.25,
       "invest_bas": 11.0, "invest_haut": 24.0, "duree": 5}
CNAF_2024 = 19450.0           # ONAPE 2025, fiche 15 (coût de revient d'une place en EAJE PSU, 2024)


def creches(cout_place):
    fonct = PLACES * cout_place / 1e9
    bas = M22["invest_bas"] / M22["duree"] + fonct * M22["part_publique"] - M22["cmg_economie"]
    haut = M22["invest_haut"] / M22["duree"] + fonct - M22["cmg_economie"]
    return {"fonctionnement_total": fonct, "bas": bas, "haut": haut}


CRECHES_M22 = creches(M22["cout_place"])     # Institut Montaigne 2022 tel quel, niveau 2032
CRECHES_MAJ = creches(CNAF_2024)             # même méthode, coût par place de 2024 (règle 14)
assert abs(CRECHES_M22["fonctionnement_total"] - 7.6905) < 1e-9

# --- Arbitrage 8 : Lisnard, IFI et DMTO ------------------------------------------------------------------
IFI = 2.3                     # même repère que Z-IFI (recettes 2025, DGFiP)
DMTO_2023 = 13.0 + 2.7        # AN, QE n° 4482, réponse du 03/06/2025 : départements 13,0 ; communes 2,7 (2023)
DMTO_2022 = (13.0 + 3.7) + 3.5   # même réponse : départements +3,7 en 2022 ; communes 3,5 en 2022

# --- Arbitrage 9 : peines minimales ---------------------------------------------------------------------
ANNEES_PLANCHERS = 4000       # Infostat Justice n° 118 (2012), p. 3 : « environ 4000 années supplémentaires par an »
PLANCHERS = ANNEES_PLANCHERS * 365 * COUT_JOUR / 1e9

# --- Arbitrage 11 : gratuité de l'école (Institut Montaigne 2024 pour la mesure entière) ----------------
GRAT_2024 = (11.8, 14.3)      # public ; public + privé sous contrat
CANTINE_2022 = (3.86, 4.65)   # cantine seule, même assiette que les 3,6 du candidat (Institut Montaigne 2022)

# ---------------------------------------------------------------------------
# 2. Grille R26 et contrôle du point de départ
# ---------------------------------------------------------------------------
G = json.load(open(GRILLE, encoding="utf-8"))
CANDS = G["candidats"]
DANS_GRILLE = [k for k, c in CANDS.items() if "composantes" in c]
for k in DANS_GRILLE:
    CANDS[k]["_n_annonces"] = CANDS[k]["solde_annonce"]["annonces_chiffrees"]


def calcule(c):
    comps = c["composantes"]
    s = sum(v(x["retenu"]) for x in comps if not x["fragile"])
    sf = sum(v(x["retenu"]) for x in comps)
    st = s - sum(v(x.get("strict_sortie")) for x in comps if not x["fragile"])
    lignes = c["il_dit_vrai"].get("lignes", [])
    ec = sum(l["ecart_min"] for l in lignes)
    mt = sum(l["montant"] for l in lignes)
    if len(lignes) >= 3:
        taux = ec / mt
        lt = lettre_idv(taux)
    else:
        taux, lt = None, "rien à vérifier"
    ann = sum(v(x.get("annonce_2032")) for x in comps)
    if "annonce_globale" in c:
        ann += c["annonce_globale"]["montant_md"]
    n = c["_n_annonces"]
    return {
        "solde_2032": r3(s), "solde_avec_fragiles": r3(sf), "solde_strict": r3(st),
        "lettre": lettre(round(s, 3)), "lettre_avec_fragiles": lettre(round(sf, 3)),
        "il_dit_vrai": {"ecarts": r3(ec), "montants": r3(mt),
                        "taux": None if taux is None else round(taux, 5), "lettre": lt,
                        "lignes_confrontees": len(lignes)},
        "solde_annonce": r3(ann) if n >= 3 else None,
        "annonces_chiffrees": n,
    }


verif, AVANT = [], {}
for k in DANS_GRILLE:
    c = CANDS[k]
    r = calcule(c)
    AVANT[k] = r
    strict_pub = [w["solde"] for w in c["variantes"] if w["variante"].startswith("solde strict")][0]
    idv = c["il_dit_vrai"]
    pub = {"solde_2032": c["solde_2032"], "solde_avec_fragiles": c["solde_avec_fragiles"],
           "solde_strict": strict_pub, "lettre": c["ca_tient"], "lettre_avec_fragiles": c["ca_tient_avec_fragiles"],
           "idv_ecarts": idv.get("ecarts_min"), "idv_montants": idv.get("montant_confronte"),
           "idv_lettre": idv["lettre"], "solde_annonce": c["solde_annonce"]["solde_md"]}
    ok = (abs(r["solde_2032"] - pub["solde_2032"]) <= 0.005
          and abs(r["solde_avec_fragiles"] - pub["solde_avec_fragiles"]) <= 0.005
          and abs(r["solde_strict"] - pub["solde_strict"]) <= 0.005
          and r["lettre"] == pub["lettre"] and r["lettre_avec_fragiles"] == pub["lettre_avec_fragiles"]
          and r["il_dit_vrai"]["lettre"] == pub["idv_lettre"]
          and (pub["idv_ecarts"] is None or abs(r["il_dit_vrai"]["ecarts"] - pub["idv_ecarts"]) <= 0.0005)
          and (pub["solde_annonce"] is None and r["solde_annonce"] is None
               or abs(r["solde_annonce"] - pub["solde_annonce"]) <= 0.005))
    verif.append((k, ok, r, pub))
assert all(ok for _, ok, _, _ in verif), [k for k, ok, _, _ in verif if not ok]


def ligne(k, i, grille=CANDS):
    return [x for x in grille[k]["composantes"] if x["id"] == i][0]


# Lignes R26 dépendantes du coût par poste, recalculées à 58 700 € (contrôle de la reprise)
REPRISE = [
    ("tondelier", "T-postes", "retenu", -postes(350000, COUT_POSTE_R26)),
    ("tondelier", "T-postes", "favorable", -postes(250000, COUT_POSTE_R26)),
    ("tondelier", "T-classes", "defavorable", -postes(27626, COUT_POSTE_R26)),
    ("philippe", "P-postes", "retenu", postes(250000, COUT_POSTE_R26)),
    ("philippe", "P-total", "favorable", 150 - 37.5 - 13.7 - postes(250000, COUT_POSTE_R26)),
    ("lisnard", "L-procureurs", "retenu", -postes(2225, COUT_POSTE_R26)),
    ("melenchon", "D-ens", "retenu", -postes(10000, COUT_POSTE_R26)),
    ("melenchon", "D-classes", "retenu", -postes(24730 - 10000, COUT_POSTE_R26)),
    ("melenchon", "D-classes", "defavorable", -postes(27626 - 10000, COUT_POSTE_R26)),
    ("attal", "A-postes", "retenu", postes(100000, COUT_POSTE_R26)),
    ("attal", "A-magistrats", "retenu", -postes(3000, COUT_POSTE_R26)),
    ("attal", "A-classes", "retenu", -postes(10887, COUT_POSTE_R26)),
    ("attal", "A-classes", "defavorable", -postes(13638, COUT_POSTE_R26)),
    ("retailleau", "F3-1", "retenu", postes(400000, COUT_POSTE_R26)),
    ("zemmour", "L1", "retenu", postes(800000, COUT_POSTE_R26)),
    ("roussel", "R1", "retenu", -(300 - 27 + postes(500000, COUT_POSTE_R26))),
    ("le-pen", "RN25-20", "retenu", -detention(30000)),
    ("lisnard", "L-prisons", "retenu", -detention(20000)),
    ("zemmour", "Z-prisons", "retenu", -detention(100000)),
]
reprise_out = []
for k, i, champ, val in REPRISE:
    pubv = ligne(k, i)[champ]
    reprise_out.append({"candidat": k, "ligne": i, "champ": champ, "recalcul": round(val, 4),
                        "grille_r26": pubv, "ecart": round(val - pubv, 4)})

# ---------------------------------------------------------------------------
# 3. Application des arbitrages 1 à 13
# ---------------------------------------------------------------------------
APRES = copy.deepcopy(CANDS)
TOUCHEES = {k: [] for k in DANS_GRILLE}
CHAMPS = ("retenu", "favorable", "defavorable", "fragile", "strict_sortie", "annonce_2032")


def maj(k, i, arbitrage, **champs):
    x = ligne(k, i, APRES)
    avant = {f: x.get(f) for f in CHAMPS}
    for f, val in champs.items():
        x[f] = r3(val) if isinstance(val, float) else val
    TOUCHEES[k].append({"id": i, "arbitrage": arbitrage, "avant": avant, "apres": {f: x.get(f) for f in CHAMPS}})


def ajoute(k, x, arbitrage, n_annonce=0):
    x.setdefault("strict_sortie", None)
    x.setdefault("annonce_2032", 0.0)
    x.setdefault("fragile", False)
    for f in ("retenu", "favorable", "defavorable", "annonce_2032", "strict_sortie"):
        if isinstance(x[f], float):
            x[f] = r3(x[f])
    APRES[k]["composantes"].append(x)
    APRES[k]["_n_annonces"] += n_annonce
    TOUCHEES[k].append({"id": x["id"], "arbitrage": arbitrage, "avant": None, "apres": {f: x.get(f) for f in CHAMPS}})


def idv_maj(k, i, ecart_min, ecart_max):
    l = [y for y in APRES[k]["il_dit_vrai"]["lignes"] if y["id"] == i][0]
    l["ecart_min"] = round(ecart_min, 3)
    l["ecart_max"] = round(ecart_max, 3)


# --- Arbitrage 1 : 59 700 € par poste --------------------------------------------------------------------
maj("tondelier", "T-postes", 1, retenu=-postes(350000), favorable=-postes(250000), defavorable=-postes(350000))
maj("philippe", "P-postes", 1, retenu=postes(250000), favorable=postes(250000), defavorable=12.1)
maj("philippe", "P-total", 1, favorable=150 - 37.5 - 13.7 - r3(postes(250000)))
maj("lisnard", "L-procureurs", 1, retenu=-postes(2225), favorable=-postes(2225), defavorable=-postes(2225))
maj("melenchon", "D-ens", 1, retenu=-postes(10000), favorable=-postes(10000), defavorable=-postes(10000))
idv_maj("melenchon", "D-ens", postes(10000) - 0.5, postes(10000) - 0.5)
maj("attal", "A-postes", 1, retenu=postes(100000), favorable=postes(100000), defavorable=postes(100000))
idv_maj("attal", "A-postes", 7.0 - postes(100000), 7.0 - postes(100000))
maj("attal", "A-magistrats", 1, retenu=-postes(3000), favorable=-postes(3000), defavorable=-postes(3000))
maj("retailleau", "F3-1", 1, retenu=postes(400000), favorable=postes(400000), defavorable=postes(400000))
idv_maj("retailleau", "F3-1", 25.0 - postes(400000), 25.0 - postes(400000))
maj("zemmour", "L1", 1, retenu=postes(800000), favorable=postes(800000), defavorable=40.0)
idv_maj("zemmour", "L1", 0.0, 0.0)
ec_r2 = postes(500000) - 27.0
maj("roussel", "R1", 1, retenu=-(300 + ec_r2), favorable=-(300 + ec_r2), defavorable=-(300 + ec_r2))
idv_maj("roussel", "R2", ec_r2, ec_r2)

# --- Arbitrage 2 : 129,33 € par journée (inchangé, recalcul de contrôle) -----------------------------------
maj("le-pen", "RN25-20", 2, retenu=-detention(30000), favorable=-detention(30000), defavorable=-detention(30000))
maj("lisnard", "L-prisons", 2, retenu=-detention(20000), favorable=-detention(20000), defavorable=-detention(20000))
maj("zemmour", "Z-prisons", 2, retenu=-detention(100000), favorable=-detention(100000), defavorable=-detention(100000))

# --- Arbitrage 3 : Zemmour, assurance chômage --------------------------------------------------------------
# Deux paramètres sur quatre chiffrables (fin de l'indemnisation des ruptures conventionnelles ; durée de 12 mois) ;
# 75 % puis 50 % et « trois mois de travail pour un mois » non chiffrables avec ces copies.
# Pas de repère de la mesure entière : non vérifiable, créditée au chiffre du candidat (règles 2 et 6) ;
# chiffrage partiel à l'autre bout ; le solde strict ne retire que la part non couverte par ce chiffrage.
maj("zemmour", "Z-chomage", 3, retenu=30.0, favorable=30.0, defavorable=CHOMAGE_PARTIEL,
    strict_sortie=30.0 - CHOMAGE_PARTIEL, categorie="non vérifiable précise, chiffrage partiel de l'auteur")

# --- Arbitrage 4 : démographie scolaire 2032 (premier degré) -----------------------------------------------
assert PRIM["19_hors_ulis"] == 0 and PRIM["19_avec_ulis"] == 0 and PRIM["20_hors_ulis"] == 0 and PRIM["20_avec_ulis"] == 0
maj("tondelier", "T-classes", 4, retenu=0, favorable=0, defavorable=-postes(PRIM["19_avec_ulis"]) + 0.0)
maj("melenchon", "D-classes", 4, retenu=-postes(max(0, PRIM["19_hors_ulis"] - DEJA_D_ENS)) + 0.0,
    favorable=-postes(max(0, PRIM["19_hors_ulis"] - DEJA_D_ENS)) + 0.0,
    defavorable=-postes(max(0, PRIM["19_avec_ulis"] - DEJA_D_ENS)) + 0.0)
maj("attal", "A-classes", 4, retenu=-postes(PRIM["20_hors_ulis"]) + 0.0, favorable=-postes(PRIM["20_hors_ulis"]) + 0.0,
    defavorable=-postes(PRIM["20_avec_ulis"]) + 0.0)

# --- Arbitrage 5 : second degré public (Mélenchon) -----------------------------------------------------------
ajoute("melenchon", {"id": "D-classes2", "libelle": "Classes de 19 élèves, second degré public (au-delà des 10 000 postes déjà comptés)",
                     "nature": "coût", "montant_candidat": None, "categorie": "calcul de l'auteur",
                     "retenu": -postes(POSTES_2D["retenu"]), "favorable": -postes(POSTES_2D["favorable"]),
                     "defavorable": -postes(POSTES_2D["defavorable"])}, 5)

# --- Arbitrage 6 : crèches ---------------------------------------------------------------------------------
ajoute("melenchon", {"id": "D-creches", "libelle": "Ouverture progressive de 500 000 places d'accueil des jeunes enfants",
                     "nature": "coût", "montant_candidat": None, "categorie": "chiffrage d'un tiers actualisé (calcul de l'auteur)",
                     "retenu": -CRECHES_MAJ["bas"], "favorable": -CRECHES_MAJ["bas"], "defavorable": -CRECHES_MAJ["haut"]}, 6)
ajoute("melenchon", {"id": "D-creches-gratuite", "libelle": "Gratuité des crèches publiques (places existantes)",
                     "nature": "coût", "montant_candidat": None, "categorie": "non trouvé",
                     "retenu": None, "favorable": None, "defavorable": None}, 6)

# --- Arbitrage 7 : CSG et CRDS déductibles (Lisnard) : aucun chiffrage officiel dans la copie -----------------
maj("lisnard", "L-CSGded", 7, retenu=None, favorable=None, defavorable=None)

# --- Arbitrage 8 : Lisnard, IFI et droits de mutation à titre onéreux ------------------------------------------
ajoute("lisnard", {"id": "L-IFI", "libelle": "Suppression de l'IFI", "nature": "coût", "montant_candidat": None,
                   "categorie": "chiffrage de l'auteur", "retenu": -IFI, "favorable": -IFI, "defavorable": -IFI}, 8)
ajoute("lisnard", {"id": "L-DMTO", "libelle": "Suppression des droits de mutation à titre onéreux (remplacement par une fiscalité foncière sans paramètre, non crédité)",
                   "nature": "coût", "montant_candidat": None, "categorie": "chiffrage de l'auteur",
                   "retenu": -DMTO_2023, "favorable": -DMTO_2023, "defavorable": -DMTO_2022}, 8)

# --- Arbitrage 9 : peines minimales générales (Philippe, Zemmour, Lisnard) ---------------------------------------
for k, i in (("philippe", "P-planchers"), ("zemmour", "Z-planchers"), ("lisnard", "L-planchers")):
    ajoute(k, {"id": i, "libelle": "Peines planchers : 4 000 années de détention de plus par an (calcul de l'auteur)",
               "nature": "coût", "montant_candidat": None, "categorie": "calcul de l'auteur",
               "retenu": -PLANCHERS, "favorable": -PLANCHERS, "defavorable": -PLANCHERS}, 9)

# --- Arbitrage 10 : Philippe, 30 000 places de prison (fonctionnement, même traitement) -----------------------------
ajoute("philippe", {"id": "P-prisons", "libelle": "30 000 places de prison pour les peines courtes (fonctionnement)",
                    "nature": "coût", "montant_candidat": None, "categorie": "calcul de l'auteur",
                    "retenu": -detention(30000), "favorable": -detention(30000), "defavorable": -detention(30000)}, 10)

# --- Arbitrage 11 : gratuité de l'école (Mélenchon) -----------------------------------------------------------------
maj("melenchon", "D-gratuite", 11, retenu=-(GRAT_2024[0] - CANTINE_2022[0]), favorable=-(GRAT_2024[0] - CANTINE_2022[0]),
    defavorable=-(GRAT_2024[1] - CANTINE_2022[1]))
maj("melenchon", "D-cantine", 11)   # inchangée : 3,86 (4,65), confrontée aux 3,6 du candidat

# --- Arbitrage 12 : Le Pen, impôt sur les sociétés : inchangé ----------------------------------------------------------
maj("le-pen", "LP-IS", 12)

# --- Arbitrage 13 : Zemmour, provinces et loi SRU : aucune ligne (une seule source, aucun paramètre ni montant) -----------

# ---------------------------------------------------------------------------
# 4. Résultats, variantes dépendantes, sorties
# ---------------------------------------------------------------------------
APRES_R = {k: calcule(APRES[k]) for k in DANS_GRILLE}


def solde_si(k, remplace, ajout=0.0):
    s = sf = 0.0
    for x in APRES[k]["composantes"]:
        val = remplace.get(x["id"], v(x["retenu"]))
        sf += val
        if not x["fragile"]:
            s += val
    return r3(s + ajout), r3(sf + ajout)


def var(k, nom, remplace=None, ajout=0.0):
    s, sf = solde_si(k, remplace or {}, ajout)
    return {"candidat": k, "variante": nom, "solde": s, "lettre": lettre(s),
            "solde_avec_fragiles": sf, "lettre_avec_fragiles": lettre(sf)}


VARIANTES = [
    var("tondelier", "Postes au programme de juillet seulement (30 200)", {"T-postes": -r3(postes(30200))}),
    var("tondelier", "Classes de 19 et de 12 comptées en plus des créations de postes",
        ajout=v(ligne("tondelier", "T-classes", APRES)["defavorable"])),
    var("philippe", "Postes à l'échelle de la fiche (12,1)", {"P-postes": 12.1}),
    var("philippe", "Totaux non détaillés crédités (A3 et P-total au bout favorable)",
        {i: ligne("philippe", i, APRES)["favorable"] for i in ("A3", "P-total")}),
    var("le-pen", "200 000 postes ajoutés aux lignes du dossier", ajout=r3(postes(200000))),
    var("zemmour", "Total de 280 Md€ crédité en entier (Z-total au bout favorable)", {"Z-total": 108.13}),
]
# Les options des cas sans règle ne sont pas calculées en variantes : leurs montants sont dans
# second_calcul_r27.md (§ 7), sans leur effet sur les lettres (consigne du dépôt).

ORDRE = ["attal", "glucksmann", "le-pen", "lisnard", "melenchon", "philippe", "retailleau",
         "roussel", "tondelier", "villepin", "zemmour"]
sortie = {}
for k in ORDRE:
    r = APRES_R[k]
    lignes = {}
    for t in TOUCHEES[k]:
        x = ligne(k, t["id"], APRES)
        lignes[t["id"]] = {"retenu": r3(x["retenu"]), "favorable": r3(x["favorable"]),
                           "defavorable": r3(x["defavorable"]), "fragile": x["fragile"]}
    sortie[k] = {"lignes": lignes, "solde_2032": r["solde_2032"], "solde_avec_fragiles": r["solde_avec_fragiles"],
                 "solde_strict": r["solde_strict"], "lettre": r["lettre"], "lettre_avec_fragiles": r["lettre_avec_fragiles"],
                 "il_dit_vrai": {kk: r["il_dit_vrai"][kk] for kk in ("ecarts", "montants", "taux", "lettre")},
                 "solde_annonce": r["solde_annonce"], "annonces_chiffrees": r["annonces_chiffrees"]}
for k, c in CANDS.items():
    if k not in sortie:
        sortie[k] = {"lignes": {}, "solde_2032": None, "solde_avec_fragiles": None, "solde_strict": None,
                     "lettre": None, "lettre_avec_fragiles": None,
                     "il_dit_vrai": {"ecarts": None, "montants": None, "taux": None, "lettre": None},
                     "solde_annonce": None, "annonces_chiffrees": None, "hors_grille": c.get("raison")}

json.dump(sortie, open(os.path.join(ICI, "second_calcul_r27.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

detail = {
    "parametres": {
        "insee": INSEE, "cout_poste": COUT_POSTE, "cout_jour": COUT_JOUR,
        "premier_degre": {"pre_pp_2032": PRE_PP_2032, "elem_pp_2032": ELEM_PP_2032, "pre_pub_2032": PRE_PUB_2032,
                          "elem_pub_2032": ELEM_PUB_2032, "eleves_pub_2032_hors_ulis": ELEVES_PUB_2032,
                          "ulis_pub_2025": ULIS_PUB_2025, **PRIM},
        "second_degre": {"pp_2032": PP_2032, "part_de_la_baisse_2025_2035_atteinte_en_2032": PART,
                         "public_2032_interpolation": PUB_2032, "public_2032_ratio": PUB_2032_RATIO,
                         "divisions_nouvelles_par_type_methode_ratio": DIV_NOUV_TYPE_RATIO,
                         "ratios_2025_2032": RATIO, "eleves_2032": E_2032, "eleves_2032_total": E_2032_TOTAL,
                         "segpa_2025": E_SEGPA_2025, "divisions_nouvelles_par_type": DIV_NOUV_TYPE,
                         "divisions_nouvelles_par_type_total": DIV_NOUV_PAR_TYPE,
                         "divisions_nouvelles_ensemble": DIV_NOUV_ENSEMBLE, "etp_par_division": ETP_PAR_DIV,
                         "etp_par_division_avec_remplacement": ETP_PAR_DIV_REMPL, "postes": POSTES_2D},
        "chomage": {"rc_2024": RC_2024, "duree_12_mois": DUREE_12_MOIS, "somme": CHOMAGE_PARTIEL_SOMME,
                    "sans_double_compte": CHOMAGE_PARTIEL, "strict_sortie": 30.0 - CHOMAGE_PARTIEL},
        "creches": {"montaigne_2022_niveau_2032": CRECHES_M22, "mise_a_jour_cnaf_2024": CRECHES_MAJ},
        "lisnard": {"ifi": IFI, "dmto_2023": DMTO_2023, "dmto_2022": DMTO_2022},
        "planchers": PLANCHERS, "prison_30000": detention(30000),
        "gratuite": {"mesure_entiere": GRAT_2024, "cantine": CANTINE_2022,
                     "hors_cantine": (GRAT_2024[0] - CANTINE_2022[0], GRAT_2024[1] - CANTINE_2022[1])},
    },
    "verification_avant": [{"candidat": k, "ok": ok, "recalcul": r, "grille_r26": p} for k, ok, r, p in verif],
    "reprise_lignes_r26": reprise_out,
    "lignes_touchees": TOUCHEES,
    "avant": AVANT, "apres": APRES_R, "variantes": VARIANTES,
}
json.dump(detail, open(os.path.join(ICI, "detail_r27.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

with open(os.path.join(ICI, "verification_avant_r27.txt"), "w", encoding="utf-8") as f:
    f.write("Contrôle du point de départ : soldes recalculés ligne à ligne sur la grille R26 (controle/r27/entree/grille_r26.json)\n\n")
    for k, ok, r, p in verif:
        f.write(f"{k:11s} {'conforme' if ok else 'ÉCART'} | solde {r['solde_2032']:9.3f} (grille {p['solde_2032']}) | "
                f"fragiles {r['solde_avec_fragiles']:9.3f} ({p['solde_avec_fragiles']}) | strict {r['solde_strict']:9.3f} "
                f"({p['solde_strict']}) | lettres {r['lettre']}/{r['lettre_avec_fragiles']} ({p['lettre']}/{p['lettre_avec_fragiles']}) | "
                f"idv {r['il_dit_vrai']['ecarts']}/{r['il_dit_vrai']['montants']} {r['il_dit_vrai']['lettre']} "
                f"({p['idv_ecarts']}/{p['idv_montants']} {p['idv_lettre']}) | annoncé {r['solde_annonce']} n={r['annonces_chiffrees']} ({p['solde_annonce']})\n")
    f.write("\nLignes R26 dépendantes du coût par poste (58 700 €) ou de la journée (129,33 €), recalculées :\n")
    for o in reprise_out:
        f.write(f"  {o['candidat']:11s} {o['ligne']:14s} {o['champ']:12s} recalcul {o['recalcul']:10.4f} grille {o['grille_r26']} écart {o['ecart']}\n")

if __name__ == "__main__":
    print("Insee :", {an: round(d["cout_par_eqtp"], 1) for an, d in INSEE.items()})
    print("Contrôle de départ :", all(ok for _, ok, _, _ in verif))
    print("Premier degré 2032 :", round(ELEVES_PUB_2032), PRIM)
    print("Second degré :", DIV_NOUV_TYPE, DIV_NOUV_PAR_TYPE, DIV_NOUV_ENSEMBLE, round(ETP_PAR_DIV, 5), round(ETP_PAR_DIV_REMPL, 5),
          {kk: round(vv) for kk, vv in POSTES_2D.items()})
    print("Chômage :", CHOMAGE_PARTIEL_SOMME, round(CHOMAGE_PARTIEL, 3))
    print("Crèches :", {kk: round(vv, 4) for kk, vv in CRECHES_M22.items()}, {kk: round(vv, 4) for kk, vv in CRECHES_MAJ.items()})
    print("Planchers :", round(PLANCHERS, 5), "Prison 30 000 :", round(detention(30000), 5))
    print(f"{'candidat':11s} {'avant':>9s} {'après':>9s} {'fragiles':>9s} {'strict':>9s} lettres  idv  annoncé (n)")
    for k in ORDRE:
        a, p = AVANT[k], APRES_R[k]
        print(f"{k:11s} {a['solde_2032']:9.3f} {p['solde_2032']:9.3f} {p['solde_avec_fragiles']:9.3f} {p['solde_strict']:9.3f} "
              f"{a['lettre']}{a['lettre_avec_fragiles']}->{p['lettre']}{p['lettre_avec_fragiles']}  "
              f"{a['il_dit_vrai']['lettre']}->{p['il_dit_vrai']['lettre']} {p['il_dit_vrai']['ecarts']}/{p['il_dit_vrai']['montants']} "
              f"{p['il_dit_vrai']['taux']}  {a['solde_annonce']}->{p['solde_annonce']} ({a['annonces_chiffrees']}->{p['annonces_chiffrees']})")
    for w in VARIANTES:
        print("VAR", w)
