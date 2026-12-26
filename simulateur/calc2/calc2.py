"""Independent second implementation of the "Et pour moi ?" simulator.

Written ONLY from /home/claude/simulateur/baremes_2026.md (barèmes 2026).
R30 (28/11/2026): Glucksmann measure rewritten from the code of the
candidate's page (monsalaire.glucks2027.fr), see t_glucksmann.
Pure Python 3 standard library. Floats everywhere, no intermediate rounding.

Public API:
    simulate(inp) -> dict
    transmission(P, n) -> dict
    prefill(carburant) -> {"litres": int, "facture": int}
"""

import itertools

INF = float("inf")

# ---------------------------------------------------------------------------
# 1. Constantes générales
# ---------------------------------------------------------------------------
SMIC_H = 12.51  # SMIC horaire brut au 1er décembre 2026 (décret n° 2026-1082)
PSS = 4005.0
PASS = 48060.0
INFLATION = 0.018
SMIC_BRUT_M = 1897.35  # SMIC brut mensuel au 1er décembre 2026
SMIC_NET_M = 1501.94   # SMIC net mensuel au 1er décembre 2026
PLAFOND_MOINS30_BRUT = 4.0 * SMIC_BRUT_M * 12.0  # Cb ("limite"), SMIC brut au 1er décembre 2026
PLAFOND_MOINS30_NET = 4.0 * SMIC_NET_M * 12.0    # Cn ("condition"), SMIC net au 1er décembre 2026
SALAIRE_MOYEN = 2733.0

# Candidats qui relèvent le SMIC : rapport entre leur SMIC mensuel et le SMIC
# mensuel actuel (net pour un objectif annoncé en net, brut pour un objectif en
# brut). Les seuils de la bonification individuelle de la prime d'activité sont
# des multiples du SMIC horaire brut (59 et 138 fois, article D. 843-2 du code
# de la sécurité sociale) : à droit constant, ils suivent le SMIC horaire du
# candidat = SMIC horaire du contexte x max(1, rapport).
SMIC_RATIO = {
    "melenchon": 1700.0 / SMIC_NET_M,
    "ruffin": 1600.0 / SMIC_NET_M,
    "roussel": 2200.0 / SMIC_BRUT_M,     # SMIC annoncé en brut (§ 10)
    "tondelier": 2000.0 / SMIC_BRUT_M,
    "glucksmann": 2040.65 / SMIC_BRUT_M,
}


def smic_h_candidat(smic_h, candidat):
    """SMIC horaire brut du candidat, à partir du SMIC horaire du contexte."""
    return smic_h * max(1.0, SMIC_RATIO[candidat])


# ---------------------------------------------------------------------------
# 2. Salariés
# ---------------------------------------------------------------------------


def _sal_gross_to_net(B, cadre):
    """Return (net, S) for monthly gross B (section 2)."""
    T1 = min(B, PSS)
    T2 = min(max(B - PSS, 0.0), 7.0 * PSS)
    cot = 0.069 * T1 + 0.004 * B                       # vieillesse
    cot += 0.0315 * T1 + 0.0864 * T2                   # Agirc-Arrco
    cot += 0.0086 * T1 + 0.0108 * T2                   # CEG
    if B > PSS:
        cot += 0.0014 * B                              # CET (only if B > PSS)
    if cadre:
        cot += 0.00024 * min(B, 4.0 * PSS)             # APEC
    S = 0.9825 * min(B, 4.0 * PSS) + max(B - 4.0 * PSS, 0.0)
    net = B - cot - 0.097 * S
    return net, S


def _bisect(f, target, lo, hi, tol=1e-9):
    # invariant: f(lo) < target <= f(hi)
    for _ in range(500):
        if hi - lo <= tol:
            break
        mid = 0.5 * (lo + hi)
        if f(mid) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def sal_net_to_gross(N, cadre):
    """Invert net(B) = N by bisection (precision 1e-9 EUR).

    v2 rule (CET jump at PSS): if net(PSS) >= N search in [0, PSS],
    otherwise in ]PSS, +inf[.
    """
    if N <= 0:
        return 0.0
    f = lambda b: _sal_gross_to_net(b, cadre)[0]
    n_pss = f(PSS)
    if N <= n_pss:
        return _bisect(f, N, 0.0, PSS)
    lo, hi = PSS, 2.0 * PSS
    while f(hi) < N:
        lo, hi = hi, 2.0 * hi
    return _bisect(f, N, lo, hi)


def make_salarie(N, cadre):
    B = sal_net_to_gross(N, cadre)
    _, S = _sal_gross_to_net(B, cadre)
    return {
        "kind": "sal",
        "N": N,            # monthly net salary (input reading)
        "B": B,            # monthly gross
        "S": S,            # monthly CSG-CRDS base
        "net_m": N,        # monthly net received
        "imp_m": N + (0.024 + 0.005) * S,  # monthly taxable salary
    }


# ---------------------------------------------------------------------------
# 3. Retraités
# ---------------------------------------------------------------------------
# (total prélevé, CSG déductible)
TAUX_ZERO = (0.0, 0.0)
TAUX_REDUIT = (0.043, 0.038)
TAUX_MEDIAN = (0.074, 0.042)
TAUX_NORMAL = (0.091, 0.059)


def taux_retraite(rfr, parts):
    d = 2.0 * (parts - 1.0)
    if rfr <= 13048.0 + 3484.0 * d:
        return TAUX_ZERO
    if rfr <= 17057.0 + 4555.0 * d:
        return TAUX_REDUIT
    if rfr <= 26472.0 + 7066.0 * d:
        return TAUX_MEDIAN
    return TAUX_NORMAL


TAUX_ORDRE = [TAUX_ZERO, TAUX_REDUIT, TAUX_MEDIAN, TAUX_NORMAL]


def make_retraite(p_monthly):
    return {"kind": "ret", "P": 12.0 * p_monthly}


# ---------------------------------------------------------------------------
# 4. Indépendants
# ---------------------------------------------------------------------------


def _interp(x, pts):
    """Piecewise-linear interpolation on sorted points; flat outside."""
    if x <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def _taux_maladie(x):
    if x < 0.2:
        return 0.0
    return _interp(x, [(0.2, 0.0), (0.4, 0.015), (0.6, 0.04), (1.1, 0.065),
                       (2.0, 0.077), (3.0, 0.085)])


def _taux_af_indep(x):
    if x <= 1.1:
        return 0.0
    return _interp(x, [(1.1, 0.0), (1.4, 0.031)])


