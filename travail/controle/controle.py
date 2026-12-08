# -*- coding: utf-8 -*-
"""Calcul de contrôle indépendant, méthode du 15/11/2026 (grille à deux axes).
Lit uniquement /home/claude/sources/<candidat>/fiche.json ; écrit /home/claude/controle/grille_controle.json.
Conventions : Md€ par an en 2032 ; signe + = réduit le déficit ; - = l'aggrave.
Chaque composante a trois valeurs : retenu (règles principales), favorable et defavorable (bouts de fourchette affichés)."""
import json, os

SRC = "/home/claude/sources"
OUT = "/home/claude/controle"
CHEMIN = 72.5            # 2,4 points de PIB
SEUIL_A, SEUIL_B, SEUIL_C = 72.5, 36.25, 0.0

def fiche(c):
    return json.load(open(os.path.join(SRC, c, "fiche.json"), encoding="utf-8"))

def lettre_ca_tient(s):
    if s is None:
        return None
    s = round(s, 6)
    return "A" if s >= SEUIL_A else "B" if s >= SEUIL_B else "C" if s >= SEUIL_C else "D"

def lettre_dit_vrai(t):
    # A : moins de 10 % ; B : 10 à 25 % inclus ; C : plus de 25 à 50 % inclus ; D : plus de 50 %
    t = round(t, 6)
    return "A" if t < 0.10 else "B" if t <= 0.25 else "C" if t <= 0.50 else "D"

# ---------------------------------------------------------------- composantes
def comp(id, libelle, source, nature, montant, categorie, retenu, favorable=None, defavorable=None,
         fragile=False, traitement="", milieu=None):
    return dict(id=id, libelle=libelle, source=source, nature=nature, montant_candidat=montant, categorie=categorie,
                traitement=traitement, retenu=round(retenu, 4),
                favorable=round(retenu if favorable is None else favorable, 4),
                defavorable=round(retenu if defavorable is None else defavorable, 4),
                milieu=round(retenu if milieu is None else milieu, 4), fragile=fragile)

def conf_eco(id, libelle, source, m, emin, emax, fragile=False, traitement=""):
    """Économie ou recette confrontée : retenu = annonce - écart min ; autre bout = annonce - écart max."""
    t = traitement or f"confrontée : {m} - écart min {emin} (notre incertitude profite au candidat) ; autre bout {m} - {emax}"
    x = comp(id, libelle, source, "économie ou recette", m, "confrontée", m - emin, m - emin, m - emax,
             fragile, t, milieu=m - (emin + emax) / 2)
    x["ecart_max_applique"] = round(m - emax, 4)
    return x

def conf_cout(id, libelle, source, m, emin, emax, traitement=""):
    t = traitement or f"coût confronté : -({m} + écart min {emin}) ; autre bout -({m} + {emax})"
    x = comp(id, libelle, source, "coût", m, "confrontée", -(m + emin), -(m + emin), -(m + emax),
             False, t, milieu=-(m + (emin + emax) / 2))
    x["ecart_max_applique"] = round(-(m + emax), 4)
    return x

def get_conf(f, id):
    fc = f["fact_check"]
    if isinstance(fc, list):
        for x in fc:
            if x.get("id") == id:
                return x["montant"], x["ecart"][0], x["ecart"][1]
    else:
        for x in fc.get("confrontes", []):
            if x["id"] == id:
                return x["montant"], x["ecart_min"], x["ecart_max"]
    raise KeyError(id)

def get_nv(f, id, cle="non_verifiables"):
    for x in f["fact_check"][cle]:
        if x["id"] == id:
            return x["montant"]
    raise KeyError(id)

CANDIDATS = {}
LIGNES_DIT_VRAI = {}
VARIANTES = {}
REMARQUES = {}
META = {}

# ================================================================ RUFFIN
c = "ruffin"; f = fiche(c); S = "ruffin/fiche.json"
L = []
for id, lib in [("E1", "Recentrer le CIR sur TPE, PME, ETI"), ("E2a", "Gel et lissage des allègements patronaux"),
                ("E3", "Apprentissage dans le supérieur"), ("E4", "Santé (9 Md€ en 2030)")]:
    m, a, b = get_conf(f, id); L.append(conf_eco(id, lib, f"{S} fact_check {id}", m, a, b))
L.append(comp("E2-hors-E2a", "Rationaliser les aides aux entreprises, hors gel des allègements", f"{S} fact_check « E2 hors E2a »",
              "économie", 5, "non vérifiable floue", 0, 5, 0,
              traitement="non vérifiable, « aucun instrument ni montant par instrument » : mesure floue, non créditée (l'imprécision du candidat ne le protège pas) ; créditée au bout favorable"))
m, a, b = get_conf(f, "R1m")
L.append(conf_eco("R1m", "Taxe Zucman 2 % au-delà de 100 M€", f"{S} fact_check R1m", m, a, b, fragile=True,
                  traitement="confrontée (écart 0 à 13,5) ; juridiquement fragile : le plan lui-même signale le risque constitutionnel (décision 2012-662 DC) et exclut la taxe du bas de sa fourchette de recettes (26 Md€) ; exclue de la lettre, comptée dans la lettre avec fragiles"))
for id, lib in [("R2m", "Impôt sur les grandes successions"), ("R3m", "Dividende climatique 2 %")]:
    m, a, b = get_conf(f, id); L.append(conf_eco(id, lib, f"{S} fact_check {id}", m, a, b))
L.append(comp("D1", "Rénovation des logements (moyenne annuelle sur 5 ans)", f"{S} fact_check D1", "coût", 5.8, "non vérifiable (coût)", -5.8,
              traitement="coût du candidat, moyenne annuelle du mandat faute de valeur 2032 ; sous-estimation probable non chiffrable"))
L.append(comp("D2", "Bâtiments publics", f"{S} fact_check D2", "coût", 2.4, "enveloppe", -2.4, traitement="enveloppe du candidat"))
m, a, b = get_conf(f, "D3"); L.append(conf_cout("D3", "Sécurité civile", f"{S} fact_check D3", m, a, b))
L.append(comp("D4", "Gestion publique des forêts", f"{S} fact_check D4", "coût", 0.2, "non vérifiable (coût)", -0.2, traitement="coût du candidat"))
m, a, b = get_conf(f, "D5"); L.append(conf_cout("D5", "Leasing social", f"{S} fact_check D5", m, a, b))
m, a, b = get_conf(f, "D6"); L.append(conf_cout("D6", "Carburants : crédit d'impôt net (hors taxe flottante)", f"{S} fact_check D6", m, a, b,
              traitement="coût confronté, cohérent ; la taxe flottante dépend des prix (aucun coût en année de prix normaux), non comptée en 2032"))
L.append(comp("HC", "Hors chiffrage officiel : fraude fiscale 7, fraude aux cotisations 1, surprofits du raffinage 2", f"{S} hors_chiffrage_officiel",
              "recette", 10, "hors total du candidat", 0, 8, 0,
              traitement="exclus par le candidat de ses propres totaux ; fraude sans instrument (floue) ; raffinage ponctuel, nul en 2032 ; bout favorable : fraude 8 créditée"))
T = {t["mesure"][:25]: t for t in f["notes"]["trous"]["mesures"]}
def trou(key, id, lib, kind):
    t = [v for k, v in T.items() if k.startswith(key)][0]; lo, hi = t["cout"]
    if kind == "auteur":
        return comp(id, lib, f"{S} notes.trous", "coût", None, "chiffrage de l'auteur", -lo, -lo, -hi,
                    traitement=f"mesure précise non chiffrée par le candidat : hypothèse sourcée la plus favorable {lo}, autre bout {hi}")
    if kind == "candidat_fourchette":
        mid = (lo + hi) / 2
        return comp(id, lib, f"{S} notes.trous", "coût", f"{lo} à {hi}", "chiffrage du candidat hors total", -mid, -lo, -hi,
                    traitement=f"montant du candidat hors de ses totaux, ramené à l'année ; fourchette du candidat : milieu {mid}")
    return comp(id, lib, f"{S} notes.trous", "coût", lo, "chiffrage du candidat hors total", -lo, traitement="montant du candidat, absent de ses totaux")
