# -*- coding: utf-8 -*-
"""Second calcul de contrôle R26 (mise à jour du 27/11/2026), écrit sans voir le premier.

Lectures : controle/r26/entree/ (grille publiée du 26/11/2026, consignes), methode.md,
controle/r23/second_calcul_annonce.md, sources/archives/ (copies). Rien d'autre.

Lancer depuis n'importe où :  python3 -I second_calcul_r26.py
Sorties (dans le dossier du script) : second_calcul_r26.json, verification_avant_r26.txt,
detail_r26.json (avant / après de chaque ligne touchée, variantes, contrôles).
"""
import copy
import json
import math
import os
import warnings

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = os.path.abspath(os.path.join(ICI, "..", "..", ".."))
GRILLE = os.path.join(TRAVAIL, "controle", "r26", "entree", "grille_publiee_2026-11-26.json")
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
# 1. Valeurs de référence (D1, D2, SMIC), vérifiées sur les copies archivées
# ---------------------------------------------------------------------------
def division_insee():
    """D1 : rémunération des salariés des APU (7.301, D1) / emploi intérieur EQTP des APU (1.109, S13)."""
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
COUT_POSTE = 58700.0                 # D1 (methode.md § 2, règle 9)
COUT_POSTE_ANCIEN = 50600.0
assert abs(round(INSEE["2024"]["cout_par_eqtp"], -2) - COUT_POSTE) < 1e-6, INSEE
COUT_JOUR = 129.33                   # D2 (methode.md § 2, règle 13 ; AN QE n° 13927, JO 26/05/2026)
COUT_JOUR_ANCIEN = 105.0
SMIC_NET = 1501.94                   # décret n° 2026-1082 du 25/11/2026 (copie service-public A17008)
SMIC_NET_ANCIEN = 1502.0
SMIC_BRUT = 1897.35                  # même copie (Tondelier part de 1 897 € brut)


def postes(n, c=COUT_POSTE):
    return n * c / 1e9


def prison(places, c=COUT_JOUR):
    return places * 365 * c / 1e9


def smic_pct(base):
    """Hausse jusqu'à 1 700 € net, en %, arrondie au centième comme dans la grille (« +13,18 % »)."""
    return round((1700 / base - 1) * 100, 2)


def smic_melenchon(base):
    p = smic_pct(base)
    return 15.5 * p / 14.39 + 3.7 * (p - 10) / 14.39


def smic_glucksmann(base):
    return 19.2 * smic_pct(base) / 14.39


# Données DEPP (consignes, fait 10) : classes de 19 (Mélenchon, Tondelier) et de 20 (Attal)
ELEVES_HORS_ULIS = 5260602
CLASSES = 252144
CLASSES_20_AVEC_ULIS = 265782
CLASSES_NOUV_19 = (24730, 27626)     # grille publiée (T-classes, D-classes)
assert math.ceil(ELEVES_HORS_ULIS / 19) - CLASSES == CLASSES_NOUV_19[0]
# moyenne strictement inférieure à 20 : premier nombre de classes N tel que élèves / N < 20
n20 = math.floor(ELEVES_HORS_ULIS / 20) + 1
assert ELEVES_HORS_ULIS / n20 < 20 <= ELEVES_HORS_ULIS / (n20 - 1)
CLASSES_NOUV_20 = (n20 - CLASSES, CLASSES_20_AVEC_ULIS - CLASSES)   # (10 887, 13 638)

# Successions (fait 2) : DG Trésor, DT n° 2021/5, tableau 1 : 7,1 Md€ payés par les enfants sur 13,4
SUCC_2023 = 15.7
DMTG_2023 = 20.8
PART_LIGNE_DIRECTE = 7.1 / 13.4
SUCC_LD = SUCC_2023 * PART_LIGNE_DIRECTE                  # 8,319
SUCC_LD_DONATIONS = SUCC_LD + (DMTG_2023 - SUCC_2023)     # 13,419 : toutes les donations ajoutées