def make_independant(R):
    A = 0.74 * R
    x = A / PASS
    cot = _taux_maladie(x) * A
    cot += _taux_af_indep(x) * A
    if A >= 0.4 * PASS:
        cot += 0.005 * A                                       # IJ
    cot += 0.1787 * min(A, PASS) + 0.0072 * max(A - PASS, 0.0)  # retraite base
    cot += 0.081 * min(A, PASS) + 0.091 * min(max(A - PASS, 0.0), 3.0 * PASS)
    cot += 0.013 * min(A, PASS)                                # invalidité-décès
    cot += 0.0025 * PASS                                       # formation pro
    dispo = R - cot - 0.092 * A - 0.005 * A
    imp = R - cot - 0.068 * A
    return {"kind": "ind", "R": R, "A": A, "cot": cot,
            "dispo_a": dispo, "imp_a": imp}


# ---------------------------------------------------------------------------
# 5. Impôt sur le revenu
# ---------------------------------------------------------------------------
BAREME_IR = [(11600.0, 0.0), (29579.0, 0.11), (84577.0, 0.30),
             (181917.0, 0.41), (INF, 0.45)]


def _bareme(x, tranches):
    if x <= 0:
        return 0.0
    t, prev = 0.0, 0.0
    for lim, rate in tranches:
        if x > prev:
            t += (min(x, lim) - prev) * rate
        prev = lim
        if x <= lim:
            break
    return t


def abat_salaires(sal_annuel):
    if sal_annuel <= 0:
        return 0.0
    return min(max(0.10 * sal_annuel, 509.0), 14555.0, sal_annuel)


def abat_pensions(pens_list):
    total = 0.0
    for p in pens_list:
        if p > 0:
            total += min(max(0.10 * p, 454.0), p)
    return min(total, 4439.0)


def abat_65(rni, n_seniors):
    if n_seniors <= 0:
        return 0.0
    if rni <= 17670.0:
        a = 2822.0
    elif rni <= 28430.0:
        a = 1411.0
    else:
        a = 0.0
    return a * n_seniors


def parts_fiscales(couple, enfants):
    p = 2.0 if couple else 1.0
    p += 0.5 * min(enfants, 2) + 1.0 * max(enfants - 2, 0)
    return p


# Plafond de l'avantage en impôt par demi-part pour charges de famille (barème
# 2026). Paramètre de impot() et de household() : seul dupont-aignan le change.
PLAFOND_QF = 1807.0


def impot(base, parts, couple, plafond_qf=PLAFOND_QF):
    N0 = 2.0 if couple else 1.0
    N = parts
    t1 = _bareme(base / N, BAREME_IR) * N
    t2 = _bareme(base / N0, BAREME_IR) * N0 - plafond_qf * 2.0 * (N - N0)
    brut = max(t1, t2)
    seuil, forf = (3277.0, 1483.0) if couple else (1982.0, 897.0)
    if brut < seuil:
        dec = forf - 0.4525 * brut
        imp = max(0.0, brut - dec)
    else:
        imp = brut
    if imp < 61.0:
        imp = 0.0
    return imp


# ---------------------------------------------------------------------------
# 6. Allocations familiales (mensuelles)
# ---------------------------------------------------------------------------


# enfants -> (t1, s1, t2, s2, t3)
BAREME_AF = {2: (152.25, 79980.0, 76.13, 106604.0, 38.06),
             3: (347.32, 86644.0, 173.66, 113268.0, 86.83)}


def alloc_fam(enfants, rni):
    """Monthly AF incl. the complément dégressif (v4). rni = resources."""
    if enfants not in BAREME_AF:
        return 0.0
    t1, s1, t2, s2, t3 = BAREME_AF[enfants]
    R = rni
    if R <= s1:
        return t1
    if R <= s2:
        return t2 + max(0.0, (s1 + 12.0 * t2 - R) / 12.0)
    return t3 + max(0.0, (s2 + 12.0 * t3 - R) / 12.0)


def alloc_fam_pleine(enfants):
    """Monthly AF without modulation by resources (dupont-aignan): the full
    amount of the first resource bracket, whatever the income."""
    if enfants not in BAREME_AF:
        return 0.0
    return BAREME_AF[enfants][0]


# ---------------------------------------------------------------------------
# 7. Prime d'activité (mensuelle)
# ---------------------------------------------------------------------------


def coef_pa(couple, enfants):
    c = 1.5 if couple else 1.0
    c += 0.3 * min(enfants, 2) + 0.4 * max(enfants - 2, 0)
    return c


def bonification(r, smic_h):
    lo, hi = 59.0 * smic_h, 138.0 * smic_h
    if r <= lo:
        return 0.0
    if r >= hi:
        return 240.63
    return 240.63 * (r - lo) / (hi - lo)


# CRDS sur les prestations familiales et la prime d'activité (§ 7, 26/12/2026)
TAUX_CRDS_PREST = 0.005


def af_avant_crds(af_m):
    """Allocations familiales mensuelles avant CRDS, à partir du montant net
    (§ 6) : c'est ce montant qui compte dans les ressources de la prime."""
    return af_m / (1.0 - TAUX_CRDS_PREST)


def prime_activite(couple, enfants, revs, prest_m, smic_h):
    """Prime d'activité mensuelle VERSÉE (nette de CRDS), sans arrondi.

    revs: list of individual monthly activity revenues.
    prest_m: prestations comptées dans les ressources, au montant à y porter :
        allocations familiales avant CRDS (af_avant_crds) ou prestation
        nouvelle d'un candidat à son montant annoncé.
    Le seuil de 15 EUR s'apprécie avant CRDS.
    """
    forfait = 638.28 * coef_pa(couple, enfants)
    act = sum(revs)
    bon = sum(bonification(r, smic_h) for r in revs)
    ress = act + prest_m
    prime = forfait + 0.5985 * act + bon - max(forfait, ress)
    if prime < 15.0:
        prime = 0.0
    return prime * (1.0 - TAUX_CRDS_PREST)


# ---------------------------------------------------------------------------
# Household engine
# ---------------------------------------------------------------------------


def _pa_revenue(p):
    if p["kind"] == "sal":
        return p["net_m"]
    if p["kind"] == "ind":
        return p["imp_a"] / 12.0
    return None