L.append(trou("Retraite à 60", "T-60ans", "Retraite à 60 ans", "auteur"))
L.append(trou("SMIC à 1 600", "T-SMIC", "SMIC à 1 600 € (lecture nette)", "auteur"))
L.append(trou("Plan salles", "T-salles", "Plan salles des fêtes", "candidat"))
L.append(trou("Logement des je", "T-logjeunes", "Logement des jeunes (8 à 12 Md€ sur 5 ans)", "candidat_fourchette"))
L.append(trou("Dépollution", "T-friches", "Friches", "candidat"))
L.append(trou("Fonds Barnier", "T-barnier", "Fonds Barnier", "candidat"))
L.append(trou("Acquisition", "T-forets", "Acquisition de forêts", "auteur"))
CANDIDATS[c] = L
LIGNES_DIT_VRAI[c] = [(x["id"], x["montant"], x["ecart"][0], x["ecart"][1]) for x in f["fact_check"] if x["ecart"] is not None]
VARIANTES[c] = [("Taxe Zucman non classée fragile (lecture de la fiche)", {"R1m": 18.5}, {"R1m"})]
REMARQUES[c] = ["Horizon : moyenne annuelle du mandat pour les dépenses nouvelles (aucune valeur 2032 publiée) ; santé à 9 Md€ (2030).",
                "Mesures floues non chiffrées : indexation des salaires, heures atypiques, 200 000 logements sociaux, PTZ, billets de train, école, autoroutes."]

# ================================================================ TONDELIER (liste à part)
c = "tondelier"; f = fiche(c); S = "tondelier/fiche.json"
CANDIDATS[c] = [
    comp("M1", "Plan d'adaptation, 7 Md€ par an d'ici 2032", f"{S} montants_annonces M1", "coût", 7, "enveloppe", -7, traitement="enveloppe ; part nouvelle non dite"),
    comp("M2", "Loi intégrale VSS, 3 Md€ (périodicité inconnue)", f"{S} montants_annonces M2", "coût", 3, "enveloppe", -3, traitement="enveloppe, horizon inconnu"),
    comp("M3", "Taxe sur le chiffre d'affaires additionnel des pétroliers, reversée", f"{S} montants_annonces M3", "neutre", 2.8, "ponctuelle et neutre", 0, traitement="2026-2027 seulement, reversée : nulle en 2032"),
    comp("M4", "Plan climat du contre-budget, environ 10 Md€", f"{S} montants_annonces M4", "coût", 10, "enveloppe", -10, traitement="ordre de grandeur oral"),
]
LIGNES_DIT_VRAI[c] = []
REMARQUES[c] = ["Liste à part : ni total ni cible, et des mesures précises non chiffrées des deux côtés (CSG +1 point, CSG du capital et PFU +3 points, cotisations retraite ; SMIC 2 000 € brut, garantie d'autonomie, AAH +250 €, enseignants +15 %, fonctionnaires +10 %) : le signe du solde ne peut pas être établi avec les fiches.",
                "Repères de la fiche (information non notée) : 62 ans 8,2 ; SMIC 7,2 à 9,4 ; APL 1,5 ; Zucman 5 à 20 ; abattement des retraités 5,3."]

# ================================================================ PHILIPPE
c = "philippe"; f = fiche(c); S = "philippe/fiche.json"
m, a, b = get_conf(f, "A1")
CANDIDATS[c] = [
    conf_eco("A1", "Retraites : 65 ans et 45 annuités (« année pleine »)", f"{S} fact_check A1", m, a, b,
             traitement="confrontée (écart 0 à 9,3) : 30 retenus ; autre bout 20,7 (repère daté 2032) ; la montée en charge « en moins de dix ans » n'est pas chiffrée par le candidat"),
    comp("P-postes", "250 000 postes en moins sur le quinquennat", f"{S} notes.trous.effets_retenus ; repère K1 (Cour des comptes, 50 600 € par poste) des fiches retailleau, zemmour, attal, melenchon",
         "économie", None, "chiffrage de l'auteur", 250000 * 50600 / 1e9, 250000 * 50600 / 1e9, 12.1,
         traitement="mesure précise : 250 000 x 50 600 € = 12,65 (même coût par poste que pour les autres candidats, hypothèse la plus favorable) ; autre bout 12,1 (fiche, échelle v5)"),
    comp("A2", "50 Md€ d'impôts de production en moins", f"{S} montants_annonces A2", "coût", 50, "enveloppe", -50, traitement="baisse d'impôt décidée : coût certain"),
    comp("A3", "50 Md€ d'aides aux entreprises en moins", f"{S} fact_check A3", "économie", 50, "non vérifiable floue", 0, 50, 0,
         traitement="« aucun instrument ni montant par dispositif » : économie floue, non créditée ; créditée au bout favorable"),
    comp("A4", "Fonds d'adaptation de 2 Md€ (Barnier + Fonds vert)", f"{S} fact_check A4", "coût", 2, "enveloppe", 0, 0, -2,
         traitement="coût net nouveau entre 0 et 2 selon la fiche (notre incertitude) : 0 retenu, -2 à l'autre bout"),
    comp("A5", "Enseignants +20 % (2,5 à 3 Md€, entourage)", f"{S} montants_annonces A5 ; repère Y5 de lisnard/fiche.json", "coût", "2,5 à 3", "non vérifiable (coût)", -2.75, -2.5, -11.1,
         traitement="fourchette du candidat : milieu 2,75 ; autre bout 11,1 (Institut Montaigne 2022, +20 % pour tous, repère Y5 de la fiche Lisnard)"),
    comp("A6", "Allocation familiale de 350 € dès le 1er enfant", f"{S} montants_annonces A6", "coût", 1, "non vérifiable (coût)", -1, traitement="« autour d'un milliard » (le candidat)"),
    comp("P-hs", "Heures au-delà de 35 h et 37 h exonérées", f"{S} notes.sensibilite.heures_sup_au_repere_TEPA", "coût", None, "non chiffrée", 0, 0, -4.5,
         traitement="aucun repère pour la mesure telle que décrite (fiche) : 0 ; autre bout 4,5 (TEPA, repère jugé trop haut par la fiche)"),
    comp("P-croiss", "« Un quart » de l'effort par la croissance", f"{S} totaux.repartition", "croissance", None, "croissance", 0,
         traitement="aucun taux publié ; aucun gain de croissance au-delà du consensus : 0"),
]
LIGNES_DIT_VRAI[c] = [("A1", m, a, b)]
VARIANTES[c] = [("Retraites au repère daté 2032 (20,7)", {"A1": 20.7}), ("Postes à l'échelle de la fiche (12,1)", {"P-postes": 12.1})]
REMARQUES[c] = ["Mesures précises non chiffrées faute de donnée dans la fiche (comptées 0, ce qui flatte le solde) : IR nul 3 ans après une naissance, 3 000 € de réduction, 500 € au premier emploi, donations, chômage limité à 12 mois, 3 jours de carence, défense."]

# ================================================================ RETAILLEAU
c = "retailleau"; f = fiche(c); S = "retailleau/fiche.json"
L = []
for id in ["F3-1", "F3-3a", "F7", "F10-2", "F8-1", "F8-3", "F6-5", "F8-4"]:
    m, a, b = get_conf(f, id)
    lib = [x["ligne"] for x in f["fact_check"]["confrontes"] if x["id"] == id][0]
    L.append(conf_eco(id, lib, f"{S} fact_check.confrontes {id}", m, a, b))
m, a, b = get_conf(f, "F14-C3S"); L.append(conf_cout("F14-C3S", "Suppression de la C3S", f"{S} fact_check.confrontes F14-C3S", m, a, b))
L.append(comp("F14-CVAE", "Suppression « définitive » de la CVAE", f"{S} fact_check.confrontes F14-CVAE", "coût", 4.3, "confrontée", 0, 0, -4.3,
              traitement="la CVAE disparaît déjà en 2030 en droit actuel : coût réel nul en 2032 (vérification) ; autre bout : coût annoncé 4,3"))
