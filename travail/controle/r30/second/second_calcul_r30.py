"""Second calcul de contrôle R30 (28/11/2026), écrit sans voir le premier.

Point de départ : controle/r30/entree/grille_r29.json. Consignes :
controle/r30/entree/consignes_second_calcul.md (décisions de Nicolas du
28/11/2026, 9 h 55 à 10 h 32). Sorties : second_calcul_r30.json (même dossier).

Lancement, depuis n'importe quel dossier : python3 -I second_calcul_r30.py
Bibliothèque standard seulement ; aucun accès au réseau.
"""
import copy
import importlib.util
import json
import os
import sys

sys.dont_write_bytecode = True     # aucun fichier écrit hors de ce dossier

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = os.path.normpath(os.path.join(ICI, "..", "..", ".."))
GRILLE = os.path.join(TRAVAIL, "controle", "r30", "entree", "grille_r29.json")
CALC2 = os.path.join(TRAVAIL, "simulateur", "calc2", "calc2.py")
SORTIE = os.path.join(ICI, "second_calcul_r30.json")

REF = 72.48          # chemin vers 3 % en 2032 (méthode, § 1)
POINT_PIB = 30.2     # Md€ par point de PIB 2026


def lettre_ca_tient(s):
    if s >= REF:
        return "A"
    if s >= REF / 2:
        return "B"
    if s >= 0:
        return "C"
    return "D"


def lettre_dit_vrai(t):
    if t < 0.10:
        return "A"
    if t < 0.25:
        return "B"
    if t <= 0.50:
        return "C"
    return "D"


# ---------------------------------------------------------------------------
# 1. Barème du simulateur de R. Glucksmann, lu dans le code de la page
#    (copie du 28/11/2026 : attente_sources/2026-11-28/b/glucks_monsalaire_index.js)
# ---------------------------------------------------------------------------
MF = 22404.2 / 12.0              # SMIC brut mensuel du modèle (1 867,02 €)
DM = MF * 1.093                  # nouveau SMIC brut au 1er septembre 2027 (2 040,65 €)
CN = 4000.0                      # plafond de la plage publiée, en net actuel
PSS = 48060.0 / 12.0
BP = [k * 0.9825 * MF for k in (1.4, 1.6, 2.0, 2.2, 2.6, 3.0)]
TX = [0.026, 0.081, 0.091, 0.091, 0.093, 0.093]


def cotisations(B):
    t = min(B, PSS)
    n = max(0.0, min(B, 8 * PSS) - PSS)
    return (B * 0.004 + t * (0.069 + 0.0315 + 0.0086) + n * (0.0864 + 0.0108)
            + (min(B, 8 * PSS) * 0.0014 if B > PSS else 0.0))


def assiette(B):
    return 0.9825 * min(B, 4 * PSS) + max(0.0, B - 4 * PSS)


def net_de_brut(B):
    return B - cotisations(B) - 0.097 * assiette(B)


def brut_de_net(N):
    lo, hi = (0.0, PSS) if N <= net_de_brut(PSS) else (PSS, 8 * PSS)
    for _ in range(200):
        m = 0.5 * (lo + hi)
        if net_de_brut(m) < N:
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi)


def csg_deductible_nouvelle(r):
    b, s = 0.0, 0.0
    for lim, t in zip(BP, TX):
        s += max(0.0, min(r, lim) - b) * t
        b = lim
    return s + max(0.0, r - BP[5]) * TX[5]


def baisse_csg(N, prolonge=False):
    """Baisse mensuelle de CSG pour un net actuel N (temps plein, non cadre).

    prolonge=False : barème du code, rien au-delà de 4 000 € net (lecture retenue
    au solde). prolonge=True : décroissance observée prolongée jusqu'à
    extinction (taux marginal de 9,3 % au-delà de 2,2 SMIC, celui de la
    dernière tranche publiée), sans plafond de 4 000 € (autre bout).
    """
    B2 = max(brut_de_net(N), DM)
    r = assiette(B2)
    if not prolonge:
        if N > CN or round(r * 100) > round(BP[5] * 100):
            return 0.0
        return 0.068 * r - csg_deductible_nouvelle(r)
    return max(0.0, 0.068 * r - csg_deductible_nouvelle(r))


# valeurs du code de la page (gainCsg), exécuté sous Node le 28/11/2026
CONTROLE_PAGE = {1478: 84.20739, 1501.94: 84.20739, 1600: 84.20739, 1650: 86.012462,
                 1700: 88.6189, 1800: 93.831777, 2000: 104.25753, 2200: 105.747272,
                 2500: 99.227219, 2800: 90.663207, 3000: 84.953867, 3300: 76.150266,
                 3500: 70.025699, 3800: 60.838849, 3999: 54.744904, 4000: 54.714281}
# hausse du net (SMIC et CSG) et gain mensuel de revenu disponible affichés par la page (ses barèmes)
PAGE_HAUSSE_NET = {1501.94: 197.640208, 1600: 99.580208, 1650: 86.012462, 2000: 104.25753, 2500: 99.227219,
                   3000: 84.953867, 3999: 54.744904, 4000: 54.714281}
PAGE_GAIN_MENSUEL = {1501.94: 139.7306, 1600: 90.1998, 1650: 84.1101, 2000: 92.4062, 2500: 84.9586,
                     3000: 62.0163, 3999: 39.9638, 4000: 39.9414}
for _n, _v in CONTROLE_PAGE.items():
    assert abs(baisse_csg(_n) - _v) < 1e-5, (_n, baisse_csg(_n), _v)

R_BP5 = 0.068 * BP[5] - csg_deductible_nouvelle(BP[5])
R_EXTINCTION = BP[5] + R_BP5 / (TX[5] - 0.068)          # assiette où la baisse s'éteint
B_EXTINCTION = R_EXTINCTION / 0.9825
N_EXTINCTION = net_de_brut(B_EXTINCTION)

