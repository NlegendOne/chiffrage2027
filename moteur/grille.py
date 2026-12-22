# -*- coding: utf-8 -*-
"""Moteur de la grille : des tables (donnees/*.csv) aux soldes, lettres, écarts, verdicts, variantes et solde annoncé.

Rien n'est saisi ici : ce module ne contient aucun montant. Les valeurs de méthode viennent de la table parametres_methode,
les montants des candidats de montants_annonces, les chiffres de comparaison de reperes (rattachés à une mesure type),
les lectures propres à une ligne de la table lectures (chacune avec son motif).

Règles appliquées (methode.md, § 1 à 3), dans l'ordre :
1. ligne créditée au chiffre du candidat (précise sans repère, coût annoncé, enveloppe) : comptée à son montant ;
2. ligne non créditée (floue, total non détaillé, retour mécanique, mécanisme non décrit) : zéro au solde, son montant au bout favorable ;
3. ligne neutre ou ponctuelle : zéro en 2032 ;
4. ligne chiffrée par l'auteur ou par un tiers : valeur du repère la plus favorable au solde (règle 6), l'autre au bout défavorable ;
   quand le repère est unitaire (par poste, par place, par point), montant = paramètre du candidat x repère ; si le candidat
   donne une fourchette de paramètre, le bout le moins favorable au solde est compté (règle 7) ;
5. ligne confrontée : écart = distance entre le montant confronté et la fourchette du repère, dans le sens qui enjolive le
   programme ; un écart inférieur au seuil (3 % du montant) est nul ; le solde compte le montant corrigé de l'écart minimum ;
6. une lecture propre à la ligne (table lectures) remplace la valeur calculée du champ nommé, et elle est listée.
"""
import math

CREDITEES = ("non vérifiable précise", "coût du candidat", "enveloppe", "enveloppe ou coût du candidat", "à risque", "ajustement",
             "chiffrage du candidat hors total", "lecture du candidat", "autofinancement non crédité")
NON_CREDITEES = ("non vérifiable floue", "non rattaché", "retour mécanique non crédité", "non créditée (mécanisme)")
NULLES = ("neutre", "ponctuelle", "croissance", "hors programme", "non chiffrée", "incluse dans une autre ligne")
ABSENTES = ("non trouvé",)
VOTEE = "hausse déjà votée"   # méthode, § 2, règle 21 : ligne commune à tous, distincte des mesures du candidat
CHIFFREES = ("chiffrage de l'auteur", "calcul de l'auteur", "chiffrage d'un tiers", VOTEE)
CONFRONTEE = "confrontée"
REGLES = CREDITEES + NON_CREDITEES + NULLES + ABSENTES + CHIFFREES + (CONFRONTEE,)

# catégories du solde annoncé (methode.md, § 9, règle 14)
NON_DETAILLE = ("non vérifiable floue", "non rattaché", "non créditée (mécanisme)", "retour mécanique non crédité", "croissance",
                "autofinancement non crédité", "hors programme")
POSTES = ("économies et recettes non détaillées ou non créditées", "mesures juridiquement fragiles", "chiffres corrigés par un repère",
          "mesures que le candidat ne chiffre pas", "autres lectures de l'auteur", "hausse déjà votée, commune à tous")
VARIANTES_GENERIQUES = ("floues créditées au montant du candidat", "totaux non détaillés crédités",
                        "solde strict : économies et recettes créditées au seul chiffre du candidat retirées",
                        "floues et totaux non détaillés crédités", "écarts confrontés au milieu", "écarts confrontés au maximum",
                        "chiffrages de l'auteur à l'autre bout")
SENS = {"améliore": 1, "dégrade": -1, "neutre": 0}


def arrondi(x, n):
    return round(x, n)


class Parametres(dict):
    """Paramètres de méthode : {cle: valeur}. Une clé absente arrête le calcul."""
    def __missing__(self, k):
        raise KeyError(f"paramètre de méthode absent : {k}")


def parametres(lignes):
    P = Parametres({l["cle"]: l["valeur"] for l in lignes})
    P["chemin_md"] = arrondi(P["chemin_points_pib"] * P["point_pib_md"], 2)      # 2,4 points de PIB : le chemin vers 3 %
    return P


def lettre_solde(s, P):
    ref = P["chemin_md"]
    return None if s is None else ("A" if s >= ref * P["seuil_solde_a"] else "B" if s >= ref * P["seuil_solde_b"] else "C" if s >= 0 else "D")