RIA_SEUIL = 1833.0   # retailleau v6.1 : revenu d'incitation à l'activité
RIA_TAUX = 0.30
# Deux lectures du RIA (06/12/2026, livret « Le travail gagnant », p. 23-24) :
#   "a" : complément de rémunération des seuls actifs (ria_mensuel) ;
#   "b" : "a", plus le RIA Socle (300 EUR par mois) pour chaque adulte du foyer
#         dont le revenu saisi est nul, si le foyer n'est pas un foyer de
#         retraités et si au moins un adulte du foyer a un revenu d'activité.
#         Le RIA Insertion (250 EUR) n'est pas compté.
RIA_SOCLE = 300.0
RIA_LECTURES = ("a", "b")


def ria_mensuel(revs):
    """RIA (v6.1): sum over actifs of max(0, 0.30 x (1833 - r)), monthly."""
    return sum(max(0.0, RIA_TAUX * (RIA_SEUIL - r)) for r in revs)


def ria_socle_adultes(ctx, persons):
    """Lecture (b) : nombre d'adultes du foyer qui reçoivent le RIA Socle.

    Un adulte (deux en couple) ; seuls les adultes au revenu saisi strictement
    positif figurent dans persons. Aucun pour un foyer de retraités ou un foyer
    sans aucun adulte ayant un revenu d'activité.
    """
    if ctx["situation"] == "retraite":
        return 0
    n_actifs = sum(1 for p in persons if p["kind"] in ("sal", "ind"))
    if n_actifs == 0:
        return 0
    n_adultes = 2 if ctx["couple"] else 1
    return max(0, n_adultes - n_actifs)


def household(ctx, persons, af_mult=1.0, af_override=None,
              parts_sans_enfant=False, ir_supprime=False, ir_reduc=0.0,
              part_entiere=False, exo_moins30=None, ria=False,
              abat_pens_nul=False, taux_implique=False, smic_candidat=None,
              plafond_qf=PLAFOND_QF, af_non_modulees=False):
    """exo_moins30: None, "limite" or "condition" (le-pen IR exemption).

    ria: prime d'activité replaced by the RIA (retailleau v6.1). False: no
        RIA; True or "a": lecture (a); "b": lecture (b), RIA Socle en plus
        (voir RIA_LECTURES).
    abat_pens_nul: 10 % pension allowance removed (tondelier v6.1).
    taux_implique: second état du taux de CSG des pensions (voir plus bas).
    smic_candidat: None, ou la clé d'un candidat qui relève le SMIC (SMIC_RATIO).
        Les seuils de la bonification de la prime d'activité se calculent alors
        sur le SMIC horaire brut de ce candidat ; rien d'autre ne change.
    plafond_qf: plafond de l'avantage en impôt par demi-part pour charges de
        famille (PLAFOND_QF par défaut ; dupont-aignan : 2 336 ou 3 000 EUR).
    af_non_modulees: allocations familiales versées au montant plein de la
        première tranche de ressources, quel que soit le revenu (dupont-aignan).
        Elles entrent comme d'habitude (avant CRDS) dans les ressources de la
        prime d'activité.
    af_override: prestation nouvelle qui remplace les allocations familiales
        (revenu familial de retailleau) : pas de CRDS, versée et comptée dans
        les ressources de la prime au montant annoncé, sans division.
    """
    couple = ctx["couple"]
    enfants = ctx["enfants"]
    smic_h = ctx["smic_h"]
    if smic_candidat is not None:
        smic_h = smic_h_candidat(smic_h, smic_candidat)

    parts = parts_fiscales(couple, enfants)
    if parts_sans_enfant:
        parts = 2.0 if couple else 1.0
    if part_entiere and enfants >= 2:
        parts += 0.5

    n_seniors = 0
    if ctx["situation"] == "retraite" and ctx["age65"]:
        n_seniors = 2 if couple else 1

    # non-pension categorical net incomes
    rni_other = 0.0
    net_other = 0.0
    for p in persons:
        if p["kind"] == "sal":
            sa = 12.0 * p["imp_m"]
            rni_other += sa - abat_salaires(sa)
            net_other += 12.0 * p["net_m"]
        elif p["kind"] == "ind":
            rni_other += p["imp_a"]
            net_other += p["dispo_a"]
    pensions = [p["P"] for p in persons if p["kind"] == "ret"]

    def fiscal(rate):
        tot, ded = rate
        pimp = [P * (1.0 - ded) for P in pensions]
        abat_p = 0.0 if abat_pens_nul else abat_pensions(pimp)
        rni = rni_other + sum(pimp) - abat_p
        rfr = rni - abat_65(rni, n_seniors)
        pnet = sum(P * (1.0 - tot) for P in pensions)
        return rni, rfr, pnet

    # v2 rule: t* = lowest rate t (zero < reduit < median < normal) such that
    # h(t) <= t, h(t) = rate given by the RFR computed with t's deductible part.
    rate = TAUX_ZERO
    if pensions:
        for t in TAUX_ORDRE:
            _, rfr_t, _ = fiscal(t)
            h = taux_retraite(rfr_t, parts)
            if TAUX_ORDRE.index(h) <= TAUX_ORDRE.index(t):
                rate = t
                break
    rni, rfr, pnet = fiscal(rate)

    # Second état (taux_implique) : le taux retenu ci-dessus donne un RFR, et
    # ce RFR implique lui-même un taux. Si c'est le même, le taux est stable et
    # rien ne change. Sinon aucun taux n'est stable (au taux inférieur le RFR
    # dépasse le plafond, au taux supérieur il repasse dessous) : on recalcule
    # alors avec le taux impliqué, qui est le taux inférieur.
    if taux_implique and pensions:
        rate = taux_retraite(rfr, parts)
        rni, rfr, pnet = fiscal(rate)

    # le-pen: exemption of under-30 earners' personal net taxable income
    exo = 0.0
    if exo_moins30 is not None:
        for p in persons:
            if not p.get("moins30"):
                continue
            if p["kind"] == "sal":
                sa = 12.0 * p["imp_m"]
                r = sa - abat_salaires(sa)
            elif p["kind"] == "ind":
                r = p["imp_a"]
            else:
                continue
            if exo_moins30 == "limite":
                exo += min(r, PLAFOND_MOINS30_BRUT)
            else:  # "condition"
                exo += r if r <= PLAFOND_MOINS30_NET else 0.0

    ir = 0.0 if ir_supprime else impot(rfr - exo, parts, couple, plafond_qf)
    ir -= min(ir, ir_reduc)   # philippe v4: reduction min(tax, C)

    if af_override is not None:
        af_m = af_override
        prest_ress_m = af_override             # montant annoncé, sans division
    elif af_non_modulees:
        af_m = alloc_fam_pleine(enfants) * af_mult
        prest_ress_m = af_avant_crds(af_m)
    else:
        af_m = alloc_fam(enfants, rni) * af_mult
        prest_ress_m = af_avant_crds(af_m)

    revs = [r for r in (_pa_revenue(p) for p in persons) if r is not None]
    if ria:
        pa_m = ria_mensuel(revs)               # montant annoncé, sans CRDS (§ 7)
        if ria == "b":
            pa_m += RIA_SOCLE * ria_socle_adultes(ctx, persons)
    else:
        pa_m = prime_activite(couple, enfants, revs, prest_ress_m, smic_h)

    net = net_other + pnet
    dispo = net + 12.0 * pa_m + 12.0 * af_m - ir
    return {
        "net": net, "pa": 12.0 * pa_m, "af": 12.0 * af_m, "ir": ir,
        "dispo": dispo, "parts": parts, "rni": rni, "rfr": rfr,
        "_pa_m": pa_m, "_af_m": af_m, "_revs": revs, "_taux": rate,
        "_prest_ress_m": prest_ress_m,
    }