# ---------------------------------------------------------------------------
# 2. Coût de la baisse de CSG (ligne G-CSG), calcul de l'auteur
#    coût = base de CSG sur les salaires x (baisse moyenne / CSG moyenne), par secteur
# ---------------------------------------------------------------------------
CSG_ACTIVITE = 107.1                       # DREES, 2024 (même base que A-brut et Z-CSG)
BASE_PRIVE = CSG_ACTIVITE * 2.0 / 3.0      # deux tiers sur les salaires du privé (CCSS, juin 2025)
BASE_PUBLIC = CSG_ACTIVITE * 0.183         # 18,3 % sur ceux du public (CCSS, juin 2025)
BASE_AUTRE_BOUT = 95.0                     # tout sauf les indépendants (autre bout de A-brut)

# Insee Première n° 2132 (octobre 2026), figure 4 : salaires nets mensuels en EQTP, privé, 2025
PRIVE_Q = [(0.1, 1519), (0.2, 1702), (0.3, 1861), (0.4, 2034), (0.5, 2238), (0.6, 2497),
           (0.7, 2850), (0.8, 3386), (0.9, 4441), (0.95, 5730), (0.99, 10552)]
PRIVE_BRUT_MOYEN = 3693.0                  # figure 1, brut moyen en EQTP
PRIVE_NET_MOYEN = 2797.0
SMIC_NET_2025 = 1426.0                     # Insee Première n° 2132, p. 2
# Insee Références 2026, fiche « Salaires dans la fonction publique », 2024, figures 1 et 2
PUBLIC_Q = [(0.1, 1730), (0.25, 2000), (0.5, 2450), (0.75, 3120), (0.9, 3950)]
PUBLIC_NET_MOYEN = 2740.0
SMIC_NET_REF = 1501.94                     # SMIC net au 1er décembre 2026 (décret n° 2026-1082)


def quantile(points):
    pts = sorted(points)

    def q(p):
        for (p0, x0), (p1, x1) in zip(pts, pts[1:]):
            if p <= p1:
                return x0 + (x1 - x0) * (p - p0) / (p1 - p0)
        return pts[-1][1]
    return q


def integrale(f, a, b, n=20000):
    h = (b - a) / n
    return sum(f(a + (i + 0.5) * h) for i in range(n)) * h


def baisse_moyenne_prive(prolonge, k=1.0):
    """Baisse moyenne par EQTP (€ par mois). Sous le 1er décile (1 519 €), tous
    les salaires sont sous le nouveau SMIC net : baisse du nouveau SMIC."""
    q = quantile(PRIVE_Q)
    bas = 0.1 * baisse_csg(DM_NET * 0.999, prolonge)  # au nouveau SMIC
    return bas + integrale(lambda p: baisse_csg(q(p) * k, prolonge), 0.1, 0.99)


DM_NET = net_de_brut(DM)    # net du nouveau SMIC avant baisse de CSG (1 615,37 €)


def public_points():
    """Quantiles publiés, plus deux bornes de l'auteur : q(0) = SMIC net 2025
    (1 426 €, plancher), q(1) calé pour retrouver le salaire net moyen (2 740 €)."""
    pts = [(0.0, SMIC_NET_2025)] + PUBLIC_Q
    m = sum((p1 - p0) * (x0 + x1) / 2 for (p0, x0), (p1, x1) in zip(pts, pts[1:]))
    q1 = 2 * (PUBLIC_NET_MOYEN - m) / 0.1 - PUBLIC_Q[-1][1]
    return pts + [(1.0, q1)], q1


def baisse_moyenne_public(prolonge):
    pts, _ = public_points()
    q = quantile(pts)
    return integrale(lambda p: baisse_csg(q(p), prolonge), 0.0, 1.0)


SMIC_BRUT_REF_ = 1897.35
CSG_MOY_PRIVE = 0.092 * 0.9825 * PRIVE_BRUT_MOYEN         # CSG moyenne par EQTP, € par mois
CSG_MOY_PUBLIC = 0.092 * assiette(brut_de_net(PUBLIC_NET_MOYEN))

part = {}
for nom, f, c in (("prive", baisse_moyenne_prive, CSG_MOY_PRIVE), ("public", baisse_moyenne_public, CSG_MOY_PUBLIC)):
    for pro in (False, True):
        b = f(pro)
        part[(nom, pro)] = dict(baisse_moyenne=b, csg_moyenne=c, part=b / c)
part_prive_smic = baisse_moyenne_prive(False, SMIC_NET_REF / SMIC_NET_2025) / CSG_MOY_PRIVE
part_prive_smic_pro = baisse_moyenne_prive(True, SMIC_NET_REF / SMIC_NET_2025) / CSG_MOY_PRIVE

cout_csg_retenu = part[("prive", False)]["part"] * BASE_PRIVE + part[("public", False)]["part"] * BASE_PUBLIC
extra = BASE_AUTRE_BOUT - BASE_PRIVE - BASE_PUBLIC
cout_csg_autre = (part[("prive", True)]["part"] * (BASE_PRIVE + extra)
                  + part[("public", True)]["part"] * BASE_PUBLIC)
def cout_seuils_indexes(facteur):
    """Sensibilité : seuils du barème multipliés par facteur (réindexation sur un autre SMIC)."""
    global BP
    sauve = BP
    BP = [x * facteur for x in sauve]
    try:
        c = (baisse_moyenne_prive(False) / CSG_MOY_PRIVE) * BASE_PRIVE + (baisse_moyenne_public(False) / CSG_MOY_PUBLIC) * BASE_PUBLIC
    finally:
        BP = sauve
    return c


