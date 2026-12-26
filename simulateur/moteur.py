# -*- coding: utf-8 -*-
"""Moteur du simulateur « Et pour moi ? » : généralisation de castypes.py à tout le périmètre.
Barèmes et règles : baremes_2026.md. Calcul statique, année pleine, sans effet sur l'emploi ni sur les prix.
Le portage JavaScript (moteur.js) suit ce fichier ligne à ligne."""
import itertools

P = {
    "smic_h": 12.51, "smic_net": 1501.94, "smic_brut": 1897.35, "pss": 4005.0, "pass": 48060.0, "inflation": 0.018, "sal_moyen": 2733.0,
    "csg_act": 0.092, "csg_ded": 0.068, "csg_nd": 0.024, "crds": 0.005,
    "tranches": [(11600, 0.0), (29579, 0.11), (84577, 0.30), (181917, 0.41), (float("inf"), 0.45)],
    "qf_plaf": 1807.0, "decote": {1: (897.0, 1982.0), 2: (1483.0, 3277.0)}, "decote_taux": 0.4525, "recouv": 61.0,
    "abt_sal": (509.0, 14555.0), "abt_pens": (454.0, 4439.0), "abt_age": [(17670.0, 2822.0), (28430.0, 1411.0)],
    "ria_plafond": 1833.0, "ria_taux": 0.30, "ria_socle": 300.0,
    "pa_mf": 638.28, "pa_taux": 0.5985, "bonif_max": 240.63, "bonif_bas": 59, "bonif_haut": 138, "pa_min": 15.0,
    "af": {2: (152.25, 76.13, 38.06, 79980.0, 106604.0), 3: (347.32, 173.66, 86.83, 86644.0, 113268.0)},
    "csg_pens_seuils": [(13048.0, 3484.0), (17057.0, 4555.0), (26472.0, 7066.0)],
    "csg_pens_taux": [(0.0, 0.0), (0.043, 0.038), (0.074, 0.042), (0.091, 0.059)],
    "accise": {"gazole": 0.6075, "sp95e10": 0.6702}, "prix_carb": {"gazole": 2.06, "sp95e10": 1.94}, "carb_taxes": 610.0,
    "logt_htva": 1872.0, "part_elec_gaz": 1549.0 / 1851.0,
    "dmtg": [(8072, .05), (12109, .10), (15932, .15), (552324, .20), (902838, .30), (1805677, .40), (float("inf"), .45)],
    "cantine_jours": 144, "cantine_prix": 3.80,
}


# ---------------- briques ----------------
def bareme(r, tr):
    impot, bas = 0.0, 0.0
    for haut, t in tr:
        if r > bas:
            impot += (min(r, haut) - bas) * t
        bas = haut
    return impot


def parts_de(couple, enfants, qf_enfants=True, part2=False):
    p = 2.0 if couple else 1.0
    if qf_enfants:
        p += 0.5 * min(enfants, 2) + 1.0 * max(enfants - 2, 0)
        if part2 and enfants >= 2:
            p += 0.5
    return p


def impot(rni, parts, couple, p=P):
    n0 = 2.0 if couple else 1.0
    brut = max(bareme(rni / parts, p["tranches"]) * parts,
               bareme(rni / n0, p["tranches"]) * n0 - p["qf_plaf"] * 2 * (parts - n0))
    forfait, seuil = p["decote"][2 if couple else 1]
    if brut < seuil:
        brut = max(0.0, brut - (forfait - p["decote_taux"] * brut))
    return brut if brut >= p["recouv"] else 0.0


def abt10(x, lo, hi):
    return min(max(x * 0.10, lo), hi, x) if x > 0 else 0.0


# ---- salariés ----
def sal_net_de_brut(b, cadre, p=P):
    pss = p["pss"]
    t1, t2 = min(b, pss), min(max(b - pss, 0.0), 7 * pss)
    cot = 0.069 * t1 + 0.004 * b + 0.0315 * t1 + 0.0864 * t2 + 0.0086 * t1 + 0.0108 * t2
    if b > pss:
        cot += 0.0014 * b
    if cadre:
        cot += 0.00024 * min(b, 4 * pss)
    s = 0.9825 * min(b, 4 * pss) + max(b - 4 * pss, 0.0)
    return b - cot - (p["csg_act"] + p["crds"]) * s, s


