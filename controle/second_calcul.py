#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Second calcul de contrôle, écrit sans voir le premier.

Lit les tables CSV de donnees/ et applique les règles de donnees/LISEZ-MOI.md,
rien d'autre. Bibliothèque standard seulement, aucun import depuis le dépôt.

Usage : python3 controle/second_calcul.py [fichier_de_sortie.json]
Sortie par défaut : sorties/second_calcul.json à la racine du dépôt.

Choix d'écriture (les cas où LISEZ-MOI.md est muet ou ambigu sont marqués
« LECTURE » dans le code et rappelés sur la sortie d'erreur à l'exécution) :
- arithmétique décimale exacte (module decimal), arrondi au plus proche,
  le demi s'éloignant de zéro ;
- une valeur absente (null) compte pour 0 dans une somme.
"""

import csv
import json
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
DONNEES = os.path.join(RACINE, "donnees")

ZERO = Decimal(0)
MILLIARD = Decimal(10) ** 9

REGLES_CREDITEES = {
    "non vérifiable précise", "coût du candidat", "enveloppe",
    "enveloppe ou coût du candidat", "à risque", "ajustement",
    "chiffrage du candidat hors total", "lecture du candidat",
    "autofinancement non crédité",
}
REGLES_NON_CREDITEES = {
    "non vérifiable floue", "non rattaché", "retour mécanique non crédité",
    "non créditée (mécanisme)",
}
REGLES_NULLES = {
    "neutre", "ponctuelle", "croissance", "hors programme", "non chiffrée",
    "incluse dans une autre ligne",
}
REGLE_DEJA_VOTEE = "hausse déjà votée"
REGLES_CHIFFREES = {
    "chiffrage de l'auteur", "calcul de l'auteur", "chiffrage d'un tiers",
    REGLE_DEJA_VOTEE,
}
REGLES_POSTE_NON_CREDITE = {
    "non vérifiable floue", "non rattaché", "non créditée (mécanisme)",
    "retour mécanique non crédité", "croissance",
    "autofinancement non crédité", "hors programme",
}

POSTE_FRAGILES = "mesures juridiquement fragiles"
POSTE_NON_CHIFFRE = "mesures que le candidat ne chiffre pas"
POSTE_NON_CREDITE = "économies et recettes non détaillées ou non créditées"
POSTE_REPERE = "chiffres corrigés par un repère"
POSTE_AUTRES = "autres lectures de l'auteur"
POSTE_DEJA_VOTEE = "hausse déjà votée, commune à tous"
POSTES = [POSTE_NON_CREDITE, POSTE_FRAGILES, POSTE_REPERE, POSTE_NON_CHIFFRE,
          POSTE_AUTRES, POSTE_DEJA_VOTEE]

V_FLOUES = "floues créditées au montant du candidat"
V_TOTAUX = "totaux non détaillés crédités"
V_FLOUES_TOTAUX = "floues et totaux non détaillés crédités"
V_MILIEU = "écarts confrontés au milieu"
V_MAXIMUM = "écarts confrontés au maximum"
V_AUTRE_BOUT = "chiffrages de l'auteur à l'autre bout"
V_STRICT_PREFIXE = "solde strict"

CHAMPS_LECTURE = ("retenu", "favorable", "defavorable", "ecart_min",
                  "ecart_max", "milieu", "ecart_max_applique",
                  "strict_sortie", "si_floues_creditees")

NOTES = []


def note(texte):
    if texte not in NOTES:
        NOTES.append(texte)


# ---------------------------------------------------------------- lecture

def lire(table):
    chemin = os.path.join(DONNEES, table + ".csv")
    with open(chemin, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def nombre(cellule):
    """Cellule vide = null ; sinon nombre décimal exact."""
    if cellule is None:
        return None
    cellule = cellule.strip()
    if cellule == "":
        return None
    return Decimal(cellule)


def booleen(cellule):
    cellule = (cellule or "").strip()
    if cellule == "oui":
        return True
    if cellule == "non":
        return False
    if cellule == "":
        return None
    raise ValueError("booléen attendu (oui/non) : %r" % cellule)


def valeur_json(cellule):
    """Colonne de type json ; cellule vide = null."""
    if cellule is None or cellule.strip() == "":
        return None
    return json.loads(cellule, parse_float=Decimal, parse_int=Decimal)


def liste(cellule):
    if cellule is None or cellule.strip() == "":
        return []
    return [e.strip() for e in cellule.split(" ; ") if e.strip() != ""]


# ---------------------------------------------------------------- arrondis

def arrondi(x, decimales, contexte=""):
    if x is None:
        return None
    pas = Decimal(1).scaleb(-decimales)
    r = x.quantize(pas, rounding=ROUND_HALF_UP)
    reste = abs(x - x.quantize(pas, rounding="ROUND_DOWN"))
    if reste * 2 == pas:
        note("arrondi au demi exact (%s décimales) : %s -> %s %s"
             % (decimales, x, r, contexte))
    if r == 0:
        r = abs(r)  # pas de zéro négatif
    return r


def somme(valeurs):
    """Somme exacte ; une valeur absente compte pour 0."""
    total = ZERO
    for v in valeurs:
        if v is not None:
            total += v
    return total


# ---------------------------------------------------------------- lignes

def signe(sens):
    if sens == "améliore":
        return 1
    if sens == "dégrade":
        return -1
    if sens == "neutre":
        return 0
    raise ValueError("sens inconnu : %r" % sens)


def fourchette_repere(mesure, repere, parametres, s):
    """Rend (bas, haut, bas_autre, haut_autre) en Md€, ou des None.

    bas/haut : fourchette du repère, calculée sur le paramètre compté pour
    un repère unitaire ; bas_autre/haut_autre : la même sur l'autre
    paramètre (bout favorable), identique s'il n'y a pas de fourchette de
    paramètre."""
    mid = mesure["mesure_id"]
    if repere is None:
        return None, None, None, None
    if (repere["parametre_methode"] or "").strip() == "":
        bas = nombre(repere["valeur_min"])
        haut = nombre(repere["valeur_max"])
        if bas is None or haut is None:
            note("%s : repère %s sans valeur_min ou valeur_max, traité comme "
                 "absent" % (mid, repere["repere_id"]))
            return None, None, None, None
        return bas, haut, bas, haut
    # repère unitaire
    cle = repere["parametre_methode"].strip()
    facteur = nombre(repere["facteur"])
    if facteur is None:
        note("%s : repère unitaire %s sans facteur, facteur 1 pris"
             % (mid, repere["repere_id"]))
        facteur = Decimal(1)
    unite = parametres[cle] * facteur
    pmin = nombre(mesure["parametre_min"])
    pmax = nombre(mesure["parametre_max"])
    if pmin is None and pmax is None:
        note("%s : repère unitaire sans paramètre du candidat, repère traité "
             "comme absent" % mid)
        return None, None, None, None
    if pmin is None:
        pmin = pmax
    if pmax is None:
        pmax = pmin
    petit, grand = min(pmin, pmax), max(pmin, pmax)
    if s > 0:
        compte, autre = petit, grand
    elif s < 0:
        compte, autre = grand, petit
    else:
        # LECTURE : LISEZ-MOI ne dit pas quel paramètre compter pour une
        # ligne de sens neutre ; le plus petit est pris, cas signalé.
        compte, autre = petit, grand
        if petit != grand:
            note("%s : fourchette de paramètre sur une ligne de sens neutre, "
                 "règle muette" % mid)
    v_compte = arrondi(compte * unite / MILLIARD, 3, "(repère unitaire %s)" % mid)
    v_autre = arrondi(autre * unite / MILLIARD, 3, "(repère unitaire %s)" % mid)
    return v_compte, v_compte, v_autre, v_autre


def ecarts(s, c, bas, haut, seuil, mid):
    """Écarts min et max (règle 6, deux premiers tirets ; règle 7)."""
    if c is None or bas is None or haut is None:
        return None, None
    if s > 0:
        e_min = max(ZERO, c - haut)
        e_max = max(ZERO, c - bas)
    elif s < 0:
        e_min = max(ZERO, bas - c)
        e_max = max(ZERO, haut - c)
    else:
        # LECTURE : aucune formule pour le sens neutre. Un montant situé
        # dans la fourchette du repère a un écart nul (méthode, § 3) ;
        # hors de la fourchette, pas de valeur.
        if bas <= c <= haut:
            note("%s : écarts d'une ligne de sens neutre, montant dans la "
                 "fourchette du repère, écarts mis à 0" % mid)
            return ZERO, ZERO
        note("%s : écarts d'une ligne de sens neutre, montant hors de la "
             "fourchette du repère, écarts laissés vides" % mid)
        return None, None
    e_min = arrondi(e_min, 3, "(écart min %s)" % mid)
    e_max = arrondi(e_max, 3, "(écart max %s)" % mid)
    limite = seuil * c
    if ZERO < e_min < limite:
        e_min = ZERO
    if ZERO < e_max < limite:
        e_max = ZERO
    return e_min, e_max


def calculer_ligne(mesure, annonce, repere, parametres, lectures):
    mid = mesure["mesure_id"]
    regle = mesure["regle"].strip()
    s = signe(mesure["sens"].strip())
    seuil = parametres["seuil_ecart_nul"]
    fragile = booleen(mesure["fragile"])
    compte_fiable = booleen(mesure["compte_chiffres_fiables"])
    poste_repere = booleen(mesure["poste_repere"])

    # annonce en vigueur
    retenu_total = nombre(annonce["retenu_dans_total_md"]) if annonce else None
    montant_texte = (annonce["montant_texte"] or "").strip() if annonce else ""
    niveau = nombre(annonce["niveau_2032_md"]) if annonce else None
    exclue = bool(annonce and booleen(annonce["exclue"]))
    chiffre = (annonce is not None
               and (retenu_total is not None or montant_texte != "")
               and regle != "hors programme")
    m = niveau if chiffre else None

    # montant confronté de la ligne
    c = nombre(mesure["montant_confronte"])
    if c is None and retenu_total is not None:
        c = abs(retenu_total)

    bas, haut, bas_autre, haut_autre = fourchette_repere(
        mesure, repere, parametres, s)
    a_repere = bas is not None

    retenu = favorable = defavorable = None
    e_min = e_max = None

    if regle in REGLES_CREDITEES:
        retenu = favorable = defavorable = m
    elif regle in REGLES_NON_CREDITEES:
        retenu, favorable, defavorable = ZERO, m, ZERO
    elif regle in REGLES_NULLES:
        retenu = favorable = defavorable = ZERO
    elif regle == "non trouvé":
        pass
    elif regle in REGLES_CHIFFREES:
        if not a_repere:
            note("%s : règle chiffrée sans repère utilisable, valeurs vides"
                 % mid)
        elif s > 0:
            favorable, defavorable = haut_autre, bas
            retenu = favorable
            if (bas, haut) != (bas_autre, haut_autre):
                # fourchette de paramètre du candidat : retenu et
                # defavorable sur le paramètre compté, favorable sur l'autre
                retenu = defavorable = bas
                favorable = haut_autre
        elif s < 0:
            favorable, defavorable = -bas_autre, -haut
            retenu = favorable
            if (bas, haut) != (bas_autre, haut_autre):
                retenu = defavorable = -haut
                favorable = -bas_autre
        else:
            note("%s : règle chiffrée sur une ligne de sens neutre, règle "
                 "muette, valeurs vides" % mid)
    elif regle == "confrontée":
        if (bas, haut) != (bas_autre, haut_autre):
            note("%s : ligne confrontée avec une fourchette de paramètre du "
                 "candidat ; repère calculé sur le paramètre compté" % mid)
        if c is None or not a_repere:
            # LECTURE : sans repère ou sans montant confronté, la règle 6
            # ne donne aucune valeur ; la ligne reste vide avant lectures.
            note("%s : ligne confrontée sans %s, valeurs vides avant lectures"
                 % (mid, "montant confronté" if c is None else "repère"))
        elif s == 0:
            note("%s : ligne confrontée de sens neutre, règle muette, "
                 "valeurs vides avant lectures" % mid)
        else:
            e_min, e_max = ecarts(s, c, bas, haut, seuil, mid)
            limite = seuil * c
            if s > 0:
                retenu = arrondi(c - e_min, 3, "(retenu %s)" % mid)
                defavorable = arrondi(c - e_max, 3, "(defavorable %s)" % mid)
                if bas > c and bas - c >= limite:
                    retenu, defavorable = haut, c
            else:
                retenu = arrondi(-(c + e_min), 3, "(retenu %s)" % mid)
                defavorable = arrondi(-(c + e_max), 3, "(defavorable %s)" % mid)
                if c > haut and c - haut >= limite:
                    retenu, defavorable = -bas, -c
            favorable = retenu
    else:
        raise ValueError("%s : règle inconnue %r" % (mid, regle))

    # règle 7 : écarts de toute ligne qui a un repère et un montant
    # confronté, et qui est confrontée ou compte pour « Chiffres fiables ? »
    if (regle == "confrontée" or compte_fiable) and a_repere and c is not None:
        if e_min is None and e_max is None:
            e_min, e_max = ecarts(s, c, bas, haut, seuil, mid)

    ligne = {
        "mesure_id": mid,
        "ligne_id": mesure["ligne_id"],
        "regle": regle,
        "sens": s,
        "fragile": fragile,
        "compte_fiable": compte_fiable,
        "ordre_fiable": nombre(mesure["ordre_chiffres_fiables"]),
        "poste_repere": poste_repere,
        "a_repere": (mesure["repere_id"] or "").strip() != "",
        "chiffre": chiffre,
        "exclue": exclue,
        "niveau": niveau,
        "c": c,
        "retenu": retenu,
        "favorable": favorable,
        "defavorable": defavorable,
        "ecart_min": e_min,
        "ecart_max": e_max,
        "milieu": None,
        "ecart_max_applique": None,
        "strict_sortie": None,
        "si_floues_creditees": None,
    }

    # règle 8 : les lectures remplacent les champs nommés
    lus = lectures.get(mid, {})
    for champ in ("retenu", "favorable", "defavorable", "ecart_min",
                  "ecart_max"):
        if champ in lus:
            ligne[champ] = lus[champ]

    # règle 9 : milieu et écart maximum appliqué (lignes confrontées)
    if (regle == "confrontée" and ligne["favorable"] is not None
            and ligne["defavorable"] is not None):
        ligne["milieu"] = arrondi(
            (ligne["favorable"] + ligne["defavorable"]) / 2, 3,
            "(milieu %s)" % mid)
        ligne["ecart_max_applique"] = ligne["defavorable"]
    for champ in ("milieu", "ecart_max_applique"):
        if champ in lus:
            ligne[champ] = lus[champ]

    # règle 10 : sortie du solde strict
    if (regle == "non vérifiable précise" and ligne["retenu"] is not None
            and ligne["retenu"] > 0 and not ligne["a_repere"]
            and not poste_repere):
        ligne["strict_sortie"] = ligne["retenu"]
    if "strict_sortie" in lus:
        ligne["strict_sortie"] = lus["strict_sortie"]

    if "si_floues_creditees" in lus:
        ligne["si_floues_creditees"] = lus["si_floues_creditees"]

    return ligne


# ---------------------------------------------------------------- candidat

def lettre_solde(solde, chemin, parametres):
    if solde >= chemin * parametres["seuil_solde_a"]:
        return "A"
    if solde >= chemin * parametres["seuil_solde_b"]:
        return "B"
    if solde >= 0:
        return "C"
    return "D"


def lettre_fiable(ecart, montant, parametres):
    """Comparaison sur le quotient non arrondi : ecart / montant < seuil
    équivaut, pour un montant strictement positif, à ecart < seuil x montant."""
    if montant is None or montant <= 0:
        return None
    for lettre, cle in (("A", "seuil_fiable_a"), ("B", "seuil_fiable_b"),
                        ("C", "seuil_fiable_c")):
        if ecart < parametres[cle] * montant:
            return lettre
    return "D"


def taux(ecart, montant, contexte):
    if montant is None or montant <= 0:
        return None
    return arrondi(ecart / montant, 5, contexte)


def deux_soldes(lignes, valeur_de, comptees_au_principal=()):
    """Somme principale (lignes non fragiles, plus les fragiles nommées) et
    somme avec les mesures fragiles, arrondies à deux décimales."""
    principal = ZERO
    fragiles = ZERO
    for l in lignes:
        v = valeur_de(l)
        if v is None:
            v = ZERO
        if (not l["fragile"]) or l["ligne_id"] in comptees_au_principal:
            principal += v
        else:
            fragiles += v
    return principal, fragiles


def calculer_candidat(cid, lignes, parametres, totaux, variantes):
    point = parametres["point_pib_md"]
    chemin = arrondi(parametres["chemin_points_pib"] * point, 2,
                     "(chemin)")
    seuil_n = parametres["seuil_nombre_montants"]
    ctx = "(%s)" % cid

    # ---- soldes
    principal, fragiles = deux_soldes(lignes, lambda l: l["retenu"])
    solde = arrondi(principal, 2, "solde " + ctx)
    # « solde + somme des retenu des lignes fragiles, arrondi à deux
    # décimales » : le solde arrondi, plus la somme des fragiles.
    solde_frag = arrondi(solde + fragiles, 2, "solde avec fragiles " + ctx)

    res = {
        "solde_2032": solde,
        "solde_2032_points": arrondi(solde / point, 2, "points " + ctx),
        "solde_avec_fragiles": solde_frag,
        "solde_avec_fragiles_points": arrondi(solde_frag / point, 2,
                                              "points avec fragiles " + ctx),
        "ca_tient": lettre_solde(solde, chemin, parametres),
        "ca_tient_avec_fragiles": lettre_solde(solde_frag, chemin, parametres),
        "lignes": {},
    }
    for l in lignes:
        if l["ligne_id"] in res["lignes"]:
            note("%s : ligne_id %s en double" % (cid, l["ligne_id"]))
        res["lignes"][l["ligne_id"]] = {
            "retenu": l["retenu"],
            "favorable": l["favorable"],
            "defavorable": l["defavorable"],
            "ecart_min": l["ecart_min"],
            "ecart_max": l["ecart_max"],
        }

    # ---- « Il dit vrai »
    comptent = [l for l in lignes if l["compte_fiable"]]
    comptent.sort(key=lambda l: (l["ordre_fiable"] is None,
                                 l["ordre_fiable"] or ZERO))
    idv = {
        "lignes_confrontees": len(comptent),
        "lettre": None,
        "montant_confronte": None,
        "ecarts_min": None,
        "ecarts_milieu": None,
        "ecarts_max": None,
        "taux": None,
        "taux_milieu": None,
        "taux_max": None,
        "lettre_milieu": None,
        "lettre_max": None,
    }
    if len(comptent) >= seuil_n:
        for l in comptent:
            if l["c"] is None:
                note("%s : ligne qui compte pour « Chiffres fiables ? » sans "
                     "montant confronté, comptée pour 0" % l["mesure_id"])
            if l["ecart_min"] is None or l["ecart_max"] is None:
                note("%s : ligne qui compte pour « Chiffres fiables ? » sans "
                     "écart, écart compté pour 0" % l["mesure_id"])
        montant = arrondi(somme(l["c"] for l in comptent), 3,
                          "montant confronté " + ctx)
        e_min = arrondi(somme(l["ecart_min"] for l in comptent), 3,
                        "écarts min " + ctx)
        e_max = arrondi(somme(l["ecart_max"] for l in comptent), 3,
                        "écarts max " + ctx)
        e_mil = arrondi((e_min + e_max) / 2, 3, "écarts milieu " + ctx)
        if montant <= 0:
            note("%s : montant confronté nul, pas de taux ni de lettre" % cid)
        idv.update({
            "lettre": lettre_fiable(e_min, montant, parametres),
            "montant_confronte": montant,
            "ecarts_min": e_min,
            "ecarts_milieu": e_mil,
            "ecarts_max": e_max,
            "taux": taux(e_min, montant, "taux " + ctx),
            "taux_milieu": taux(e_mil, montant, "taux milieu " + ctx),
            "taux_max": taux(e_max, montant, "taux max " + ctx),
            "lettre_milieu": lettre_fiable(e_mil, montant, parametres),
            "lettre_max": lettre_fiable(e_max, montant, parametres),
        })
    res["il_dit_vrai"] = idv

    # ---- solde annoncé
    total = ZERO
    annonces = 0
    postes = {p: ZERO for p in POSTES}
    for l in lignes:
        if l["exclue"]:
            continue
        a = l["niveau"] if l["niveau"] is not None else ZERO
        if l["fragile"]:
            v = ZERO
        else:
            v = l["retenu"] if l["retenu"] is not None else ZERO
        if l["chiffre"]:
            total += a
            if l["regle"] != "neutre":
                annonces += 1
        elif a != 0:
            note("%s : ligne que le candidat ne chiffre pas avec un niveau "
                 "2032 non nul ; il entre dans son poste, pas dans le total"
                 % l["mesure_id"])
        if l["fragile"]:
            poste = POSTE_FRAGILES
        elif l["regle"] == REGLE_DEJA_VOTEE:
            # avant le test « chiffre » : ce n'est pas une mesure du candidat
            poste = POSTE_DEJA_VOTEE
        elif not l["chiffre"]:
            poste = POSTE_NON_CHIFFRE
        elif l["regle"] in REGLES_POSTE_NON_CREDITE:
            poste = POSTE_NON_CREDITE
        elif l["regle"] == "confrontée" or l["poste_repere"]:
            poste = POSTE_REPERE
        else:
            poste = POSTE_AUTRES
        postes[poste] += a - v
    for t in totaux:
        if t["perimetre"].strip() != "annonce globale sans ligne":
            continue
        valeur = nombre(t["valeur_md"])
        if valeur is None:
            note("%s : annonce globale sans ligne sans valeur_md, comptée "
                 "pour une annonce de valeur 0" % cid)
            valeur = ZERO
        poste = (t["poste"] or "").strip()
        if poste == "":
            note("%s : annonce globale sans ligne sans poste, valeur mise "
                 "dans « %s »" % (cid, POSTE_AUTRES))
            poste = POSTE_AUTRES
        if poste not in postes:
            note("%s : annonce globale sans ligne, poste hors des six : %s"
                 % (cid, poste))
            postes[poste] = ZERO
        total += valeur
        postes[poste] += valeur
        annonces += 1
    postes = {p: arrondi(v, 2, "poste %s %s" % (p, ctx))
              for p, v in postes.items()}
    if annonces >= seuil_n:
        total_a = arrondi(total, 2, "solde annoncé " + ctx)
        ecart = arrondi(total_a - solde, 2, "écart annoncé " + ctx)
    else:
        total_a = None
        ecart = None
    res["solde_annonce"] = {
        "solde_md": total_a,
        "annonces_chiffrees": annonces,
        "ecart_md": ecart,
        "postes": postes,
    }

    # ---- solde strict
    def valeur_stricte(l):
        if l["strict_sortie"] is not None and l["strict_sortie"] != 0:
            return ZERO
        return l["retenu"]

    strict, _ = deux_soldes(lignes, valeur_stricte)
    res["solde_strict"] = arrondi(strict, 2, "solde strict " + ctx)

    # ---- variantes
    par_ligne_id = {l["ligne_id"]: l for l in lignes}
    res["variantes"] = []
    for var in variantes:
        libelle = var["libelle"].strip()
        genre = var["type"].strip()
        comptees = ()
        valeur_de = None
        if genre == "générique":
            if libelle == V_FLOUES:
                def valeur_de(l):
                    if l["regle"] == "non vérifiable floue":
                        return l["favorable"]
                    if l["si_floues_creditees"] is not None:
                        return l["si_floues_creditees"]
                    return l["retenu"]
            elif libelle == V_TOTAUX:
                def valeur_de(l):
                    if l["regle"] == "non rattaché":
                        return l["favorable"]
                    return l["retenu"]
            elif libelle == V_FLOUES_TOTAUX:
                def valeur_de(l):
                    if l["regle"] in ("non vérifiable floue", "non rattaché"):
                        return l["favorable"]
                    if l["si_floues_creditees"] is not None:
                        return l["si_floues_creditees"]
                    return l["retenu"]
            elif libelle == V_MILIEU:
                def valeur_de(l):
                    if l["regle"] == "confrontée" and l["milieu"] is not None:
                        return l["milieu"]
                    return l["retenu"]
            elif libelle == V_MAXIMUM:
                def valeur_de(l):
                    if (l["regle"] == "confrontée"
                            and l["ecart_max_applique"] is not None):
                        return l["ecart_max_applique"]
                    return l["retenu"]
            elif libelle == V_AUTRE_BOUT:
                def valeur_de(l):
                    if (l["regle"] in ("chiffrage de l'auteur",
                                       "calcul de l'auteur")
                            and l["defavorable"] is not None):
                        return l["defavorable"]
                    return l["retenu"]
            elif libelle.startswith(V_STRICT_PREFIXE):
                # LECTURE : ce libellé n'est pas dans la liste des variantes
                # génériques de LISEZ-MOI ; la règle du solde strict lui est
                # appliquée, lignes fragiles comprises pour le second solde.
                valeur_de = valeur_stricte
            else:
                note("%s : variante générique inconnue de LISEZ-MOI : %s"
                     % (cid, libelle))
        elif genre == "propre":
            subs = valeur_json(var["substitutions"])
            if subs is None:
                subs = {}
            comptees = tuple(liste(var["fragiles_comptees"]))
            for cle in list(subs) + list(comptees):
                if cle not in par_ligne_id:
                    note("%s : variante « %s », ligne inconnue : %s"
                         % (cid, libelle, cle))
            for cle in comptees:
                if cle in par_ligne_id and not par_ligne_id[cle]["fragile"]:
                    note("%s : variante « %s », fragiles_comptees nomme une "
                         "ligne non fragile : %s" % (cid, libelle, cle))
            for cle in subs:
                l = par_ligne_id.get(cle)
                if l is not None and l["fragile"] and cle not in comptees:
                    note("%s : variante « %s », substitution sur la ligne "
                         "fragile %s qui n'est pas dans fragiles_comptees : "
                         "elle reste hors du solde principal de la variante"
                         % (cid, libelle, cle))

            def valeur_de(l, subs=subs):
                if l["ligne_id"] in subs:
                    v = subs[l["ligne_id"]]
                    if v is None:
                        return l["favorable"]
                    return v
                return l["retenu"]
        else:
            note("%s : type de variante inconnu : %s" % (cid, genre))

        if valeur_de is None:
            res["variantes"].append({
                "variante": libelle, "solde": None, "lettre": None,
                "solde_avec_fragiles": None, "lettre_avec_fragiles": None})
            continue
        p, f = deux_soldes(lignes, valeur_de, comptees)
        s_var = arrondi(p, 2, "variante « %s » %s" % (libelle, ctx))
        s_var_frag = arrondi(s_var + f, 2,
                             "variante avec fragiles « %s » %s" % (libelle, ctx))
        res["variantes"].append({
            "variante": libelle,
            "solde": s_var,
            "lettre": lettre_solde(s_var, chemin, parametres),
            "solde_avec_fragiles": s_var_frag,
            "lettre_avec_fragiles": lettre_solde(s_var_frag, chemin,
                                                 parametres),
        })
    return res


# ---------------------------------------------------------------- sortie

def en_json(objet):
    if isinstance(objet, Decimal):
        if objet == objet.to_integral_value() and abs(objet) < Decimal(10) ** 15:
            return float(int(objet))
        return float(objet)
    raise TypeError("type non prévu : %r" % type(objet))


def principal(argv):
    sortie = (argv[1] if len(argv) > 1
              else os.path.join(RACINE, "sorties", "second_calcul.json"))

    parametres = {}
    for r in lire("parametres_methode"):
        parametres[r["cle"].strip()] = nombre(r["valeur"])

    candidats = [r for r in lire("candidats")
                 if r["grille_statut"].strip() == "grille"]
    candidats.sort(key=lambda r: int(r["ordre"]))

    reperes = {r["repere_id"].strip(): r for r in lire("reperes")}

    # annonce en vigueur : celle dont remplace_par est vide
    annonces = {}
    for r in lire("montants_annonces"):
        if (r["remplace_par"] or "").strip() != "":
            continue
        mid = r["mesure_id"].strip()
        if mid in annonces:
            note("%s : plusieurs annonces en vigueur, la dernière du fichier "
                 "est prise" % mid)
        annonces[mid] = r

    lectures = {}
    for r in lire("lectures"):
        champ = r["champ"].strip()
        if champ not in CHAMPS_LECTURE:
            continue  # categorie_verdict : affichage, hors calcul
        mid = r["mesure_id"].strip()
        valeur = valeur_json(r["valeur"])
        if valeur is not None and not isinstance(valeur, Decimal):
            raise ValueError("lecture non numérique : %s.%s = %r"
                             % (mid, champ, valeur))
        if champ in lectures.setdefault(mid, {}):
            note("%s : deux lectures du champ %s, la dernière du fichier "
                 "est prise" % (mid, champ))
        lectures[mid][champ] = valeur

    mesures = {}
    for r in lire("mesures"):
        if booleen(r["active"]) is False:
            # LECTURE : LISEZ-MOI ne dit rien de la colonne « active » ;
            # la ligne est gardée, le cas est signalé.
            note("%s : ligne non active gardée dans le calcul (colonne "
                 "« active » absente des règles)" % r["mesure_id"])
        mesures.setdefault(r["candidat_id"].strip(), []).append(r)

    totaux = {}
    for r in lire("totaux_annonces"):
        totaux.setdefault(r["candidat_id"].strip(), []).append(r)

    variantes = {}
    for r in lire("variantes"):
        variantes.setdefault(r["candidat_id"].strip(), []).append(r)

    resultat = {"candidats": {}}
    for cand in candidats:
        cid = cand["candidat_id"].strip()
        lignes = []
        for mes in sorted(mesures.get(cid, []), key=lambda r: int(r["ordre"])):
            rid = (mes["repere_id"] or "").strip()
            repere = None
            if rid != "":
                if rid not in reperes:
                    raise ValueError("%s : repère inconnu %s"
                                     % (mes["mesure_id"], rid))
                repere = reperes[rid]
            lignes.append(calculer_ligne(
                mes, annonces.get(mes["mesure_id"].strip()), repere,
                parametres, lectures))
        vars_c = sorted(variantes.get(cid, []), key=lambda r: int(r["ordre"]))
        resultat["candidats"][cid] = calculer_candidat(
            cid, lignes, parametres, totaux.get(cid, []), vars_c)

    dossier = os.path.dirname(os.path.abspath(sortie))
    if not os.path.isdir(dossier):
        os.makedirs(dossier)
    with open(sortie, "w", encoding="utf-8") as f:
        json.dump(resultat, f, ensure_ascii=False, indent=1, default=en_json)
        f.write("\n")

    n_lignes = sum(len(c["lignes"]) for c in resultat["candidats"].values())
    sys.stderr.write("second calcul : %d candidats, %d lignes, écrit dans %s\n"
                     % (len(resultat["candidats"]), n_lignes, sortie))
    if NOTES:
        sys.stderr.write("cas signalés (règle muette, ambiguë ou cas limite) "
                         ": %d\n" % len(NOTES))
        for n in NOTES:
            sys.stderr.write(" - " + n + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(principal(sys.argv))