# Gratuité de l'école (fait 8) : Institut Montaigne 2022, tableau (public ; public + privé sous contrat)
MONTAIGNE = {"fournitures": (0.67, 0.84), "manuels": (0.07, 0.09), "cantine": (3.86, 4.65),
             "transport": (0.33, 0.51), "periscolaire": (2.24, 2.58)}
HORS_CANTINE = tuple(sum(MONTAIGNE[k][i] for k in MONTAIGNE if k != "cantine") for i in (0, 1))


# ---------------------------------------------------------------------------
# 2. Lecture de la grille publiée et contrôle du point de départ
# ---------------------------------------------------------------------------
G = json.load(open(GRILLE, encoding="utf-8"))
CANDS = G["candidats"]


def calcule(c):
    """Soldes, lettres, « Il dit vrai », solde annoncé d'un candidat (structure de la grille)."""
    comps = c["composantes"]
    s = sum(v(x["retenu"]) for x in comps if not x["fragile"])
    sf = sum(v(x["retenu"]) for x in comps)
    st = s - sum(v(x.get("strict_sortie")) for x in comps if not x["fragile"])
    lignes = c["il_dit_vrai"]["lignes"]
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


DANS_GRILLE = [k for k, c in CANDS.items() if "composantes" in c]
for k in DANS_GRILLE:
    CANDS[k]["_n_annonces"] = CANDS[k]["solde_annonce"]["annonces_chiffrees"]

verif = []
AVANT = {}
for k in DANS_GRILLE:
    c = CANDS[k]
    r = calcule(c)
    AVANT[k] = r
    strict_pub = [w["solde"] for w in c["variantes"] if w["variante"].startswith("solde strict")][0]
    idv = c["il_dit_vrai"]
    pub = {"solde_2032": c["solde_2032"], "solde_avec_fragiles": c["solde_avec_fragiles"],
           "solde_strict": strict_pub, "lettre": c["ca_tient"],
           "lettre_avec_fragiles": c["ca_tient_avec_fragiles"],
           "idv_ecarts": idv.get("ecarts_min"), "idv_montants": idv.get("montant_confronte"),
           "idv_lettre": idv["lettre"], "solde_annonce": c["solde_annonce"]["solde_md"]}
    ok = (abs(r["solde_2032"] - pub["solde_2032"]) <= 0.005
          and abs(r["solde_avec_fragiles"] - pub["solde_avec_fragiles"]) <= 0.005
          and abs(r["solde_strict"] - pub["solde_strict"]) <= 0.005
          and r["lettre"] == pub["lettre"] and r["lettre_avec_fragiles"] == pub["lettre_avec_fragiles"]
          and r["il_dit_vrai"]["lettre"] == pub["idv_lettre"]
          and (pub["solde_annonce"] is None and r["solde_annonce"] is None
               or abs(r["solde_annonce"] - pub["solde_annonce"]) <= 0.005))
    verif.append((k, ok, r, pub))

# Lignes dépendantes recalculées avec les anciennes valeurs (50 600 €, 105 €, 1 502 €)
def ligne(k, i):
    return [x for x in CANDS[k]["composantes"] if x["id"] == i][0]