def sal_brut_de_net(n, cadre, p=P):
    # la CET fait baisser le net au passage du PSS : on cherche sous le PSS si c'est possible
    if sal_net_de_brut(p["pss"], cadre, p)[0] >= n:
        lo, hi = min(n, p["pss"]), p["pss"]
    else:
        lo, hi = p["pss"], max(n * 2.0, p["pss"] * 2.0)
    for _ in range(200):
        mid = (lo + hi) / 2
        if sal_net_de_brut(mid, cadre, p)[0] < n:
            lo = mid
        else:
            hi = mid
        if hi - lo < 1e-9:
            break
    return (lo + hi) / 2


def salarie(n, cadre, p=P):
    """n : net mensuel. Retourne dict mensuel : net, imposable, assiette CSG."""
    b = sal_brut_de_net(n, cadre, p)
    _, s = sal_net_de_brut(b, cadre, p)
    return {"net": n, "imp": n + (p["csg_nd"] + p["crds"]) * s, "s": s, "brut": b}


# Glucksmann (simulateur du candidat, monsalaire.glucks2027.fr, code de la page lu le 28/11/2026 ; décision A3 du 28/11/2026) :
# SMIC porté à 2 040,65 € brut ; pour un net avant mesure d'au plus 4 000 € par mois, la part de 6,8 % de la CSG est remplacée par un
# barème par tranches d'assiette (seuils : k x 0,9825 x 1 867,02 €) ; au-delà de 4 000 € net, rien (lecture retenue au solde).
# La part qui remplace les 6,8 % reste déductible de l'impôt sur le revenu (lecture de l'auteur).
GL_SMIC_BRUT = 2040.65
GL_SEUILS = [k * 0.9825 * 22404.2 / 12 for k in (1.4, 1.6, 2.0, 2.2, 2.6, 3.0)]
GL_TAUX = [0.026, 0.081, 0.091, 0.091, 0.093, 0.093]


def glucks_sal(n, cadre, p=P):
    """n : net mensuel avant mesure. Retourne (net, imposable) mensuels après la hausse du SMIC brut et la baisse de CSG."""
    b = max(salarie(n, cadre, p)["brut"], GL_SMIC_BRUT)
    net0, s = sal_net_de_brut(b, cadre, p)
    if n > 4000.0:
        return net0, net0 + (p["csg_nd"] + p["crds"]) * s
    l, lo = 0.0, 0.0
    for seuil, t in zip(GL_SEUILS, GL_TAUX):
        l += max(0.0, min(s, seuil) - lo) * t
        lo = seuil
    l += max(0.0, s - GL_SEUILS[-1]) * GL_TAUX[-1]
    net1 = net0 + max(0.0, p["csg_ded"] * s - l)
    return net1, net1 + (p["csg_nd"] + p["crds"]) * s


# ---- indépendants ----
def lin(x, x0, x1, y0, y1):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def tns(r, p=P):
    pas = p["pass"]
    a = 0.74 * r
    x = a / pas
    if x < 0.2: tm = 0.0
    elif x < 0.4: tm = lin(x, 0.2, 0.4, 0.0, 0.015)
    elif x < 0.6: tm = lin(x, 0.4, 0.6, 0.015, 0.04)
    elif x < 1.1: tm = lin(x, 0.6, 1.1, 0.04, 0.065)
    elif x < 2.0: tm = lin(x, 1.1, 2.0, 0.065, 0.077)
    else: tm = lin(min(x, 3.0), 2.0, 3.0, 0.077, 0.085)
    if x <= 1.1: ta = 0.0
    elif x < 1.4: ta = lin(x, 1.1, 1.4, 0.0, 0.031)
    else: ta = 0.031
    cot = tm * a + ta * a
    cot += 0.005 * a if a >= 0.4 * pas else 0.0
    cot += 0.1787 * min(a, pas) + 0.0072 * max(a - pas, 0.0)
    cot += 0.081 * min(a, pas) + 0.091 * min(max(a - pas, 0.0), 3 * pas)
    cot += 0.013 * min(a, pas)
    cot += 0.0025 * pas
    csg = p["csg_act"] * a
    crds = p["crds"] * a
    return {"a": a, "cot": cot, "dispo": r - cot - csg - crds, "imp": r - cot - p["csg_ded"] * a}