NVP = {  # non vérifiables précis : crédités au montant du candidat (notre incertitude)
    "F3-3b": "enveloppe de coupe (choix du candidat)", "F3-5": "levier identifié (doublons du rapport Ravignon)", "F3-6": "levier précis (3 jours de carence, autorisations d'absence)",
    "F5-1": "levier identifié (gel des avoirs), borné par l'écart notifié-recouvré", "F5-4": "scénario 3 du rapport IGF-IGÉSR cité",
    "F6-6": "levier précis (régimes spéciaux), effet progressif", "F8-2": "paramètre publié (plafond de 70 % du SMIC net)",
    "F8-1b": "paramètres publiés (6 mois, plafond) ; méthode du candidat erronée selon la fiche, écart non chiffrable", "F8-1c": "paramètres publiés (rechargement 9 ou 12 mois)",
    "F8-5": "paramètres publiés (300 €, -30 % du salaire)"}
NVF = {  # non vérifiables flous : non crédités
    "F3-2": "aucun levier décrit ni source", "F3-4": "« budget base zéro » : méthode, pas mesure ; gain non reconstituable", "F5-2": "contrôles par l'IA sans paramètre ni base",
    "F5-3": "sans base ni source", "F6-7": "fraude, indus, gestion : sans source ni levier", "F11": "coûts de gestion : objectif sans levier", "F12": "« objectif sans levier détaillé » (fiche)"}
for x in f["fact_check"]["non_verifiables"]:
    id, lib, mt = x["id"], x["ligne"], x["montant"]
    if id in NVP:
        L.append(comp(id, lib, f"{S} fact_check.non_verifiables {id}", "économie", mt, "non vérifiable précise", mt,
                      traitement=f"crédité au montant du candidat : {NVP[id]}"))
    elif id in NVF:
        L.append(comp(id, lib, f"{S} fact_check.non_verifiables {id}", "économie", mt, "non vérifiable floue", 0, mt, 0,
                      traitement=f"non crédité : {NVF[id]} ; crédité au bout favorable"))
    elif id == "F4":
        L.append(comp("F4", "Périmètre de l'État : 8 lignes d'enveloppes (hors « autres » et hors volet État de l'immigration)", f"{S} fact_check.non_verifiables F4 ; notes_lecture fiche 4",
                      "économie", 32, "non vérifiable précise", 32 - 3 - 4.9,
                      traitement="enveloppes de coupe créditées (24,1) ; « immigration volet État 3 » retiré car déjà compté dans les lignes de la fiche 9 (le livret fait 200 pour 197) ; « autres 4,9 » traité à part (flou)"))
        L.append(comp("F4-autres", "Périmètre de l'État : « autres »", f"{S} notes_lecture fiche 4", "économie", 4.9, "non vérifiable floue", 0, 4.9, 0,
                      traitement="montant sans mesure : non crédité ; crédité au bout favorable"))
    elif id == "F6-1":
        L.append(comp("F6-1", lib, f"{S} fact_check.non_verifiables F6-1 ; incoherences", "économie", "12 ou 9", "non vérifiable précise", 9, 12, 9,
                      traitement="deux chiffres du candidat (12 dans le livret, « près de 9 » sur la page de la mesure) : le moins favorable, 9, est retenu ; 12 au bout favorable"))
    elif id == "F9":
        L.append(comp("F9", "Immigration hors référendum (6 lignes)", f"{S} fact_check.non_verifiables F9 ; incoherences", "économie", 5.5, "non vérifiable précise", 5.5 - 0.31, 5.5, 5.5 - 0.31,
                      traitement="chiffres de l'OID crédités ; hébergement OQTF ramené de 0,5 à 0,19, chiffre de la propre source du candidat (incohérence relevée)"))
    elif id == "F10-1":
        L.append(comp("F10-1", "Fraude aux prestations (2,7 moins l'ajustement de 0,3 du tableau de la fiche 10)", f"{S} fact_check.non_verifiables F10-1 ; notes_lecture fiche 10",
                      "économie", 2.4, "non vérifiable floue", 0, 2.4, 0,
                      traitement="taux de recouvrement supposé, sans instrument : non crédité ; 2,4 au bout favorable"))
    else:
        raise ValueError(id)
L.append(comp("F8-arr", "Ajustement d'arrondi chômage (lignes 14,1, total du candidat 14)", f"{S} notes_lecture fiche 8", "ajustement", -0.1, "ajustement", -0.1,
              traitement="le candidat retient 14 dans son total"))
for x in f["fact_check"]["a_risque"]:
    L.append(comp(x["id"], x["ligne"], f"{S} fact_check.a_risque {x['id']}", "économie", x["montant"], "à risque", x["montant"], fragile=True,
                  traitement=f"à risque selon la fiche ({x['raison'][:90]}...) : exclu de la lettre, compté au montant du candidat avec fragiles"))
L.append(comp("R-rendus", "Baisses rendues hors C3S et CVAE (cotisations salariales 15, familles 3, MaPrimeRénov' et CEE 3, cotisations patronales 15, autres impôts de production 5,4)",
              f"{S} totaux.rendus_detail", "coût", 41.4, "enveloppe", -41.4, traitement="baisses décidées : coût certain"))
L.append(comp("R-seuil0", "Seuil « zéro cotisation » (dit autofinancé)", f"{S} totaux.autofinances ; notes_lecture 03.02 et livret Travail", "coût", 10, "autofinancement non crédité", -4.3, 0, -4.3,
              traitement="la neutralité repose sur 16 heures travaillées en plus (effet de comportement) : non créditée ; coût statique sur les heures déjà faites, 4,3 (chiffre du candidat) ; 0 au bout favorable (lecture de la fiche)"))
L.append(comp("R-CEE", "Fin des CEE (dite autofinancée)", f"{S} totaux.autofinances ; notes_lecture 08.07", "neutre", 4, "neutre", 0, traitement="« coût budgétaire nul » : les CEE ne passent pas par le budget"))
L.append(comp("R-RF", "Revenu familial à budget constant (41 supprimés, 40,3 de coût, bonus du 3e enfant, gestion 0,6 à 0,8)", f"{S} totaux.hors_totaux_budget_constant ; incoherences",
              "coût", None, "chiffrage du candidat hors total", 41 + 0.7 - 40.3 - 3.0, 41 + 0.7 - 40.3 - 1.5, 41 + 0.6 - 40.3 - 3.0,
              traitement="bonus du 3e enfant : 3 (note du livret) ou 1,5 (texte) : le moins favorable, 3, est retenu ; gestion au milieu de la fourchette du candidat (0,7)"))
L.append(comp("R-hors", "Coûts chiffrés hors totaux : IA 9,8 sur 5 ans (1,96/an), Fonds France Production 0,2, éloignements 2,4", f"{S} notes.trous.hors_totaux", "coût", 4.56,
              "chiffrage du candidat hors total", -4.56, traitement="montants du candidat ; IA ramenée à l'année"))
L.append(comp("R-9000", "9 000 € par logement neuf versés aux communes", f"{S} notes.sensibilite.logement_9000_euros ; notes_lecture 06.02", "coût", None, "chiffrage de l'auteur",
              -2.4, -2.4, -4.1, traitement="mesure précise : 270 000 mises en chantier x 9 000 € = 2,4 (hypothèse la plus favorable) ; 450 000 visés = 4,1 ; le retour de TVA invoqué par le candidat est un effet de comportement, non crédité"))
CANDIDATS[c] = L
LIGNES_DIT_VRAI[c] = [(x["id"], x["montant"], x["ecart_min"], x["ecart_max"]) for x in f["fact_check"]["confrontes"]]
VARIANTES[c] = [("Âge de départ à 12 (livret)", {"F6-1": 12}), ("CVAE au coût annoncé (4,3)", {"F14-CVAE": -4.3}),
                ("Seuil zéro cotisation autofinancé (0)", {"R-seuil0": 0}), ("9 000 € par logement non comptés (fiche)", {"R-9000": 0})]
