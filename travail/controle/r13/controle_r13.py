#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Second calcul de contrôle, mise à jour R13 (23/11/2026).
Écrit sans voir le premier calcul. Entrées lues : methode.md, synthese/grille_v612.json,
work/maj_2026-11-18_temps1.md, work/maj_2026-11-23_arbitrage.md,
sources/villepin/releve_2026-11-23_reussir_a_nouveau.md.
Sortie : controle_r13.json (même dossier que ce script)."""
import json, os

BASE = "/home/claude/presidentielle-2027/travail"
ICI = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(BASE, "synthese/grille_v612.json"), encoding="utf-8"))
REF = 72.48          # methode.md § 1 : 2,4 points de PIB x 30,2
POSTE = 50600e-9     # Md€ par poste (methode.md § 2, règle 9)


def lettre_tient(s):
    return "A" if s >= REF else "B" if s >= REF / 2 else "C" if s >= 0 else "D"


def lettre_vrai(lignes):
    if len(lignes) < 3:
        return "rien à vérifier", None
    m = sum(l["montant"] for l in lignes)
    e = sum(l["ecart_min"] for l in lignes)
    t = e / m
    return ("A" if t < 0.10 else "B" if t < 0.25 else "C" if t < 0.50 else "D"), round(t, 5)


def soldes(comps):
    s = sum(c["retenu"] for c in comps if c["retenu"] is not None and not c["fragile"])
    sf = sum(c["retenu"] for c in comps if c["retenu"] is not None)
    return round(s + 1e-9, 2), round(sf + 1e-9, 2)


def reprise(c):
    """Composante de la grille 6.12 reprise telle quelle."""
    r, f, d = c["retenu"], c.get("favorable"), c.get("defavorable")
    autre = d if d != r else f
    return dict(id=c["id"], libelle=c["libelle"], montant_candidat=c.get("montant_candidat"),
                retenu=r, autre_bout=autre, favorable=f, defavorable=d, fragile=c["fragile"],
                statut="inchangée (grille 6.12)", justification=c["traitement"])


def L(id, libelle, retenu, autre, fragile, justification, cand=None, statut="nouvelle (R13)"):
    return dict(id=id, libelle=libelle, montant_candidat=cand, retenu=retenu, autre_bout=autre,
                fragile=fragile, statut=statut, justification=justification)


# ---------------------------------------------------------------- 0. contrôle de départ
# La règle « solde = somme des retenus non fragiles » doit redonner la grille 6.12.
ecarts_depart = {}
for k, v in G["candidats"].items():
    if v.get("liste_a_part"):
        continue
    s, sf = soldes(v["composantes"])
    if abs(s - v["solde_2032"]) > 0.011 or abs(sf - v["solde_avec_fragiles"]) > 0.011:
        ecarts_depart[k] = (s, v["solde_2032"], sf, v["solde_avec_fragiles"])
    lt, _ = lettre_vrai(v["il_dit_vrai"]["lignes"])
    assert lt == v["il_dit_vrai"]["lettre"], (k, lt)
    assert lettre_tient(v["solde_2032"]) == v["ca_tient"], k
print("Écarts de reproduction de la grille 6.12 :", ecarts_depart or "aucun")

OUT = {}


def publier(nom, comps, lignes, notes=None, non_comptees=None):
    s, sf = soldes(comps)
    lt, taux = lettre_vrai(lignes)
    OUT[nom] = dict(composantes=comps, solde_2032=s, solde_avec_fragiles=sf,
                    ca_tient=lettre_tient(s), ca_tient_avec_fragiles=lettre_tient(sf),
                    il_dit_vrai=dict(lignes=lignes, lettre=lt, taux=taux,
                                     montant_confronte=round(sum(l["montant"] for l in lignes), 2),
                                     ecarts_min=round(sum(l["ecart_min"] for l in lignes), 2)),
                    solde_v612=G["candidats"][nom]["solde_2032"],
                    solde_avec_fragiles_v612=G["candidats"][nom]["solde_avec_fragiles"],
                    notes=notes or [], non_comptees=non_comptees or [])


def base(nom, retirer=()):
    return [reprise(c) for c in G["candidats"][nom]["composantes"] if c["id"] not in retirer]


def idv(nom):
    return [dict(l) for l in G["candidats"][nom]["il_dit_vrai"]["lignes"]]


# ---------------------------------------------------------------- 1. Villepin (reconstruit)
niches_total = 35 * 5                    # V1 : cinq paliers cumulés
niches_deficit = round(niches_total / 3, 2)
V = [
    L("V47", "Extinction des niches fiscales et sociales (prop. 47) : part affectée au déficit",
      niches_deficit, 0, False,
      "V1 : paliers cumulés, 5 x 35 = 175 Md€ en cinquième année, dont un tiers au déficit = 58,33 ; les deux autres tiers "
      "(compensation, politiques publiques) sont reversés, neutres. Ligne lue comme précise (levier : toutes les niches ; "
      "paramètre : 35 Md€ par an sur cinq ans ; § 2 règle 2), comme la ligne M3 de la grille 6.12. Repère du total : "
      "environ 176,5 Md€ (88,3 + 88,2, relevé), écart nul. Autre bout 0 si la ligne est jugée floue (règle 3) ; "
      "11,67 si un seul palier de 35.", cand=175),
    L("V8", "Décarbonation : budget d'atténuation et d'adaptation +4,5 Md€ par an (prop. 8)", -4.5, -22.5, False,
      "V4 : niveau annuel supplémentaire ; coût compté en entier, la taxe carbone qui le financerait n'a ni taux ni montant "
      "(règle 5). Autre bout : hausse qui s'ajoute chaque année, 4,5 x 5.", cand=4.5),
    L("V39", "Consortium européen d'IA : dotation initiale d'1 Md€ par membre (prop. 39)", 0, -1.0, False,
      "Dotation initiale, donc ponctuelle : 0 en 2032 (règle 1, même traitement que l'investissement de départ G-secu de "
      "Glucksmann) ; -1 à l'autre bout. Les 400 Md€ sont une capacité d'emprunt européenne, hors budget français.", cand=1),
    L("V68", "Violences faites aux femmes et aux enfants : 3 Md€ par an jusqu'en 2032 (prop. 68)", -3.0, -3.0, False,
      "Coût annuel du candidat, en vigueur en 2032, sans financement dit : compté en entier (règles 1 et 5).", cand=3),
    L("V106", "Transfert de plus de 200 Md€ de cotisations vers la CSG sur dix ans (prop. 106)", 0, None, False,
      "V3 : transfert neutre pour le solde, signalé comme non précisé par le candidat. Autre bout non trouvé "
      "(le programme ne donne plus le rythme de hausse de la CSG).", cand=200),
    L("V162", "Étage de capitalisation publique : 15 Md€ par an versés sur des comptes individuels (prop. 162)",
      -15.0, 0, False,
      "Dépense annuelle du candidat, financement non dit : comptée en entier (règle 5). Autre bout 0 si le versement est "
      "classé transfert interne à un fonds public, comme le flux de capitalisation de Le Pen (C3).", cand=15),
    L("V186", "Fonds France : 100 Md€ supplémentaires mobilisés pour l'investissement (prop. 186)", 0, -20.0, False,
      "Opération financière sur des actifs de l'État, origine des 100 Md€ non dite : pas d'effet établi sur le déficit, 0 ; "
      "-20 par an à l'autre bout si c'est une dépense budgétaire étalée sur cinq ans.", cand=100),
    L("V206", "Recherche et enseignement supérieur : 5 Md€ de crédits annuels en fin de quinquennat (prop. 206)",
      -5.0, -5.0, False, "Montant annuel du candidat en fin de mandat, compté en entier (règles 1 et 5).", cand=5),
    L("V222", "Agriculture : 1,5 Md€ supplémentaires par an (prop. 222)", -1.5, -1.5, False,
      "Coût annuel du candidat, compté en entier (règle 5).", cand=1.5),
    L("V232", "Foncières publiques régionales : enveloppe de 10 Md€ (prop. 232)", -2.0, 0, False,
      "Enveloppe pluriannuelle divisée par sa durée (règle 1), durée non dite : cinq ans, 10 / 5 = 2. Autre bout 0 si "
      "l'enveloppe est une prise de participation financée par le Fonds France (opération financière).", cand=10),
    L("V10", "Impôt sur la fortune, barème proche de 2016, biens professionnels exonérés (prop. 10)", 4.5, 2.0, False,
      "Mesure précise sans montant : même repère que l'ISF rétabli de Tondelier (T-ISF), 4,5 Md€ (Institut Avant-garde, "
      "2026), 2,0 à l'autre bout (ISF 2017 moins IFI). Calcul de l'auteur, règles 5 et 6."),
    L("V101", "Aide au développement portée à 0,7 % (prop. 101)", -5.7, -9.36, False,
      "Même repère que T-APD de Tondelier : +8,6 Md€ d'aide, deux tiers en crédits budgétaires = 5,7 ; 9,36 à l'autre bout."),
    L("V114", "Leasing social : 1 million de véhicules électriques sur le quinquennat (prop. 114)", 0, -2.6, False,
      "Même traitement que Glucksmann et Tondelier : 0 (financement par les certificats d'économies d'énergie, hors budget), "
      "2,6 à l'autre bout. Réserve : le programme supprime aussi ces certificats (prop. 116, 236), voir choix_controle_r13.md."),
    L("V189", "Métiers pédagogiques revalorisés d'au moins 10 % (prop. 189)", -3.3, -3.65, False,
      "Même repère que T-ens et que l'ancienne ligne V-scol : +10 % sans contrepartie = 3,3 Md€ (Institut Montaigne, 2022) ; "
      "autre bout 7,3 pour +20 % (actifs seuls) x 0,5 = 3,65. Autres personnels non chiffrés."),
    L("V237", "Impôts de production supprimés, « intégrés » dans l'impôt sur les sociétés (prop. 237)", -9.1, -23.8, False,
      "Même repère que l'ancienne ligne V-prod : périmètre sourcé le plus étroit (CFE et C3S, 9,1 ; Institut Montaigne, 2022), "
      "23,8 à l'autre bout. Entre deux lectures (coût, ou reprise neutre par l'impôt sur les sociétés), la moins favorable "
      "(règle 7) ; 0 si « intégrés » veut dire recette maintenue."),
    L("V63", "Point d'indice réindexé sur l'inflation, effectifs stabilisés (prop. 63)", 0, -24.76, False,
      "Convention de la grille : indexation nulle en euros constants (comme T-indice et M-indexation) ; 24,76 à l'autre bout "
      "(écart à un point gelé, chiffre de T-indice)."),
    L("V66", "Sécurité : 1 000 fonctionnaires pour environ 75 brigades spécialisées (prop. 66)",
      round(-1000 * POSTE, 2), 0, False,
      "1 000 x 50 600 € = 0,05 (règle 9). Autre bout 0 : redéploiement, puisque les effectifs sont « strictement stabilisés » "
      "(prop. 63) ; entre deux lectures, la moins favorable (règle 7)."),
    L("V9", "Successions : barème relevé au-delà de 1 M€, supplément reversé sur des comptes pour les naissances (prop. 9)",
      0, 0, False, "V5 : recette reversée, neutre pour le solde."),
]
V_NON = [
    "prop. 50, défense à 3,5 % du PIB : non comptée, repère non trouvé (ni niveau actuel ni année cible dans les fichiers lus)",
    "prop. 188, dépense par élève +20 % à dix ans : non comptée, repère non trouvé",
    "prop. 170, 150 000 emplois associatifs au SMIC : non comptée, part financée par l'État et coût chargé non trouvés "
    "(ordre de grandeur du seul salaire brut : 150 000 x 1 897 € x 12 = 3,4 Md€)",
    "prop. 167, associations à 2,5 % du budget de l'État : non comptée, repère non trouvé",
    "prop. 168, chèque fiscal associatif de 30 € par déclarant : non comptée, nombre de déclarants non trouvé dans les fichiers lus",
    "prop. 246, revenu garanti des artistes à 1 000 € par mois : non comptée, nombre de bénéficiaires non trouvé",
    "prop. 151, 100 000 places d'EHPAD sur dix ans ; prop. 133, 30 000 places d'hébergement ; prop. 71 et 72, 20 000 places : "
    "non comptées, coût par place non trouvé",
    "prop. 124, prévention en santé +50 % : non comptée, base non trouvée",
    "prop. 172, successions hors famille exonérées jusqu'à 100 000 € : non comptée, repère non trouvé",
    "prop. 4, prix du carburant borné par l'accise : non comptée, dépend des prix (comme la taxe flottante de la grille 6.12)",
    "prop. 107, 500 000 logements par an ; prop. 112 ; prop. 116 et 236 ; prop. 199 ; prop. 211 ; prop. 223 ; prop. 231 ; "
    "prop. 52 : non comptées, repère non trouvé ou mesure sans instrument chiffrable",
    "prop. 147, bourses de 400 € remboursables : avance remboursable, non comptée",
    "prop. 33, 4 % de l'impôt sur le revenu affectés à l'audiovisuel public : affectation, neutre",
    "prop. 161 et 162, retraites à trois étages : aucun paramètre d'âge ni de durée, non chiffrable (hors les 15 Md€ comptés)",
]
V_IDV = [dict(id="V47", montant=175, ecart_min=0.0, ecart_max=0.0)]
publier("villepin", V, V_IDV, non_comptees=V_NON, notes=[
    "Toutes les composantes de la grille 6.12 sont remplacées (V2 : les chiffres d'août sortent du solde).",
    "Une seule ligne confrontée (total des niches, repère connu par des reprises seulement) : « rien à vérifier » dans tous les cas.",
    "Variantes : niches jugées floues, solde %.2f ; palier unique de 35 Md€, %.2f ; capitalisation à 0, %.2f ; dépenses "
    "chiffrées par le candidat lues comme comprises dans le tiers « politiques publiques », voir choix."
    % (soldes(V)[0] - niches_deficit, soldes(V)[0] - niches_deficit + round(35 / 3, 2), soldes(V)[0] + 15)])

# ---------------------------------------------------------------- 2. Le Pen
LP = base("le-pen", retirer=("LP-62", "E3"))
LP += [
    L("LP-ret17", "Retraites, projet du 17/11 : abrogation de 2023 au 01/01/2028, cinq seuils de 60 à 62 ans, 40 à 42 annuités",
      -18.6, -18.6, False,
      "C1 (a) : coût brut de la candidate, 18,6 Md€ en 2032 (règle 11 : dépense brute), connu par la presse, plusieurs titres "
      "(C13). Remplace LP-62 (31,5, chiffrage de l'auteur) et le chiffrage du 6/10. C4 (b) : le repère de l'Institut Montaigne "
      "(31,5 à 34,7) est celui d'une mesure voisine, affiché sans verdict : ligne non vérifiable, non confrontée.", cand=18.6),
    L("LP-decote", "Décote de 5 % par trimestre, plafonnée à 50 %", 2.7, 0, False,
      "C2 (a) : ligne précise au montant de la candidate, sans année donc en vigueur en 2032 (règle 1), aucun repère. "
      "Condition C13 (deux titres) supposée remplie d'après la note du 18/11 (« presse ») ; 0 sinon. "
      "Contrôle : 18,6 - 2,7 - 5,8 = 10,1, le coût net annoncé.", cand=2.7),
    L("LP-plancher", "Plancher de 160 trimestres", 5.8, 0, False,
      "C2 (a) : même traitement que la décote.", cand=5.8),
    L("LP-APA", "APA et Aspa suspendues au-delà de 3 000 € de pension (9,7 Md€)", 0, 9.7, False,
      "C2 et C13 : Public Sénat seul, « une seule source » : n'entre pas ; 9,7 au bout favorable.", cand=9.7),
    L("LP-peres", "Majoration pour enfants supprimée pour les pères (5 Md€ en 2032)", 0, 5.0, False,
      "C2 et C13 : SeniorActu seul, « une seule source » : n'entre pas ; hausse pour les mères sans montant.", cand=5.0),
    L("LP-capi", "Fonds de capitalisation : 12 Md€ par an de prélèvements réaffectés", 0, None, False,
      "C3 (c) : compté zéro et signalé (les organismes privés de ces recettes ne sont pas refinancés).", cand=12),
    L("LP-unedic", "Moitié des excédents de l'Unédic ; validation du chômage plafonnée ; indexation des pensions cinq ans",
      0, None, False, "Sans montant : non créditées, non chiffrées (C2 ; règle 3)."),
]
publier("le-pen", LP, idv("le-pen"), notes=[
    "Dossier du 6 octobre (TVA énergies 12,2 ; TICPE 3,9 ; TVA nulle 3,5) non intégré dans cette passe : consigne de périmètre.",
    "E3 (« corrections de mesures injustes », 15 à 20, déjà non créditée) est retirée : remplacée par le paquet du 17/11 ; "
    "le bout favorable de la ligne NR (49,7) est à recalculer par le premier calcul.",
    "LP-TVA, E6 (agences, N1) et les autres lignes : inchangées."])

# ---------------------------------------------------------------- 3. Attal
A = base("attal")
for c in A:
    if c["id"] == "A-brut":
        c["statut"] = "inchangée (C6 : une seule mesure, 40)"
        c["justification"] += " ; C6 : la suppression de la CSG sur les salaires et le droit au brut sont une même mesure, " \
                              "comptée une fois, au chiffre connu (40) ; les « 50 milliards » ne sont pas attribuables : non trouvé."
    if c["id"] == "A-total":
        c["statut"] = "retenu inchangé ; bout favorable modifié (C7)"
        c["favorable"] = c["autre_bout"] = 18.0
        c["justification"] += " ; C7 : « 150 Md€ sur cinq ans » lus comme un cumul (lecture la moins favorable), " \
                              "soit 30 par an, moins les 12 de postes et de chômage = 18 dans la variante ; toujours non crédité."
    if c["id"] == "A-postes":
        c["justification"] += " ; R13 : les 7 Md€ ne sont crédités qu'à hauteur du coût par poste (5,06) ; " \
                              "le surplus est une économie non détaillée, non créditée."
A.append(L("A-magistrats", "3 000 magistrats et greffiers", round(-3000 * POSTE, 2), 0, False,
           "C8 (a) : en plus des 100 000 postes en moins ; 3 000 x 50 600 € = 0,15 (règle 9). "
           "Réserve : franceinfo seul ; 0 si le filtre C13 s'applique."))
publier("attal", A, idv("attal"), non_comptees=[
    "moins de 20 élèves par classe en primaire (franceinfo seul) : non comptée, repère non trouvé",
    "enseignants « 200 à 500 € » (Public Sénat seul) : non comptée, unité non trouvée",
    "banque publique, suppression de l'âge légal : sans montant"])

# ---------------------------------------------------------------- 4. Glucksmann
GL = base("glucksmann", retirer=("G-SMIC",))
h = 1700 / 1502 - 1
h2 = 1700 / 1477.93 - 1
smic = round(19.2 * h * 100 / 14.39, 2)
smic2 = round(19.2 * h2 * 100 / 14.39, 2)
GL.append(L("G-SMIC", "SMIC à 1 700 € net (presse)", -smic, -smic2, False,
            "C9 (a) : 1 700 € net, annonce la plus récente, deux titres. Même repère que Mélenchon (T-SMIC à 1 700) : "
            "19,2 Md€ pour +14,39 %% (Institut Montaigne, 2024), +%.2f %% depuis 1 502 € net = %.2f ; masse salariale publique "
            "comprise, faute d'une hausse du point d'indice qui la couvrirait ; autre bout +%.2f %% depuis 1 477,93 € = %.2f. "
            "Remplace 8,6 (1 600 € net)." % (h * 100, smic, h2 * 100, smic2), statut="modifiée (C9)"))
publier("glucksmann", GL, idv("glucksmann"), non_comptees=[
    "enseignants +10 % et jusqu'à +25 % (Public Sénat seul) : « une seule source », n'entre pas (C13) ; "
    "3,3 Md€ au repère commun si elle entrait",
    "CSG progressive, +85 € au SMIC : barème non publié, non chiffrable",
    "« 200 € nets de plus par mois » (presse sans source) : non retenu"])

# ---------------------------------------------------------------- 5. Zemmour
Z = base("zemmour")
somme_lignes = sum(c["montant_candidat"] for c in Z if c["id"].startswith("L"))
Z.append(L("Z-280", "Total de 280 Md€ d'économies par an : part au-delà des 24 lignes détaillées", 0,
           round(280 - somme_lignes, 2), False,
           "N2 (a) : total annoncé sans les mesures qui le composent, non crédité (règle 4) ; variante seulement "
           "(280 moins la somme des 24 lignes, %.2f). La moitié des 280 financerait des baisses d'impôts." % somme_lignes,
           cand=280))
for c in Z:
    if c["id"] == "Z-prisons":
        c["justification"] += " ; C12 : les 40 000 surveillants sont compris dans ce coût de fonctionnement " \
                              "(coût moyen par place), pas de double compte : rien n'est ajouté."
    if c["id"] == "L9":
        c["justification"] += " ; N1 (a) : les deux bornes sont des budgets de l'agence, pas des économies ; ligne laissée " \
                              "en l'état tant que le relevé fonctionnement / interventions n'est pas fait."
publier("zemmour", Z, idv("zemmour"), non_comptees=[
    "suppression des impôts de production (Toulon, 21/11 ; Capital, repris par Yahoo) : une seule source indépendante, "
    "n'entre pas (C13) ; au repère commun (V-prod) elle coûterait 9,1 à 23,8 Md€",
    "2,2 millions d'emplois « sanctuarisés », centaine d'agences supprimées : sans montant ni liste"],
    notes=["Agences (L8, L9, L10, L11, L13) : la règle de la section 7 demande un relevé par structure qui n'existe pas "
           "encore ; aucune valeur changée ici."])

# ---------------------------------------------------------------- 6. Retailleau
R = base("retailleau")
RI = idv("retailleau")
for c in R:
    if c["id"] == "F3-3a":
        c["defavorable"] = c["autre_bout"] = 2.0
        c["statut"] = "retenu inchangé ; autre bout modifié (N1)"
        c["justification"] += " ; N1 (a) : le chiffre de la commission d'enquête du Sénat (0,54) n'est plus un repère ; " \
                              "reste le chiffre du gouvernement (2 à 3 Md€) : 4 - 1 = 3 retenu, 2 à l'autre bout, sous " \
                              "réserve de la relecture de cette source."
for l in RI:
    if l["id"] == "F3-3a":
        l["ecart_max"] = 2.0
publier("retailleau", R, RI, non_comptees=[
    "heures supplémentaires sans cotisation, « au moins 30 milliards » : non trouvé (C14)"])

# ---------------------------------------------------------------- 7. candidats réputés inchangés
inchanges = {}
for k in ("tondelier", "philippe", "lisnard", "roussel", "melenchon"):
    v = G["candidats"][k]
    inchanges[k] = dict(solde_2032=v["solde_2032"], solde_avec_fragiles=v["solde_avec_fragiles"],
                        ca_tient=v["ca_tient"], ca_tient_avec_fragiles=v["ca_tient_avec_fragiles"],
                        il_dit_vrai=v["il_dit_vrai"]["lettre"])
t = G["candidats"]["tondelier"]
tp = next(c for c in t["composantes"] if c["id"] == "T-postes")
d_bas, d_haut = round(-350000 * POSTE - tp["retenu"], 2), round(-250000 * POSTE - tp["retenu"], 2)
inchanges["tondelier"]["point_ouvert"] = dict(
    texte="T1 : 250 000 à 350 000 postes (presse, nombre de titres non dit). Si l'annonce entre (C13), C10 retient le bout le "
          "moins favorable et C12 y range les 30 200 postes de T-postes.",
    retenu_si_entre=round(-350000 * POSTE, 2), autre_bout=round(-250000 * POSTE, 2),
    solde_si_entre=round(t["solde_2032"] + d_bas, 2),
    solde_avec_fragiles_si_entre=round(t["solde_avec_fragiles"] + d_bas, 2),
    ca_tient_si_entre=lettre_tient(t["solde_2032"] + d_bas),
    ca_tient_avec_fragiles_si_entre=lettre_tient(t["solde_avec_fragiles"] + d_bas),
    ca_tient_avec_fragiles_si_250000=lettre_tient(t["solde_avec_fragiles"] + d_haut))

OUT["_inchanges"] = inchanges
OUT["_meta"] = dict(date="2026-11-23", base="synthese/grille_v612.json", reference_md=REF,
                    ruffin="retiré le 21/11/2026 : hors grille, non calculé",
                    ecarts_reproduction_v612=ecarts_depart)
json.dump(OUT, open(os.path.join(ICI, "controle_r13.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("%-11s %9s %9s  %s %s  %s" % ("candidat", "solde", "avec fr.", "CT", "CT+f", "il dit vrai"))
for k in ("villepin", "le-pen", "attal", "glucksmann", "zemmour", "retailleau"):
    o = OUT[k]
    print("%-11s %9.2f %9.2f  %s  %s    %s %s   (6.12 : %.2f / %.2f)" % (
        k, o["solde_2032"], o["solde_avec_fragiles"], o["ca_tient"], o["ca_tient_avec_fragiles"],
        o["il_dit_vrai"]["lettre"], o["il_dit_vrai"]["taux"], o["solde_v612"], o["solde_avec_fragiles_v612"]))
print(json.dumps(inchanges["tondelier"]["point_ouvert"], ensure_ascii=False))
print(OUT["villepin"]["notes"][-1])
print("somme lignes Zemmour", somme_lignes)