# ---------------------------------------------------------------------------
# 9. Énergie
# ---------------------------------------------------------------------------
ACCISE = {"gazole": 0.6075, "sp95e10": 0.6702}


def _l0(carburant):
    return 610.0 / ACCISE[carburant]


PRIX_TTC_2026 = {"gazole": 2.06, "sp95e10": 1.94}   # v4, EUR/L


def _prix_ht_2026(carburant):
    return PRIX_TTC_2026[carburant] / 1.2


def _prix_ht(carburant):  # v1-v3 implied price, no longer used
    return 1409.0 / _l0(carburant)


# Accise sur l'électricité (baremes_2026.md § 9), sans arrondi :
#   T : tarif « ménages et assimilés », EUR/MWh (1er août 2026 - 31 janvier 2027) ;
#   s : part de l'État dans l'accise brute (PLF 2027 : 5,3 Md€ sur 10,3 Md€) ;
#   C : consommation moyenne d'un site résidentiel, MWh par an
#       (144,6 TWh / 35 035 000 sites).
ACCISE_ELEC_T = 30.62
ACCISE_ELEC_PART_ETAT = 5.3 / 10.3
CONSO_ELEC_MOY = 144600000.0 / 35035000.0
# lisnard, seconde lecture (§ 10) : chiffre du candidat, « 300 EUR d'économie
# annuelle moyenne » (discours de Lyon du 13/12/2026, S518), EUR par an.
LISNARD_ELEC_CANDIDAT = 300.0


# roussel (baremes_2026.md § 10) : SMIC à 2 200 EUR brut par mois ; objectif de
# « 30 % » de baisse des prix du gaz et de l'électricité (seconde lecture de la
# mesure énergie, part de la facture TTC) ; carburant plafonné à 1,60 EUR le
# litre TTC.
ROUSSEL_SMIC_BRUT = 2200.0
ROUSSEL_BAISSE_ENERGIE = 0.30
ROUSSEL_PLAFOND_CARBURANT = 1.60

# melenchon (baremes_2026.md § 10, S83) : carburant bloqué à 1,70 EUR le litre TTC.
MELENCHON_PLAFOND_CARBURANT = 1.70

# dupont-aignan (baremes_2026.md § 10, S466) : carburants, deux lectures
DA_TVA_SUR_ACCISE = 0.20       # (a) part de l'accise du carburant, par litre
DA_CARBURANT_PAR_LITRE = 0.40  # (b) EUR par litre (« baisser de 40 centimes »)
# dupont-aignan (§ 10, S466) : électricité à moitié prix, gaz 20 % moins cher,
# deux lectures en part de la facture TTC : (a) tout en gaz, (b) tout en électricité
DA_BAISSE_ENERGIE = (0.20, 0.50)

# dupont-aignan : plafond par demi-part « au niveau de 2012 » (S466, S491) et
# « 3 000 EUR par demi-part » (S471)
DA_PLAFONDS_QF = (2336.0, 3000.0)


def _round_half_up(x):
    return int(x + 0.5)


def prefill(carburant):
    return {"litres": _round_half_up(_l0(carburant)),
            "facture": _round_half_up(1872.0 * 1549.0 / 1851.0 * 1.2)}


# ---------------------------------------------------------------------------
# Person transformations for measures
# ---------------------------------------------------------------------------


def _copy(persons):
    return [dict(p) for p in persons]


def t_smic(persons, seuil, cadre):
    out = []
    for p in persons:
        if p["kind"] == "sal" and p["N"] < seuil:
            q = make_salarie(seuil, cadre)
            q["moins30"] = p.get("moins30", False)
            out.append(q)
        else:
            out.append(dict(p))
    return out


# glucksmann (R30, 28/11/2026) : hausse du SMIC brut et baisse de CSG, barème lu
# dans le code de la page monsalaire.glucks2027.fr (copie du 28/11/2026,
# glucks_monsalaire_index.js), sans recours au moteur principal.
#   SMIC brut du modèle : 22 404,2 / 12 = 1 867,02 € ; nouveau SMIC : x 1,093
#   = 2 040,65 € brut au 1er septembre 2027.
#   CSG déductible (6,8 % de l'assiette) remplacée, si le net actuel est au plus
#   4 000 €, par un barème progressif sur l'assiette S (0,9825 x brut), seuils en
#   multiples de 0,9825 x SMIC brut du modèle : 1,4 / 1,6 / 2 / 2,2 / 2,6 / 3,
#   taux 2,6 / 8,1 / 9,1 / 9,1 / 9,3 / 9,3 %, puis 9,3 % au-delà ; aucune baisse
#   si S dépasse 3 x 0,9825 x SMIC (condition du code). CSG non déductible
#   (2,4 %) et CRDS inchangées.
#   Au-delà de 4 000 € net : barème non publié, aucune baisse (lecture de
#   l'auteur, celle retenue au solde).
#   Impôt sur le revenu : la baisse porte sur la part déductible, le salaire
#   imposable (net + 2,4 % + 0,5 % de S) monte donc du montant de la baisse,
#   comme dans le code de la page (lecture de l'auteur signalée).
#   Le statut cadre n'y change rien : même barème (lecture de l'auteur).
#   Prime d'activité : barème 2026 du calculateur, sans le recalibrage annoncé
#   (non chiffré dans « Et pour moi ? »).
GLK_SMIC_MODELE = 22404.2 / 12.0
GLK_SMIC_NOUVEAU = GLK_SMIC_MODELE * 1.093
GLK_PLAFOND_NET = 4000.0
GLK_SEUILS = [k * 0.9825 * GLK_SMIC_MODELE for k in (1.4, 1.6, 2.0, 2.2, 2.6, 3.0)]
GLK_TAUX = [0.026, 0.081, 0.091, 0.091, 0.093, 0.093]