REMARQUES[c] = ["Mesures précises non chiffrées faute de donnée dans la fiche (0) : épargne retraite, intérêts d'emprunt déductibles, dons de 150 000 €, statut du bailleur, indemnisation des expulsions, professeurs +135 à +300 €, seniors, stocks d'uranium ; thèmes Justice, Sécurité, Santé « à venir ».",
                "Lignes « à risque » de la fiche : deux relèvent de la comptabilité nationale (réserves, cotisation de 1 % versée sur des comptes individuels) plus que du droit ; même traitement que les fragiles (exclues de la lettre)."]

# ================================================================ LISNARD
c = "lisnard"; f = fiche(c); S = "lisnard/fiche.json"
m, a, b = get_conf(f, "A6")
CANDIDATS[c] = [
    conf_eco("A6", "Cinq ans de résidence pour les prestations non contributives", f"{S} fact_check.confrontes A6", m, a, b),
    comp("A1", "200 Md€ d'économies « documentées », non ventilées (hors A6)", f"{S} fact_check.non_verifiables A1 ; notes.trous.non_rattache", "économie", 192,
         "non rattaché", 0, 192, 0, traitement="total annoncé non détaillé (192 sur 200) : non crédité ; crédité au bout favorable"),
    comp("A7", "AME remplacée, économie « réaffectée intégralement »", f"{S} fact_check.non_verifiables A7", "neutre", 0.7, "neutre", 0, traitement="réaffectée aux déserts médicaux : nulle pour le solde"),
    comp("A3", "Baisse des cotisations des actifs", f"{S} fact_check.enveloppes_non_confrontees A3", "coût", 120, "enveloppe", -120, traitement="baisse décidée : coût certain"),
    comp("A4", "Baisse des impôts de production (dont C3S et CVAE, ligne A8 incluse)", f"{S} fact_check.enveloppes_non_confrontees A4", "coût", 40, "enveloppe", -40,
         traitement="enveloppe de 40 ; la ligne A8 (11,5, texte ancien) est comprise dedans"),
    comp("A5", "40 Md€ « au désendettement ou à la modernisation de l'État »", f"{S} fact_check.enveloppes_non_confrontees A5 ; incoherences", "coût", 40, "lecture du candidat",
         -40, 0, -40, traitement="deux affectations dites par le candidat (dette dans la FAQ, hausses de rémunération à Saint-Raphaël) : la moins favorable, dépense de 40, est retenue ; 0 au bout favorable"),
    comp("L-ens", "Enseignants +20 %", f"{S} notes.trous.hors_totaux_calc", "coût", None, "chiffrage de l'auteur", 0, -5.8, 0,
         traitement="compris dans les 40 de « modernisation » retenus en dépense : 0 (de même au bout défavorable, pour ne pas compter deux fois) ; si les 40 vont à la dette (bout favorable), 5,8 (Montaigne, version modulée), jusqu'à 11,1"),
    comp("L-transm", "Transmission d'entreprise « totalement libérée »", f"{S} notes.trous.hors_totaux_bas", "coût", None, "chiffrage de l'auteur", -5.0,
         traitement="plus de 5 Md€/an (Institut Montaigne 2022, mesure identique)"),
    comp("L-IS", "IS ramené à 20 % avec une part de 0 à 5 % aux collectivités", f"{S} mesures_sans_montant", "coût", None, "non chiffrée", 0, 0, -6.6,
         traitement="effet net incertain (part locale) : 0 ; autre bout 6,6 (5 points au coût de la baisse de 33,3 à 25 %, 11 Md€ pour 8,3 points, règle de proportion de l'auteur)"),
]
LIGNES_DIT_VRAI[c] = [(x["id"], x["montant"], x["ecart_min"], x["ecart_max"]) for x in f["fact_check"]["confrontes"]]
VARIANTES[c] = [("40 Md€ affectés à la dette (FAQ)", {"A5": 0, "L-ens": -5.8})]
REMARQUES[c] = ["Non chiffrées (0) : barème des successions, défense, prisons, magistrats, médecins, versement automatique des prestations, capitalisation ; alignement de la CSG des actifs sur 6,6 % dit compris dans les 120.",
                "La condition de cinq ans de résidence n'est pas classée « à risque » par la fiche, alors que la ligne voisine de Retailleau l'est (conditionnée à un référendum) : effet 2,7 Md€, sans effet sur la lettre."]

# ================================================================ VILLEPIN
c = "villepin"; f = fiche(c); S = "villepin/fiche.json"
m, a, b = get_conf(f, "M5")
CANDIDATS[c] = [
    comp("M3", "Abolition des niches : part au déficit", f"{S} fact_check.non_verifiables M3 ; fact_check.controles", "économie", "43,3 ou 12", "non vérifiable précise", 12, 43.3, 12,
         traitement="deux chiffres dans le même texte (deux tiers de 65 = 43,3 ; clé des tiers : 12 au déficit sur 34) : le moins favorable, 12, est retenu ; 43,3 au bout favorable"),
    comp("M5", "Impôt unique sur le patrimoine", f"{S} fact_check.confrontes M5", "recette", m, "confrontée", m - a, m - a, 3.0,
         traitement="confrontée, prudente (écart nul) : 8 ; autre bout 3 (barème de l'ISF 2017, sensibilité de la fiche)", milieu=m - (a + b) / 2),
    comp("M6", "Fiscalité environnementale 9 Md€", f"{S} fact_check.non_verifiables M6", "recette", 9, "non vérifiable floue", 0, 9, 0,
         traitement="taux non publié et recettes annoncées comme redistribuées en dividende climat : non créditée ; 9 au bout favorable"),
    comp("M7", "Fraude fiscale et sociale 2,5 Md€", f"{S} fact_check.non_verifiables M7", "recette", 2.5, "non vérifiable floue", 0, 2.5, 0,
         traitement="sans instrument (« préconisations de la Cour des comptes ») : non créditée ; bout favorable"),
    comp("M2-reste", "Reste des 65 Md€ « par les mesures » non rattaché", f"{S} totaux ; fact_check.controles", "économie", 2.2, "non rattaché", 0, 2.2, 0,
         traitement="65 - 43,3 - 19,5 = 2,2 dans la lecture favorable : non crédité"),
    comp("M1-croiss", "Apport implicite de la croissance (environ 60 Md€)", f"{S} totaux.croissance", "croissance", 60, "croissance", 0,
         traitement="non crédité : l'effort de 125 inclut le tendanciel, que la grille ne compte pas ; seules les mesures comptent"),
    comp("V-scol", "Personnels scolaires +10 % au moins", f"{S} notes.trous.hors_totaux_bas/haut", "coût", None, "chiffrage de l'auteur", -4.1, -4.1, -5.8,
         traitement="repère enseignants +10 % : 4,1 (le plus favorable) à 5,8"),
    comp("V-prod", "Abolition des impôts de production", f"{S} mesures_sans_montant ; notes.sensibilite", "coût", None, "non chiffrée", 0, 0, -23.8,
         traitement="périmètre et calendrier non précisés, en partie couverte par les 11 Md€ de compensation : 0 ; autre bout 23,8 (repère W6)"),
    comp("V-bascule", "Bascule cotisations vers CSG (-20 Md€ de cotisations et « un peu plus d'un point » de CSG par an)", f"{S} fact_check.controles", "neutre", 200, "lecture du candidat", 0, 0, -30,
         traitement="présentée comme neutre : 0 ; autre bout : un point = 14 Md€ (repère W5), soit 6 Md€ par an non couverts, 30 en 2032 après cinq marches (calcul de l'auteur)"),
]
LIGNES_DIT_VRAI[c] = [("M5", m, a, b)]
VARIANTES[c] = [("Niches à 43,3 (deux tiers de 65)", {"M3": 43.3})]
REMARQUES[c] = ["Candidature non confirmée au 12/11/2026.", "Non chiffrées (0) : électricité -15 %, logement, leasing, R&D, liaison horaire, successions, Fonds France, revenu des artistes."]