REPRISE = [
    ("tondelier", "T-postes", "retenu", -postes(350000, COUT_POSTE_ANCIEN)),
    ("tondelier", "T-postes", "favorable", -postes(250000, COUT_POSTE_ANCIEN)),
    ("tondelier", "T-classes", "defavorable", -postes(27626, COUT_POSTE_ANCIEN)),
    ("philippe", "P-postes", "retenu", postes(250000, COUT_POSTE_ANCIEN)),
    ("philippe", "P-total", "favorable", 150 - 37.5 - 13.7 - postes(250000, COUT_POSTE_ANCIEN)),
    ("lisnard", "L-procureurs", "retenu", -postes(2225, COUT_POSTE_ANCIEN)),
    ("melenchon", "D-ens", "retenu", -postes(10000, COUT_POSTE_ANCIEN)),
    ("melenchon", "D-classes", "retenu", -postes(24730 - 10000, COUT_POSTE_ANCIEN)),
    ("melenchon", "D-classes", "defavorable", -postes(27626 - 10000, COUT_POSTE_ANCIEN)),
    ("attal", "A-postes", "retenu", postes(100000, COUT_POSTE_ANCIEN)),
    ("attal", "A-magistrats", "retenu", -postes(3000, COUT_POSTE_ANCIEN)),
    ("retailleau", "F3-1", "retenu", postes(400000, COUT_POSTE_ANCIEN)),
    ("zemmour", "L1", "retenu", max(40.0, postes(800000, COUT_POSTE_ANCIEN))),
    ("roussel", "R1", "retenu", -(300 - 27 + max(27.0, postes(500000, COUT_POSTE_ANCIEN)))),
    ("roussel", "R1 (R2 au repère, règle écrite)", None, -(300 - 27 + postes(500000, COUT_POSTE_ANCIEN))),
    ("le-pen", "RN25-20", "retenu", -prison(30000, COUT_JOUR_ANCIEN)),
    ("lisnard", "L-prisons", "retenu", -prison(20000, COUT_JOUR_ANCIEN)),
    ("zemmour", "Z-prisons", "retenu", -prison(100000, COUT_JOUR_ANCIEN)),
    ("melenchon", "T-SMIC à 1 700", "retenu", -smic_melenchon(SMIC_NET_ANCIEN)),
    ("glucksmann", "G-SMIC", "retenu", -smic_glucksmann(SMIC_NET_ANCIEN)),
]
reprise_out = []
for k, i, champ, val in REPRISE:
    pubv = ligne(k, i)[champ] if champ else None
    reprise_out.append({"candidat": k, "ligne": i, "champ": champ, "recalcul": round(val, 4),
                        "publie": pubv,
                        "ecart": None if pubv is None else round(val - pubv, 4)})

# ---------------------------------------------------------------------------
# 3. Application de D1, D2 et des faits nouveaux 1 à 11
# ---------------------------------------------------------------------------
APRES = copy.deepcopy(CANDS)
TOUCHEES = {k: [] for k in DANS_GRILLE}
JUGEMENTS = []


def maj(k, i, **champs):
    c = APRES[k]
    x = [y for y in c["composantes"] if y["id"] == i][0]
    avant = {f: x.get(f) for f in ("retenu", "favorable", "defavorable", "fragile", "strict_sortie", "annonce_2032")}
    for f, val in champs.items():
        x[f] = r3(val) if isinstance(val, float) else val
    TOUCHEES[k].append({"id": i, "avant": avant,
                        "apres": {f: x.get(f) for f in avant}})


def ajoute(k, x, n_annonce=0):
    x.setdefault("strict_sortie", None)
    x.setdefault("annonce_2032", 0.0)
    for f in ("retenu", "favorable", "defavorable", "annonce_2032", "strict_sortie"):
        if isinstance(x[f], float):
            x[f] = r3(x[f])
    APRES[k]["composantes"].append(x)
    APRES[k]["_n_annonces"] += n_annonce
    TOUCHEES[k].append({"id": x["id"], "avant": None,
                        "apres": {f: x.get(f) for f in ("retenu", "favorable", "defavorable", "fragile", "strict_sortie", "annonce_2032")}})


def idv_maj(k, i, montant=None, ecart_min=None, ecart_max=None, ajout=False):
    lignes = APRES[k]["il_dit_vrai"]["lignes"]
    if ajout:
        lignes.append({"id": i, "montant": montant, "ecart_min": round(ecart_min, 3), "ecart_max": round(ecart_max, 3)})
        return
    l = [y for y in lignes if y["id"] == i][0]
    if montant is not None:
        l["montant"] = montant
    l["ecart_min"] = round(ecart_min, 3)
    l["ecart_max"] = round(ecart_max, 3)