sensib = {
    "seuils réindexés sur le SMIC du 1er décembre 2026 (1 897,35 €)": cout_seuils_indexes(SMIC_BRUT_REF_ / MF),
    "seuils réindexés sur le nouveau SMIC (2 040,65 €)": cout_seuils_indexes(DM / MF),
    "prolongation seule (base 91,0)": part[("prive", True)]["part"] * BASE_PRIVE + part[("public", True)]["part"] * BASE_PUBLIC,
    "base 95,0 seule (plafond de 4 000 €)": part[("prive", False)]["part"] * (BASE_PRIVE + extra) + part[("public", False)]["part"] * BASE_PUBLIC,
    "privé placé au SMIC du 1er décembre 2026 (plafond)": part_prive_smic * BASE_PRIVE + part[("public", False)]["part"] * BASE_PUBLIC,
    "privé placé au SMIC du 1er décembre 2026 (autre bout)": part_prive_smic_pro * (BASE_PRIVE + extra) + part[("public", True)]["part"] * BASE_PUBLIC,
    "CSG moyenne du privé recalculée par le modèle (net moyen 2 797 €)": (
        part[("prive", False)]["baisse_moyenne"] / (0.092 * assiette(brut_de_net(PRIVE_NET_MOYEN)))) * BASE_PRIVE
        + part[("public", False)]["part"] * BASE_PUBLIC,
}

# ---------------------------------------------------------------------------
# 3. Hausse du SMIC brut (ligne G-SMIC) : règle de proportion de Mélenchon
# ---------------------------------------------------------------------------
MONTAIGNE_MD, MONTAIGNE_HAUSSE = 19.2, 0.1439       # Institut Montaigne, 2024
SMIC_BRUT_REF, SMIC_BRUT_AVANT = 1897.35, 1867.02     # 1er décembre 2026 ; juin 2026
SMIC_BRUT_GLK = 2040.65                               # simulateur, 1er septembre 2027
h_ref = SMIC_BRUT_GLK / SMIC_BRUT_REF - 1
h_avant = SMIC_BRUT_GLK / SMIC_BRUT_AVANT - 1
smic_retenu = MONTAIGNE_MD * h_ref / MONTAIGNE_HAUSSE
smic_autre = MONTAIGNE_MD * h_avant / MONTAIGNE_HAUSSE

# ---------------------------------------------------------------------------
# 4. Plus-values latentes transmises par héritage (Terra Nova, 2022, p. 11)
# ---------------------------------------------------------------------------
TN_BASE, TN_TAUX, TN_DMTG = 15.0, 0.20, 0.30
pv_latentes = TN_BASE * TN_TAUX * (1 - TN_DMTG)        # 2,1 Md€ (note 36)

# ---------------------------------------------------------------------------
# 5. Lignes touchées
# ---------------------------------------------------------------------------
G = json.load(open(GRILLE, encoding="utf-8"))
C = G["candidats"]


def ligne(cand, i):
    for k in C[cand]["composantes"]:
        if k["id"] == i:
            return k
    raise KeyError((cand, i))


def r3(x):
    return round(x, 3)


lignes = {}
# Philippe A5 (décision 1)
K = {c: copy.deepcopy(C[c]["composantes"]) for c in ("philippe", "attal", "glucksmann", "tondelier")}
for k in K["philippe"]:
    if k["id"] == "A5":
        k.update(libelle="Enseignants +20 % en moyenne sur le quinquennat (non chiffré par le candidat)",
                 montant_candidat=None, categorie="chiffrage de l'auteur",
                 retenu=-5.1, favorable=-5.1, defavorable=-7.3, milieu=-5.1, annonce_2032=0.0,
                 traitement="correction de fait (décision du 28/11/2026) : les « 2,5 à 3 Md€ » sont ceux de "
                 "l'entourage de G. Attal (L'Essentiel de l'Éco, 27/08/2026 : « Édouard Philippe n'a produit "
                 "aucun chiffrage ») ; mesure précise non chiffrée par le candidat (§ 2, règle 5), comptée au "
                 "repère commun : Institut Montaigne (2022), +20 % modulés selon la carrière, 5,1 en estimation "
                 "basse (§ 2, règle 6), 7,3 à l'autre bout (+20 % à tous les enseignants en activité) ; aucun "
                 "montant du candidat : pas de confrontation ; R30")
        lignes["philippe/A5"] = k

# Attal (décisions 2 à 4)
attal_ens = dict(id="A-ens", libelle="Enseignants : +200 € nets par mois dès la rentrée 2027, jusqu'à +500 € en milieu "
                 "de carrière (2,5 à 3 Md€, entourage)", nature="coût", montant_candidat="2,5 à 3",
                 categorie="coût du candidat", retenu=-3.0, favorable=-2.5, defavorable=-3.0, milieu=-3.0,
                 fragile=False, annonce_2032=-2.75,
                 source="attalpresident.fr, mesure du 01/09/2026 (copie du 28/11/2026) ; L'Essentiel de l'Éco, "
                 "27/08/2026 ; Public Sénat, 25/08/2026 et 31/08/2026 ; AFP (La Gazette France), 25/08/2026",
                 traitement="coût de l'entourage « entre 2,5 et 3 milliards d'euros » par an (L'Essentiel de l'Éco, "
                 "27/08/2026), 2,5 (Public Sénat et AFP, 25/08/2026 ; Public Sénat, 31/08/2026) : fourchette du "
                 "candidat, bout le moins favorable au solde, 3 (§ 2, règle 7), 2,5 à l'autre bout ; compté en "
                 "entier (§ 2, règle 5) ; financement « notamment par des économies sur les dépenses sociales » non "
                 "détaillé, non crédité ; non confronté, comme G-ens : le repère commun (Institut Montaigne, 2022) "
                 "ne couvre que le plancher pour tous, la part modulée jusqu'à 500 € n'a pas de paramètre publié ; "
                 "annonce : milieu de la fourchette, 2,75 ; R30")
attal_eau = dict(id="A-eau", libelle="Plan eau : 600 M€ de crédits redéployés (400 du Plan eau, 200 du Fonds vert)",
                 nature="neutre", montant_candidat=0.6, categorie="neutre", retenu=0.0, favorable=0.0,
                 defavorable=0.0, milieu=0.0, fragile=False, annonce_2032=0.0,
                 source="attalpresident.fr, mesure du 10/08/2026 (copie du 28/11/2026)",
                 traitement="crédits existants nommés, changés d'affectation (levier précis) : effet nul ; prêts de "
                 "la Banque des Territoires remboursés sur la durée des ouvrages : sans effet retenu ; R30")