# ================================================================ CAZENEUVE (liste à part)
CANDIDATS["cazeneuve"] = []
LIGNES_DIT_VRAI["cazeneuve"] = []
REMARQUES["cazeneuve"] = ["Liste à part : aucun montant budgétaire (deux montants par bénéficiaire, sans nombre de bénéficiaires), ni total ni cible."]

# ================================================================ ROUSSEL
c = "roussel"; f = fiche(c); S = "roussel/fiche.json"
m, a, b = get_conf(f, "R2")
CANDIDATS[c] = [
    comp("R1", "Dépenses publiques du programme, « de l'ordre de 300 milliards chaque année » (dont R2 27 et R3 60)", f"{S} fact_check.non_verifiables R1 ; montants_annonces", "coût", 300,
         "coût du candidat", -300, traitement="total de dépenses du candidat : compté en entier (un coût non détaillé reste un coût) ; R2 (27, cohérent) et R3 (60) sont dedans"),
    comp("R4", "Recettes du plein emploi (+230 Md€)", f"{S} fact_check.non_verifiables R4", "croissance", 230, "croissance", 0,
         traitement="gain de croissance très au-delà du consensus : non crédité"),
    comp("R10", "Contribution de 2 % sur les dividendes", f"{S} montants_annonces R10", "recette", 2, "non vérifiable précise", 2, traitement="paramètre précis : 2 Md€ (chiffre du candidat, 2021)"),
]
LIGNES_DIT_VRAI[c] = [("R2", m, a, b)]
VARIANTES[c] = [("Hors méthode : recettes du plein emploi créditées (+230)", {"R4": 230})]
REMARQUES[c] = ["Programme de 2022 non confirmé pour 2027 : résultat indicatif.",
                "Recettes fiscales sans montant (ISF triplé, IR à 15 tranches, IS progressif, fin du CIR, des niches et du PFU) non chiffrées ; le candidat ne les présente pas comme le financement des 300 Md€ (financement : croissance et création monétaire)."]

# ================================================================ ZEMMOUR
c = "zemmour"; f = fiche(c); S = "zemmour/fiche.json"
L = []
lib = {x["id"]: x["mesure"] for x in f["montants_annonces"]["plan_knafo"]}
for x in f["fact_check"]["confrontes"]:
    L.append(conf_eco(x["id"], lib[x["id"]], f"{S} fact_check.confrontes {x['id']}", x["montant"], x["ecart_min"], x["ecart_max"]))
for x in f["fact_check"]["a_risque"]:
    L.append(comp(x["id"], lib[x["id"]], f"{S} fact_check.a_risque {x['id']}", "économie", x["montant"], "à risque", x["montant"], fragile=True,
                  traitement="à risque (fiche) : exclu de la lettre ; compté au montant du candidat (milieu de fourchette pour L3) avec fragiles"))
ZP = {"L10": "mesure précise (suppression de la mise en relation)", "L11": "mesure précise (suppression des ARS)", "L13": "mesure précise (CESE et Ceser)",
      "L19": "mesure précise", "L20": "mesure précise", "L23": "mesure précise (aides à la presse)", "L24": "mesure précise"}
ZF = {"L2": "gains de productivité de l'IA sans paramètre, rapport cité sans chiffre", "L5": "fraude sans instrument chiffrable", "L12": "liste ouverte (« … »), périmètre non défini",
      "L18": "hausse des visas sans montant de hausse", "L22": "critère « politisées » non défini"}
for x in f["fact_check"]["non_verifiables"]:
    id = x["id"]
    if id in ZP:
        L.append(comp(id, lib[id], f"{S} fact_check.non_verifiables {id}", "économie", x["montant"], "non vérifiable précise", x["montant"], traitement=f"crédité : {ZP[id]}, sans repère public"))
    else:
        L.append(comp(id, lib[id], f"{S} fact_check.non_verifiables {id}", "économie", x["montant"], "non vérifiable floue", 0, x["montant"], 0,
                      traitement=f"non crédité : {ZF[id]} ; bout favorable"))
L += [
    comp("Z-CSG", "Suppression de la CSG des actifs", f"{S} notes.trous.sans_chiffrage", "coût", None, "chiffrage de l'auteur", -108.1, -87.5, -108.1,
         traitement="70,3 % des 153,8 Md€ de CSG 2024 (DREES) = 108,1 ; bout favorable 87,5 (chiffre attribué au livre par la presse, non vérifié)"),
    comp("Z-succ", "Fin des droits de succession", f"{S} notes.trous.sans_chiffrage", "coût", None, "chiffrage de l'auteur", -15.7, -15.7, -20.8,
         traitement="15,7 (successions seules, le plus favorable) ; 20,8 avec les donations"),
    comp("Z-carb", "Baisse de 40 centimes des taxes sur les carburants", f"{S} notes.trous.sans_chiffrage ; volume Ufip 47,5 Md de litres (ruffin/fiche.json D6)", "coût", None,
         "chiffrage de l'auteur", -0.40 * 47.5, -10.5, -0.40 * 47.5,
         traitement="deux promesses (un tiers de l'accise en mai, 40 centimes en novembre) : la plus récente et la moins favorable ; 0,40 x 47,5 Md de litres = 19,0 (calcul de l'auteur) ; 10,5 au bout favorable"),
    comp("Z-IFI", "Fin de l'IFI", f"{S} notes.trous.sans_chiffrage", "coût", None, "chiffrage de l'auteur", -2.3, traitement="recettes 2025 (DGFiP)"),
    comp("Z-prisons", "100 000 places de prison en 24 mois", f"{S} notes.trous.non_chiffres_comptes_zero", "coût", None, "non chiffrée", 0,
         traitement="investissement achevé avant 2032 ; coût de fonctionnement non trouvé : 0"),
]
CANDIDATS[c] = L
LIGNES_DIT_VRAI[c] = [(x["id"], x["montant"], x["ecart_min"], x["ecart_max"]) for x in f["fact_check"]["confrontes"]]
VARIANTES[c] = [("CSG au chiffre du livre (87,5)", {"Z-CSG": -87.5}), ("Carburants au tiers de l'accise (10,5)", {"Z-carb": -10.5})]
REMARQUES[c] = ["Programme non officialisé par le candidat ; chiffres mis en avant par Reconquête (plan Knafo).",
                "Non-rattaché nul : les 24 lignes (138,4 à 145,4) couvrent le total de 140.",
                "Non chiffrées (0) : remigration, logement social réservé, déserts médicaux, école."]

# ================================================================ LE PEN
c = "le-pen"; f = fiche(c); S = "le-pen/fiche.json"
L = []
for x in f["fact_check"]["a_risque"]:
    lib = [y["mesure"] for y in f["montants_annonces"]["composantes_des_140"] if y["id"] == x["id"]][0]
    L.append(comp(x["id"], lib, f"{S} fact_check.a_risque {x['id']}", "économie", x["montant"], "à risque", x["montant"], fragile=True,
                  traitement="à risque (fiche) : exclu de la lettre, compté avec fragiles"))