def lettre_fiabilite(t, P):
    return "A" if t < P["seuil_fiable_a"] else "B" if t < P["seuil_fiable_b"] else "C" if t < P["seuil_fiable_c"] else "D"


def bornes_repere(m, rep, P):
    """Fourchette du chiffre de comparaison de la ligne, en Md€ : (bas, haut) pour le paramètre retenu, et pour l'autre bout du
    paramètre quand le candidat donne une fourchette. Renvoie None s'il n'y a pas de repère."""
    if rep is None or (rep["valeur_min"] is None and not rep["parametre_methode"]):
        return None
    lo, hi = rep["valeur_min"], rep["valeur_max"]
    if rep["parametre_methode"]:      # repère unitaire dont la valeur est un paramètre de méthode (même coût pour tous)
        u = P[rep["parametre_methode"]]
        lo = hi = u * rep["facteur"]
    if rep["unite"] == "Md€":
        return (lo, hi), None
    pmin, pmax = m["parametre_min"], m["parametre_max"]
    if pmin is None:
        raise ValueError(f"{m['mesure_id']} : repère unitaire sans paramètre")
    s = SENS[m["sens"]]
    # règle 7 : entre deux paramètres du candidat, le moins favorable au solde est compté
    p_compte, p_autre = (pmin, pmax) if s > 0 else (pmax, pmin)
    f = lambda p: (arrondi(p * lo / 1e9, 3), arrondi(p * hi / 1e9, 3))
    return f(p_compte), (f(p_autre) if pmax != pmin else None)


def calculer_ligne(m, rep, P, lectures):
    """m : ligne de la table mesures, enrichie de montant_candidat (montant retenu par le candidat, None s'il ne chiffre pas) ;
    rep : son repère (ou None) ; lectures : {champ: valeur} propres à la ligne. Renvoie le dict des sorties de la ligne."""
    s = SENS[m["sens"]]
    regle = m["regle"]
    mc = m["montant_candidat"]
    # niveau 2032 de l'annonce (méthode, § 2, règle 1) : montant annuel en vigueur en 2032, enveloppe divisée par sa durée
    M = m["annonce_2032"] if (m.get("annonce_2032") is not None and (isinstance(mc, (int, float)) or m.get("montant_texte"))) else None
    b = bornes_repere(m, rep, P)
    r = f = d = None
    emin = emax = None
    favorable_au_solde = False
    if regle in CREDITEES:
        r = f = d = M
    elif regle in NON_CREDITEES:
        r, f, d = 0, M, 0
    elif regle in NULLES:
        r = f = d = 0
    elif regle in ABSENTES:
        pass
    elif regle in CHIFFREES:
        if b is None:
            raise ValueError(f"{m['mesure_id']} : ligne chiffrée sans repère")
        (lo, hi), autre = b
        f, d = (hi, lo) if s > 0 else (-lo, -hi)
        r = f
        if autre:                       # fourchette de paramètre du candidat : l'autre bout va au bout favorable
            f = autre[1] if s > 0 else -autre[0]
    elif regle == CONFRONTEE:
        pass
    else:
        raise ValueError(f"{m['mesure_id']} : règle inconnue {regle!r}")
    conf = m["montant_confronte"] if m["montant_confronte"] is not None else (abs(mc) if isinstance(mc, (int, float)) else None)
    if b is not None and conf is not None and (regle == CONFRONTEE or m["compte_chiffres_fiables"]):
        (lo, hi), _ = b
        if s >= 0:      # économie ou recette : enjolivée si elle dépasse le repère
            emin, emax = max(0.0, conf - hi), max(0.0, conf - lo)
        else:           # coût : enjolivé s'il est inférieur au repère
            emin, emax = max(0.0, lo - conf), max(0.0, hi - conf)
        emin, emax = arrondi(emin, 3), arrondi(emax, 3)
        seuil = P["seuil_ecart_nul"] * conf
        if 0 < emin < seuil:
            emin = 0
        if 0 < emax < seuil:
            emax = 0
        if regle == CONFRONTEE:
            if s >= 0:
                r, d = arrondi(conf - emin, 3), arrondi(conf - emax, 3)
            else:
                r, d = -arrondi(conf + emin, 3), -arrondi(conf + emax, 3)
            # précédent du 15/11/2026 (v6.8) : un montant annoncé moins favorable au solde que le repère (économie inférieure, coût
            # supérieur), au-delà du seuil, cède la place au repère le plus favorable ; le chiffre du candidat va à l'autre bout
            if s >= 0 and lo - conf >= seuil and lo > conf:
                r, d, favorable_au_solde = hi, conf, True
            elif s < 0 and conf - hi >= seuil and conf > hi:
                r, d, favorable_au_solde = -lo, -conf, True
            f = r
    if b is not None and conf is not None and regle != CONFRONTEE and m["compte_chiffres_fiables"]:
        (lo, hi), _ = b
        favorable_au_solde = (s >= 0 and lo - conf >= P["seuil_ecart_nul"] * conf and lo > conf) or (s < 0 and conf - hi >= P["seuil_ecart_nul"] * conf and conf > hi)
    out = dict(retenu=r, favorable=f, defavorable=d, ecart_min=emin, ecart_max=emax, favorable_au_solde=favorable_au_solde)
    for champ in ("retenu", "favorable", "defavorable", "ecart_min", "ecart_max"):
        if champ in lectures:
            out[champ] = lectures[champ]
    # bouts des variantes « écarts confrontés au milieu » et « au maximum » : seulement pour les lignes confrontées
    if regle == CONFRONTEE and out["favorable"] is not None and out["defavorable"] is not None:
        out["milieu"] = arrondi((out["favorable"] + out["defavorable"]) / 2, 3)
        out["ecart_max_applique"] = out["defavorable"]
    else:
        out["milieu"] = out["ecart_max_applique"] = None
    # solde strict (methode.md, § 2, règle 2) : économie ou recette créditée au seul chiffre du candidat, sans repère
    out["strict_sortie"] = out["retenu"] if (regle == "non vérifiable précise" and out["retenu"] is not None and out["retenu"] > 0
                                             and rep is None and not m["poste_repere"]) else None
    out["si_floues_creditees"] = None
    for champ in ("milieu", "ecart_max_applique", "strict_sortie", "si_floues_creditees"):
        if champ in lectures:
            out[champ] = lectures[champ]
    return out


