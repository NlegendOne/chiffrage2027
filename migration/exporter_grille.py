# -*- coding: utf-8 -*-
"""Migration en tables, étape 1 : export de la grille publiée (travail/synthese/grille_finale.json) et des lignes vérifiées du
jeu publié vers les tables de la grille : mesures, montants_annonces, reperes, mesures_types, lectures, variantes, fiches_lignes.

Outil joué une fois (06/12/2026). Il lit l'état étiqueté avant-migration-2026-12-06, le catalogue rapproché
(migration/catalogue/catalogue.csv et catalogue_types.csv) et écrit donnees/. Toute valeur publiée que les règles générales du moteur
ne redonnent pas devient une ligne de la table lectures, avec son motif : c'est la liste que la porte de contrôle fait relire.

Usage : python3 -I migration/exporter_grille.py <dossier travail de référence> <catalogue.csv> <catalogue_types.csv>"""
import csv, json, os, re, sys, unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, RACINE)
from moteur import tables as TB, grille as GR

REF, CAT_L, CAT_T = sys.argv[1], sys.argv[2], sys.argv[3]
G = json.load(open(os.path.join(REF, "synthese", "grille_finale.json"), encoding="utf-8"))["candidats"]
JEU = json.load(open(os.path.join(REF, "out_maj_2026-12-05", "presidentielle2027_simulateur.json"), encoding="utf-8"))
J = {c["id"]: c for c in JEU["candidats"]}
SCH = TB.schema()
P = GR.parametres(TB.lire("parametres_methode", SCH))


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def signe(k):
    n = (k.get("nature") or "").lower()
    if n.startswith("positif"):
        return 1
    if n.startswith("négatif"):
        return -1
    for x in (k.get("retenu"), k.get("favorable"), k.get("defavorable")):
        if isinstance(x, (int, float)) and x != 0:
            return 1 if x > 0 else -1
    if any(w in n for w in ("coût", "dépense")):
        return -1
    if any(w in n for w in ("économie", "recette", "croissance")):
        return 1
    return 0


# ---- catalogue rapproché : (candidat, ligne) -> mesure type et paramètre ; types
cat = {}
for r in csv.DictReader(open(CAT_L, encoding="utf-8", newline="")):
    cat[(r["candidat"], r["ligne_id"])] = r
types = {r["mesure_type_id"]: r for r in csv.DictReader(open(CAT_T, encoding="utf-8", newline=""))}

# repères unitaires : même valeur pour tous, par construction (methode.md, § 2, règles 9, 11 et 13)
UNITAIRES = {
    "postes_publics": dict(unite="€ par poste", parametre_methode="cout_poste_public", facteur=1, valeur=None,
                           perimetre="emploi en équivalent temps plein, rémunération et cotisations employeur comprises (methode.md, § 2, règle 9)"),
    "prisons_places": dict(unite="€ par place et par an", parametre_methode="cout_journee_detention", facteur=365, valeur=None,
                           perimetre="coût moyen d'une journée de détention x 365 (methode.md, § 2, règle 13)"),
}
PARAM_UNITAIRE = {  # paramètres publiés par les candidats, relevés dans les textes des lignes (premier relevé du 06/12/2026)
    ("tondelier", "T-postes"): (250000, 350000), ("philippe", "P-postes"): (250000, 250000), ("retailleau", "F3-1"): (400000, 400000),
    ("lisnard", "L-fonct"): (400000, 450000), ("zemmour", "L1"): (800000, 800000), ("attal", "A-postes"): (100000, 100000),
    ("melenchon", "D-ens"): (10000, 10000), ("melenchon", "M-r80-pjj"): (10000, 10000), ("attal", "A-magistrats"): (3000, 3000),
    ("lisnard", "L-procureurs"): (2225, 2225), ("melenchon", "M-r80-juges"): (470, 470), ("melenchon", "M-r80-psy"): (2500, 2500),
    ("philippe", "P-prisons"): (30000, 30000), ("lisnard", "L-prisons"): (20000, 20000), ("zemmour", "Z-prisons"): (100000, 100000),
    ("le-pen", "RN25-20"): (30000, 30000),
}


# ligne qui partage le repère d'une autre ligne de la même mesure type, sa valeur comptée venant d'une lecture motivée :
# Lisnard, enseignants +20 % : même chiffrage que chez Philippe (Institut Montaigne, 5,1 à 7,3), compté 0 parce que compris dans les 40 Md€
# de « modernisation » déjà retenus en dépense (texte de la ligne)
REPERE_PARTAGE = {("lisnard", "L-ens"): (5.1, 7.3)}