L += [
    comp("E2", "Réorganisation de l'État, dont centralisation de la TVA", f"{S} fact_check.non_verifiables E2", "économie", 20.7, "non vérifiable floue", 0, 20.7, 0,
         traitement="« aucun détail publié » : non créditée ; bout favorable"),
    comp("E3", "Retraites : « corrections de mesures injustes » (15 à 20)", f"{S} fact_check.non_verifiables E3", "économie", 17.5, "non vérifiable floue", 0, 20, 0,
         traitement="mesures non nommées : non créditée ; bout favorable 20"),
    comp("E5-det", "Collectivités : part détaillée (EPCI et métropoles 0,25)", f"{S} fact_check.non_verifiables E5", "économie", 0.25, "non vérifiable précise", 0.25,
         traitement="seule part détaillée hors effectifs (les 0,8 d'effectifs sont dans les 200 000 postes ci-dessous)"),
    comp("E5-reste", "Collectivités : reste non détaillé (7,15) et effectifs (0,8, dans les postes)", f"{S} fact_check.non_verifiables E5", "économie", 7.95, "non vérifiable floue", 0, 7.95, 0,
         traitement="7,15 sans détail : non crédités ; 0,8 d'effectifs comptés dans la ligne des postes"),
    comp("E6", "Agences et « organismes parasites »", f"{S} fact_check.non_verifiables E6", "économie", 3.4, "non vérifiable floue", 0, 3.4, 0, traitement="missions non listées : non créditée"),
    comp("NR", "Non rattaché des 140 Md€", f"{S} notes.trous.non_rattache", "économie", "49,7 à 54,7", "non rattaché", 0, 140 - 85.3 - (20 - 15), 0,
         traitement="total annoncé non détaillé : non crédité ; au bout favorable, 140 - 85,3 - 5 = 49,7 (E3 étant déjà pris à 20)"),
    comp("LP-postes", "Au moins 200 000 postes en moins sur cinq ans", f"{S} montants_annonces.autres ; repère K1 Cour des comptes (zemmour/fiche.json)", "économie", None,
         "chiffrage de l'auteur", 200000 * 50600 / 1e9, 0, 200000 * 50600 / 1e9,
         traitement="mesure précise sans montant de la candidate : 200 000 x 50 600 € = 10,12 (calcul de l'auteur) ; au bout favorable, comprise dans E2 (créditée à 20,7)"),
    comp("B1", "Baisse de 20 Md€ des impôts de production", f"{S} fact_check.non_verifiables B1", "coût", 20, "enveloppe", -20, traitement="baisse décidée"),
    comp("B2", "Reste des 30 Md€ de baisses d'impôts (dont IR des moins de 30 ans et part fiscale)", f"{S} fact_check.non_verifiables B2", "coût", 10, "coût du candidat", -10,
         traitement="coût non détaillé compté ; J1 et J2 supposés compris"),
    comp("N1", "Droits nouveaux provisionnés (dont permis et prime d'activité étudiante)", f"{S} fact_check.non_verifiables N1", "coût", 15, "enveloppe", -15, traitement="J3 et J4 supposés compris"),
]
for x in f["fact_check"]["confrontes"]:
    m, a, b = x["montant"], x["ecart_min"], x["ecart_max"]
    L.append(comp(x["id"] + "-sur", f"Correction du coût de {x['ligne'][:50]} (compris dans B2 ou N1)", f"{S} fact_check.confrontes {x['id']}", "coût", m, "confrontée",
                  -a, -a, -b, traitement=f"sous-estimation confrontée : -{a} retenu (écart min), -{b} à l'autre bout", milieu=-(a + b) / 2))
    L[-1]["ecart_max_applique"] = -b
L += [
    comp("J-hors", "Mesures jeunes hors des enveloppes (lecture défavorable)", f"{S} montants_annonces.autres", "coût", 6.8, "lecture du candidat", 0, 0, -6.8,
         traitement="si J1 à J4 s'ajoutent aux 30 et 15 : -6,8 à l'autre bout"),
    comp("LP-62", "Retour à 62 ans, 60 ans pour les carrières commencées avant 20 ans", f"{S} notes.trous.sans_chiffrage", "coût", None, "chiffrage de l'auteur", -31.5, -31.5, -34.7,
         traitement="31,5 (le plus favorable) à 34,7 (Institut Montaigne 2024) ; rien ne dit que les 140 nets l'incluent"),
    comp("LP-TVA", "TVA à 5,5 % sur les carburants", f"{S} notes.trous.sans_chiffrage", "coût", None, "chiffrage de l'auteur", -10.0, -10.0, -10.3,
         traitement="10 (gouvernement) à 10,3 (Montaigne) ; mesure contraire au droit européen selon le gouvernement, mais un coût promis reste compté"),
]
for x in L:
    if x["id"] == "LP-postes":
        x["si_floues_creditees"] = 0.0   # comprise dans E2 quand E2 est créditée
CANDIDATS[c] = L
LIGNES_DIT_VRAI[c] = [(x["id"], x["montant"], x["ecart_min"], x["ecart_max"]) for x in f["fact_check"]["confrontes"]]
VARIANTES[c] = [("200 000 postes non chiffrés (fiche)", {"LP-postes": 0}), ("Coût de 62 ans supposé inclus dans les 140", {"LP-62": 0})]
REMARQUES[c] = ["Aucun document écrit : montants de presse (conférence du 06/10/2026).", "Non chiffrées (0) : CVEC, dons familiaux, capitalisation."]

# ================================================================ MÉLENCHON
c = "melenchon"; f = fiche(c); S = "melenchon/fiche.json"
L = []
lib = {x["id"]: x["mesure"] for x in f["montants_annonces"]["recettes"] + f["montants_annonces"]["depenses"]}
for x in f["fact_check"]["confrontes"]:
    id, m, a, b = x["id"], x["montant"], x["ecart_min"], x["ecart_max"]
    if id.startswith("R-"):
        if id == "R-zucman":
            L.append(conf_eco(id, lib[id], f"{S} fact_check.confrontes {id}", m, a, b, fragile=True,
                              traitement="confrontée (écart 0 à 10,25) ; même mesure que chez Ruffin, dont le plan signale le risque constitutionnel : classée fragile par souci d'une même grille ; exclue de la lettre"))
        else:
            L.append(conf_eco(id, lib[id], f"{S} fact_check.confrontes {id}", m, a, b))
    else:
        L.append(conf_cout(id, lib[id], f"{S} fact_check.confrontes {id}", m, a, b))
MF = {"R-niches": "niches « à passer au crible », sans liste", "R-gafam": "taux non publié", "R-cvae": "paramètres non publiés", "R-is": "barème non publié",
      "R-multi": "paramètres non publiés", "R-superprofits": "seuil non publié", "R-rachats": "taux et assiette non publiés", "R-crypto": "paramètres non publiés", "R-fraude": "fraude sans instrument"}
for x in f["fact_check"]["non_verifiables"]:
    id, mt = x["id"], x["montant"]
    if id in MF:
        L.append(comp(id, lib[id], f"{S} fact_check.non_verifiables {id}", "recette", mt, "non vérifiable floue", 0, mt, 0,
                      traitement=f"non créditée : {MF[id]} (impossible à chiffrer même avec des données) ; bout favorable"))
    elif id == "D-prest":
        L.append(comp(id, lib[id], f"{S} fact_check.non_verifiables {id}", "coût", mt, "non vérifiable (coût)", -8, -8, -40,
                      traitement="coût du candidat (8), cohérent avec L'Avenir en commun qui ne cite que les APL à +10 % ; autre bout : lecture littérale, environ 40 (fiche)"))
    else:
        L.append(comp(id, lib[id], f"{S} fact_check.non_verifiables {id}", "coût", mt, "enveloppe ou coût du candidat", -mt, traitement="coût du candidat"))
for t in f["notes"]["trous"]["sans_chiffrage"]:
    lo, hi = t["cout"]
    L.append(comp("T-" + t["mesure"][:12], t["mesure"][:90], f"{S} notes.trous.sans_chiffrage", "coût", None, "chiffrage de l'auteur", -lo, -lo, -hi,
                  traitement=f"mesure précise de L'Avenir en commun absente du budget 2027 : {lo} (le plus favorable) à {hi}"))