# ---- prestations ----
def bonif(r, p=P):
    lo, hi = p["bonif_bas"] * p["smic_h"], p["bonif_haut"] * p["smic_h"]
    if r <= lo:
        return 0.0
    if r >= hi:
        return p["bonif_max"]
    return p["bonif_max"] * (r - lo) / (hi - lo)


def coef_pa(couple, enfants):
    c = 1.5 if couple else 1.0
    return c + 0.3 * min(enfants, 2) + 0.4 * max(enfants - 2, 0)


def prime_avant_crds(revenus, couple, enfants, autres, p=P):
    # autres : prestations du foyer avant CRDS ; seuil de versement de 15 euros testé avant CRDS (suivi législatif Cnaf, 10.6)
    mf = p["pa_mf"] * coef_pa(couple, enfants)
    tot = sum(revenus)
    b = sum(bonif(r, p) for r in revenus if r > 0)
    pa = mf + p["pa_taux"] * tot + b - max(mf, tot + autres)
    return pa if pa >= p["pa_min"] else 0.0


def prime_activite(revenus, couple, enfants, autres, p=P):
    # prime versée, nette de CRDS (ordonnance n° 96-50, art. 14, II, 9° ; registre A-2026-12-26-14)
    return prime_avant_crds(revenus, couple, enfants, autres, p) * (1 - p["crds"])


def alloc_fam(enfants, rni, p=P):
    if enfants < 2:
        return 0.0
    t1, t2, t3, s1, s2 = p["af"][min(enfants, 3)]
    if rni <= s1:
        return t1
    if rni <= s2:   # complément dégressif (CSS D521-2) : (plafond + 12 x montant dû - ressources) / 12
        return t2 + max(0.0, (s1 + 12 * t2 - rni) / 12)
    return t3 + max(0.0, (s2 + 12 * t3 - rni) / 12)


def taux_pension(rfr, parts, p=P):
    d = 2 * (parts - 1)
    for i, (s, inc) in enumerate(p["csg_pens_seuils"]):
        if rfr <= s + inc * d:
            return p["csg_pens_taux"][i]
    return p["csg_pens_taux"][3]


# ---------------- foyer ----------------
def _base_csg(f, s):
    """assiette de CSG supprimée pour un salarié : toute l'assiette (sans_csg), ou limitée par un salaire brut mensuel (csg_plaf : (limite, "plafond" ou "seuil")) ;
    « plafond » : supprimée pour tous sur la part du salaire sous la limite ; « seuil » : supprimée seulement si le salaire est sous la limite (R36, 05/12/2026)"""
    if f.get("sans_csg"):
        return s
    cp = f.get("csg_plaf")
    if not cp:
        return 0.0
    lim = 0.9825 * cp[0]
    return min(s, lim) if cp[1] == "plafond" else (s if s < lim else 0.0)