# --- D1 : coût par poste public -------------------------------------------
# Tondelier
maj("tondelier", "T-postes", retenu=-postes(350000), favorable=-postes(250000), defavorable=-postes(350000))
maj("tondelier", "T-classes", retenu=0, favorable=0, defavorable=-postes(27626))
# Philippe : autre bout 12,1 (« fiche, échelle v5 ») gardé tel quel (cas sans règle n° 2)
maj("philippe", "P-postes", retenu=postes(250000), favorable=postes(250000), defavorable=12.1)
maj("philippe", "P-total", favorable=150 - 37.5 - 13.7 - r3(postes(250000)))
# Lisnard
maj("lisnard", "L-procureurs", retenu=-postes(2225), favorable=-postes(2225), defavorable=-postes(2225))
# Mélenchon : D-ens confrontée, coût annoncé 0,5 sous le repère 0,587
maj("melenchon", "D-ens", retenu=-postes(10000), favorable=-postes(10000), defavorable=-postes(10000))
idv_maj("melenchon", "D-ens", ecart_min=postes(10000) - 0.5, ecart_max=postes(10000) - 0.5)
maj("melenchon", "D-classes", retenu=-postes(24730 - 10000), favorable=-postes(24730 - 10000),
    defavorable=-postes(27626 - 10000))
# Attal : économie annoncée 7 au-dessus du repère 5,87
maj("attal", "A-postes", retenu=postes(100000), favorable=postes(100000), defavorable=postes(100000))
idv_maj("attal", "A-postes", ecart_min=7.0 - postes(100000), ecart_max=7.0 - postes(100000))
maj("attal", "A-magistrats", retenu=-postes(3000), favorable=-postes(3000), defavorable=-postes(3000))
# Retailleau : économie annoncée 25 au-dessus du repère 23,48
maj("retailleau", "F3-1", retenu=postes(400000), favorable=postes(400000), defavorable=postes(400000))
idv_maj("retailleau", "F3-1", ecart_min=25.0 - postes(400000), ecart_max=25.0 - postes(400000))
# Zemmour : économie annoncée 40 sous le repère 46,96 : le repère est retenu, écart nul,
# le chiffre du candidat à l'autre bout (précision v6.8, comme Roussel R10) (cas n° 3)
maj("zemmour", "L1", retenu=postes(800000), favorable=postes(800000), defavorable=40.0)
idv_maj("zemmour", "L1", ecart_min=0.0, ecart_max=0.0)
# Roussel : R2 (27 annoncés, 29,35 au repère) compris dans R1 : R1 = -(300 + écart)
ec_r2 = postes(500000) - 27.0
maj("roussel", "R1", retenu=-(300 + ec_r2), favorable=-(300 + ec_r2), defavorable=-(300 + ec_r2))
idv_maj("roussel", "R2", ecart_min=ec_r2, ecart_max=ec_r2)

# --- D2 : journée de détention ---------------------------------------------
maj("le-pen", "RN25-20", retenu=-prison(30000), favorable=-prison(30000), defavorable=-prison(30000))
maj("lisnard", "L-prisons", retenu=-prison(20000), favorable=-prison(20000), defavorable=-prison(20000))
maj("zemmour", "Z-prisons", retenu=-prison(100000), favorable=-prison(100000), defavorable=-prison(100000))

# --- Fait 1 : Zemmour, assurance chômage (deux sources, leviers nommés, aucun repère) ----
ajoute("zemmour", {"id": "Z-chomage", "libelle": "Assurance chômage : 12 mois au plus, 75 % puis 50 %, trois mois de travail pour un mois, fin de l'indemnisation des ruptures conventionnelles",
                   "nature": "économie", "montant_candidat": 30.0, "categorie": "non vérifiable précise",
                   "retenu": 30.0, "favorable": 30.0, "defavorable": 30.0, "fragile": False,
                   "strict_sortie": 30.0, "annonce_2032": 30.0}, n_annonce=1)