L.append(comp("M-ajust", "« Ajustement » de 25 Md€ l'année suivante", f"{S} totaux.annee_suivante", "économie", 25, "non rattaché", 0, 25, 0, traitement="sans mesure : non crédité ; bout favorable"))
CANDIDATS[c] = L
LIGNES_DIT_VRAI[c] = [(x["id"], x["montant"], x["ecart_min"], x["ecart_max"]) for x in f["fact_check"]["confrontes"]]
VARIANTES[c] = [("Taxe Zucman non classée fragile (lecture de la fiche)", {"R-zucman": 15}, {"R-zucman"}), ("Pensions en lecture littérale (-40)", {"D-prest": -40})]
REMARQUES[c] = ["Le chiffrage du candidat porte sur 2027 seulement : montants 2027 pris pour 2032 (aucune valeur 2032 publiée).",
                "Non chiffrées (0) : garantie d'autonomie pour tous, minima sociaux, indexation des salaires publics, fin des jours de carence, première tranche gratuite d'énergie, crédit d'impôt par enfant, 700 000 rénovations, classes de 19, carburant à 1,70 € ; fin des exonérations au-dessus de 2 SMIC (économie non chiffrée)."]

# ================================================================ GLUCKSMANN
c = "glucksmann"; f = fiche(c); S = "glucksmann/fiche.json"
m, a, b = get_conf(f, "G-cepic")
CANDIDATS[c] = [
    comp("G-invest", "200 Md€ d'investissements publics sur le quinquennat", f"{S} fact_check.non_verifiables G-invest", "coût", 200, "enveloppe", -40,
         traitement="enveloppe pluriannuelle ramenée à l'année : 200 / 5 = 40 ; calendrier non publié"),
    comp("G-cepic", "Contribution exceptionnelle de 5 % au-delà de 100 M€, une seule année", f"{S} fact_check.confrontes G-cepic", "recette", m, "ponctuelle", 0, 0, 0, fragile=True,
         traitement="recette d'une seule année : nulle en 2032 ; risque de contentieux (confiscatoire) : fragile"),
    comp("G-succ", "Successions du 1 % reversées en salaire net", f"{S} fact_check.non_verifiables G-succ", "neutre", 15, "neutre", 0, traitement="recette reversée : neutre"),
    comp("G-secu", "Sécurité civile, 1 Md€ d'investissement dès juin 2027", f"{S} fact_check.non_verifiables G-secu", "coût", 1, "ponctuelle", 0, 0, -1,
         traitement="investissement de départ (ou compris dans les 200) : 0 en 2032 ; -1 à l'autre bout"),
    comp("G-SMIC", "SMIC à 1 600 € net en deux ans", f"{S} mesures_sans_chiffrage_reperes", "coût", None, "chiffrage de l'auteur", -8.6, -8.6, -10.9, traitement="8,6 à 10,9 (règle de proportion, Montaigne 2024)"),
    comp("G-cheque", "Chèque énergie (500 € x 6 millions, 200 € x 10 millions)", f"{S} mesures_sans_chiffrage_reperes", "coût", None, "chiffrage de l'auteur", -5.0,
         traitement="5,0 avec les paramètres du candidat, supposé annuel"),
    comp("G-zucman", "Taxe Zucman de 2 % (sans montant du candidat)", f"{S} mesures_sans_montant ; repères Q1 et Q2", "recette", None, "chiffrage de l'auteur", 20, 20, 4.75, fragile=True,
         traitement="mesure précise : 20 (G. Zucman, hypothèse sourcée la plus favorable) à 4,75 (CAE) ; fragile (même grille que Ruffin et Mélenchon) : exclue de la lettre"),
]
LIGNES_DIT_VRAI[c] = [("G-cepic", m, a, b)]
VARIANTES[c] = [("Contribution de 50 étalée sur cinq ans (+10)", {"G-cepic": 10})]
REMARQUES[c] = ["Programme partiel (« première partie » écologique) ; fiscalité, salaires, retraites connus par la presse.",
                "Non chiffrées (0) : leasing, pompes à chaleur et pass mobilité à 1 € par jour (coûts), superprofits, kérosène, billets d'avion (recettes sans montant), baisse de CSG sur les bas salaires."]

# ================================================================ ATTAL
c = "attal"; f = fiche(c); S = "attal/fiche.json"
m1, a1, b1 = get_conf(f, "A-postes"); m2, a2, b2 = get_conf(f, "A-chomage")
CANDIDATS[c] = [
    conf_eco("A-postes", "100 000 postes en moins", f"{S} fact_check.confrontes A-postes", m1, a1, b1),
    conf_eco("A-chomage", "Réforme de l'assurance chômage", f"{S} fact_check.confrontes A-chomage", m2, a2, b2),
    comp("A-chomage-cot", "Économies du chômage affectées à la baisse des cotisations", f"{S} incoherences", "coût", 5, "enveloppe", -5, traitement="affectation dite par le candidat : neutre avec la ligne précédente"),
    comp("A-total", "150 Md€ d'économies, non rattachées hors postes et chômage", f"{S} fact_check.non_verifiables A-total ; notes.trous.non_rattache", "économie", 138, "non rattaché", 0, 138, 0,
         traitement="total annoncé non détaillé, horizon de cinq ou dix ans : non crédité ; 138 au bout favorable"),
    comp("A-frein", "« Frein d'urgence » de 20 Md€ dès 2027", f"{S} fact_check.non_verifiables A-frein", "économie", 20, "non vérifiable floue", 0, 0, 0,
         traitement="objectif sans mesure, compris dans les 150 : non crédité, pas d'ajout au bout favorable"),
    comp("A-brut", "Droit au brut (suppression de la part salariale de la cotisation vieillesse)", f"{S} notes.trous.couts_hors_totaux", "coût", 40, "coût du candidat", -40,
         traitement="coût selon le parti (presse), hors des 150 ; dit financé par des économies non détaillées"),
    comp("A-ia", "Part publique du plan IA (100 Md€ d'ici dix ans)", f"{S} notes.trous.couts_hors_totaux", "coût", 100, "coût du candidat", -10, traitement="ramené à l'année : 100 / 10"),
]
LIGNES_DIT_VRAI[c] = [("A-postes", m1, a1, b1), ("A-chomage", m2, a2, b2)]
VARIANTES[c] = [("150 lus comme un cumul sur dix ans, crédités (13,8 par an)", {"A-total": 13.8})]
REMARQUES[c] = ["Non chiffrées (0) : année blanche sur les prestations (économie précise, sans donnée dans la fiche), retraites, arrêts maladie, échelon de collectivité, primes de départ, aide aux professionnels du véhicule."]

LISTE_A_PART = {"tondelier", "cazeneuve"}
NOMS = {c: fiche(c)["nom"] for c in CANDIDATS}

# ---------------------------------------------------------------- calculs
def somme(L, cle, fragiles):
    return sum(x[cle] for x in L if fragiles or not x["fragile"])

def variante(L, choix, fragiles=False):
    """choix : fonction composante -> valeur."""
    return sum(choix(x) for x in L if fragiles or not x["fragile"])