def categorie_verdict(m, o):
    """Catégorie affichée du verdict (methode.md, § 3) : sortie, jamais saisie."""
    if m["regle"] == "à risque":
        return "à risque"
    if (m["regle"].startswith("non vérifiable") or m["regle"] == CONFRONTEE) and not m["compte_chiffres_fiables"]:
        return "non vérifiable"
    if o["ecart_min"] is None:
        return "non vérifiable"
    s = SENS[m["sens"]]
    if o["ecart_min"] > 0 or o["ecart_max"] > 0:      # écart minimum nul et maximum positif : « possible », même catégorie (§ 3)
        return "sous-estimé" if s < 0 else "surestimé"
    return "favorable au solde" if o["favorable_au_solde"] else "cohérent"


def fiabilite(lignes, P, mention=None):
    """Axe « Il dit vrai » : lignes = [{id, montant, ecart_min, ecart_max}] ; mention : texte rédigé qui remplace la mention par défaut."""
    v = dict(lignes_confrontees=len(lignes), lignes=lignes)
    if len(lignes) < P["seuil_nombre_montants"]:
        v.update(lettre="rien à vérifier", mention=mention or f"moins de {P['seuil_nombre_montants']} montants confrontés")
        return v
    m = arrondi(sum(l["montant"] for l in lignes), 3)
    e0 = arrondi(sum(l["ecart_min"] for l in lignes), 3)
    e1 = arrondi(sum(l["ecart_max"] for l in lignes), 3)
    em = arrondi((e0 + e1) / 2, 3)
    v.update(montant_confronte=m, ecarts_min=e0, ecarts_milieu=em, ecarts_max=e1,
             taux=arrondi(e0 / m, 5), lettre=lettre_fiabilite(e0 / m, P), taux_milieu=arrondi(em / m, 5), lettre_milieu=lettre_fiabilite(em / m, P),
             taux_max=arrondi(e1 / m, 5), lettre_max=lettre_fiabilite(e1 / m, P), mention=None)
    return v