# --- Fait 5 : total de 280 Md€, le reste non rattaché baisse des 30 désormais détaillés ----
z_total = 280 - 141.87 - 30.0
maj("zemmour", "Z-total", favorable=z_total, annonce_2032=z_total)
# --- Fait 2 : Zemmour, successions en ligne directe (8 Md€ du candidat : une seule source, non entré)
maj("zemmour", "Z-succ", retenu=-SUCC_LD, favorable=-SUCC_LD, defavorable=-SUCC_LD_DONATIONS)
# --- Faits 3 et 4 : Zemmour, retraites et impôts de production : une seule source, non entrés ;
# Z-prod reste floue (0), aucune ligne nouvelle pour les retraites (pas de paramètre ni de montant)
maj("zemmour", "Z-prod")

# --- Fait 6 : Le Pen, intercommunalités : RN24-04 remplacée par une annonce sans levier chiffré
maj("le-pen", "RN24-04", retenu=0, favorable=0, defavorable=0, strict_sortie=None, annonce_2032=0.0,
    categorie="remplacée par une annonce plus récente")
APRES["le-pen"]["_n_annonces"] -= 1
# --- Fait 7 : Le Pen, impôt sur les sociétés à cinq tranches : coût du candidat compté en entier ;
# « à enveloppe constante » (une seule source) et tranche supérieure sans taux ni seuil : non crédités
ajoute("le-pen", {"id": "LP-IS", "libelle": "Impôt sur les sociétés à cinq tranches : -3,2 Md€ pour les TPE, -3,0 Md€ pour les PME",
                  "nature": "coût", "montant_candidat": 6.2, "categorie": "coût du candidat",
                  "retenu": -6.2, "favorable": -6.2, "defavorable": -6.2, "fragile": False,
                  "annonce_2032": -6.2}, n_annonce=1)

# --- Fait 8 : Mélenchon, gratuité de l'éducation publique -----------------------------
# D-cantine (3,6 du candidat) confrontée au poste cantine de l'Institut Montaigne (2022) ;
# les autres postes (fournitures, manuels, transport, périscolaire) chiffrés par l'auteur (même source)
maj("melenchon", "D-cantine", retenu=-MONTAIGNE["cantine"][0], favorable=-MONTAIGNE["cantine"][0],
    defavorable=-MONTAIGNE["cantine"][1], categorie="confrontée")
idv_maj("melenchon", "D-cantine", montant=3.6, ecart_min=MONTAIGNE["cantine"][0] - 3.6,
        ecart_max=MONTAIGNE["cantine"][1] - 3.6, ajout=True)
ajoute("melenchon", {"id": "D-gratuite", "libelle": "Gratuité de l'éducation publique hors cantine (fournitures, manuels, transport, périscolaire)",
                     "nature": "coût", "montant_candidat": None, "categorie": "chiffrage de l'auteur",
                     "retenu": -HORS_CANTINE[0], "favorable": -HORS_CANTINE[0], "defavorable": -HORS_CANTINE[1],
                     "fragile": False})

# --- Fait 9 : Lisnard, droits de succession en ligne directe : même repère que Zemmour ----
ajoute("lisnard", {"id": "L-succ", "libelle": "Suppression des droits de succession en ligne directe",
                   "nature": "coût", "montant_candidat": None, "categorie": "calcul de l'auteur",
                   "retenu": -SUCC_LD, "favorable": -SUCC_LD, "defavorable": -SUCC_LD, "fragile": False})
# L-transm : « ce qui règle par ailleurs la transmission des entreprises familiales » : comprise dans
# L-succ, pas de double compte (notre incertitude profite au candidat) ; gardée à l'autre bout (cas n° 11)
maj("lisnard", "L-transm", retenu=0, favorable=0, defavorable=-7.9)
ajoute("lisnard", {"id": "L-CSGded", "libelle": "CSG et CRDS entièrement déductibles de l'impôt sur le revenu",
                   "nature": "coût", "montant_candidat": None, "categorie": "non trouvé",
                   "retenu": None, "favorable": None, "defavorable": None, "fragile": False})

# --- Fait 10 : Attal, moins de 20 élèves par classe en moyenne en primaire ------------------
ajoute("attal", {"id": "A-classes", "libelle": "Moins de 20 élèves par classe en moyenne en primaire d'ici cinq ans",
                 "nature": "coût", "montant_candidat": None, "categorie": "calcul de l'auteur",
                 "retenu": -postes(CLASSES_NOUV_20[0]), "favorable": -postes(CLASSES_NOUV_20[0]),
                 "defavorable": -postes(CLASSES_NOUV_20[1]), "fragile": False})