res = {}
for c, L in CANDIDATS.items():
    r = dict(nom=NOMS[c], liste_a_part=c in LISTE_A_PART, composantes=L, remarques=REMARQUES.get(c, []))
    if c in LISTE_A_PART:
        r.update(solde_2032=None, ca_tient=dict(lettre=None, lettre_avec_fragiles=None, mention="liste à part : solde non reconstituable, même en fourchette"))
    else:
        s0 = somme(L, "retenu", False); s1 = somme(L, "retenu", True)
        f0 = (somme(L, "defavorable", False), somme(L, "favorable", False))
        f1 = (somme(L, "defavorable", True), somme(L, "favorable", True))
        r["solde_2032"] = dict(sans_fragiles=round(s0, 2), avec_fragiles=round(s1, 2),
                               fourchette_sans_fragiles=[round(f0[0], 2), round(f0[1], 2)], fourchette_avec_fragiles=[round(f1[0], 2), round(f1[1], 2)],
                               part_du_chemin_sans_fragiles=round(s0 / CHEMIN, 3), part_du_chemin_avec_fragiles=round(s1 / CHEMIN, 3))
        r["ca_tient"] = dict(lettre=lettre_ca_tient(s0), lettre_avec_fragiles=lettre_ca_tient(s1),
                             lettres_aux_bouts_sans_fragiles=[lettre_ca_tient(f0[0]), lettre_ca_tient(f0[1])],
                             lettres_aux_bouts_avec_fragiles=[lettre_ca_tient(f1[0]), lettre_ca_tient(f1[1])])
        # variantes générales
        gen = {
            "floues créditées au montant du candidat": lambda x: x["favorable"] if x["categorie"] == "non vérifiable floue" else x.get("si_floues_creditees", x["retenu"]),
            "totaux non détaillés crédités": lambda x: x["favorable"] if x["categorie"] == "non rattaché" else x["retenu"],
            "floues et totaux non détaillés crédités": lambda x: x["favorable"] if x["categorie"] in ("non vérifiable floue", "non rattaché") else x.get("si_floues_creditees", x["retenu"]),
            "écarts confrontés au milieu": lambda x: x["milieu"] if x["categorie"] == "confrontée" else x["retenu"],
            "écarts confrontés au maximum": lambda x: x.get("ecart_max_applique", x["retenu"]) if x["categorie"] == "confrontée" else x["retenu"],
            "chiffrages de l'auteur à l'autre bout": lambda x: x["defavorable"] if x["categorie"] == "chiffrage de l'auteur" else x["retenu"],
        }
        vs = []
        for nom, fn in gen.items():
            v0 = variante(L, fn, False); v1 = variante(L, fn, True)
            vs.append(dict(variante=nom, solde=round(v0, 2), lettre=lettre_ca_tient(v0), solde_avec_fragiles=round(v1, 2), lettre_avec_fragiles=lettre_ca_tient(v1),
                           change_la_lettre=lettre_ca_tient(v0) != r["ca_tient"]["lettre"], change_la_lettre_avec_fragiles=lettre_ca_tient(v1) != r["ca_tient"]["lettre_avec_fragiles"]))
        for item in VARIANTES.get(c, []):
            nom, over = item[0], item[1]
            defrag = item[2] if len(item) > 2 else set()
            fr0 = lambda x, o=over: (o[x["id"]] if x["id"] in o else x["retenu"])
            v0 = sum(fr0(x) for x in L if not x["fragile"] or x["id"] in defrag)
            v1 = sum(fr0(x) for x in L)
            vs.append(dict(variante=nom, solde=round(v0, 2), lettre=lettre_ca_tient(v0), solde_avec_fragiles=round(v1, 2), lettre_avec_fragiles=lettre_ca_tient(v1),
                           change_la_lettre=lettre_ca_tient(v0) != r["ca_tient"]["lettre"], change_la_lettre_avec_fragiles=lettre_ca_tient(v1) != r["ca_tient"]["lettre_avec_fragiles"]))
        r["variantes_ca_tient"] = vs
        r["ca_tient"]["choix_qui_changent_la_lettre"] = [f"{v['variante']} : {v['lettre']} (avec fragiles {v['lettre_avec_fragiles']})" for v in vs
                                                         if v["change_la_lettre"] or v["change_la_lettre_avec_fragiles"]]
    # Il dit vrai
    lig = LIGNES_DIT_VRAI.get(c, [])
    if len(lig) < 3:
        r["il_dit_vrai"] = dict(lignes_confrontees=len(lig), lignes=[dict(id=i, montant=m, ecart_min=a, ecart_max=b) for i, m, a, b in lig],
                                lettre="rien à vérifier", mention="moins de 3 montants confrontés")
    else:
        M = sum(x[1] for x in lig); emin = sum(x[2] for x in lig); emax = sum(x[3] for x in lig); emid = (emin + emax) / 2
        r["il_dit_vrai"] = dict(lignes_confrontees=len(lig), lignes=[dict(id=i, montant=m, ecart_min=a, ecart_max=b) for i, m, a, b in lig],
                                montant_confronte=round(M, 3), ecarts_min=round(emin, 3), ecarts_milieu=round(emid, 3), ecarts_max=round(emax, 3),
                                taux=round(emin / M, 5), lettre=lettre_dit_vrai(emin / M),
                                taux_milieu=round(emid / M, 5), lettre_milieu=lettre_dit_vrai(emid / M),
                                taux_max=round(emax / M, 5), lettre_max=lettre_dit_vrai(emax / M))
    res[c] = r

# sensibilité « Il dit vrai » : ligne 5 ans de séjour de Retailleau confrontée au repère Y1 de la fiche Lisnard (1,6 à 2,7)
lig = LIGNES_DIT_VRAI["retailleau"] + [("F9-5ans", 3.6, 3.6 - 2.7, 3.6 - 1.6)]
M = sum(x[1] for x in lig); emin = sum(x[2] for x in lig)
res["retailleau"]["il_dit_vrai"]["sensibilite_5_ans_de_sejour_confrontes"] = dict(taux=round(emin / M, 5), lettre=lettre_dit_vrai(emin / M))

meta = dict(
    objet="Calcul de contrôle indépendant, écrit sans voir le premier calcul (dossier synthese non lu)",
    date="2026-11-15", methode="grille à deux axes du 15/11/2026",
    donnees="/home/claude/sources/<candidat>/fiche.json (build_fiche.py et notes_lecture.md pour comprendre les champs)",
    conventions=["Md€ par an en 2032, signe + = réduction du déficit", "chemin : 5,4 % (2026) à 3 % (2032) = 72,5 Md€ ; A >= 72,5 ; B >= 36,25 ; C >= 0 ; D < 0",
                 "Il dit vrai : taux = somme des écarts min / somme des montants confrontés ; A < 10 % ; B 10 à 25 % inclus ; C plus de 25 à 50 % inclus ; D > 50 % ; moins de 3 lignes : rien à vérifier",
                 "retenu = règles principales ; favorable et defavorable = bouts de fourchette affichés ; les fragiles sont hors de la lettre et comptés dans la lettre avec fragiles",
                 "choix d'interprétation détaillés dans choix_controle.md"],
)
json.dump(dict(meta=meta, candidats=res), open(os.path.join(OUT, "grille_controle.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- affichage
ordre = ["ruffin", "tondelier", "philippe", "retailleau", "lisnard", "villepin", "cazeneuve", "roussel", "zemmour", "le-pen", "melenchon", "glucksmann", "attal"]
for c in ordre:
    r = res[c]; s = r["solde_2032"]; ct = r["ca_tient"]; dv = r["il_dit_vrai"]
    if s:
        print(f"{c:11s} solde {s['sans_fragiles']:8.1f} [{s['fourchette_sans_fragiles'][0]:7.1f} ; {s['fourchette_sans_fragiles'][1]:7.1f}] {ct['lettre']}  avec fragiles {s['avec_fragiles']:8.1f} {ct['lettre_avec_fragiles']}  bouts {ct['lettres_aux_bouts_sans_fragiles']}", end="")
    else:
        print(f"{c:11s} LISTE A PART", end="")
    if "taux" in dv:
        print(f" | IDV {100*dv['taux']:.1f} % {dv['lettre']} (milieu {100*dv['taux_milieu']:.1f} % {dv['lettre_milieu']}, max {100*dv['taux_max']:.1f} % {dv['lettre_max']})")
    else:
        print(f" | IDV {dv['lettre']} ({dv['lignes_confrontees']} lignes)")
print()
for c in ordre:
    for v in res[c].get("variantes_ca_tient", []):
        if v["change_la_lettre"] or v["change_la_lettre_avec_fragiles"]:
            print(f"{c:11s} {v['variante'][:60]:60s} {v['solde']:8.1f} {v['lettre']} | avec fragiles {v['solde_avec_fragiles']:8.1f} {v['lettre_avec_fragiles']}")
print(res["retailleau"]["il_dit_vrai"]["sensibilite_5_ans_de_sejour_confrontes"])
import sys
if "-v" in sys.argv:
    for c in ordre:
        for v in res[c].get("variantes_ca_tient", []):
            print(f"{c:11s} {v['variante'][:60]:60s} {v['solde']:8.1f} {v['lettre']} | avec fragiles {v['solde_avec_fragiles']:8.1f} {v['lettre_avec_fragiles']}")