def origine(texte, regle):
    t = (texte or "").lower()
    if "calcul de l'auteur" in t:
        return "calcul de l'auteur"
    if "promoteur" in t:
        return "promoteur"
    if "donnée officielle" in t or "données officielles" in t:
        return "donnée officielle"
    if "tiers" in t:
        return "tiers"
    if regle == "chiffrage d'un tiers":
        return "tiers"
    if regle in ("chiffrage de l'auteur", "calcul de l'auteur"):
        return "calcul de l'auteur"
    return None


mesures, annonces, lectures, fiches, variantes = [], [], [], [], []
# texte publié du traitement de chaque ligne (annexe A du rapport), relevé dans l'état de référence (migration/traitements_publies_reference.json)
TPUB = json.load(open(os.path.join(ICI, "traitements_publies_reference.json"), encoding="utf-8"))
reperes = {}        # clé -> ligne
vus_ids = set()
manque_type = []

for cid, g in G.items():
    comps = list(g.get("composantes") or [])
    ivd = [l["id"] for l in (g.get("il_dit_vrai") or {}).get("lignes", [])]
    ivd_l = {l["id"]: l for l in (g.get("il_dit_vrai") or {}).get("lignes", [])}
    lv = {x["id"]: x for x in J[cid]["lignes_verifiees"]}
    # ligne confrontée sans composante propre (incluse dans une autre ligne du solde)
    for i in ivd:
        if not any(k["id"] == i for k in comps):
            x = lv[i]
            comps.append(dict(id=i, libelle=x["mesure"], nature=x["nature"], montant_candidat=None, categorie="incluse dans une autre ligne",
                              traitement=None, retenu=0, favorable=0, defavorable=0, milieu=0, fragile=False, annonce_2032=0.0, _hors_grille=True))
    for n, k in enumerate(comps, 1):
        mid = f"{cid}.{slug(k['id'])}"
        assert mid not in vus_ids, mid
        vus_ids.add(mid)
        s = signe(k)
        if k.get("_hors_grille"):
            s = -1 if "coût" in (k["libelle"] or "").lower() else 1
        regle = k["categorie"]
        x = lv.get(k["id"])
        c = cat.get((cid, k["id"]), {})
        tid = c.get("mesure_type_id") or None
        mc = k["montant_candidat"]
        dans_ivd = k["id"] in ivd
        l0 = ivd_l.get(k["id"])
        conf = l0["montant"] if l0 else None
        m = dict(mesure_id=mid, candidat_id=cid, ligne_id=k["id"], ordre=n, libelle=k["libelle"], nature=k["nature"],
                 sens={1: "améliore", -1: "dégrade", 0: "neutre"}[s], regle=regle, fragile=bool(k["fragile"]), mesure_type_id=tid, repere_id=None,
                 parametre_min=None, parametre_max=None, parametre_texte=c.get("parametre_ligne") or None,
                 compte_chiffres_fiables=dans_ivd, ordre_chiffres_fiables=(ivd.index(k["id"]) + 1 if dans_ivd else None),
                 montant_confronte=(conf if (dans_ivd and (not isinstance(mc, (int, float)) or conf != abs(mc))) else None),
                 poste_repere=(cid, k["id"]) in {("philippe", "A1"), ("philippe", "A2"), ("philippe", "A5"), ("retailleau", "F9")},
                 active=True, active_depuis=None, provenance=k.get("source"), traitement=k.get("traitement"),
                 traitement_publie=TPUB.get(f"{cid}|{k['id']}") or None)
        # ---- repère
        b = None
        unit = UNITAIRES.get(tid) if (cid, k["id"]) in PARAM_UNITAIRE else None
        if unit:
            m["parametre_min"], m["parametre_max"] = PARAM_UNITAIRE[(cid, k["id"])]
            cle = (tid, "unitaire")
            reperes.setdefault(cle, dict(mesure_type_id=tid, perimetre=unit["perimetre"], valeur_min=None, valeur_max=None, unite=unit["unite"],
                                         parametre_methode=unit["parametre_methode"], facteur=unit["facteur"], origine="calcul de l'auteur",
                                         origine_texte=None, annee=None, _lignes=[]))["_lignes"].append(mid)
            m["_cle"] = cle
        elif x and x.get("repere_min_md") is not None:      # toute ligne affichée avec les bornes de son chiffre de comparaison
            b = (x["repere_min_md"], x["repere_max_md"])
        elif (cid, k["id"]) in REPERE_PARTAGE:
            b = REPERE_PARTAGE[(cid, k["id"])]
        elif regle in GR.CHIFFREES and k.get("retenu") is not None:
            vals = [abs(v) for v in (k.get("retenu"), k.get("defavorable")) if v is not None]
            b = (min(vals), max(vals))
        if b:
            if tid is None:
                manque_type.append((cid, k["id"], k["libelle"][:60]))
            cle = (tid or mid, b[0], b[1])
            reperes.setdefault(cle, dict(mesure_type_id=tid, perimetre=None, valeur_min=b[0], valeur_max=b[1], unite="Md€", parametre_methode=None,
                                         facteur=None, origine=origine((x or {}).get("origine_comparaison"), regle),
                                         origine_texte=(x or {}).get("origine_comparaison"), annee=(x or {}).get("annee_comparaison"),
                                         _lignes=[]))["_lignes"].append(mid)
            m["_cle"] = cle
        m["_pub"] = k
        m["_lv"] = x
        mesures.append(m)
        # ---- annonce du candidat
        a2032 = k.get("annonce_2032", 0.0)
        if mc is not None or a2032 not in (0.0, 0) or k.get("annonce_note"):
            num = mc if isinstance(mc, (int, float)) else None
            annonces.append(dict(annonce_id="a." + mid, mesure_id=mid, valeur_min_md=num, valeur_max_md=num, retenu_dans_total_md=num,
                                 montant_texte=(mc if isinstance(mc, str) else None), niveau_2032_md=a2032, exclue=(a2032 is None),
                                 horizon_annonce=None, source_id=None, page_ou_ancre=None, date_annonce=None, remplace_par=None,
                                 note=k.get("annonce_note")))
    # ---- lignes affichées dans la fiche (textes rédigés)
    for n, x in enumerate(J[cid]["lignes_verifiees"], 1):
        mid = f"{cid}.{slug(x['id'])}"
        assert mid in vus_ids, mid
        fiches.append(dict(mesure_id=mid, ordre=n, libelle_affiche=x["mesure"], nature_affichee=x["nature"], verdict_libelle=x["verdict"],
                           repere_texte=x["repere"], origine_comparaison=x["origine_comparaison"], annee_comparaison=x["annee_comparaison"],
                           traitement_texte=x["traitement_solde_2032"]))