def _fn_generique(nom):
    if nom == "floues créditées au montant du candidat":
        return lambda k: k["favorable"] if k["regle"] == "non vérifiable floue" else (k["si_floues_creditees"] if k["si_floues_creditees"] is not None else k["retenu"])
    if nom == "totaux non détaillés crédités":
        return lambda k: k["favorable"] if k["regle"] == "non rattaché" else k["retenu"]
    if nom.startswith("solde strict"):
        return lambda k: 0 if k["strict_sortie"] else k["retenu"]
    if nom == "floues et totaux non détaillés crédités":
        return lambda k: k["favorable"] if k["regle"] in ("non vérifiable floue", "non rattaché") else (k["si_floues_creditees"] if k["si_floues_creditees"] is not None else k["retenu"])
    if nom == "écarts confrontés au milieu":
        return lambda k: (k["milieu"] if k["milieu"] is not None else k["retenu"]) if k["regle"] == CONFRONTEE else k["retenu"]
    if nom == "écarts confrontés au maximum":
        return lambda k: (k["ecart_max_applique"] if k["ecart_max_applique"] is not None else k["retenu"]) if k["regle"] == CONFRONTEE else k["retenu"]
    if nom == "chiffrages de l'auteur à l'autre bout":
        return lambda k: (k["defavorable"] if k["defavorable"] is not None else k["retenu"]) if k["regle"] in ("chiffrage de l'auteur", "calcul de l'auteur") else k["retenu"]
    raise ValueError(nom)


def variante(nom, typ, substitutions, defragilise, K, P):
    if typ == "générique":
        fn = _fn_generique(nom)
    else:
        fav = {k["ligne_id"]: k["favorable"] for k in K}
        o = {i: (fav[i] if v is None else v) for i, v in substitutions.items()}
        inconnues = set(o) - set(fav)
        if inconnues:
            raise ValueError(f"variante {nom!r} : lignes inconnues {sorted(inconnues)}")
        fn = lambda k: o[k["ligne_id"]] if k["ligne_id"] in o else k["retenu"]
    v0 = arrondi(sum((fn(k) or 0) for k in K if not k["fragile"] or k["ligne_id"] in defragilise), 2)
    v1 = arrondi(sum((fn(k) or 0) for k in K), 2)
    return dict(variante=nom, solde=v0, lettre=lettre_solde(v0, P), solde_avec_fragiles=v1, lettre_avec_fragiles=lettre_solde(v1, P))


def annonce(K, solde, annonce_globale, P):
    """Solde annoncé et écart en six postes (methode.md, § 9, règle 14). K : lignes calculées, avec annonce_2032 (niveau 2032 de
    l'annonce du candidat, null si l'annonce est remplacée), chiffre (le candidat chiffre la ligne) et compte_annonce."""
    tot, n, postes = 0.0, 0, {p: 0.0 for p in POSTES}
    for k in K:
        if k["annonce_exclue"]:      # annonce remplacée : hors du solde annoncé (donnees/LISEZ-MOI.md, « Pour chaque ligne non exclue »)
            continue
        a = k["annonce_2032"]
        a = a or 0.0
        v = 0.0 if k["fragile"] else (k["retenu"] or 0.0)
        if k["chiffre"]:
            tot += a
            n += 1 if k["regle"] != "neutre" else 0
        dlt = a - v
        if k["fragile"]:
            postes["mesures juridiquement fragiles"] += dlt
        elif k["regle"] == VOTEE:
            postes["hausse déjà votée, commune à tous"] += dlt
        elif not k["chiffre"]:
            postes["mesures que le candidat ne chiffre pas"] += dlt
        elif k["regle"] in NON_DETAILLE:
            postes["économies et recettes non détaillées ou non créditées"] += dlt
        elif k["regle"] == CONFRONTEE or k["poste_repere"]:
            postes["chiffres corrigés par un repère"] += dlt
        else:
            postes["autres lectures de l'auteur"] += dlt
    if annonce_globale:
        tot += annonce_globale["montant_md"]
        n += 1
        postes[annonce_globale["poste"]] += annonce_globale["montant_md"]
    tot = arrondi(tot, 2)
    ec = arrondi(tot - solde, 2)
    postes = {p: arrondi(x, 2) for p, x in postes.items()}
    if abs(sum(postes.values()) - ec) >= 0.05:
        raise ValueError(f"solde annoncé : la somme des postes ({sum(postes.values()):.2f}) ne fait pas l'écart ({ec})")
    assez = n >= P["seuil_nombre_montants"]
    return dict(solde_md=tot if assez else None, annonces_chiffrees=n, mention=None if assez else "trop peu d'annonces chiffrées",
                ecart_md=ec if assez else None, postes=postes if assez else None,
                dont_credite_au_seul_chiffre_du_candidat=arrondi(sum(k["strict_sortie"] or 0 for k in K if not k["fragile"]), 2))