def foyer(f, p=P):
    """f : situation normalisée (voir normalise). Retourne le détail annuel."""
    sit, couple, enf = f["situation"], f["couple"], f["enfants"]
    parts = parts_de(couple, enf, f.get("qf_enfants", True), f.get("part2", False))
    revs = [r for r in (f["r1"], f["r2"]) if r > 0]
    out = {"parts": parts}
    act_mens = []          # revenus d'activité mensuels pour la prime d'activité
    net = 0.0
    if sit in ("salarie_non_cadre", "salarie_cadre"):
        cadre = sit == "salarie_cadre"
        rnc = 0.0
        pers = []
        for i, n in enumerate(revs):
            s = salarie(n, cadre, p)
            dn = f["dnet"][i] if i < len(f["dnet"]) else 0.0
            bc = _base_csg(f, s["s"])
            net_m = n + dn + p["csg_act"] * bc
            imp_m = s["imp"] + dn + p["csg_ded"] * bc
            if f.get("glucks"):
                n1, i1 = glucks_sal(n, cadre, p)
                net_m, imp_m = n1 + dn, i1 + dn
            imp = imp_m * 12
            pers.append(imp - abt10(imp, *p["abt_sal"]))
            rnc += pers[-1]
            net += net_m * 12
            act_mens.append(net_m)
        rni = rnc
        rfr = rni
    elif sit == "independant":
        rnc = 0.0
        pers = []
        for r in revs:
            t = tns(r, p)
            d = t["dispo"] + (p["csg_act"] * t["a"] if f.get("sans_csg") else 0.0)
            imp = t["imp"] + (p["csg_ded"] * t["a"] if f.get("sans_csg") else 0.0)
            net += d
            rnc += imp
            pers.append(imp)
            act_mens.append(imp / 12)
        rni = rnc
        rfr = rni
    else:   # retraités
        pens = [12 * r * f.get("pens_coef", 1.0) for r in revs]

        def calc(t):
            imps = [x * (1 - t[1]) for x in pens]
            abt = 0.0 if f.get("sans_abt10") else (min(sum(min(max(0.1 * x, p["abt_pens"][0]), x) for x in imps), p["abt_pens"][1]) if imps else 0.0)
            rn = sum(imps) - abt
            aa = 0.0
            if f["age65"]:
                for plaf, m in p["abt_age"]:
                    if rn <= plaf:
                        aa = m
                        break
                if couple:
                    aa *= 2
            return rn, rn - aa
        tl = p["csg_pens_taux"]
        taux = tl[3]
        for i, t in enumerate(tl):     # plus bas taux t tel que h(t) <= t
            if tl.index(taux_pension(calc(t)[1], parts, p)) <= i:
                taux = t
                break
        if f.get("csg_pens_bas"):      # aucun taux stable : l'autre état, le taux qu'implique le revenu obtenu (lissage, année suivante)
            bas = taux_pension(calc(taux)[1], parts, p)
            if tl.index(bas) < tl.index(taux):
                taux = bas
        rni_af, rfr = calc(taux)
        net = sum(x * (1 - taux[0]) for x in pens)
        rni = rfr      # impôt calculé après l'abattement des 65 ans et plus
        out["rni_af"] = rni_af
    # allocations familiales (ou revenu familial qui les remplace)
    # af_univ : allocations familiales sans modulation selon les ressources (Dupont-Aignan, registre du 10/12/2026, H3)
    af_m = alloc_fam(enf, 0.0 if f.get("af_univ") else out.get("rni_af", rni), p) * f.get("af_coef", 1.0)
    af_res = af_m / (1 - p["crds"])   # allocations avant CRDS dans les ressources de la prime (registre A-2026-12-26-26)
    if f.get("af_override") is not None:
        af_m = af_res = f["af_override"]   # prestation nouvelle sans CRDS annoncée : montant annoncé (A-2026-12-26-27)
    if f.get("ria"):
        pa_m = sum(max(0.0, p["ria_taux"] * (p["ria_plafond"] - x)) for x in act_mens)
        # R94 : seconde lecture, RIA Socle (300 € par mois) pour l'adulte sans revenu d'activité d'un foyer d'actifs (livret Travail, p. 23)
        if f.get("ria_socle") and sit != "retraite" and act_mens:
            pa_m += p["ria_socle"] * max(0, (2 if couple else 1) - len(act_mens))
    else:
        # R61 : les seuils de la bonification suivent le SMIC horaire du candidat quand il relève le SMIC (art. D. 843-2 du CSS)
        pa_m = prime_activite(act_mens, couple, enf, af_res, dict(p, smic_h=f["smic_h"]) if f.get("smic_h") else p) if act_mens else 0.0
    rni_ir = rni
    if f.get("exo30") and sit != "retraite":
        cap = 4 * (p["smic_brut"] if f["exo30"] == "limite" else p["smic_net"]) * 12
        ys = [y for y, r in zip(f["young"], (f["r1"], f["r2"])) if r > 0]
        for y, r in zip(ys, pers):
            if y:
                rni_ir -= min(r, cap) if f["exo30"] == "limite" else (r if r <= cap else 0.0)
    ir = impot(rni_ir, parts, couple, dict(p, qf_plaf=f["qf_plaf"]) if f.get("qf_plaf") else p)   # qf_plaf : plafond du candidat (H3)
    out.update({"net": net, "af": af_m * 12, "pa": pa_m * 12, "ir": ir, "rni": rni, "rfr": rfr,
                "dispo": net + af_m * 12 + pa_m * 12 - ir, "act_mens": act_mens})
    return out