# ---- identifiants des repères
par_type = {}
for cle, r in reperes.items():
    par_type.setdefault(cle[0], []).append((cle, r))
rep_rows, rep_id = [], {}
for t, lst in par_type.items():
    for n, (cle, r) in enumerate(lst, 1):
        rid = "r." + t.replace(".", "-") + ("" if len(lst) == 1 else f".{n}")
        rep_id[cle] = rid
        lib = [m for m in mesures if m["mesure_id"] in r["_lignes"]]
        per = r["perimetre"] or " ; ".join(sorted({(m["parametre_texte"] or m["libelle"]) for m in lib}))
        rep_rows.append(dict(repere_id=rid, mesure_type_id=r["mesure_type_id"], perimetre=per, valeur_min=r["valeur_min"], valeur_max=r["valeur_max"],
                             unite=r["unite"], parametre_methode=r["parametre_methode"], facteur=r["facteur"], euros_de=None, horizon=None,
                             origine=r["origine"], origine_texte=r["origine_texte"], annee_comparaison=r["annee"], formule=None, source_id=None,
                             page=None, valable_du=None, remplace_repere_id=None))
REP = {r["repere_id"]: r for r in rep_rows}

# ---- lectures : tout ce que les règles générales ne redonnent pas
CHAMPS = ("retenu", "favorable", "defavorable", "milieu", "ecart_max_applique", "strict_sortie", "si_floues_creditees")
ann_par = {a["mesure_id"]: a for a in annonces}


def egal(a, b):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) < 1e-9


