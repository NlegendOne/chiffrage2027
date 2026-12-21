# -*- coding: utf-8 -*-
"""Contrôle du nouveau rapport (refonte éditoriale) contre le jeu de données corrigé.
Usage : python3 -I controle_rapport_v2.py <rapport_complet.md> <jeu.json> [<grand_public.md>] [-- fichiers de travail...]
 1. Résultats : tableau de synthèse de l'annexe A, tableaux des fiches courtes, « En une phrase », gain contre facture,
    recalculés à partir du jeu de données et comparés au texte.
 2. Nombres : chaque nombre du rapport (liens retirés) est cherché dans le jeu de données, puis dans les fichiers de travail
    (grille, fiches, méthode, moteur) ; le reste est listé par section pour relecture.
 3. Forme : aucun tiret long, aucune mention de travail hors annexe F."""
import json, os, re, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from controle_textes_travail import chercher as chercher_travail  # contrôle 7 renforcé (27/11/2026)
from collections import Counter, defaultdict

args = sys.argv[1:]
travail = args[args.index("--") + 1:] if "--" in args else []
args = args[:args.index("--")] if "--" in args else args
rap = open(args[0], encoding="utf-8").read()
D = json.load(open(args[1], encoding="utf-8"))
gp = open(args[2], encoding="utf-8").read() if len(args) > 2 else None
C = {c["id"]: c for c in D["candidats"]}
# grille calculée, pour le pourcentage « à l'autre bout » de la phrase-réponse (fenêtre de présentation du 07/12/2026)
GR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(args[1])), "grille.json"), encoding="utf-8"))["candidats"]
GRID = [c for c in D["candidats"] if c["grille"].get("liste_a_part") is False]
NOMS = {"attal": "Gabriel Attal", "glucksmann": "Raphaël Glucksmann", "le-pen": "Marine Le Pen", "lisnard": "David Lisnard", "melenchon": "Jean-Luc Mélenchon",
        "philippe": "Édouard Philippe", "retailleau": "Bruno Retailleau", "roussel": "Fabien Roussel", "ruffin": "François Ruffin", "tondelier": "Marine Tondelier",
        "villepin": "Dominique de Villepin", "zemmour": "Éric Zemmour", "dupont-aignan": "Nicolas Dupont-Aignan", "polony": "Natacha Polony"}
err, ok = [], 0
# Vocabulaire aligné le 16/11/2026 (décision de 17 h 01, étendue au rapport) : seuils, calculs et clés inchangés.
AXE = "Chiffres fiables ?"
MOTS = {"A": "fiables", "B": "plutôt fiables", "C": "enjolivés", "D": "très enjolivés"}
RIEN = "trop peu de chiffres vérifiables"
# Axe « Et le déficit ? » (08/12/2026) : les libellés écrits dans le rapport sont relus contre sorties/axe_deficit.json ; le niveau de chaque
# programme est recalculé ici depuis le solde du jeu, sans lire ce fichier.
AXD = json.load(open(os.path.join(os.path.dirname(os.path.abspath(args[1])), "axe_deficit.json"), encoding="utf-8"))["candidats"]
SERAIT = {"A": "ramènerait le déficit sous 3 %", "B": "ferait plus de la moitié du chemin vers 3 %",
          "C": "ferait moins de la moitié du chemin vers 3 %", "D": "creuserait le déficit"}
MOTS_AXE = {"sous 3 %": "Ramène le déficit sous 3 %", "réduit": "Réduit le déficit", "inchangé": "Laisse le déficit inchangé", "creuse": "Creuse le déficit"}


def niveau_axe(c):
    v = c["grille"]["ca_tient"]["solde_2032_md"]
    if math.floor(abs(v) * 10 + 0.5) / 10 == 0:
        return "inchangé"
    return "creuse" if v < 0 else ("sous 3 %" if v >= D["meta"]["grille"]["ca_tient"]["chemin_md"] else "réduit")