def normalise(inp):
    couple = bool(inp.get("couple"))
    r2 = float(inp.get("revenu2") or 0.0) if couple else 0.0
    return {"situation": inp["situation"], "couple": couple, "enfants": int(inp.get("enfants", 0)),
            "moins3": bool(inp.get("moins3")) and int(inp.get("enfants", 0)) > 0,
            "r1": float(inp["revenu1"]), "r2": r2, "age65": bool(inp.get("age65")), "dnet": [0.0, 0.0],
            "young": [bool(inp.get("moins30_1")), bool(inp.get("moins30_2")) and couple]}


def variante(f, **kw):
    g = dict(f)
    g["dnet"] = list(f["dnet"])
    g.update(kw)
    return g


# ---------------- énergie ----------------
def energie(inp, p=P):
    acc = p["accise"][inp.get("carburant", "gazole")]
    prix_ht = p["prix_carb"][inp.get("carburant", "gazole")] / 1.2   # prix moyen 2026 hors TVA
    litres, facture = float(inp.get("litres", 0)), float(inp.get("facture", 0))
    return {"tva_carb": 0.145 * litres * prix_ht, "tva_elec": 0.145 * facture / 1.2, "accises": litres * acc / 3 * 1.2, "carb40": litres * 0.40,
            "tva_accise": 0.20 * acc * litres,   # Dupont-Aignan (H2) : TVA sur l'accise, calcul de l'auteur
            # Roussel (registre A-2026-12-21-09 et 10) : 30 % de la facture d'électricité et de gaz, chiffre du candidat ; carburant plafonné à 1,60 € le litre
            "elec30": 0.30 * facture, "carb160": litres * max(0.0, p["prix_carb"][inp.get("carburant", "gazole")] - 1.60),
            # registre A-2026-12-22-02 et 05 : carburant à 1,70 € le litre (Mélenchon) ; gaz 20 % moins cher, électricité divisée par deux (Dupont-Aignan)
            "carb170": litres * max(0.0, p["prix_carb"][inp.get("carburant", "gazole")] - 1.70), "fact20": 0.20 * facture, "fact50": 0.50 * facture}


def prefill(carburant, p=P):
    return {"litres": int(round(p["carb_taxes"] / p["accise"][carburant])),
            "facture": int(round(p["logt_htva"] * p["part_elec_gaz"] * 1.2))}


# Lisnard (registre A-2026-12-17-23) : suppression de la part de l'État dans l'accise sur l'électricité, gain direct le même pour tous
# les foyers = consommation moyenne d'un site résidentiel (CRE, T2 2026 : 144,6 TWh / 35 035 000 sites) x tarif des ménages du
# 1er août 2026 (30,62 €/MWh) x part de l'État dans l'accise brute prévue en 2027 (5,3 / 10,3, PLF 2027) x 1,2 (TVA) ;
# autre lecture, décision de Nicolas du 17/12/2026 : le chiffre du candidat, 300 € par an
LISNARD_ACCISE_ELEC = (144.6e6 / 35035000.0) * 30.62 * (5.3 / 10.3) * 1.2

# ---------------- mesures ----------------
SAL = ("salarie_non_cadre", "salarie_cadre")