# --- Fait 11 : SMIC net à 1 501,94 € (même formule que la grille : hausse arrondie au centième) ---
maj("melenchon", "T-SMIC à 1 700", retenu=-smic_melenchon(SMIC_NET), favorable=-smic_melenchon(SMIC_NET))
maj("glucksmann", "G-SMIC", retenu=-smic_glucksmann(SMIC_NET), favorable=-smic_glucksmann(SMIC_NET))

# ---------------------------------------------------------------------------
# 4. Résultats après mise à jour, variantes dépendantes, sorties
# ---------------------------------------------------------------------------
APRES_R = {k: calcule(APRES[k]) for k in DANS_GRILLE}


def solde_si(k, remplace):
    c = APRES[k]
    s = 0.0
    sf = 0.0
    for x in c["composantes"]:
        val = remplace.get(x["id"], v(x["retenu"]))
        sf += val
        if not x["fragile"]:
            s += val
    return r3(s), r3(sf)


def var(k, nom, remplace=None, ajout=0.0):
    s, sf = solde_si(k, remplace or {})
    s, sf = r3(s + ajout), r3(sf + ajout)
    return {"candidat": k, "variante": nom, "solde": s, "lettre": lettre(s),
            "solde_avec_fragiles": sf, "lettre_avec_fragiles": lettre(sf)}


VARIANTES = [
    var("tondelier", "Postes au programme de juillet seulement (30 200)", {"T-postes": -r3(postes(30200))}),
    var("tondelier", "Classes de 19 et de 12 comptées en plus des créations de postes", ajout=-r3(postes(27626))),
    var("philippe", "Postes à l'échelle de la fiche (12,1)", {"P-postes": 12.1}),
    var("philippe", "Totaux non détaillés crédités (A3 et P-total au bout favorable)",
        {i: [x for x in APRES["philippe"]["composantes"] if x["id"] == i][0]["favorable"] for i in ("A3", "P-total")}),
    var("le-pen", "200 000 postes ajoutés aux lignes du dossier", ajout=r3(postes(200000))),
    var("zemmour", "Total de 280 Md€ crédité en entier (Z-total au bout favorable)", {"Z-total": r3(z_total)}),
]

ORDRE = ["attal", "glucksmann", "le-pen", "lisnard", "melenchon", "philippe", "retailleau",
         "roussel", "tondelier", "villepin", "zemmour"]
sortie = {}
for k in ORDRE:
    r = APRES_R[k]
    lignes = {}
    for t in TOUCHEES[k]:
        x = [y for y in APRES[k]["composantes"] if y["id"] == t["id"]][0]
        lignes[t["id"]] = {"retenu": r3(x["retenu"]), "favorable": r3(x["favorable"]),
                           "defavorable": r3(x["defavorable"]), "fragile": x["fragile"]}
    sortie[k] = {"lignes": lignes, "solde_2032": r["solde_2032"], "solde_avec_fragiles": r["solde_avec_fragiles"],
                 "solde_strict": r["solde_strict"], "lettre": r["lettre"],
                 "lettre_avec_fragiles": r["lettre_avec_fragiles"],
                 "il_dit_vrai": {kk: r["il_dit_vrai"][kk] for kk in ("ecarts", "montants", "taux", "lettre")},
                 "solde_annonce": r["solde_annonce"], "annonces_chiffrees": r["annonces_chiffrees"]}
for k, c in CANDS.items():
    if k not in sortie:
        sortie[k] = {"lignes": {}, "solde_2032": None, "solde_avec_fragiles": None, "solde_strict": None,
                     "lettre": None, "lettre_avec_fragiles": None,
                     "il_dit_vrai": {"ecarts": None, "montants": None, "taux": None, "lettre": None},
                     "solde_annonce": None, "annonces_chiffrees": None,
                     "hors_grille": c.get("raison")}

