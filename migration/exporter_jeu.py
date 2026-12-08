# -*- coding: utf-8 -*-
"""Migration en tables, étape 2 : export du jeu publié (out_maj_2026-12-05/presidentielle2027_simulateur.json) vers les tables hors
grille : candidats, sources, totaux_annonces, transparence, documents_lus, remarques, chiffres_cles, trajectoires, mesures_cles,
ménages, situation de départ, décisions ; et vers le cadre du jeu (gabarits/jeu_cadre.json : textes de méthode du champ meta).

Outil joué une fois (06/12/2026) sur l'état étiqueté avant-migration-2026-12-06.
Usage : python3 -I migration/exporter_jeu.py <dossier travail de référence>"""
import csv, json, os, re, sys, unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, RACINE)
from moteur import tables as TB, grille as GR, menages as MN

REF = sys.argv[1]
JEU = json.load(open(os.path.join(REF, "out_maj_2026-12-05", "presidentielle2027_simulateur.json"), encoding="utf-8"))
SCH = TB.schema()
P = GR.parametres(TB.lire("parametres_methode", SCH))


def slug_adresse(nom):
    s = "".join(c for c in unicodedata.normalize("NFD", nom) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# ---------------- sources : copies archivées (index du jour et empreintes)
arch = {}
emp = {r["fichier"]: r["sha256"] for r in csv.DictReader(open(os.path.join(REF, "sources", "archives", "empreintes.csv"), encoding="utf-8"))}
base = os.path.join(REF, "sources", "archives")
for jour in sorted(os.listdir(base)):
    idx = os.path.join(base, jour, "INDEX.md")
    if not os.path.isfile(idx):
        continue
    for line in open(idx, encoding="utf-8"):
        if not line.startswith("|") or line.startswith("|---") or line.startswith("| Fichier"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        f = cells[0].strip("`")
        for c in cells[1:]:
            for u in re.findall(r"https?://[^\s)|>]+", c):
                arch.setdefault(u.rstrip("/"), (f"sources/archives/{jour}/{f}", jour[:10]))
sources = []
for n, s in enumerate(JEU["sources"], 1):
    a = arch.get((s["url"] or "").rstrip("/"))
    sources.append(dict(source_id=s["id"], ordre=n, candidat_id=None, type=None, organisme=s["auteur"], titre=s["titre"], url=s["url"],
                        date_publication=s["date"], date_consultation=(a[1] if a and re.match(r"^\d{4}-\d{2}-\d{2}$", a[1]) else None),
                        archive=(a[0] if a else None), empreinte=(emp.get(a[0]) if a else None), mode_lecture=None, limites_lecture=None))

# ---------------- candidats et tables par candidat
# titre de la fiche de chaque candidat dans le rapport (liste CANDIDATS de travail/site_gen/construire_site.py, état de référence)
TITRE_FICHE = {"attal": "Gabriel Attal (Renaissance)", "glucksmann": "Raphaël Glucksmann (Place publique)", "le-pen": "Marine Le Pen (Rassemblement national)",
               "lisnard": "David Lisnard (Nouvelle Énergie)", "melenchon": "Jean-Luc Mélenchon (La France insoumise)", "philippe": "Édouard Philippe (Horizons)",
               "retailleau": "Bruno Retailleau (Les Républicains)", "tondelier": "Marine Tondelier (Les Écologistes)",
               "villepin": "Dominique de Villepin (La France humaniste)", "zemmour": "Éric Zemmour (Reconquête)", "cazeneuve": "Bernard Cazeneuve (La Convention)",
               "polony": "Natacha Polony (Nous sommes la France)", "riner": "Teddy Riner (sans étiquette)", "roussel": "Fabien Roussel (PCF)",
               "ruffin": "François Ruffin (Debout !)"}
candidats, totaux, transp, docs, rems, cles, traj, mcles, effets, mparams, mnc, lfiab = [], [], [], [], [], [], [], [], [], [], [], []
PERIM = {"depenses_nouvelles": "dépenses nouvelles", "economies": "économies", "recettes_nouvelles": "recettes nouvelles", "solde_net": "solde net"}
GLOBAL_POSTE = {"zemmour": "mesures que le candidat ne chiffre pas"}     # synthese/annonce_r23.py, GLOBAL
for n, c in enumerate(JEU["candidats"], 1):
    cid, g = c["id"], c["grille"]
    statut_g = "retiré" if g.get("retire") else "hors grille" if g.get("liste_a_part") is None else "liste à part" if g["liste_a_part"] else "grille"
    candidats.append(dict(candidat_id=cid, ordre=n, nom=c["nom"], formation=c["parti"], slug=slug_adresse(c["nom"]), titre_fiche=TITRE_FICHE.get(cid), statut=c["statut"], statut_date=None,
                          statut_source_id=None, profondeur=None, programme=None, programme_date=c["date_version_programme"]["date"],
                          programme_libelle=c["date_version_programme"]["libelle"], mention_programme=c.get("mention_programme"),
                          resume_neutre=c["resume_neutre"], notes_budget=c.get("notes_budget"), grille_statut=statut_g, grille_motif=g.get("motif"),
                          mention_fiabilite=((g.get("il_dit_vrai") or {}).get("mention") if (g.get("il_dit_vrai") or {}).get("mention") != "moins de 3 montants confrontés" else None)))
    for k, per in PERIM.items():
        b = c["budget"][k]
        a = b["annonce"]
        if a is None and not b["sources"]:
            continue
        rng = isinstance(a, dict)
        totaux.append(dict(candidat_id=cid, perimetre=per, valeur_md=(None if rng else a), valeur_min_md=(a["min"] if rng else None),
                           valeur_max_md=(a["max"] if rng else None), sources=b["sources"] or None, texte=None, pourquoi=None, poste=None,
                           horizon_annonce=None, detaille=None, date_annonce=None))
    ann = (g.get("ca_tient") or {}).get("annonce") or {}
    if ann.get("bilan_candidat"):
        b = ann["bilan_candidat"]
        totaux.append(dict(candidat_id=cid, perimetre="bilan du candidat", valeur_md=b["montant_md"], valeur_min_md=None, valeur_max_md=None,
                           sources=[b["source"]], texte=b["texte"], pourquoi=b["pourquoi"], poste=None, horizon_annonce=None, detaille=None, date_annonce=None))
    if ann.get("annonce_globale"):
        b = ann["annonce_globale"]
        totaux.append(dict(candidat_id=cid, perimetre="annonce globale sans ligne", valeur_md=b["montant_md"], valeur_min_md=None, valeur_max_md=None,
                           sources=None, texte=b["texte"], pourquoi=None, poste=GLOBAL_POSTE[cid], horizon_annonce=None, detaille=False, date_annonce=None))
    for i, x in enumerate((g.get("transparence") or {}).get("criteres", []), 1):
        transp.append(dict(candidat_id=cid, ordre=i, critere=x["critere"], valeur=x["oui"], justification=x["justification"], source_id=None, date=None))
    for i, x in enumerate(g.get("documents_lus") or [], 1):
        docs.append(dict(candidat_id=cid, ordre=i, source_id=x))
    for i, x in enumerate(g.get("remarques") or [], 1):
        rems.append(dict(candidat_id=cid, ordre=i, texte=x))
    for i, x in enumerate(c["chiffres_cles"], 1):
        cles.append(dict(candidat_id=cid, ordre=i, libelle=x["libelle"], valeur=x["valeur"], source=x["source"]))
    for i, x in enumerate(c["trajectoire"], 1):
        assert list(x)[:5] == ["annee", "deficit_pct_pib", "comparateur", "dette_pct_pib", "source"]
        traj.append(dict(candidat_id=cid, ordre=i, annee=x["annee"], deficit_pct_pib=x["deficit_pct_pib"], comparateur=x["comparateur"],
                         dette_pct_pib=x["dette_pct_pib"], source=x["source"], note=x.get("note")))
    for i, x in enumerate(c["mesures"], 1):
        assert list(x)[:5] == ["theme", "intitule", "cout_annonce", "origine_chiffrage", "sources"], list(x)
        mcles.append(dict(candidat_id=cid, ordre=i, theme=x["theme"], intitule=x["intitule"], cout_annonce=x["cout_annonce"],
                          origine_chiffrage=x["origine_chiffrage"], sources=x["sources"] or None, horizon=x.get("horizon"), unite=x.get("unite"),
                          note=x.get("note"), cles=list(x)[5:] or None))
        assert x["cout_annonce"] is None or isinstance(x["cout_annonce"], (int, float, dict))
    for i, x in enumerate(c["parametres_menages"], 1):
        mparams.append(dict(candidat_id=cid, ordre=i, **{k: x[k] for k in ("mesure", "parametre", "valeur_proposee", "valeur_actuelle", "unite", "assiette",
                                                                           "seuil", "date_effet", "statut", "source", "note")}))
    for i, x in enumerate(c["mesures_menages_non_chiffrables"], 1):
        mnc.append(dict(candidat_id=cid, ordre=i, texte=x))
    al = (g.get("il_dit_vrai") or {}).get("autre_lecture")
    if al:
        assert cid == "attal"
        lfiab.append(dict(candidat_id=cid, mesure_id="attal.a-brut", valeur_min=al["cout_md"], valeur_max=al["cout_md"], texte=al["texte"]))

# ---------------- ménages : profils, barèmes, lecture des montants dans les sorties du simulateur
EN = {"carburant": "gazole"}
PROFILS = [
    ("C1", True, dict(situation="salarie_non_cadre", couple=False, enfants=0, revenu1=1501.94, revenu2=0, **EN)),
    ("C2", True, dict(situation="salarie_non_cadre", couple=True, enfants=2, moins3=False, revenu1=2238, revenu2=2238, **EN)),
    ("C3", True, dict(situation="salarie_cadre", couple=False, enfants=0, revenu1_de_brut_annuel=80000, revenu2=0, **EN)),
    ("C4", True, dict(situation="retraite", couple=False, enfants=0, revenu1=1600, revenu2=0, age65=True, **EN)),
    ("C5", True, dict(situation="independant", couple=False, enfants=0, revenu1=75000, revenu2=0, **EN)),
    ("C6", True, dict(transmission=[2000000, 2])),
    ("C2u3", False, dict(situation="salarie_non_cadre", couple=True, enfants=2, moins3=True, revenu1=2238, revenu2=2238, **EN)),
    ("C4b", False, dict(situation="retraite", couple=False, enfants=0, revenu1=1600, revenu2=0, age65=False, **EN)),
]
CT = {x["id"]: x for x in JEU["cas_types"]}
VAR = {"C2u3": "Variante de calcul du cas-type C2 : un enfant de moins de trois ans.", "C4b": "Variante de calcul du cas-type C4 : retraité de moins de 65 ans."}
profils = [dict(profil_id=pid, ordre=i, affiche=aff, libelle=(CT[pid]["libelle"] if aff else None), description=(CT[pid]["description"] if aff else VAR[pid]),
                simulation=sim) for i, (pid, aff, sim) in enumerate(PROFILS, 1)]
assert [p["profil_id"] for p in profils if p["affiche"]] == [x["id"] for x in JEU["cas_types"]]
M = MN.simulateur()
baremes = [dict(cle=k, valeur=v, reference="simulateur/baremes_2026.md") for k, v in MN.baremes_du_moteur(M).items()]
R = MN.simuler(profils, P)
# lectures écrites dans le contrôle des cas-types de l'état de référence (simulateur/valid_castypes.py, tableau MAP) : priorité sur le total
EXPLICITE = {
    ("melenchon", "C4", "max"): "mesure:C4:pensions10:max", ("melenchon", "C4", "min"): "mesure:C4b:pensions10:max",
    ("zemmour", "C1", "min"): "mesure:C1:csg:min", ("zemmour", "C2", "min"): "mesure:C2:csg:min", ("zemmour", "C3", "min"): "mesure:C3:csg:min",
    ("zemmour", "C5", "min"): "mesure:C5:csg:min", ("philippe", "C2", "max"): "total:C2u3:max",
    ("zemmour", "C6", "min"): "transmission:C6:zemmour", ("zemmour", "C6", "max"): "transmission:C6:zemmour",
    ("villepin", "C6", "min"): "transmission:C6:villepin", ("villepin", "C6", "max"): "transmission:C6:villepin",
    ("philippe", "C6", "min"): "transmission:C6:philippe", ("philippe", "C6", "max"): "transmission:C6:philippe",
    ("retailleau", "C6", "min"): "transmission:C6:retailleau_min", ("retailleau", "C6", "max"): "transmission:C6:retailleau_max",
    # lectures relevées par la migration (06/12/2026), absentes du contrôle des cas-types de l'état de référence :
    # Lisnard, suppression des droits de succession en ligne directe : gain égal aux droits de référence ;
    # Attal, retraité : la fiche publie aux deux bouts le gel de la pension (« si la pension n'est pas jugée petite »), le simulateur
    # donnant 0 à l'autre bout (pension protégée) : la lecture publiée est celle du bout bas, dite dans le texte de la fiche
    ("lisnard", "C6", "min"): "transmission:C6:base_droits", ("lisnard", "C6", "max"): "transmission:C6:base_droits",
    ("attal", "C4", "max"): "total:C4:min",
}
non_resolus = []
for c in JEU["candidats"]:
    cid = c["id"]
    assert [e["cas_type"] for e in c["impact_cas_types"]] == ["C1", "C2", "C3", "C4", "C5", "C6"]
    for e in c["impact_cas_types"]:
        calc = {}
        for champ in ("min", "max"):
            v = e[champ]
            if v is None:
                calc[champ] = None
                continue
            cands = [EXPLICITE.get((cid, e["cas_type"], champ)), f"total:{e['cas_type']}:{champ}"]
            ok = None
            for sp in cands:
                if not sp:
                    continue
                try:
                    if MN.lire_montant(sp, cid, R) == v:
                        ok = sp
                        break
                except KeyError:
                    pass
            if ok is None:
                non_resolus.append((cid, e["cas_type"], champ, v))
            calc[champ] = ok
        effets.append(dict(candidat_id=cid, profil_id=e["cas_type"], min_calcul=calc["min"], max_calcul=calc["max"], hypotheses=e["hypotheses"],
                           source=e["source"], niveau_confiance=e["niveau_confiance"], niveau_confiance_detail=e["niveau_confiance_detail"]))
        for x in c["impact_deciles"]:
            assert x["effet_pct_niveau_de_vie"] is None and x["source"] is None
if non_resolus:
    print("montants de cas-types sans lecture dans le simulateur :", non_resolus)

# ---------------- situation de départ
SD = JEU["situation_depart"]
tete = [k for k in SD if k not in ("precisions", "trajectoire_politique_inchangee", "sources")]
sd = []
for i, (k, x) in enumerate(SD["precisions"].items(), 1):
    assert set(x) <= {"valeur", "periode", "source"}, x
    assert list(x) == [z for z in ("valeur", "periode", "source") if z in x]
    if k in tete:
        assert SD[k] == x["valeur"], k
    sd.append(dict(cle=k, ordre=i, valeur=x["valeur"], periode=x.get("periode"), source_id=x["source"], en_tete=k in tete))
assert [x["cle"] for x in sd if x["en_tete"]] == tete or sorted(x["cle"] for x in sd if x["en_tete"]) == sorted(tete)
tref = [dict(annee=x["annee"], deficit_pct_pib=x["deficit_pct_pib"], dette_pct_pib=x["dette_pct_pib"], convention=x["convention"], source_id=x["source"])
        for x in SD["trajectoire_politique_inchangee"]]
for x in SD["trajectoire_politique_inchangee"]:
    assert list(x) == ["annee", "deficit_pct_pib", "dette_pct_pib", "convention", "source"]

# ---------------- décisions : registre des arbitrages délégués
decisions = []
reg = open(os.path.join(REF, "registre_arbitrages.md"), encoding="utf-8").read()
vus = set()
for m in re.finditer(r"^\| (A-(\d{4}-\d{2}-\d{2})-\d+[^|]*?) \|(.*)\|\s*$", reg, re.M):
    did, date, reste = m.group(1).strip(), m.group(2), m.group(3)
    cells = [c.strip() for c in reste.split(" | ")]
    ident = slug(did)
    if ident in vus:
        ident += "-" + str(sum(1 for v in vus if v.startswith(ident)) + 1)
    vus.add(ident)
    niveau = cells[-1] if re.match(r"^[123]\b", cells[-1]) else None
    decisions.append(dict(decision_id=ident, date=date, niveau=niveau, portee="cas", texte=cells[0], decision=(cells[-3] if len(cells) >= 4 else cells[1] if len(cells) > 1 else None),
                          regle_ou_precedent=(cells[-2] if len(cells) >= 3 else None), paragraphe_methode=None, effet_connu_avant=None, tables_touchees=None))

# ---------------- cadre du jeu : textes de méthode du champ meta, nombres remplacés par des renvois aux paramètres
meta = json.loads(json.dumps(JEU["meta"]))


def renvoi(obj, cle, param, attendu=None):
    v = P[param]
    assert obj[cle] == (attendu if attendu is not None else v), (cle, obj[cle], v)
    obj[cle] = {"$param": param}


renvoi(meta["grille"]["ca_tient"], "point_de_pib_md", "point_pib_md")
renvoi(meta["grille"]["ca_tient"], "chemin_md", "chemin_md")
renvoi(meta["reference_pib"], "valeur_md", "pib_reference_md")
renvoi(meta["nombre_menages"], "valeur", "nombre_menages")
renvoi(meta["engagement_europeen"], "deficit_cible_pct_pib", "deficit_cible_pct_pib")
cadre = {"meta": meta, "situation_depart_sources": SD["sources"]}
os.makedirs(os.path.join(RACINE, "gabarits"), exist_ok=True)
json.dump(cadre, open(os.path.join(RACINE, "gabarits", "jeu_cadre.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

for nom, lignes in (("candidats", candidats), ("sources", sources), ("totaux_annonces", totaux), ("transparence", transp), ("documents_lus", docs),
                    ("remarques", rems), ("chiffres_cles", cles), ("trajectoires", traj), ("mesures_cles", mcles), ("menages_profils", profils),
                    ("menages_baremes", baremes), ("menages_effets", effets), ("menages_parametres", mparams), ("menages_non_chiffrables", mnc),
                    ("situation_depart", sd), ("trajectoire_reference", tref), ("lectures_fiabilite", lfiab), ("decisions", decisions)):
    TB.ecrire(nom, lignes, SCH)
    print(f"{nom} : {len(lignes)}")
print("sources avec copie archivée et empreinte :", sum(1 for s in sources if s["empreinte"]), "sur", len(sources))