def tronq(v, dec=1):
    """Taux de « Chiffres fiables ? », en pour cent : décimale tronquée, jamais arrondie (règle d'affichage du 21/12/2026)."""
    return (int(round(v * 1000)) // 10 ** (3 - dec)) / 10 ** dec


def fmt(v, dec, sign=False):
    p = 10 ** dec; r = math.floor(abs(v) * p + 0.5) / p
    i, _, d = f"{r:.{dec}f}".partition(".")
    s = re.sub(r"\B(?=(\d{3})+(?!\d))", " ", i) + ("," + d if d else "")
    return s if r == 0 else ("-" + s if v < 0 else ("+" if sign else "") + s)


def norm(s):
    return s.replace(" ", " ").replace(" ", " ")


def attendu(cond, quoi):
    global ok
    if cond: ok += 1
    else: err.append(quoi)


rapn = norm(rap)
L = rapn.split("\n")


def autres_lectures(c):
    """Choix P2 (fenêtre de présentation du 07/12/2026) : les lettres que donneraient les lectures publiées, quand elles diffèrent."""
    g = c["grille"]; ct, vr = g["ca_tient"], g["il_dit_vrai"]
    out = []
    vs = [v for v in ct["variantes_qui_changent_la_lettre"] if v["lettre"] != ct["lettre"] and not v["variante"].lower().startswith("solde strict")]
    ls = sorted({v["lettre"] for v in vs})
    if ls:
        ls = [SERAIT[x] for x in ls]
        out.append(("selon d'autres lectures publiées, le programme " if len(vs) > 1 else "selon une autre lecture publiée, le programme ")
                   + (", ".join(ls[:-1]) + " ou " + ls[-1] if len(ls) > 1 else ls[0]))
    # autre lecture de « Chiffres fiables ? » : hors de la phrase de tête tant qu'elle n'est structurée que pour un candidat (registre, 07/12/2026)
    return out


def phrase(c, gr, courte=False):
    """Phrase-réponse d'une fiche. gr : le candidat dans la grille (sorties/grille.json), pour le pourcentage à l'autre bout."""
    g = c["grille"]; ct, vr = g["ca_tient"], g["il_dit_vrai"]; v = ct["solde_2032_md"]
    debut = "Après vérification" if vr["lignes_confrontees"] else "Selon le calcul de l'auteur"
    s = debut + ", le programme " + AXD[c["id"]]["libelle_en_phrase"]
    if vr["rien_a_verifier"]:
        s += " ; trop peu de montants confrontés à un repère pour juger de leur fiabilité"
    else:
        tm = (gr.get("il_dit_vrai") or {}).get("taux_max")
        s += f" ; les montants vérifiés sont enjolivés de {fmt(tronq(vr['taux'] * 100), 1)} %"
        if not courte and tm is not None and fmt(tronq(tm * 100), 1) != fmt(tronq(vr["taux"] * 100), 1):
            s += f" ({fmt(tronq(tm * 100), 1)} % à l'autre bout de nos fourchettes)"
    for a in ([] if courte else autres_lectures(c)):
        s += " ; " + a
    return s + "." + "".join(" " + r["texte"] for r in AXD[c["id"]]["reserves"])


# ---------------------------------------------------------------- 1. résultats
i0 = next(i for i, l in enumerate(L) if l.startswith("| Candidat | Solde 2032 vérifié | Et le déficit ? |"))
synth = {}
for l in L[i0 + 2:]:
    if not l.startswith("|"): break
    cells = [x.strip() for x in l.strip().strip("|").split("|")]
    cid = next(k for k, n in NOMS.items() if cells[0].startswith(n))
    synth[cid] = cells
attendu(set(synth) == {c["id"] for c in GRID}, f"synthèse : candidats {sorted(synth)}")
for c in GRID:
    cid, g = c["id"], c["grille"]; ct, vr, tr = g["ca_tient"], g["il_dit_vrai"], g["transparence"]; s = synth[cid]
    attendu(s[1] == f"{fmt(ct['solde_2032_md'], 1, True)} Md€ ({fmt(ct['solde_2032_points'], 2, True)} pt)", f"synthèse {cid} solde : {s[1]}")
    attendu(s[2] == MOTS_AXE[niveau_axe(c)] and AXD[cid]["niveau"] == niveau_axe(c), f"synthèse {cid} niveau : {s[2]}")
    fr = "aucune mesure fragile" if not ct["mesures_fragiles"] else AXD[cid]["avec_fragiles"]["libelle"]
    attendu(s[3] == fr, f"synthèse {cid} avec fragiles : {s[3]} / {fr}")
    if vr["rien_a_verifier"]:
        n = vr["lignes_confrontees"]; a = f"{RIEN} ({n} montant{'s' if n > 1 else ''} confronté{'s' if n > 1 else ''})"
    else:
        a = f"{MOTS[vr['lettre']]} ({fmt(tronq(vr['taux'] * 100), 1)} % : {fmt(vr['ecarts_md'], 2)} Md€ sur {fmt(vr['montant_confronte_md'], 1)}, {vr['lignes_confrontees']} montants)"
    attendu(s[4].startswith(a), f"synthèse {cid} il dit vrai : {s[4]} / {a}")
    attendu(s[5] == f"{tr['oui']}/{tr['sur']}", f"synthèse {cid} transparence : {s[5]}")
    V = [v for v in ct["variantes_qui_changent_la_lettre"] if not v["variante"].lower().startswith("solde strict")]   # solde strict publié à part, sans lettre (registre, 07/12/2026)
    parts = [] if s[6] == "aucun" else s[6].split(" ; ")
    attendu(len(parts) == len(V), f"synthèse {cid} : {len(parts)} choix dans le rapport, {len(V)} dans le jeu")
    chx = {x["variante"]: x for x in AXD[cid]["choix"]}
    for v in V:
        x = chx[v["variante"]]
        fin = x["libelle_en_phrase"] if v["lettre"] != ct["lettre"] else f"{x['libelle_en_phrase']} (avec les mesures fragiles : {x['avec_fragiles']['libelle_en_phrase']})"
        attendu(any(p.endswith(" : " + fin) for p in parts), f"synthèse {cid} variante « {v['variante']} » absente : {s[6][:200]}")
    # fiche courte
    nom = NOMS[cid]
    j = next(i for i, l in enumerate(L) if l.startswith("### " + nom) and "Annexe" not in l)
    bloc = "\n".join(L[j:j + 30])
    attendu("**En une phrase.** " + phrase(c, GR.get(c['id']) or {}) in bloc, f"fiche {cid} : en une phrase")
    p1 = fmt(ct["solde_2032_points"], 1, True)
    # Depuis le 11/12/2026, le libellé n'est plus suivi du solde signé : il dit déjà le montant, relu contre la grille par controle_axe_deficit.py.
    attendu(f"| Et le déficit ? | **{AXD[cid]['libelle']}** en 2032 ({p1} point" in bloc
            and all(r["texte"] in bloc for r in AXD[cid]["reserves"]), f"fiche {cid} : ligne Et le déficit ?")
    attendu(f"| Transparence | {tr['oui']} critère{'s' if tr['oui'] > 1 else ''} sur {tr['sur']} |" in bloc, f"fiche {cid} : transparence")
    an = ct["annonce"]
    attendu((f"| Ce que le programme annonce | {fmt(an['solde_md'], 1, True)} Md€ en 2032 (total des {an['annonces_chiffrees']} annonces chiffrées" if an.get("solde_md") is not None
             else "| Ce que le programme annonce | Trop peu d'annonces chiffrées") in bloc, f"fiche {cid} : solde annoncé")
    attendu((f"| Solde strict | {fmt(ct['solde_strict_md'], 1, True)} Md€ : sans les {fmt(ct['credite_au_seul_chiffre_md'], 1)} Md€" if ct.get("credite_au_seul_chiffre_md")
             else "| Solde strict | Identique") in bloc, f"fiche {cid} : solde strict")
    if ct["mesures_fragiles"]:
        attendu(f"| Avec les mesures juridiquement fragiles | **{AXD[cid]['avec_fragiles']['libelle']}** en 2032 |" in bloc, f"fiche {cid} : avec fragiles")
    else:
        attendu("| Avec les mesures juridiquement fragiles | Aucune mesure fragile |" in bloc, f"fiche {cid} : aucune mesure fragile")
    if vr["rien_a_verifier"]:
        attendu(f"| {AXE} | {RIEN.capitalize()} ({vr['lignes_confrontees']} montant" in bloc, f"fiche {cid} : rien à vérifier")
    else:
        attendu(f"| {AXE} | **{MOTS[vr['lettre']].capitalize()}** : {fmt(tronq(vr['taux'] * 100), 1)} % ({fmt(vr['ecarts_md'], 2)} Md€ d'écarts sur {fmt(vr['montant_confronte_md'], 1)} Md€ confrontés, {vr['lignes_confrontees']} montants)" in bloc, f"fiche {cid} : il dit vrai")
for c in D["candidats"]:
    if c["grille"].get("liste_a_part") is True:
        tr = c["grille"]["transparence"]
        j = next(i for i, l in enumerate(L) if l.startswith("### " + c["nom"]) and "Annexe" not in l)
        attendu(f"| Transparence | {tr['oui']} critère sur {tr['sur']} |" in "\n".join(L[j:j + 30]) or f"{tr['oui']} critère sur {tr['sur']}" in "\n".join(L[j:j + 30]), f"fiche {c['id']} : transparence liste à part")
# gain contre facture
men = D["meta"]["nombre_menages"]["valeur"]
i1 = next(i for i, l in enumerate(L) if l.startswith("| Candidat | Solde 2032 vérifié | Par ménage et par an |"))
for l in L[i1 + 2:]:
    if not l.startswith("|"): break
    cells = [x.strip() for x in l.strip().strip("|").split("|")]
    cid = next(k for k, n in NOMS.items() if cells[0].startswith(n))
    if C[cid]["grille"].get("retire"):  # mise à jour de novembre 2026 : un candidat retiré ne doit plus figurer dans ce tableau
        attendu(False, f"facture {cid} : candidat retiré encore dans le tableau"); continue
    ct = C[cid]["grille"]["ca_tient"]
    eur = lambda md: fmt(md * 1e9 / men, 0, True) + " €"
    attendu(cells[1] == fmt(ct["solde_2032_md"], 1, True) + " Md€" and cells[2] == eur(ct["solde_2032_md"]), f"facture {cid} : {cells[1]} {cells[2]} / {eur(ct['solde_2032_md'])}")
    attendu(cells[3] == ("identique" if not ct["mesures_fragiles"] else eur(ct["solde_avec_fragiles_md"])), f"facture {cid} avec fragiles : {cells[3]}")
# grille de l'essentiel
i2 = next(i for i, l in enumerate(L) if l.startswith(f"| Et le déficit ? (lignes) / {AXE} (colonnes) | Fiables | Plutôt fiables | Enjolivés | Très enjolivés | {RIEN.capitalize()} |"))
cols = ["A", "B", "C", "D", "rien"]
lignes_grille = []
for l in L[i2 + 2:]:
    if not l.startswith("|"): break
    cells = [x.strip() for x in l.strip().strip("|").split("|")]; r = cells[0].strip("*")
    lignes_grille.append(r)
    niv = next((k for k, m in MOTS_AXE.items() if m == r), None)
    for k, col in enumerate(cols):
        noms = sorted(x.strip().replace("\\*", "") for x in cells[k + 1].split(",") if x.strip())
        att = sorted(re.sub(r"^\S+\s", "", c["nom"]).replace("de Villepin", "Villepin") for c in GRID if niveau_axe(c) == niv and (("rien" if c["grille"]["il_dit_vrai"]["rien_a_verifier"] else c["grille"]["il_dit_vrai"]["lettre"]) == col))
        attendu(noms == att, f"grille de l'essentiel, case {r}/{col} : {noms} / {att}")
voulues = [MOTS_AXE[k] for k in ("sous 3 %", "réduit", "inchangé", "creuse") if k != "inchangé" or any(niveau_axe(c) == "inchangé" for c in GRID)]
attendu(lignes_grille == voulues, f"grille de l'essentiel : lignes {lignes_grille}, attendues {voulues}")
if gp:
    gpn = norm(gp)
    for c in GRID:
        g = c["grille"]; nom = NOMS[c["id"]]
        l = next((x for x in gpn.split("\n") if x.startswith("| " + nom)), "")
        cells = [x.strip() for x in l.strip().strip("|").split("|")]
        an = g["ca_tient"]["annonce"]["solde_md"]
        attendu(len(cells) == 5 and cells[1] == (fmt(an, 1, True) + " Md€" if an is not None else "trop peu d'annonces chiffrées") and cells[2] == AXD[c["id"]]["libelle"]
                and cells[3] == (RIEN if g["il_dit_vrai"]["rien_a_verifier"] else MOTS[g["il_dit_vrai"]["lettre"]]) and cells[4] == phrase(c, GR.get(c['id']) or {}, courte=True), f"grand public {c['id']} : {l[:200]}")
    attendu("—" not in gp and "–" not in gp, "grand public : tiret long")
    attendu(not re.search(r"Il dit vrai|[Rr]ien à vérifier|embelli", gp), "grand public : ancien vocabulaire")
    attendu(f"| Candidat | Ce que le programme annonce | Et le déficit ? | {AXE} | En une phrase |" in gpn, "grand public : en-tête du tableau")
# ancien vocabulaire : seulement dans la phrase de correspondance de l'annexe B et dans la ligne de l'annexe F
iB = next(i for i, l in enumerate(L) if l.startswith("## Annexe B")); iC = next(i for i, l in enumerate(L) if l.startswith("## Annexe C")); iF = next(i for i, l in enumerate(L) if l.startswith("## Annexe F"))
anciens = [i for i, l in enumerate(L) if re.search(r"Il dit vrai|[Rr]ien à vérifier", l)]
attendu(len(anciens) == 2 and iB < anciens[0] < iC and anciens[1] > iF, f"ancien vocabulaire hors correspondance : lignes {[i + 1 for i in anciens]}")
attendu(all(len(re.findall(r"Il dit vrai", L[i])) == 1 and len(re.findall(r"rien à vérifier", L[i])) == 1 for i in anciens), "correspondance : une mention de chaque ancien nom par ligne")
# axe « Et le déficit ? » (08/12/2026) : plus aucune lettre de l'axe hors de la correspondance (glossaire, annexe B) et des lignes datées
# (annexe C, annexe F, corrections, annonces modifiées)
iCorr = next((i for i, l in enumerate(L) if l.startswith("## Corrections")), len(L)); iAnn = next((i for i, l in enumerate(L) if l.startswith("## Annonces modifiées")), len(L))
iG = next((i for i, l in enumerate(L) if l.startswith("## Annexe G")), len(L))
def _zone(debut, fin):
    a = next((i for i, l in enumerate(L) if l.startswith(debut)), None)
    return range(0) if a is None else range(a - 3, next(j for j, l in enumerate(L) if j > a and l.startswith(fin)))
_RETIRES = set(_zone("#### François Ruffin", "## ")) | set(_zone("### Annexe A · François Ruffin", "### Annexe A ·"))   # fiche gardée telle qu'au 16/11/2026
def _datee(i):
    return i in _RETIRES or iC <= i < next(j for j, l in enumerate(L) if j > iC and l.startswith("## ")) or (iF <= i < iG and i >= min(iF, iCorr, iAnn)) or i >= min(iF, iCorr, iAnn) and i < iG
LETTRE_AXE = re.compile(r"\(lettre [A-D]\)|lettre « ?Ça tient|changerai(?:en)?t (?:la|une) lettre|ne change la lettre|passerai(?:en)?t en [A-D]\b|resterait en [A-D]\b|\| \*\*[A-D]\*\* ")
restes = [i + 1 for i, l in enumerate(L) if not _datee(i) and LETTRE_AXE.search(l)]
attendu(not restes, f"axe « Et le déficit ? » : une lettre de l'axe hors des lignes datées, lignes {restes[:12]}")
tient = [i + 1 for i, l in enumerate(L) if "Ça tient" in l and not _datee(i)]
# depuis le 09/12/2026, la correspondance n'est plus dite au glossaire : une ligne au moins (annexe B), et aucune autre mention
attendu(len(tient) >= 1 and all("s'appelle « Ça tient »" in L[i - 1] for i in tient), f"axe « Et le déficit ? » : ancien nom hors correspondance, lignes {tient[:12]}")
if gp:
    attendu(not re.search(r"Ça tient|passerai(?:en)?t en [A-D]\b|de [A-D] à [A-D]\b", gp), "grand public : ancien nom ou lettre de l'axe")
# nombres écrits dans les phrases de synthèse, en lettres comme en chiffres (registre, A-2026-12-07-54)
LETTRES = {"aucun": 0, "aucune": 0, "un": 1, "une": 1, "un seul": 1, "une seule": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8,
           "neuf": 9, "dix": 10, "onze": 11, "douze": 12, "treize": 13, "quatorze": 14, "quinze": 15, "seize": 16, "dix-sept": 17, "dix-huit": 18,
           "dix-neuf": 19, "vingt": 20}
def entier(m):
    m = m.lower()
    return int(m) if m.isdigit() else LETTRES.get(m)
CHEMIN = D["meta"]["grille"]["ca_tient"]["chemin_md"]
nb_annonce = sum(1 for c in GRID if c["grille"]["ca_tient"]["annonce"]["solde_md"] is not None and c["grille"]["ca_tient"]["annonce"]["solde_md"] >= CHEMIN)
nb_lettre = Counter(c["grille"]["ca_tient"]["lettre"] for c in GRID)
nb_niveau = Counter(niveau_axe(c) for c in GRID)
nb_rien = sum(1 for c in GRID if c["grille"]["il_dit_vrai"]["rien_a_verifier"])
def premier_poste(c):
    p = c["grille"]["ca_tient"]["annonce"]["postes"] or []
    return max(p, key=lambda x: abs(x["montant_md"]))["poste"] if p else None
nb_non_det = sum(1 for c in GRID if premier_poste(c) == "économies et recettes non détaillées ou non créditées")
NB = r"(\d+|aucun|aucune|un seul|une seule|un|une|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|dix-sept|dix-huit|dix-neuf|vingt)"
REGLES = [(NB + r" programmes? ramèneraient le déficit sous 3 %", lambda g: [nb_annonce], "programmes sous 3 % sur leurs propres chiffres"),
          (r"vérification[^.]*?, " + NB + r" ne le ramènen?t", lambda g: [nb_niveau["sous 3 %"]], "programmes sous 3 % après vérification"),
          (r": " + NB + r" (?:ne )?le rédui(?:t|sent)", lambda g: [nb_niveau["réduit"]], "programmes qui réduisent le déficit"),
          (r"et " + NB + r" (?:ne )?le creusen?t \(calcul", lambda g: [nb_niveau["creuse"]], "programmes qui creusent le déficit"),
          (NB + r" (?:fait|font) plus de la moitié du chemin", lambda g: [nb_lettre["B"]], "programmes qui font plus de la moitié du chemin"),
          (r"et " + NB + r" creusent le déficit", lambda g: [nb_lettre["D"]], "programmes qui creusent le déficit"),
          (r"Chez " + NB + r" des " + NB + r" programmes comparables", lambda g: [nb_non_det, len(GRID)], "premier poste de l'écart"),
          (NB + r" programmes? donnen?t trop peu de chiffres", lambda g: [nb_rien], "programmes sans assez de chiffres vérifiables"),
          (r"Les " + NB + r" autres le creusent", lambda g: [nb_lettre["D"]], "programmes qui creusent le déficit")]
for nom_doc, doc in (("rapport", rapn), ("grand public", norm(gp) if gp else "")):
    for motif, att, quoi in REGLES:
        for m in re.finditer(motif, doc, flags=re.I):
            vus = [entier(x) for x in m.groups()]
            attendu(vus == att(m), f"{nom_doc} : {quoi} : « {m.group(0)} » ({vus} au lieu de {att(m)})")
# un nombre suivi du nom d'un candidat entre parenthèses doit être un nombre de ce candidat
PAR_NOM = {v: k for k, v in NOMS.items()}
def nombres_de(o, S):
    if isinstance(o, dict):
        for v in o.values(): nombres_de(v, S)
    elif isinstance(o, list):
        for v in o: nombres_de(v, S)
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        for dec in (0, 1, 2): S.add(fmt(o, dec).lstrip("-+")); S.add(fmt(o * 100, dec).lstrip("-+"))
        if 0 <= o <= 1: S.add(fmt(tronq(o * 100), 1))   # taux de « Chiffres fiables ? », affiché à une décimale tronquée
PROPRES = {}
for cid in C:
    S = set(); nombres_de(C[cid].get("grille"), S); PROPRES[cid] = S
NOM_RE = "|".join(re.escape(v) for v in NOMS.values())
for nom_doc, doc in (("rapport", rapn), ("grand public", norm(gp) if gp else "")):
    for m in re.finditer(r"(\d[\d ]*(?:,\d+)?) ?(%|Md€) \((" + NOM_RE + r")\)", doc):
        cid = PAR_NOM[m.group(3)]
        if cid not in C or "grille" not in C[cid]:
            continue
        attendu(m.group(1).replace(" ", " ") in PROPRES[cid], f"{nom_doc} : « {m.group(0)} » n'est pas un nombre de la grille de ce candidat")
print(f"1. Résultats : {ok} comparaisons conformes, {len(err)} écarts")
for e in err: print("   ECART", e)

# ---------------------------------------------------------------- 2. nombres
NUM = re.compile(r"\d[\d ]*(?:,\d+)?")
LETTRES_NOM = re.compile(r"\b(deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|dix-sept|dix-huit|dix-neuf|vingt) (?=(?:programmes?|candidat(?:e|s|es)?|mesures?)\b)", re.I)
def jetons(s):
    s = norm(s)
    return ([(re.sub(r" ", "", m.group(0)).rstrip(","), m.start()) for m in NUM.finditer(s)]
            + [(str(LETTRES[m.group(1).lower()]), m.start()) for m in LETTRES_NOM.finditer(s)])
def collecte(o, S):
    if isinstance(o, dict):
        for v in o.values(): collecte(v, S)
    elif isinstance(o, list):
        for v in o: collecte(v, S)
    elif isinstance(o, str):
        S.update(x for x, _ in jetons(o)); S.update(x for x, _ in jetons(o.replace(".", ",")))
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        for dec in (0, 1, 2, 3): S.add(fmt(o, dec).lstrip("-").replace(" ", ""))
        S.add(fmt(o * 100, 0).lstrip("-").replace(" ", "")); S.add(fmt(o * 100, 1).lstrip("-").replace(" ", ""))
J, W = set(), set()
collecte(D, J)
for p in travail:
    t = open(p, encoding="utf-8").read()
    try: collecte(json.loads(t), W)
    except Exception: collecte(t, W)
texte = re.sub(r"\]\([^)]*\)", "]", rapn)          # cibles des liens (adresses et ancres) retirées
texte = re.sub(r"https?://\S+", "", texte)
TL = texte.split("\n")
sect, section_de = "", []
for l in TL:
    if l.startswith("## "): sect = l[3:].split(".")[0][:40]
    section_de.append(sect)
tot = dans_j = dans_w = 0; reste = defaultdict(list)
for n, l in enumerate(TL):
    for x, _ in jetons(l):
        tot += 1
        if x in J: dans_j += 1
        elif x in W: dans_w += 1
        else: reste[section_de[n]].append((x, n + 1))
print(f"2. Nombres : {tot} dans le rapport ; {dans_j} dans le jeu de données ; {dans_w} dans les fichiers de travail seulement ; {sum(len(v) for v in reste.values())} ailleurs")
for s, v in reste.items():
    print(f"   {s or '(en-tête)'} : {len(v)} ->", ", ".join(f"{x} (l.{n})" for x, n in v[:60]))

# ---------------------------------------------------------------- 3. forme
bad = [(n + 1, m.group(0)) for n, l in enumerate(L) for m in re.finditer(r"—|–|A_REPRENDRE|\bR\d{1,2} \(|La v\d|restent à recalculer|choix du calcul de contrôle", l)]
hors_f = [(n + 1, m.group(0)) for n, l in enumerate(L) for m in re.finditer(r"\bv\d\.\d\b|version \d", l) if not section_de[n].startswith("Annexe F")]
t7 = [(n + 1, nom, ext) for n, l in enumerate(L) for nom, ext in chercher_travail(l)]
if gp:
    t7 += [("grand public", nom, ext) for l in gp.split("\n") for nom, ext in chercher_travail(l)]
t7 += [("annexe F", "colonne « Version »", l) for n, l in enumerate(L) if section_de[n].startswith("Annexe F") and re.match(r"\| *Date *\| *Version *\|", l)]
print("3. Forme :", "aucune mention interdite" if not bad and not hors_f else (bad, hors_f))
print("4. Contrôle 7 (texte de travail, numéro de version) :", "aucune formule" if not t7 else t7[:20])
sys.exit(1 if err or bad or hors_f or t7 else 0)