attal_geo_a = dict(id="A-geo", libelle="Géoénergie : subventions doublées, portées à 160 M€ par an dès 2027 "
                   "(« sans dépense supplémentaire »)", nature="coût", montant_candidat=0.16,
                   categorie="autofinancement non crédité", retenu=-0.08, favorable=0.0, defavorable=-0.08,
                   milieu=-0.08, fragile=False, annonce_2032=0.0,
                   source="attalpresident.fr, mesure du 25/06/2026 (copie du 28/11/2026)",
                   traitement="lecture (a), non arbitrée : hausse de 160 - 80 = 0,08 (niveau actuel déduit du "
                   "doublement, calcul de l'auteur sur les chiffres du candidat ; niveau de 2026 non trouvé dans "
                   "une source officielle) ; financement par des budgets sous-consommés « notamment la biomasse » : "
                   "liste ouverte, non crédité ; annonce : zéro, « sans dépense supplémentaire » selon le candidat ; R30")
attal_geo_b = dict(attal_geo_a, categorie="neutre", nature="neutre", retenu=0.0, favorable=0.0, defavorable=0.0,
                   milieu=0.0, traitement="lecture (b), non arbitrée : effet nul (redéploiement de crédits "
                   "sous-consommés) ; R30")

# Glucksmann (décisions 5 à 8)
for k in K["glucksmann"]:
    if k["id"] == "G-SMIC":
        k.update(libelle="SMIC brut porté à 2 040,65 € au 1er septembre 2027 (1 700 € net avec la baisse de CSG)",
                 source="monsalaire.glucks2027.fr (code de la page, copie du 28/11/2026) ; Institut Montaigne (2024)",
                 retenu=-r3(smic_retenu), favorable=-r3(smic_retenu), defavorable=-r3(smic_autre),
                 milieu=-r3(smic_retenu),
                 traitement="hausse du SMIC brut du simulateur : 2 040,65 € (22 404,2 / 12 x 1,093) ; même règle "
                 "de proportion que chez Mélenchon : Institut Montaigne (2024), 19,2 Md€ pour +14,39 %% ; "
                 "+%.2f %% depuis 1 897,35 € brut (1er décembre 2026) : 19,2 x %.4f / 14,39 = %.2f ; autre bout "
                 "+%.2f %% depuis 1 867,02 € : %.2f ; aucune mesure du candidat sur le point d'indice : masse "
                 "publique comprise ; R30" % (100 * h_ref, 100 * h_ref, smic_retenu, 100 * h_avant, smic_autre))
        lignes["glucksmann/G-SMIC"] = k
    if k["id"] == "G-succ":
        k.update(libelle="Successions de plus de 2 M€ (taux marginaux) et pacte Dutreil dégressif : 15 Md€ annoncés "
                 "pour la taxation des successions du 1 %", nature="recette", categorie="non vérifiable floue",
                 retenu=0, favorable=r3(15.0 - pv_latentes), defavorable=0, milieu=0, annonce_2032=0.0,
                 source="Public Sénat, 24/08/2026 (15 Md€) ; monsalaire.glucks2027.fr, « Comment c'est financé » "
                 "(copie du 28/11/2026)",
                 traitement="n'est plus neutre : la mesure de salaire qu'elle finance est chiffrée à part (G-SMIC, "
                 "G-CSG) ; hausse des droits au-delà de 2 M€ et réforme du pacte Dutreil sans taux ni paramètre : "
                 "lignes floues, non créditées (§ 2, règle 3) ; créditée au bout favorable pour 15 moins les "
                 "plus-values latentes comptées à part (%.1f) = %.1f ; confrontation gardée (CAE, 2021 : 9 à 19 Md€, "
                 "écart 0 à 6) ; annonce : zéro, recette affectée par le candidat à la mesure de salaire ; R30"
                 % (pv_latentes, 15.0 - pv_latentes))
        lignes["glucksmann/G-succ"] = k
g_csg = dict(id="G-CSG", libelle="Baisse de la CSG des salariés jusqu'à 4 000 € net par mois (barème du simulateur)",
             nature="coût", montant_candidat=None, categorie="chiffrage de l'auteur",
             retenu=-r3(cout_csg_retenu), favorable=-r3(cout_csg_retenu), defavorable=-r3(cout_csg_autre),
             milieu=-r3(cout_csg_retenu), fragile=False, annonce_2032=0.0,
             source="monsalaire.glucks2027.fr (code de la page, copie du 28/11/2026) ; Insee Première n° 2132 "
             "(2026), figures 1 et 4 ; Insee Références 2026, fiche « Salaires dans la fonction publique » (2024), "
             "figures 1 et 2 ; DREES (2024) et CCSS (juin 2025), base de la ligne A-brut",
             traitement="calcul de l'auteur (§ 2, règle 5) : coût = base de CSG sur les salaires x baisse moyenne / "
             "CSG moyenne, par secteur ; privé %.4f x 71,40 ; public %.4f x 19,60 ; total %.2f ; rien au-delà de "
             "4 000 € net (lecture la plus favorable, § 2, règle 6) ; autre bout %.2f : décroissance prolongée "
             "jusqu'à extinction (%.0f € net) et base de 95,0 ; effets sur l'impôt sur le revenu et la prime "
             "d'activité non comptés (§ 2, règle 11) ; R30"
             % (part[("prive", False)]["part"], part[("public", False)]["part"], cout_csg_retenu, cout_csg_autre,
                N_EXTINCTION))