def _smic(f, seuil, smic_h=None):
    """SMIC net porté à `seuil` ; smic_h : SMIC horaire brut du candidat, qui déplace les seuils de la bonification de la prime d'activité
    pour tous les foyers, salariés ou non (R61, 05/12/2026 ; jamais sous le SMIC horaire actuel)"""
    if smic_h is not None:
        f = variante(f, smic_h=smic_h)
    if f["situation"] not in SAL:
        return f
    r1 = max(f["r1"], seuil) if f["r1"] > 0 else 0.0
    r2 = max(f["r2"], seuil) if f["r2"] > 0 else 0.0
    return variante(f, r1=r1, r2=r2)


def mesures_scenarios(f, e, p=P):
    """Pour chaque candidat : liste de mesures ; chaque mesure = liste de lectures ;
    chaque lecture = (transformation du foyer, gain direct, composante séparée ?)."""
    sal = f["situation"] in SAL
    ret = f["situation"] == "retraite"
    enf = f["enfants"]
    revs = [r for r in (f["r1"], f["r2"]) if r > 0]
    cant = (enf - (1 if f["moins3"] else 0)) * p["cantine_jours"] * p["cantine_prix"] if enf > 0 else 0.0
    M = {}
    h_net = lambda net: p["smic_h"] * max(1.0, net / p["smic_net"])        # SMIC horaire brut d'un SMIC net visé, à cotisations inchangées
    h_brut = lambda brut: p["smic_h"] * max(1.0, brut / p["smic_brut"])    # SMIC horaire brut d'un SMIC brut mensuel annoncé
    M["melenchon"] = {
        "smic": [lambda g: _smic(g, 1700.0, h_net(1700.0))],
        "af10": [lambda g: variante(g, af_coef=g.get("af_coef", 1.0) * 1.1)],
        "cantine": [("direct", cant)],
        "pensions10": [lambda g: variante(g, pens_coef=1.1), lambda g: g] if ret else [lambda g: g],
        "carburant": [("direct", e["carb170"])],
    }
    M["ruffin"] = {"smic": [lambda g: _smic(g, 1600.0, h_net(1600.0))]}
    M["glucksmann"] = {"smic": [lambda g: variante(g, glucks=True, smic_h=h_brut(GL_SMIC_BRUT)) if g["situation"] in SAL else variante(g, smic_h=h_brut(GL_SMIC_BRUT))]}   # R30 : SMIC brut et CSG (simulateur du candidat)
    M["zemmour"] = {"csg": [lambda g: variante(g, sans_csg=True) if g["situation"] != "retraite" else g],
                    "carburants": [("direct", e["carb40"])]}
    act = f["situation"] != "retraite" and any(y and r > 0 for y, r in zip(f["young"], (f["r1"], f["r2"])))
    M["le-pen"] = {"tva_carburants": [("direct", e["tva_carb"])],
                   "tva_elec_gaz": [("direct", e["tva_elec"])],   # R65 : le dossier du RN du 06/10/2026 compte l'électricité et le gaz, plus de borne à zéro
                   "ir_moins30": [lambda g: variante(g, exo30="limite"), lambda g: variante(g, exo30="condition")] if act else [lambda g: g],
                   "part_entiere": [lambda g: variante(g, part2=True)] if enf >= 2 else [lambda g: g]}
    def pct(k):
        return lambda g: variante(g, dnet=[k * g["r1"], k * g["r2"]]) if g["situation"] in SAL else g
    # Retailleau : revenu familial (240 € par enfant, quotient familial supprimé), cotisations salariales, RIA
    if enf == 0:
        rf = [lambda g: g]
    else:
        ms = [240.0 * enf]
        if enf >= 3 and 1000.0 > 240.0 * enf:
            ms.append(1000.0)
        rf = [(lambda m: (lambda g: variante(g, af_override=m, qf_enfants=False)))(m) for m in ms]
    M["retailleau"] = {"revenu_familial": rf, "cotisations": [pct(500.0 / 12 / 2238.0)],
                       "ria": [lambda g: variante(g, ria=True), lambda g: variante(g, ria=True, ria_socle=True)]}
    M["philippe"] = {"ir_jeunes_parents": [("ir_red", 2500.0), ("ir_red", 3000.0)] if f["moins3"] else [("direct", 0.0)]}
    M["lisnard"] = {"salaire": [pct(0.10), pct(0.16)], "accise_elec": [("direct", LISNARD_ACCISE_ELEC), ("direct", 300.0)]}
    M["villepin"] = {"salaire": [pct(100.0 / 1501.94), pct(200.0 / 2797.0)]}  # programme du 20/11/2026, prop. 106 ; 2 797 € : Insee Première n° 2132
    # R36 (05/12/2026) : brochure du 02/12/2026, CSG supprimée jusqu'à 3 000 € bruts par mois ; l'autre lecture (seulement sous 3 000 € bruts) est retirée le 22/12/2026, le site du candidat l'écartant (A-2026-12-22-25)
    M["attal"] = {"droit_au_brut": [lambda g: variante(g, csg_plaf=(3000.0, "plafond")) if g["situation"] in SAL else g]}
    smic2000 = sal_net_de_brut(2000.0, False, p)[0]
    M["tondelier"] = {"smic": [lambda g: _smic(g, smic2000, h_brut(2000.0))],
                      "abattement_pensions": [lambda g: variante(g, sans_abt10=True), lambda g: variante(g, sans_abt10=True, csg_pens_bas=True)] if ret else [lambda g: g]}
    # Roussel (registre A-2026-12-21-07 à 10) : SMIC à 2 200 € brut ; TVA à 5,5 % sur le gaz et l'électricité (calcul de l'auteur) ou 30 % de la
    # facture (chiffre du candidat) ; carburant plafonné à 1,60 € le litre
    smic2200 = sal_net_de_brut(2200.0, False, p)[0]
    M["roussel"] = {"smic": [lambda g: _smic(g, smic2200, h_brut(2200.0))],
                    "energie": [("direct", e["tva_elec"]), ("direct", e["elec30"])],
                    "carburant": [("direct", e["carb160"])]}
    # Dupont-Aignan (registre du 10/12/2026, H1 à H3) : SMIC à 1 600 € net par une baisse des cotisations salariales (brut inchangé),
    # TVA sur l'accise des carburants supprimée, quotient familial et allocations familiales « au niveau de 2012 »
    def nda_smic(g):
        if g["situation"] not in SAL:
            return g
        return variante(g, dnet=[g["dnet"][0] + (max(0.0, 1600.0 - g["r1"]) if g["r1"] > 0 else 0.0),
                                 g["dnet"][1] + (max(0.0, 1600.0 - g["r2"]) if g["r2"] > 0 else 0.0)])
    M["dupont-aignan"] = {"smic": [nda_smic],
                          "carburants": [("direct", e["tva_accise"]), ("direct", e["carb40"])],   # A-2026-12-22-04 : TVA seule, ou 40 centimes
                          "energie": [("direct", e["fact20"]), ("direct", e["fact50"])],         # A-2026-12-22-05 : tout gaz, ou tout électrique
                          "qf_af": [lambda g: variante(g, qf_plaf=2336.0, af_univ=True), lambda g: variante(g, qf_plaf=3000.0, af_univ=True)] if enf > 0 else [lambda g: g]}
    # Polony (registre A-2026-12-17-21 ; S508, p. 4) : + 250 € nets par mois à brut inchangé pour chaque salarié dont le brut mensuel,
    # déduit de son net, est d'au plus 4 500 € ; financement par la CSG élargie non chiffré pour les foyers (barème non publié)
    def polony_sal(g):
        if g["situation"] not in SAL:
            return g
        cadre = g["situation"] == "salarie_cadre"
        d = [250.0 if r > 0 and round(sal_brut_de_net(r, cadre, p), 2) <= 4500.0 else 0.0 for r in (g["r1"], g["r2"])]
        return variante(g, dnet=[g["dnet"][0] + d[0], g["dnet"][1] + d[1]])
    M["polony"] = {"salaire": [polony_sal]}
    return M