def glk_csg_deductible(S):
    """CSG « déductible » du barème progressif sur l'assiette mensuelle S."""
    b, s = 0.0, 0.0
    for lim, t in zip(GLK_SEUILS, GLK_TAUX):
        s += max(0.0, min(S, lim) - b) * t
        b = lim
    return s + max(0.0, S - GLK_SEUILS[-1]) * GLK_TAUX[-1]


def glk_baisse_csg(S, net_avant):
    """Baisse mensuelle de CSG ; zéro au-delà de 4 000 EUR net actuel."""
    if net_avant > GLK_PLAFOND_NET:
        return 0.0
    if round(S * 100.0) > round(GLK_SEUILS[-1] * 100.0):
        return 0.0
    return 0.068 * S - glk_csg_deductible(S)


def t_glucksmann(persons, cadre):
    out = []
    for p in persons:
        if p["kind"] != "sal" or p["N"] > GLK_PLAFOND_NET:
            out.append(dict(p))
            continue
        B2 = max(p["B"], GLK_SMIC_NOUVEAU)
        net2, S2 = _sal_gross_to_net(B2, cadre)
        baisse = glk_baisse_csg(S2, p["N"])
        q = dict(p)
        q["B"] = B2
        q["S"] = S2
        q["N"] = net2 + baisse
        q["net_m"] = net2 + baisse
        q["imp_m"] = net2 + baisse + (0.024 + 0.005) * S2
        out.append(q)
    return out


def t_pensions(persons, k):
    out = _copy(persons)
    for p in out:
        if p["kind"] == "ret":
            p["P"] = p["P"] * k
    return out


def t_knafo_csg(persons):
    out = _copy(persons)
    for p in out:
        if p["kind"] == "sal":
            p["net_m"] += 0.092 * p["S"]
            p["imp_m"] += 0.068 * p["S"]
        elif p["kind"] == "ind":
            p["dispo_a"] += 0.092 * p["A"]
            p["imp_a"] += 0.068 * p["A"]
    return out


# attal (R35, 05/12/2026) : « droit au brut », brochure du candidat du
# 02/12/2026. Suppression de la CSG (9,2 % de l'assiette, 98,25 % du brut) sur
# les revenus d'activité des seuls salariés, cadres ou non, dans la limite de
# 3 000 EUR de salaire brut mensuel. Indépendants, retraités et autres revenus :
# aucun effet. La CRDS (0,5 %) reste due. La part déductible (6,8 points)
# redevient imposable : le salaire imposable monte de 6,8 % de l'assiette
# concernée. Calcul personne par personne, sur le brut reconstitué du net saisi.
# Deux lectures :
#   "plafond" : CSG supprimée pour tous sur la part du brut jusqu'à 3 000 EUR
#               (assiette concernée : 0,9825 x min(brut, 3 000)) ;
#   "seuil"   : CSG supprimée seulement si le brut est strictement inférieur à
#               3 000 EUR (toute l'assiette), rien sinon.
# Le brut est comparé au centime (la bissection rend le brut à 1e-9 près).
ATTAL_DAB_LIMITE_BRUT = 3000.0
ATTAL_DAB_LECTURES = ("plafond",)  # "seuil" retirée le 22/12/2026 : le site du candidat l'écarte (A-2026-12-22-25)


def attal_dab_assiette(B, S, lecture):
    """Assiette mensuelle de CSG concernée par le droit au brut."""
    if lecture == "plafond":
        return min(S, 0.9825 * min(B, ATTAL_DAB_LIMITE_BRUT))
    if lecture == "seuil":
        if round(B * 100.0) < round(ATTAL_DAB_LIMITE_BRUT * 100.0):
            return S
        return 0.0
    raise ValueError("lecture inconnue: %r" % lecture)


def t_attal_csg(persons, lecture):
    out = _copy(persons)
    for p in out:
        if p["kind"] == "sal":
            a = attal_dab_assiette(p["B"], p["S"], lecture)
            p["net_m"] += 0.092 * a
            p["imp_m"] += 0.068 * a
    return out


def t_sal_add(persons, fn):
    """Add fn(N) EUR/month to net and taxable salary of each salarié."""
    out = _copy(persons)
    for p in out:
        if p["kind"] == "sal":
            x = fn(p["N"])
            p["net_m"] += x
            p["imp_m"] += x
    return out


# dupont-aignan (règles du registre des arbitrages du 10/12/2026, table
# menages_parametres, source S466) : SMIC à 1 600 EUR net par mois « compensé
# par une baisse des cotisations salariales », réduction dégressive.
# Le brut ne change pas, donc ni l'assiette S ni la CSG ni la CRDS. Pour chaque
# salarié (cadre ou non, chaque membre d'un couple à part) dont le net mensuel
# est strictement inférieur à 1 600 EUR, le net est porté à 1 600 EUR : le
# supplément (1 600 - net) s'ajoute au net et au salaire imposable (cotisation
# salariale en moins = revenu imposable en plus). Au-dessus : aucun effet (barème
# dégressif non publié). Retraités et indépendants : aucun effet. Les seuils de
# la bonification de la prime d'activité ne bougent pas (pas de smic_candidat).
DA_SMIC_NET = 1600.0


def t_dupont_smic(persons):
    out = _copy(persons)
    for p in out:
        if p["kind"] == "sal" and p["net_m"] < DA_SMIC_NET:
            x = DA_SMIC_NET - p["net_m"]
            p["net_m"] += x
            p["imp_m"] += x
    return out