g_pv = dict(id="G-pvlat", libelle="Imposition des plus-values latentes transmises par héritage",
            nature="recette", montant_candidat=None, categorie="chiffrage de l'auteur",
            retenu=r3(pv_latentes), favorable=r3(pv_latentes), defavorable=0.0, milieu=r3(pv_latentes),
            fragile=False, annonce_2032=0.0,
            source="Terra Nova, G. Hannezo, 09/02/2022, p. 1, 10 et 11 (note 36)",
            traitement="levier identifié, taux non dit ; chiffrage d'un tiers, promoteur de la mesure (Terra Nova, "
            "2022) : base annuelle taxable des seules successions 15 Md€, taux moyen 20 %, droits de mutation "
            "imputés à 30 % : 15 x 0,2 x (1 - 0,3) = 2,1, rendement « de croisière » ; autre bout 0 : taux non dit "
            "par le candidat, montée en charge non publiée (traitement prévu à défaut de chiffrage) ; l'ordre de "
            "grandeur de 4,5 transposé des États-Unis (p. 10) vise une mesure plus large (donations, tous "
            "patrimoines) et n'est pas retenu ; R30")
import re as _re
for _k in [k for k in K["glucksmann"] if k["id"] in ("G-SMIC", "G-succ")] + [g_csg]:
    _k["traitement"] = _re.sub(r"(\d)\.(\d)", r"\1,\2", _k["traitement"])
lignes["glucksmann/G-CSG"] = g_csg
lignes["glucksmann/G-pvlat"] = g_pv
K["glucksmann"].append(g_csg)
K["glucksmann"].append(g_pv)

# Tondelier (décision 10)
for k in K["tondelier"]:
    if k["id"] == "T-Cope":
        k.update(defavorable=5.7, source="Cour des comptes, observations définitives S2026-0514 (juin 2026), "
                 "p. 8, 11, 27, 30, 31 et 43",
                 traitement="7,1 Md€ par an en moyenne de 2019 à 2024, à comportement constant, série fiabilisée "
                 "avec la DLF (Cour des comptes, juin 2026, p. 27, 30-31 et 43 ; « autour de 7 Md€ » dans la "
                 "synthèse, p. 8), valeur sourcée la plus favorable ; autre bout 5,7 Md€ pour 2025 (PLF 2026, "
                 "chiffre de la DLF cité par la Cour, p. 8 et 11), à la place des 5 Md€ de 2019 ; R30")
        lignes["tondelier/T-Cope"] = k

K_attal_a = K["attal"] + [attal_ens, attal_eau, attal_geo_a]
K_attal_b = K["attal"] + [copy.deepcopy(attal_ens), copy.deepcopy(attal_eau), attal_geo_b]
lignes["attal/A-ens"] = attal_ens
lignes["attal/A-eau"] = attal_eau
lignes["attal/A-geo (lecture a)"] = attal_geo_a
lignes["attal/A-geo (lecture b)"] = attal_geo_b

# ---------------------------------------------------------------------------
# 6. Soldes, variantes, lettres
# ---------------------------------------------------------------------------
AUT = ("chiffrage de l'auteur", "calcul de l'auteur")


def val(k, mode):
    r = k.get("retenu") or 0
    c = k["categorie"]
    if mode in ("floues", "floues+totaux"):
        if c == "non vérifiable floue":
            return k.get("favorable") or 0
        if "si_floues_creditees" in k:
            return k["si_floues_creditees"]
    if mode in ("totaux", "floues+totaux") and c == "non rattaché":
        return k.get("favorable") or 0
    if mode == "strict":
        return r - (k.get("strict_sortie") or 0)
    if mode == "milieu" and c == "confrontée":
        return k["milieu"] if k.get("milieu") is not None else r
    if mode == "max" and c == "confrontée":
        return k["ecart_max_applique"] if k.get("ecart_max_applique") is not None else r
    if mode == "auteur" and c in AUT:
        return k["defavorable"] if k.get("defavorable") is not None else r
    return r


def soldes(KK, mode=None, remplace=None):
    remplace = remplace or {}
    s = sf = 0.0
    for k in KK:
        v = remplace[k["id"]] if k["id"] in remplace else val(k, mode)
        sf += v
        if not k.get("fragile"):
            s += v
    return round(s, 2), round(sf, 2)


GENERIQUES = [("floues créditées au montant du candidat", "floues"),
              ("totaux non détaillés crédités", "totaux"),
              ("solde strict : économies et recettes créditées au seul chiffre du candidat retirées", "strict"),
              ("floues et totaux non détaillés crédités", "floues+totaux"),
              ("écarts confrontés au milieu", "milieu"),
              ("écarts confrontés au maximum", "max"),
              ("chiffrages de l'auteur à l'autre bout", "auteur")]


def specifiques(cand, KK):
    out = []
    if cand == "philippe":
        out.append(("Retraites à 30 Md€ (année pleine, après 2032)", None, {"A1": 30.0}))
        out.append(("150 Md€ lus comme un cumul sur cinq ans : rien ne reste hors croissance, retraites et postes (0)", None, {"P-total": 0.0}))
    if cand == "attal":
        out.append(("Total de 150 Md€ crédité en entier (138 hors postes et chômage)", None, {"A-total": 138.0}))
        out.append(("150 Md€ lus comme un cumul sur cinq ans, crédités (12)", None, {"A-total": 12.0}))
    if cand == "glucksmann":
        out.append(("Contribution de 50 étalée sur cinq ans (+10)", None, {"G-cepic": 10.0}))
        out.append(("Chèque énergie annuel (-5)", None, {"G-cheque": -5.0}))
        out.append(("SMIC à 1 600 € en deux ans (annonce précédente, 8,6), à la place de G-SMIC", None, {"G-SMIC": -8.6}))
        out.append(("Baisse de CSG prolongée au-delà de 4 000 € net, base 91,0", None, {"G-CSG": -round(sensib["prolongation seule (base 91,0)"], 3)}))
        out.append(("Plus-values latentes non créditées (0)", None, {"G-pvlat": 0.0}))
        out.append(("Successions (15) créditées en entier, plus-values latentes comprises", None, {"G-succ": 15.0, "G-pvlat": 0.0}))
    return out


def recopie_specifiques_tondelier(cand):
    """Variantes propres de Tondelier : aucune ligne qu'elles touchent ne change en R30
    (T-Cope garde 7,1 au solde) ; elles sont reprises de R29, avec leurs soldes."""
    return [v for v in C[cand]["variantes"] if v["variante"] not in dict(GENERIQUES)]