def _attal(f, base, p=P):
    k = 1 + p["inflation"]
    if base["act_mens"]:
        # revenus d'activité indexés, paramètres de la prime et allocations familiales gelés
        pa_gel = prime_activite([r * k for r in base["act_mens"]], f["couple"], f["enfants"], base["af"] / 12 / (1 - p["crds"]), p) * 12
        pa = pa_gel - k * base["pa"]
    else:
        pa = 0.0
    af = -p["inflation"] * base["af"]
    if f["situation"] == "retraite":
        pen = foyer(f, p)["dispo"] - foyer(variante(f, pens_coef=k), p)["dispo"]
    else:
        pen = 0.0
    return {"pa": (pa, pa), "af": (af, af), "pensions": (min(pen, 0.0), max(pen, 0.0)) if pen != 0 else (0.0, 0.0)}


def _eval(f, base, lectures, p=P):
    """lectures : liste d'éléments (fonction, ('direct', x), ('ir_red', plafond)) combinés ensemble."""
    g = f
    direct = 0.0
    ir_red = 0.0
    for l in lectures:
        if callable(l):
            g = l(g)
        elif l[0] == "direct":
            direct += l[1]
        elif l[0] == "ir_red":   # réduction d'impôt plafonnée (Philippe)
            ir_red += l[1]
    r = foyer(g, p) if g is not f else base
    d = r["dispo"] - base["dispo"] + direct
    if ir_red:
        d += min(r["ir"], ir_red)
    return d, r