for m in mesures:
    k, x = m.pop("_pub"), m.pop("_lv")
    cle = m.pop("_cle", None)
    m["repere_id"] = rep_id.get(cle)
    a = ann_par.get(m["mesure_id"])
    mm = dict(m, montant_candidat=(a["retenu_dans_total_md"] if a else None), montant_texte=(a["montant_texte"] if a else None),
              annonce_2032=(a["niveau_2032_md"] if a else 0.0))
    o = GR.calculer_ligne(mm, REP.get(m["repere_id"]), P, {})
    motif = (k.get("traitement") or "")
    pub = {c: k.get(c) for c in CHAMPS}
    l0 = next((l for l in (G[m["candidat_id"]].get("il_dit_vrai") or {}).get("lignes", []) if l["id"] == k["id"]), None)
    if l0:
        pub["ecart_min"], pub["ecart_max"] = l0["ecart_min"], l0["ecart_max"]
    for champ, v in pub.items():
        if champ in ("milieu", "ecart_max_applique") and k["categorie"] != "confrontée":
            continue        # bouts de variantes qui ne servent que pour les lignes confrontées
        if champ == "milieu" and "milieu" not in k:
            v = k.get("retenu")
        if not egal(o.get(champ), v):
            lectures.append(dict(mesure_id=m["mesure_id"], champ=champ, valeur=v, valeur_regle_generale=o.get(champ), nature="à classer", motif=motif))
    # second passage : valeurs dérivées (milieu, bout de la variante au maximum) recalculées avec les lectures de la ligne
    lec = {l["champ"]: l["valeur"] for l in lectures if l["mesure_id"] == m["mesure_id"]}
    o = GR.calculer_ligne(mm, REP.get(m["repere_id"]), P, lec)
    for champ in ("milieu", "ecart_max_applique"):
        if k["categorie"] != "confrontée" or champ in lec:
            continue
        v = k.get(champ, k.get("retenu") if champ == "milieu" else None)
        if not egal(o.get(champ), v):
            lectures.append(dict(mesure_id=m["mesure_id"], champ=champ, valeur=v, valeur_regle_generale=o.get(champ), nature="à classer", motif=motif))
    lec = {l["champ"]: l["valeur"] for l in lectures if l["mesure_id"] == m["mesure_id"]}
    o = GR.calculer_ligne(mm, REP.get(m["repere_id"]), P, lec)
    if x is not None:
        calc = GR.categorie_verdict(mm, o)
        if calc != x["categorie"]:
            lectures.append(dict(mesure_id=m["mesure_id"], champ="categorie_verdict", valeur=x["categorie"], valeur_regle_generale=calc,
                                 nature="à classer", motif=x["verdict"]))

# ---- nature de chaque lecture : documentée par le texte de la ligne, ou asymétrie relevée par la migration (porte de contrôle, § 3)
LEPEN_MILIEU = {"le-pen.rn24-11", "le-pen.rn24-21", "le-pen.rn24-22", "le-pen.rn24-49", "le-pen.rn25-04", "le-pen.rn25-06", "le-pen.rn25-18",
                "le-pen.rn25-29", "le-pen.rn25-30", "tondelier.t-renov", "tondelier.t-cotisclim", "tondelier.t-ordo", "retailleau.f14-cvae",
                "attal.a-postes", "melenchon.r-zucman", "melenchon.d-univ"}
LIBELLE_FOURCHETTE = {"retailleau.f8-1", "retailleau.f8-3", "zemmour.l17", "melenchon.r-isf", "glucksmann.g-succ"}
for l in lectures:
    mid, champ = l["mesure_id"], l["champ"]
    l["nature"] = "lecture documentée"
    if champ == "milieu" and mid in LEPEN_MILIEU:
        l["nature"] = "asymétrie : variante au milieu"
        l["motif"] = "Variante « écarts confrontés au milieu » : la ligne y garde son montant retenu au lieu du milieu de ses deux bouts (état hérité des modules de mise à jour) ; sans effet sur les soldes ni sur les lettres. " + (l["motif"] or "")
    elif champ == "ecart_max_applique" and l["valeur"] is None:
        l["nature"] = "asymétrie : variante au maximum"
        l["motif"] = "Variante « écarts confrontés au maximum » : la ligne y garde son montant retenu au lieu de son bout défavorable (état hérité des modules de mise à jour) ; sans effet sur les soldes ni sur les lettres. " + (l["motif"] or "")
    elif champ == "categorie_verdict" and mid in LIBELLE_FOURCHETTE:
        l["nature"] = "asymétrie : libellé du verdict"
        l["motif"] = "Montant dans la fourchette du repère, affiché « cohérent » alors que les lignes du même cas s'affichent « surestimé possible » ou « sous-estimé possible » (méthode, § 3, harmonisation du 16/11/2026) ; sans effet sur les écarts ni sur les lettres. Verdict publié : " + (l["motif"] or "")
    elif mid == "retailleau.f3-3a" and champ in ("milieu", "ecart_max_applique"):
        l["nature"] = "erreur : bout périmé dans deux variantes"
        l["motif"] = ("Depuis le 23/11/2026, le chiffre de la commission d'enquête du Sénat (0,54) n'est plus un repère de cette ligne et son autre bout est 2,0 ; "
                      "les variantes « écarts confrontés au milieu » et « au maximum » ont gardé 0,54 (milieu 1,77 au lieu de 2,5 ; maximum 0,54 au lieu de 2,0). "
                      "Soldes et lettres principales non touchés ; les deux variantes publiées de Bruno Retailleau le sont. " + (l["motif"] or ""))
    elif mid == "melenchon.d-univ" and champ in ("retenu", "favorable", "categorie_verdict"):
        l["nature"] = "asymétrie : coût annoncé supérieur au repère"
        l["motif"] = "Coût annoncé (3,5) supérieur de 6 % au repère (3,3) et gardé tel quel, verdict « cohérent » ; ailleurs, un coût annoncé supérieur au repère au-delà du seuil cède la place au repère, verdict « favorable au solde » (précédent du 15/11/2026, précisé le 05/12/2026). " + (l["motif"] or "")
    elif mid == "le-pen.rn25-13" and champ == "categorie_verdict":
        l["nature"] = "asymétrie : libellé du verdict"
        l["motif"] = "Coût annoncé (0,19) supérieur au repère (0,17 à 0,179) : le repère est compté, mais le verdict affiché reste « cohérent » au lieu de « favorable au solde ». " + (l["motif"] or "")