def ligne_variante(nom, s, s0):
    return dict(variante=nom, solde=s[0], lettre=lettre_ca_tient(s[0]), solde_avec_fragiles=s[1],
                lettre_avec_fragiles=lettre_ca_tient(s[1]),
                change_la_lettre=lettre_ca_tient(s[0]) != lettre_ca_tient(s0[0]),
                change_la_lettre_avec_fragiles=lettre_ca_tient(s[1]) != lettre_ca_tient(s0[1]))


def il_dit_vrai(cand):
    I = copy.deepcopy(C[cand]["il_dit_vrai"])
    L = I["lignes"]
    if len(L) < 3:
        return dict(lignes_confrontees=len(L), lignes=L, lettre="rien à vérifier", mention="moins de 3 montants confrontés")
    m = sum(x["montant"] for x in L)
    e0 = sum(x["ecart_min"] for x in L)
    e1 = sum(x["ecart_max"] for x in L)
    return dict(lignes_confrontees=len(L), lignes=L, montant_confronte=round(m, 2), ecarts_min=round(e0, 2),
                taux=round(e0 / m, 5), lettre=lettre_dit_vrai(e0 / m),
                taux_milieu=round((e0 + e1) / 2 / m, 5), lettre_milieu=lettre_dit_vrai((e0 + e1) / 2 / m),
                taux_max=round(e1 / m, 5), lettre_max=lettre_dit_vrai(e1 / m))


NON_DETAILLE = ("non vérifiable floue", "non rattaché", "non créditée (mécanisme)", "retour mécanique non crédité",
                "croissance", "autofinancement non crédité", "hors programme")
POSTE_REPERE = {("philippe", "A1"), ("philippe", "A2"), ("philippe", "A5"), ("retailleau", "F9")}
POSTES = ("économies et recettes non détaillées ou non créditées", "mesures juridiquement fragiles",
          "chiffres corrigés par un repère", "mesures que le candidat ne chiffre pas", "autres lectures de l'auteur")


def annonce(cand, KK, solde):
    tot, n, postes = 0.0, 0, {p: 0.0 for p in POSTES}
    for k in KK:
        a = k.get("annonce_2032")
        m = k.get("montant_candidat")
        chiffre = isinstance(m, (int, float, str)) and m not in ("", None) and k.get("categorie") != "hors programme"
        compte = chiffre and k.get("categorie") != "neutre"
        if a is None:
            continue
        v = 0.0 if k.get("fragile") else (k.get("retenu") or 0.0)
        if chiffre:
            tot += a
            n += compte
        d = a - v
        if k.get("fragile"):
            postes["mesures juridiquement fragiles"] += d
        elif not chiffre:
            postes["mesures que le candidat ne chiffre pas"] += d
        elif k.get("categorie") in NON_DETAILLE:
            postes["économies et recettes non détaillées ou non créditées"] += d
        elif k.get("categorie") == "confrontée" or (cand, k["id"]) in POSTE_REPERE:
            postes["chiffres corrigés par un repère"] += d
        else:
            postes["autres lectures de l'auteur"] += d
    tot = round(tot, 2)
    ec = round(tot - solde, 2)
    postes = {p: round(x, 2) for p, x in postes.items()}
    assert abs(sum(postes.values()) - ec) < 0.05, (cand, ec, postes)
    if n < 3:
        return dict(solde_md=None, annonces_chiffrees=n, mention="trop peu d'annonces chiffrées")
    return dict(solde_md=tot, annonces_chiffrees=n, ecart_md=ec, postes=postes)


# contrôle de la reproduction : R29 retrouvé à l'identique avant les changements
for cand in ("philippe", "attal", "glucksmann", "tondelier"):
    KK = C[cand]["composantes"]
    s0 = soldes(KK)
    assert s0 == (C[cand]["solde_2032"], C[cand]["solde_avec_fragiles"]), cand
    for nom, mode in GENERIQUES:
        v = [x for x in C[cand]["variantes"] if x["variante"] == nom][0]
        assert soldes(KK, mode) == (v["solde"], v["solde_avec_fragiles"]), (cand, nom)
    for nom, _, rem in specifiques(cand, KK):
        v = [x for x in C[cand]["variantes"] if x["variante"].startswith(nom[:25])]
        if v and not nom.startswith(("Baisse de CSG", "Plus-values", "Successions")):
            assert soldes(KK, None, rem) == (v[0]["solde"], v[0]["solde_avec_fragiles"]), (cand, nom)
    a0 = annonce(cand, KK, C[cand]["solde_2032"])
    r0 = C[cand]["solde_annonce"]
    assert a0["solde_md"] == r0["solde_md"] and a0["annonces_chiffrees"] == r0["annonces_chiffrees"], (cand, a0, r0)
    if r0.get("postes"):
        assert a0["postes"] == r0["postes"], (cand, a0, r0)


def bilan(cand, KK, etiquette=None):
    s0 = soldes(KK)
    var = [ligne_variante(nom, soldes(KK, mode), s0) for nom, mode in GENERIQUES]
    if cand == "tondelier":
        var += recopie_specifiques_tondelier(cand)
    else:
        var += [ligne_variante(nom, soldes(KK, None, rem), s0) for nom, _, rem in specifiques(cand, KK)]
    st = soldes(KK, "strict")
    return dict(
        lecture=etiquette,
        solde_2032=s0[0], solde_2032_points=round(s0[0] / POINT_PIB, 2), ca_tient=lettre_ca_tient(s0[0]),
        solde_avec_fragiles=s0[1], solde_avec_fragiles_points=round(s0[1] / POINT_PIB, 2),
        ca_tient_avec_fragiles=lettre_ca_tient(s0[1]),
        solde_strict=st[0], solde_strict_avec_fragiles=st[1],
        il_dit_vrai=il_dit_vrai(cand),
        variantes=var,
        variantes_qui_changent_la_lettre=[v["variante"] for v in var if v["change_la_lettre"] or v["change_la_lettre_avec_fragiles"]],
        solde_annonce=annonce(cand, KK, s0[0]),
        r29=dict(solde_2032=C[cand]["solde_2032"], solde_avec_fragiles=C[cand]["solde_avec_fragiles"],
                 ca_tient=C[cand]["ca_tient"], ca_tient_avec_fragiles=C[cand]["ca_tient_avec_fragiles"],
                 il_dit_vrai=C[cand]["il_dit_vrai"]["lettre"], solde_annonce=C[cand]["solde_annonce"].get("solde_md")))