json.dump(sortie, open(os.path.join(ICI, "second_calcul_r26.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

detail = {
    "parametres": {"insee": INSEE, "cout_poste": COUT_POSTE, "cout_jour": COUT_JOUR, "smic_net": SMIC_NET,
                   "smic_pct_avant": smic_pct(SMIC_NET_ANCIEN), "smic_pct_apres": smic_pct(SMIC_NET),
                   "classes_nouvelles_20": CLASSES_NOUV_20, "part_ligne_directe": PART_LIGNE_DIRECTE,
                   "succ_ligne_directe": SUCC_LD, "succ_ld_et_donations": SUCC_LD_DONATIONS,
                   "montaigne_hors_cantine": HORS_CANTINE, "z_total": z_total},
    "verification_avant": [{"candidat": k, "ok": ok, "recalcul": r, "publie": p} for k, ok, r, p in verif],
    "reprise_lignes_anciennes_valeurs": reprise_out,
    "lignes_touchees": TOUCHEES,
    "avant": AVANT, "apres": APRES_R, "variantes": VARIANTES,
}
json.dump(detail, open(os.path.join(ICI, "detail_r26.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

with open(os.path.join(ICI, "verification_avant_r26.txt"), "w", encoding="utf-8") as f:
    f.write("Contrôle du point de départ : soldes recalculés ligne à ligne sur la grille publiée du 26/11/2026\n\n")
    for k, ok, r, p in verif:
        f.write(f"{k:11s} {'conforme' if ok else 'ÉCART'} | solde {r['solde_2032']:9.3f} (publié {p['solde_2032']}) | "
                f"fragiles {r['solde_avec_fragiles']:9.3f} ({p['solde_avec_fragiles']}) | strict {r['solde_strict']:9.3f} "
                f"({p['solde_strict']}) | lettres {r['lettre']}/{r['lettre_avec_fragiles']} ({p['lettre']}/{p['lettre_avec_fragiles']}) | "
                f"idv {r['il_dit_vrai']['ecarts']}/{r['il_dit_vrai']['montants']} {r['il_dit_vrai']['lettre']} ({p['idv_ecarts']}/{p['idv_montants']} {p['idv_lettre']}) | "
                f"annoncé {r['solde_annonce']} n={r['annonces_chiffrees']} ({p['solde_annonce']})\n")
    f.write("\nLignes dépendantes recalculées avec les anciennes valeurs (50 600 €, 105 €, 1 502 €) :\n")
    for o in reprise_out:
        f.write(f"  {o['candidat']:11s} {o['ligne']:32s} {str(o['champ']):12s} recalcul {o['recalcul']:10.4f} publié {o['publie']} écart {o['ecart']}\n")

if __name__ == "__main__":
    print("Insee :", {an: round(d["cout_par_eqtp"], 1) for an, d in INSEE.items()})
    print("Contrôle de départ :", all(ok for _, ok, _, _ in verif))
    print(f"{'candidat':11s} {'solde avant':>11s} {'après':>9s} {'fragiles':>9s} {'strict':>9s} lettres  idv(avant->après)  annoncé (n)")
    for k in ORDRE:
        a, p = AVANT[k], APRES_R[k]
        print(f"{k:11s} {a['solde_2032']:11.3f} {p['solde_2032']:9.3f} {p['solde_avec_fragiles']:9.3f} {p['solde_strict']:9.3f} "
              f"{a['lettre']}{a['lettre_avec_fragiles']}->{p['lettre']}{p['lettre_avec_fragiles']}  "
              f"{a['il_dit_vrai']['lettre']}->{p['il_dit_vrai']['lettre']} {p['il_dit_vrai']['ecarts']}/{p['il_dit_vrai']['montants']} {p['il_dit_vrai']['taux']}  "
              f"{a['solde_annonce']}->{p['solde_annonce']} ({a['annonces_chiffrees']}->{p['annonces_chiffrees']})")
    for w in VARIANTES:
        print("VAR", w)