# ---- variantes
# définitions des variantes propres dans l'état de référence (dictionnaires SPEC de synthese/grille_finale.py et des modules de mise à jour,
# relevés après l'exécution de la chaîne par migration/variantes_reference.json), plus les trois variantes d'Attal écrites dans le code
SPEC = {c: [(x["libelle"], x["substitutions"], x["fragiles_comptees"] or []) for x in lst]
        for c, lst in json.load(open(os.path.join(ICI, "variantes_reference.json"), encoding="utf-8")).items()}
SPEC.setdefault("attal", []).extend([
    ("Les trois étages du tableau lus comme des niveaux annuels et crédités en entier (150 Md€)",
     {"A-total": 116.0, "A-postes": 3.0, "A-chomage": 13.0, "A-gel": 8.0, "A-etat": 10.0}, []),
    # coût de la lecture « seuil » (synthese/attal_r35.py) ; montée en charge régulière, 40 % de 3 Md€, et chômage au chiffre du texte (synthese/methode_r38.py)
    ("CSG supprimée seulement pour les salaires inférieurs à 3 000 € bruts (autre lecture du texte)", {"A-brut": -30.69}, []),
    ("Troisième étage du tableau lu avec une montée en charge régulière (dernière année : 40 % du cumul)", {"A-postes": 1.2, "A-chomage": 5.0}, [])])
for cid, g in G.items():
    for n, v in enumerate(g.get("variantes") or [], 1):
        nom = v["variante"]
        if nom in GR.VARIANTES_GENERIQUES:
            variantes.append(dict(candidat_id=cid, ordre=n, libelle=nom, type="générique", substitutions=None, fragiles_comptees=None))
            continue
        sp = [x for x in SPEC.get(cid, []) if x[0] == nom]
        assert len(sp) == 1, (cid, nom, len(sp))
        variantes.append(dict(candidat_id=cid, ordre=n, libelle=nom, type="propre", substitutions=dict(sp[0][1]),
                              fragiles_comptees=(list(sp[0][2]) or None)))

# ---- mesures types
type_rows = []
utilises = {m["mesure_type_id"] for m in mesures if m["mesure_type_id"]}
for t, r in types.items():
    if t in utilises:
        type_rows.append(dict(mesure_type_id=t, libelle=r["libelle"], theme=r["theme"], nature=r["nature"], parametre=r["parametre"] or None))
assert utilises <= set(types), utilises - set(types)

TB.ecrire("mesures", mesures, SCH)
TB.ecrire("montants_annonces", annonces, SCH)
TB.ecrire("reperes", rep_rows, SCH)
TB.ecrire("mesures_types", type_rows, SCH)
TB.ecrire("lectures", lectures, SCH)
TB.ecrire("variantes", variantes, SCH)
TB.ecrire("fiches_lignes", fiches, SCH)
print(f"mesures {len(mesures)} ; annonces {len(annonces)} ; repères {len(rep_rows)} ; mesures types {len(type_rows)} ; lectures {len(lectures)} ; "
      f"variantes {len(variantes)} ; lignes de fiche {len(fiches)}")
if manque_type:
    print("lignes avec repère sans mesure type :", len(manque_type))
    for x in manque_type:
        print("  ", x)