resultats = {
    "philippe": bilan("philippe", K["philippe"]),
    "attal": {"lecture_a_geoenergie_cout_comptee": bilan("attal", K_attal_a, "a"),
              "lecture_b_geoenergie_effet_nul": bilan("attal", K_attal_b, "b")},
    "glucksmann": bilan("glucksmann", K["glucksmann"]),
    "tondelier": bilan("tondelier", K["tondelier"]),
}

# ---------------------------------------------------------------------------
# 7. « Et pour moi ? » : calc2.py modifié, dix situations de contrôle
# ---------------------------------------------------------------------------
spec = importlib.util.spec_from_file_location("calc2", CALC2)
calc2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc2)
SITUATIONS = [1501.94, 1600, 1650, 2000, 2500, 3000, 3999, 4000, 4001, 6000]
controle = []
for N in SITUATIONS:
    inp = dict(situation="salarie_non_cadre", couple=False, enfants=0, revenu1=N, age65=False,
               carburant="gazole", litres=0, facture=0)
    r = calc2.simulate(inp)
    p0 = calc2.make_salarie(float(N), False)
    p1 = calc2.t_glucksmann([p0], False)[0]
    d_net = p1["net_m"] - p0["net_m"]
    if N in PAGE_HAUSSE_NET:
        assert abs(d_net - PAGE_HAUSSE_NET[N]) < 1e-4, (N, d_net)
    controle.append(dict(
        net_mensuel=N, niveau="paramètres publiés" if N <= CN else "lecture de l'auteur (pas de baisse au-delà de 4 000 € net)",
        brut_avant=round(p0["B"], 2), brut_apres=round(p1["B"], 2),
        hausse_nette_mensuelle=round(d_net, 2), dont_baisse_csg_mensuelle=round(baisse_csg(N), 2),
        gain_annuel=round(r["candidats"]["glucksmann"]["min"], 2),
        gain_annuel_max=round(r["candidats"]["glucksmann"]["max"], 2),
        base_prime_activite_annuelle=round(r["base"]["pa"], 2), base_impot_annuel=round(r["base"]["ir"], 2),
        gain_annuel_affiche_par_la_page=(round(12 * PAGE_GAIN_MENSUEL[N], 2) if N in PAGE_GAIN_MENSUEL else None)))