# polony (baremes_2026.md § 10, ligne du 17/12/2026 ; « 15 mesures pour changer
# la France », 11/12/2026, S508, p. 4) : salaire net + 250 EUR par mois
# « jusqu'à 4 500 EUR brut ». Salariés seulement, cadres ou non, chaque membre
# d'un couple à part : si le brut mensuel B déduit du net saisi (§ 2) est
# inférieur ou égal à 4 500 EUR, le net et le salaire imposable montent de
# 250 EUR par mois, à brut inchangé (ni l'assiette S, ni la CSG, ni la CRDS ne
# bougent). Au-dessus de 4 500 EUR brut : rien. Indépendants et retraités : rien.
# Une seule lecture. La hausse de CSG qui finance la mesure n'est pas chiffrée.
# Le brut est comparé au centime (la bissection rend le brut à 1e-9 près).
POLONY_HAUSSE_NET = 250.0
POLONY_LIMITE_BRUT = 4500.0


def t_polony(persons):
    out = _copy(persons)
    for p in out:
        if (p["kind"] == "sal"
                and round(p["B"] * 100.0) <= round(POLONY_LIMITE_BRUT * 100.0)):
            p["net_m"] += POLONY_HAUSSE_NET
            p["imp_m"] += POLONY_HAUSSE_NET
    return out


def t_pct(persons, k):
    """Opérateur pct(k) (v6.1): each salarié's net and taxable monthly
    salary rise by k x his net monthly salary. No effect otherwise."""
    out = _copy(persons)
    for p in out:
        if p["kind"] == "sal":
            x = k * p["net_m"]
            p["net_m"] += x
            p["imp_m"] += x
    return out


def _mm(values):
    values = list(values)
    return {"min": min(values), "max": max(values)}


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------
SITUATIONS = ("salarie_non_cadre", "salarie_cadre", "retraite", "independant")