def simulate(inp, p=None):
    p = dict(P) if p is None else p
    if "smic_h_bonif" in inp:
        p = dict(p); p["smic_h"] = inp["smic_h_bonif"]
    f = normalise(inp)
    base = foyer(f, p)
    e = energie(inp, p)
    M = mesures_scenarios(f, e, p)
    mes, cand = {}, {}
    for cid, ms in M.items():
        mes[cid] = {}
        for k, lects in ms.items():
            vals = [_eval(f, base, [l], p)[0] for l in lects]
            mes[cid][k] = {"min": min(vals), "max": max(vals)}
        combos = [_eval(f, base, list(c), p)[0] for c in itertools.product(*ms.values())]
        cand[cid] = {"min": min(combos), "max": max(combos)}
    a = _attal(f, base, p)
    mes["attal"].update({k: {"min": v[0], "max": v[1]} for k, v in a.items()})
    cand["attal"] = {"min": cand["attal"]["min"] + sum(v[0] for v in a.values()), "max": cand["attal"]["max"] + sum(v[1] for v in a.values())}
    b = {k: base[k] for k in ("net", "pa", "af", "ir", "dispo", "parts", "rni", "rfr")}
    return {"base": b, "mesures": mes, "candidats": cand}


def cascade(inp, cid, key, lecture=0, p=None):
    """Effet brut, prime d'activité, allocations, impôt, gain net pour une mesure (lecture donnée)."""
    p = dict(P) if p is None else p
    f = normalise(inp)
    base = foyer(f, p)
    e = energie(inp, p)
    if cid == "attal" and key != "droit_au_brut":
        return None
    l = mesures_scenarios(f, e, p)[cid][key][lecture]
    d, r = _eval(f, base, [l], p)
    if not callable(l):
        if l[0] == "ir_red":
            return {"brut": min(base["ir"], l[1]), "pa": 0.0, "af": 0.0, "ir": 0.0, "net": d}
        return {"brut": l[1], "pa": 0.0, "af": 0.0, "ir": 0.0, "net": d}
    return {"brut": r["net"] - base["net"], "pa": r["pa"] - base["pa"], "af": r["af"] - base["af"],
            "ir": -(r["ir"] - base["ir"]), "net": d}


def dmtg(x, p=P):
    return bareme(max(x, 0.0), p["dmtg"])


def transmission(P_, n, p=P):
    s = P_ / n
    base = n * dmtg(s - 100000, p)
    ret = (n * dmtg(min(s, 150000) - 131865, p), n * dmtg(min(max(s - 100000, 0), 150000), p))
    return {"base_droits": base, "zemmour": base, "philippe": n * dmtg(min(s, 200000) - 100000, p),
            "retailleau_min": min(ret), "retailleau_max": max(ret),
            "villepin": base if s <= 1000000 else None}