def calculer_candidat(cid, T, P):
    """T : tables indexées (voir charger()). Renvoie les sorties de la grille pour un candidat du périmètre de calcul."""
    K = []
    for m in T["mesures_par_candidat"].get(cid, []):
        rep = T["reperes"].get(m["repere_id"]) if m["repere_id"] else None
        o = calculer_ligne(m, rep, P, T["lectures"].get(m["mesure_id"], {}))
        k = dict(m)
        k.update(o)
        k["categorie_verdict"] = T["lectures"].get(m["mesure_id"], {}).get("categorie_verdict") or categorie_verdict(m, o)
        K.append(k)
    s = arrondi(sum(k["retenu"] for k in K if not k["fragile"] and k["retenu"] is not None), 2)
    sf = arrondi(s + sum(k["retenu"] for k in K if k["fragile"] and k["retenu"] is not None), 2)
    lignes = [dict(id=k["ligne_id"], montant=(k["montant_confronte"] if k["montant_confronte"] is not None else abs(k["montant_candidat"])),
                   ecart_min=k["ecart_min"], ecart_max=k["ecart_max"])
              for k in sorted((k for k in K if k["compte_chiffres_fiables"]), key=lambda k: k["ordre_chiffres_fiables"])]
    out = dict(solde_2032=s, solde_2032_points=arrondi(s / P["point_pib_md"], 2), solde_avec_fragiles=sf,
               solde_avec_fragiles_points=arrondi(sf / P["point_pib_md"], 2), ca_tient=lettre_solde(s, P), ca_tient_avec_fragiles=lettre_solde(sf, P),
               composantes=K, il_dit_vrai=fiabilite(lignes, P, T["mentions"].get(cid)))
    vs = []
    for v in T["variantes"].get(cid, []):
        x = variante(v["libelle"], v["type"], v["substitutions"] or {}, set(v["fragiles_comptees"] or []), K, P)
        x["change_la_lettre"] = x["lettre"] != out["ca_tient"]
        x["change_la_lettre_avec_fragiles"] = x["lettre_avec_fragiles"] != out["ca_tient_avec_fragiles"]
        vs.append(x)
    out["variantes"] = vs
    out["solde_annonce"] = annonce(K, s, T["annonces_globales"].get(cid), P)
    return out


def charger(tables):
    """Indexe les tables pour le calcul."""
    ann = {}
    for a in tables["montants_annonces"]:
        if a["remplace_par"] is None:
            ann[a["mesure_id"]] = a
    par = {}
    for m in sorted(tables["mesures"], key=lambda m: (m["candidat_id"], m["ordre"])):
        a = ann.get(m["mesure_id"])
        m = dict(m)
        m["montant_candidat"] = a["retenu_dans_total_md"] if a else None
        m["montant_texte"] = a["montant_texte"] if a else None
        m["annonce_2032"] = a["niveau_2032_md"] if a else 0.0
        m["annonce_exclue"] = bool(a and a["exclue"])
        m["chiffre"] = bool(a and (a["retenu_dans_total_md"] is not None or a["montant_texte"] is not None)) and m["regle"] != "hors programme"
        par.setdefault(m["candidat_id"], []).append(m)
    lect = {}
    for l in tables["lectures"]:
        lect.setdefault(l["mesure_id"], {})[l["champ"]] = l["valeur"]
    var = {}
    for v in sorted(tables["variantes"], key=lambda v: (v["candidat_id"], v["ordre"])):
        var.setdefault(v["candidat_id"], []).append(v)
    glob = {t["candidat_id"]: dict(montant_md=t["valeur_md"], poste=t["poste"], texte=t["texte"])
            for t in tables["totaux_annonces"] if t["perimetre"] == "annonce globale sans ligne"}
    mentions = {c["candidat_id"]: c["mention_fiabilite"] for c in tables["candidats"]}
    return dict(mentions=mentions, mesures_par_candidat=par, reperes={r["repere_id"]: r for r in tables["reperes"]}, lectures=lect, variantes=var,
                annonces_globales=glob)


def calculer(tables):
    P = parametres(tables["parametres_methode"])
    T = charger(tables)
    out = {}
    for c in tables["candidats"]:
        if c["grille_statut"] == "grille":
            out[c["candidat_id"]] = calculer_candidat(c["candidat_id"], T, P)
    return out