def simulate(inp):
    situation = inp["situation"]
    if situation not in SITUATIONS:
        raise ValueError("situation inconnue: %r" % situation)
    couple = bool(inp.get("couple", False))
    enfants = int(inp.get("enfants", 0))
    moins3 = bool(inp.get("moins3", False)) and enfants >= 1
    r1 = float(inp.get("revenu1", 0.0))
    r2 = float(inp.get("revenu2", 0.0)) if couple else 0.0
    age65 = bool(inp.get("age65", False))
    carburant = inp.get("carburant", "gazole")
    litres = float(inp.get("litres", 0.0))
    facture = float(inp.get("facture", 0.0))
    smic_h = float(inp.get("smic_h_bonif", SMIC_H))
    m30_1 = bool(inp.get("moins30_1", False))
    m30_2 = bool(inp.get("moins30_2", False)) and couple

    ctx = {"situation": situation, "couple": couple, "enfants": enfants,
           "age65": age65, "smic_h": smic_h}
    cadre = situation == "salarie_cadre"

    persons = []
    for r, m30 in ((r1, m30_1), (r2, m30_2)):
        if r <= 0:
            continue
        if situation in ("salarie_non_cadre", "salarie_cadre"):
            p = make_salarie(r, cadre)
        elif situation == "retraite":
            p = make_retraite(r)
            m30 = False          # no effect for retirees
        else:
            p = make_independant(r)
        p["moins30"] = m30
        persons.append(p)

    base = household(ctx, persons)
    D0 = base["dispo"]

    def eff(ps, **kw):
        return household(ctx, ps, **kw)["dispo"] - D0

    # --- direct gains ---------------------------------------------------
    n_cantine = (enfants - 1) if moins3 else enfants
    g_cantine = max(n_cantine, 0) * 144.0 * 3.80
    accise = ACCISE[carburant]
    g_accises = litres * accise / 3.0 * 1.2
    g_tva_carb = 0.145 * litres * _prix_ht_2026(carburant)
    g_tva_elec = 0.145 * facture / 1.2

    # --- readings per measure (each list = effect of each reading) -------
    # Mesures SMIC : seuils de bonification de la prime d'activité sur le SMIC
    # horaire du candidat (smic_candidat), pour tous les foyers, salariés ou non.
    smic1700 = [eff(t_smic(persons, 1700.0, cadre), smic_candidat="melenchon")]
    smic1600 = [eff(t_smic(persons, 1600.0, cadre), smic_candidat="ruffin")]
    glucksmann = [eff(t_glucksmann(persons, cadre),    # R30 : SMIC brut + CSG
                      smic_candidat="glucksmann")]
    af10 = [eff(_copy(persons), af_mult=1.1)]
    cantine = [g_cantine]
    pensions10 = [eff(t_pensions(persons, 1.1)), 0.0]
    # melenchon, carburant : bloqué à 1,70 EUR le litre, gain direct, une seule
    # lecture : litres x max(0 ; prix moyen TTC 2026 du carburant choisi - 1,70).
    mel_carb = [litres * max(0.0, PRIX_TTC_2026[carburant]
                             - MELENCHON_PLAFOND_CARBURANT)]

    knafo_csg = [eff(t_knafo_csg(persons))]
    accises = [g_accises]
    g_carb40 = litres * 0.40  # Zemmour (novembre 2026) : 40 centimes de taxes en moins par litre
    tva_carb = [g_tva_carb]
    tva_elec = [g_tva_elec]   # R65 : mesure du dossier du RN du 06/10/2026, plus de lecture à zéro
    EXO_MODES = ("limite", "condition")
    ir_moins30 = [eff(_copy(persons), exo_moins30=m) for m in EXO_MODES]
    part_entiere = [eff(_copy(persons), part_entiere=True)]

    # attal : prime versée (nette de CRDS) dans les deux termes, seuil de 15 EUR
    # apprécié avant CRDS
    revs_up = [r * (1.0 + INFLATION) for r in base["_revs"]]
    pa_up = prime_activite(couple, enfants, revs_up,
                           base["_prest_ress_m"], smic_h)
    attal_pa = [12.0 * (pa_up - (1.0 + INFLATION) * base["_pa_m"])]
    attal_af = [-INFLATION * base["af"]]
    attal_pens = [D0 - household(ctx, t_pensions(persons, 1.0 + INFLATION))["dispo"],
                  0.0]
    # R35 : droit au brut, CSG des salariés supprimée jusqu'à 3 000 EUR bruts,
    # lectures "plafond" puis "seuil" (voir t_attal_csg)
    attal_dab = [eff(t_attal_csg(persons, m)) for m in ATTAL_DAB_LECTURES]

    # retailleau (v6.1)
    # revenu_familial: m = 240 x n ; second reading m = 1000 if n >= 3 and
    # 1000 > 240 n. AF replaced by m (non taxable, counted in the
    # PA resources at its announced amount, without the CRDS division),
    # children give no more quotient familial parts.
    if enfants >= 1:
        Ms = [240.0 * enfants]
        if enfants >= 3 and 1000.0 > 240.0 * enfants:
            Ms.append(1000.0)
        rf_kw = [{"af_override": M, "parts_sans_enfant": True} for M in Ms]
    else:
        rf_kw = [{}]            # no effect without children
    retailleau_rf = [eff(_copy(persons), **kw) if kw else 0.0 for kw in rf_kw]
    K_RET_COT = 500.0 / 12.0 / 2238.0
    retailleau_cot = [eff(t_pct(persons, K_RET_COT))]
    # RIA : lectures (a) puis (b) (voir RIA_LECTURES)
    retailleau_ria = [eff(_copy(persons), ria=m) for m in RIA_LECTURES]

    # philippe
    # v4: gain = min(household tax, C), C in {2500, 3000}, only if moins3
    philippe = ([eff(_copy(persons), ir_reduc=C) for C in (2500.0, 3000.0)]
                if moins3 else [0.0])

    # lisnard (v6.1): pct(0.10), pct(0.16)
    lisnard = [eff(t_pct(persons, k)) for k in (0.10, 0.16)]
    # lisnard : suppression de la part de l'État dans l'accise sur
    # l'électricité (§ 10, S518). Gain direct, le même pour tous les foyers,
    # en deux lectures : calcul de l'auteur C x T x s x 1,2 (TVA), puis chiffre
    # du candidat (300 EUR par an). La facture saisie n'y entre pas.
    g_lisnard_elec = (CONSO_ELEC_MOY * ACCISE_ELEC_T * ACCISE_ELEC_PART_ETAT
                      * 1.2)
    lisnard_elec = [g_lisnard_elec, LISNARD_ELEC_CANDIDAT]
    # polony (17/12/2026) : + 250 EUR net par mois si brut <= 4 500 EUR, une
    # seule lecture (voir t_polony)
    polony = [eff(t_polony(persons))]

    # villepin (v6.1): pct(0.06), pct(100 / 1477.93)
    villepin = [eff(t_pct(persons, k)) for k in (100.0 / 1501.94, 200.0 / 2797.0)]

    # tondelier (v6.1)
    SEUIL_TONDELIER = _sal_gross_to_net(2000.0, False)[0]   # non-cadre
    tond_smic = [eff(t_smic(persons, SEUIL_TONDELIER, cadre),
                     smic_candidat="tondelier")]
    # Abattement de 10 % supprimé : quand aucun taux de CSG n'est stable, la
    # mesure a deux effets, celui du taux supérieur (retenu jusqu'ici) puis
    # celui du taux inférieur (impliqué par le RFR obtenu au taux supérieur).
    # Taux stable : les deux effets sont identiques. La situation de départ
    # (D0) garde un seul état.
    tond_abat = ([eff(_copy(persons), abat_pens_nul=True, taux_implique=b)
                  for b in (False, True)]
                 if situation == "retraite" else [0.0])

    # roussel (baremes_2026.md § 10, lignes du 21/12/2026)
    # smic : SMIC à 2 200 EUR brut par mois. Tout salarié (cadre ou non) dont
    # le net est inférieur à N0 passe à N0, net d'un non-cadre pour 2 200 EUR
    # brut (§ 2) ; les seuils de la bonification de la prime d'activité suivent
    # le SMIC horaire du candidat, pour tous les foyers.
    SEUIL_ROUSSEL = _sal_gross_to_net(ROUSSEL_SMIC_BRUT, False)[0]   # non-cadre
    rous_smic = [eff(t_smic(persons, SEUIL_ROUSSEL, cadre),
                     smic_candidat="roussel")]
    # energie : gain direct en deux lectures, calcul de l'auteur sur la TVA
    # seule (14,5 % x facture / 1,2), puis chiffre du candidat (30 % de la
    # facture TTC saisie). Les carburants n'y entrent pas.
    rous_energie = [g_tva_elec, ROUSSEL_BAISSE_ENERGIE * facture]
    # carburant : plafond à 1,60 EUR le litre, gain direct, une seule lecture :
    # litres x max(0 ; prix moyen TTC 2026 du carburant choisi - 1,60).
    rous_carb = [litres * max(0.0, PRIX_TTC_2026[carburant]
                              - ROUSSEL_PLAFOND_CARBURANT)]

    # dupont-aignan (règles du 10/12/2026)
    # smic : net porté à 1 600 EUR par baisse des cotisations salariales, une
    # seule lecture (voir t_dupont_smic).
    da_smic = [eff(t_dupont_smic(persons))]
    # carburants : gain direct annuel. Lectures : (a) calcul de l'auteur, TVA de
    # l'accise seule, 20 % de l'accise du carburant choisi par litre ;
    # (b) chiffre du candidat, 0,40 EUR par litre.
    da_carb = [DA_TVA_SUR_ACCISE * accise * litres,
               DA_CARBURANT_PAR_LITRE * litres]
    # energie : gain direct annuel sur la facture TTC saisie (électricité et gaz
    # ensemble). Lectures : (a) 20 % (tout en gaz) ; (b) 50 % (tout en électricité).
    da_energie = [k * facture for k in DA_BAISSE_ENERGIE]
    # qf_af : quotient familial et allocations familiales « au niveau de 2012 ».
    # Chaque lecture applique les deux changements à la fois : plafond par
    # demi-part de 2 336 EUR (lecture 1) ou 3 000 EUR (lecture 2), et allocations
    # familiales au montant plein quel que soit le revenu. Sans enfant : une
    # seule lecture, sans effet.
    if enfants >= 1:
        da_qf_kw = [{"plafond_qf": P, "af_non_modulees": True}
                    for P in DA_PLAFONDS_QF]
    else:
        da_qf_kw = [{}]
    da_qf = [eff(_copy(persons), **kw) if kw else 0.0 for kw in da_qf_kw]

    mesures = {
        "melenchon": {"smic": _mm(smic1700), "af10": _mm(af10),
                      "cantine": _mm(cantine), "pensions10": _mm(pensions10),
                      "carburant": _mm(mel_carb)},
        "ruffin": {"smic": _mm(smic1600)},
        "glucksmann": {"smic": _mm(glucksmann)},
        "zemmour": {"csg": _mm(knafo_csg), "carburants": _mm([g_carb40])},
        "le-pen": {"tva_carburants": _mm(tva_carb),
                   "tva_elec_gaz": _mm(tva_elec),
                   "ir_moins30": _mm(ir_moins30),
                   "part_entiere": _mm(part_entiere)},
        "attal": {"pa": _mm(attal_pa), "af": _mm(attal_af),
                  "pensions": _mm(attal_pens),
                  "droit_au_brut": _mm(attal_dab)},
        "retailleau": {"revenu_familial": _mm(retailleau_rf),
                       "cotisations": _mm(retailleau_cot),
                       "ria": _mm(retailleau_ria)},
        "philippe": {"ir_jeunes_parents": _mm(philippe)},
        "lisnard": {"salaire": _mm(lisnard),
                    "accise_elec": _mm(lisnard_elec)},
        "polony": {"salaire": _mm(polony)},
        "villepin": {"salaire": _mm(villepin)},
        "tondelier": {"smic": _mm(tond_smic),
                      "abattement_pensions": _mm(tond_abat)},
        "roussel": {"smic": _mm(rous_smic), "energie": _mm(rous_energie),
                    "carburant": _mm(rous_carb)},
        "dupont-aignan": {"smic": _mm(da_smic), "carburants": _mm(da_carb),
                          "energie": _mm(da_energie), "qf_af": _mm(da_qf)},
    }

    # --- candidate totals: measures applied together ---------------------
    # melenchon: SMIC 1700 + AF x1.1 + pensions {x1.1, x1} + cantine
    # + carburant bloqué (gains directs)
    mel = []
    for k in (1.1, 1.0):
        ps = t_pensions(t_smic(persons, 1700.0, cadre), k)
        mel.append(eff(ps, af_mult=1.1, smic_candidat="melenchon") + g_cantine
                   + mel_carb[0])

    # zemmour (plan Knafo fondu): CSG on activity income + 40 centimes per litre
    kn = [knafo_csg[0] + g_carb40]

    # le-pen: carburants + elec/gaz readings + IR <30 readings + part entière
    lp = []
    for m in EXO_MODES:
        d_ir = eff(_copy(persons), part_entiere=True, exo_moins30=m)
        for e in tva_elec:
            lp.append(g_tva_carb + e + d_ir)

    # attal (v6.1): droit au brut + gel, effects added
    attal_parts = (attal_dab, attal_pa, attal_af, attal_pens)
    attal_tot = {"min": sum(min(v) for v in attal_parts),
                 "max": sum(max(v) for v in attal_parts)}

    # retailleau (v6.1): revenu familial x cotisations x RIA, applied together
    # (toutes les lectures du revenu familial croisées avec les lectures (a)
    # et (b) du RIA)
    ps_ret = t_pct(persons, K_RET_COT)
    ret_tot = [eff(_copy(ps_ret), ria=m, **kw)
               for kw in rf_kw for m in RIA_LECTURES]

    # tondelier: SMIC + pension allowance removal, applied together
    # Comme pour la mesure seule, la situation avec les mesures a deux états
    # pour un retraité : taux de CSG supérieur, puis taux inférieur (voir
    # tond_abat). Taux stable : les deux totaux sont identiques.
    retraite = situation == "retraite"
    tond_tot = [eff(t_smic(persons, SEUIL_TONDELIER, cadre),
                    abat_pens_nul=retraite, taux_implique=b,
                    smic_candidat="tondelier")
                for b in ((False, True) if retraite else (False,))]

    # roussel : SMIC à 2 200 EUR brut, plus les gains directs (énergie en deux
    # lectures, carburant), qui s'ajoutent sans effet sur la prime ni l'impôt
    rous_tot = [rous_smic[0] + g + rous_carb[0] for g in rous_energie]

    # lisnard: salaire readings + accise sur l'électricité (direct gain, additive),
    # toutes les combinaisons des lectures des deux mesures
    lis_tot = [v + g for v in lisnard for g in lisnard_elec]

    # dupont-aignan: SMIC + quotient familial et AF dans le même foyer (un seul
    # calcul du revenu disponible), plus les gains directs (carburants, énergie) ;
    # toutes les combinaisons des lectures de qf_af, de carburants et d'energie.
    da_tot = [eff(t_dupont_smic(persons), **kw) + g + e
              for kw in da_qf_kw for g in da_carb for e in da_energie]

    candidats = {
        "melenchon": _mm(mel),
        "ruffin": _mm(smic1600),
        "glucksmann": _mm(glucksmann),
        "zemmour": _mm(kn),
        "le-pen": _mm(lp),
        "attal": attal_tot,
        "retailleau": _mm(ret_tot),
        "philippe": _mm(philippe),
        "lisnard": _mm(lis_tot),
        "polony": _mm(polony),
        "villepin": _mm(villepin),
        "tondelier": _mm(tond_tot),
        "roussel": _mm(rous_tot),
        "dupont-aignan": _mm(da_tot),
    }

    base_out = {k: base[k] for k in
                ("net", "pa", "af", "ir", "dispo", "parts", "rni", "rfr")}
    return {"base": base_out, "mesures": mesures, "candidats": candidats}