sortie = dict(
    date="2026-11-28", calcul="second calcul de contrôle R30, écrit sans voir le premier",
    point_de_depart="controle/r30/entree/grille_r29.json",
    reproduction_r29="soldes, variantes génériques, variantes propres et solde annoncé de R29 retrouvés à l'identique pour les quatre candidats avant les changements",
    resultats=resultats,
    lignes_touchees=lignes,
    calculs=dict(
        g_smic=dict(hausse_depuis_1897_35=round(h_ref, 6), retenu=round(smic_retenu, 3),
                    hausse_depuis_1867_02=round(h_avant, 6), autre_bout=round(smic_autre, 3)),
        g_csg=dict(
            bareme=dict(smic_brut_modele=round(MF, 4), nouveau_smic_brut=round(DM, 4), net_du_nouveau_smic_avant_baisse=round(DM_NET, 2),
                        seuils_assiette=[round(x, 2) for x in BP], taux=TX, baisse_au_nouveau_smic=round(baisse_csg(1501.94), 4),
                        baisse_a_4000=round(baisse_csg(4000), 4), baisse_au_seuil_3_smic=round(R_BP5, 4),
                        extinction_assiette=round(R_EXTINCTION, 2), extinction_brut=round(B_EXTINCTION, 2),
                        extinction_net=round(N_EXTINCTION, 2)),
            formule="coût = sum_secteur base_CSG_secteur x (baisse moyenne par EQTP / CSG moyenne par EQTP) ; baisse moyenne = intégrale sur p de baisse(q(p)), q interpolé entre les quantiles publiés",
            prive={("plafond" if not pro else "prolongation"): dict(baisse_moyenne=round(part[("prive", pro)]["baisse_moyenne"], 4),
                   csg_moyenne=round(part[("prive", pro)]["csg_moyenne"], 4), part=round(part[("prive", pro)]["part"], 5)) for pro in (False, True)},
            public={("plafond" if not pro else "prolongation"): dict(baisse_moyenne=round(part[("public", pro)]["baisse_moyenne"], 4),
                    csg_moyenne=round(part[("public", pro)]["csg_moyenne"], 4), part=round(part[("public", pro)]["part"], 5)) for pro in (False, True)},
            public_q1_cale=round(public_points()[1], 1),
            bases=dict(prive=round(BASE_PRIVE, 4), public=round(BASE_PUBLIC, 4), total=round(BASE_PRIVE + BASE_PUBLIC, 4), autre_bout=BASE_AUTRE_BOUT),
            eqtp_implicites_millions=dict(prive=round(BASE_PRIVE * 1e3 / (12 * CSG_MOY_PRIVE), 2), public=round(BASE_PUBLIC * 1e3 / (12 * CSG_MOY_PUBLIC), 2)),
            retenu=round(cout_csg_retenu, 3), autre_bout=round(cout_csg_autre, 3),
            sensibilites={k: round(v, 3) for k, v in sensib.items()}),
        g_pvlat=dict(formule="15 x 0,2 x (1 - 0,3)", retenu=round(pv_latentes, 3), autre_bout=0.0)),
    et_pour_moi=dict(fichier="simulateur/calc2/calc2.py (t_glucksmann)", situations=controle),
)
CAS_SANS_REGLE = [
    "Attal, A-ens : le haut de la fourchette (3 Md€) n'est rapporté que par un titre (L'Essentiel de l'Éco) ; 2,5 Md€ l'est par trois (Public Sénat deux fois, AFP). Si la règle des deux sources (§ 4) s'applique bout par bout, seul 2,5 vaut : solde +0,5 (-86,35 en lecture a, -86,27 en lecture b), aucune lettre ne change.",
    "Attal, A-ens : contrôle du seul plancher (+200 € nets pour tous) contre le repère commun non fait, comme pour G-ens ; indication : 200 € font 6,5 % du salaire net moyen des enseignants de 2024 (3 090 €, DEPP, cité par L'Essentiel de l'Éco), soit environ 2,4 Md€ sur les 7,3 Md€ de Montaigne pour +20 % (salaires de 2019) : sous la fourchette de l'entourage ; non utilisé.",
    "Attal, A-geo : lecture (a) ou (b), non arbitrée ; niveau de 2026 des subventions à la géoénergie non trouvé (80 M€ déduits du doublement).",
    "Glucksmann, G-CSG : distributions prises telles que publiées (privé 2025, public 2024), sans revalorisation, comme la base de CSG de 2024 ; placées au SMIC du 1er décembre 2026, le coût baisse de 0,31 (21,67).",
    "Glucksmann, G-CSG : seuils du barème en euros du modèle (multiples du SMIC de juin 2026, 1 867,02 €), comme dans le code ; réindexés sur le SMIC du 1er décembre 2026 : 22,33 ; sur le nouveau SMIC : 23,79.",
    "Glucksmann, G-CSG : net en EQTP de l'Insee (après contributions salariales de complémentaire santé et de prévoyance) lu comme le net du simulateur (sans mutuelle) ; CSG moyenne du privé tirée du brut moyen publié (3 693 €) ; recalculée par le modèle sur le net moyen : 22,75.",
    "Glucksmann, G-CSG : temps partiel : la distribution en EQTP revient à proratiser les seuils ; la page ne vaut que pour le temps plein et ne dit rien du temps partiel.",
    "Glucksmann, G-CSG : agents publics traités avec le modèle de cotisations du privé non cadre ; bornes de la distribution publique de l'auteur : q(0) = 1 426 € (SMIC net 2025), q(1) = 6 444 € calé sur le net moyen ; apprentis et stagiaires sous le SMIC comptés à la baisse du nouveau SMIC, leur exonération de CSG non isolée.",
    "Glucksmann, G-CSG : l'autre bout cumule la prolongation (décision 5) et la base de 95,0 (autre bout de A-brut) : 23,75 ; prolongation seule : 22,77 ; base de 95,0 seule : 22,93.",
    "Glucksmann, G-pvlat : chiffrage d'un promoteur (Terra Nova, 2022) fait sur ses propres paramètres (taux de 20 %, anciens redevables de l'ISF, droits imputés à 30 %), le candidat ne donnant pas de taux ; niveau de 2032 d'un rendement « de croisière » perçu à la revente, montée en charge non trouvée ; autre bout 0 (traitement prévu à défaut de chiffrage) ou 2,0 (« autour de 2 milliards ») ; chiffre de 2022 non revalorisé ; interaction avec la hausse des droits de succession non chiffrée.",
    "Glucksmann, G-succ : ligne floue (règle 3) ou total sans les mesures qui le composent (règle 4) : la lettre ne change dans aucun cas ; confrontation au repère du CAE gardée ; annonce comptée zéro (recette affectée par le candidat à la mesure de salaire), +15 sinon (solde annoncé -31,0) ; comptée parmi les annonces chiffrées (5), 4 si elle ne l'était pas.",
    "Glucksmann, prime d'activité (décision 8) : aucune ligne n'en résulte (la règle 11 ne compte ni la baisse mécanique de la prime ni son retour ; repère du SMIC pris tel qu'écrit) ; mais le contenu du repère de l'Institut Montaigne (19,2 Md€) pour la prime d'activité n'est pas dans les copies locales : s'il déduit une économie de prime, le recalibrage la reprendrait ; le code de la page ajoute 45 € au montant forfaitaire (personne seule), paramètre absent du texte, ni chiffré au solde ni appliqué dans « Et pour moi ? ».",
    "Glucksmann, variante « SMIC à 1 600 € en deux ans (annonce précédente, 8,6) » : gardée telle quelle à la place de G-SMIC, son sens a changé (la hausse publiée est en brut, avec une baisse de CSG à part) ; à garder ou retirer par la production.",
]
sortie["cas_sans_regle"] = CAS_SANS_REGLE
json.dump(sortie, open(SORTIE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(os.path.join(ICI, "situations_controle_glucksmann.csv"), "w", encoding="utf-8") as f:
    f.write("net_mensuel;niveau;brut_avant;brut_apres;hausse_nette_mensuelle;dont_baisse_csg_mensuelle;gain_annuel_calc2;gain_annuel_affiche_par_la_page\n")
    for x in controle:
        f.write(";".join(str(v) if v is not None else "" for v in (
            x["net_mensuel"], x["niveau"], x["brut_avant"], x["brut_apres"], x["hausse_nette_mensuelle"],
            x["dont_baisse_csg_mensuelle"], x["gain_annuel"], x["gain_annuel_affiche_par_la_page"])) + "\n")
for c, r in resultats.items():
    rr = [r] if c != "attal" else list(r.values())
    for x in rr:
        print(c, x["lecture"], x["solde_2032"], x["ca_tient"], x["solde_avec_fragiles"], x["ca_tient_avec_fragiles"],
              x["il_dit_vrai"]["lettre"], x["solde_strict"], x["solde_annonce"].get("solde_md"), x["variantes_qui_changent_la_lettre"])
print("G-SMIC", round(smic_retenu, 3), round(smic_autre, 3), "G-CSG", round(cout_csg_retenu, 3), round(cout_csg_autre, 3), "PV", pv_latentes)
for x in controle:
    print(x)