# ---------------------------------------------------------------------------
# 11. Transmission
# ---------------------------------------------------------------------------
BAREME_SUCC = [(8072.0, 0.05), (12109.0, 0.10), (15932.0, 0.15),
               (552324.0, 0.20), (902838.0, 0.30), (1805677.0, 0.40),
               (INF, 0.45)]


def bareme_succession(x):
    return _bareme(x, BAREME_SUCC)


def transmission(P, n):
    P = float(P)
    n = int(n)
    s = P / n
    base = n * bareme_succession(max(s - 100000.0, 0.0))
    philippe = n * bareme_succession(max(min(s, 200000.0) - 100000.0, 0.0))
    remplace = n * bareme_succession(max(min(s, 150000.0) - 131865.0, 0.0))
    ajoute = n * bareme_succession(min(max(s - 100000.0, 0.0), 150000.0))
    # villepin (v6.1): current duties fully avoided if each child's share
    # <= 1 000 000 EUR, otherwise not quantifiable (None)
    villepin = base if s <= 1000000.0 else None
    return {"base_droits": base, "zemmour": base, "philippe": philippe,
            "retailleau_min": min(remplace, ajoute),
            "retailleau_max": max(remplace, ajoute),
            "villepin": villepin}


if __name__ == "__main__":
    import json
    ex = {"situation": "salarie_non_cadre", "couple": True, "enfants": 2,
          "moins3": True, "revenu1": 1800, "revenu2": 1500, "age65": False,
          "carburant": "gazole", "litres": 1004, "facture": 1880}
    print(json.dumps(simulate(ex)["base"], indent=1))
