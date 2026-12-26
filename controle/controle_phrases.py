"""Contrôle des phrases rédigées du rapport (05/12/2026).

Le contrôle du rapport (controle_rapport_v2.py) compare les tableaux aux données. Il ne lit pas les phrases rédigées des fiches courtes
et des annexes A, que des outils de lot ou l'auteur écrivent à la main : plusieurs y sont restées périmées après une correction
(relevé du 05/12/2026, § 26 à 31). Ce contrôle les lit.

Règle : dans les fiches d'un candidat (fiche courte et annexe A), tout montant en Md€ écrit dans une phrase doit se retrouver
 - dans les données du candidat (jeu de données et grille : valeurs et textes), ou
 - dans un tableau de ses fiches (les tableaux sont contrôlés ou générés), ou
 - dans la situation de départ du jeu (pour les montants en Md€, ses seuls champs en milliards et ses textes, depuis R87 du 06/12/2026), ou
 - parmi trois sommes recalculées ici sur la grille (économies et recettes comptées, coûts comptés, montants des lignes sans paramètre), ou
 - dans la liste des montants admis (controle_phrases_admis.json : chiffres de sources, d'historique ou de fiches gelées, avec leur motif).
Second volet (R61) : dans le tableau des six cas-types de l'annexe D, l'effet de chaque candidat (minimum et maximum du jeu de données) doit figurer dans son passage.
Un montant introuvable arrête la chaîne : soit la phrase est périmée, soit le montant est à admettre avec son motif.
Troisième volet (06/12/2026) : dans les mêmes phrases, tout pourcentage (« 49,7 % ») et tout montant en euros (« 750 € », hors M€ et Md€) doit se
retrouver de la même façon (les parts et taux du jeu sont aussi lus multipliés par cent), ou dans les listes « pourcentages » et « euros » des montants
admis, avec leur motif.
Quatrième volet (R84, 06/12/2026) : les mentions d'historique (« jusqu'au …, … », « avant le …, … », « au lieu de … ») ne servent pas de
référence dans les données et ne sont pas lues dans les phrases : une valeur périmée qui ne survit que dans l'historique d'une ligne est vue.
Cinquième volet (R84) : un montant écrit juste après le nom d'une ligne du candidat doit être une valeur de cette ligne.
Limite : un montant périmé qui existe ailleurs dans les données courantes du même candidat, et qui ne suit pas le nom de sa ligne, n'est pas vu.
Ce contrôle ne remplace pas la relecture.

Usage : python3 -I controle_phrases.py <rapport.md> <jeu.json> [grille_finale.json] [grille_v612.json] [admis.json]
"""
import math, json, os, re, sys
from decimal import Decimal, ROUND_HALF_UP

ici = os.path.dirname(os.path.abspath(__file__))
rap, jeu_p = sys.argv[1], sys.argv[2]
gr_p = sys.argv[3] if len(sys.argv) > 3 else os.path.join(ici, "synthese", "grille_finale.json")
g612_p = sys.argv[4] if len(sys.argv) > 4 else os.path.join(ici, "synthese", "grille_v612.json")
adm_p = sys.argv[5] if len(sys.argv) > 5 else os.path.join(ici, "controle_phrases_admis.json")

propre = lambda s: s.replace(" ", " ").replace(" ", " ")
T = propre(open(rap, encoding="utf-8").read()).split("\n")
jeu = json.load(open(jeu_p, encoding="utf-8"))
gr = json.load(open(gr_p, encoding="utf-8"))["candidats"]
g612 = json.load(open(g612_p, encoding="utf-8"))
g612 = g612.get("candidats", g612)
admis = json.load(open(adm_p, encoding="utf-8"))

NUM = r"(?<![\d,])(?:\d{1,3}(?: \d{3})+|\d+)(?:,\d+)?(?![\d])"
# ce qui n'est pas un montant : dates, renvois de source, numéros, pages, années, heures, rangs, paragraphes, règles, lots, adresses
HORS = re.compile(r"\d{1,2}/\d{1,2}/\d{4}|\d{1,2}/\d{1,2}|\bS\d+\b|n° ?\d+|p\. ?\d+(?: (?:à|et) \d+)?|\b(?:19|20)\d{2}\b|\d+ h \d+|\d+(?:er|e|ème)\b|"
                  r"§ ?\d+(?:[.,]\d+)?|règles? \d+|\bR\d+\b|https?://\S+")


# mentions d'historique (« jusqu'au 06/12/2026, … », « avant le …, … », « … au lieu de 4,44 ») : du marqueur au point-virgule suivant (R84, 06/12/2026).
# Dans les données, elles ne servent pas de référence : une valeur périmée qui ne survit que là n'excuse plus une phrase (cas des crèches, R80).
# Dans les phrases, elles ne sont pas lues : citer l'ancienne valeur après un de ces marqueurs reste permis.
HIST = re.compile(r"(?i)\b(?:jusqu'au|jusqu’au|avant le|avant la|avant R\d+|au lieu de|auparavant)\b[^;|]*")


def sans_histoire(s):
    return HIST.sub(" ", s)


def nombres(s):
    return set(m.group(0).replace(" ", "") for m in re.finditer(NUM, HORS.sub(" ", sans_histoire(propre(s)))))


def formes(v):
    """Écritures possibles d'une valeur : 0 à 3 décimales, arrondi au plus proche et arrondi commercial (105,05 s'écrit 105,1 dans les fiches)."""
    out, a = set(), abs(v)
    for d in (0, 1, 2, 3):
        for s in (f"{a:.{d}f}", str(Decimal(str(a)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))):
            s = s.replace(".", ",")
            out.add(s)
            if "," in s:
                out.add(s.rstrip("0").rstrip(","))
    return out


def ramasse(o, S):
    if isinstance(o, dict):
        for v in o.values():
            ramasse(v, S)
    elif isinstance(o, list):
        for v in o:
            ramasse(v, S)
    elif isinstance(o, str):
        S |= nombres(o)
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        S |= formes(o)


def sommes(g):
    """Trois sommes que les fiches écrivent en toutes lettres, recalculées sur la grille."""
    S, K = set(), g.get("composantes", [])
    hors_fragiles = [k for k in K if not k.get("fragile") and k.get("retenu")]
    S |= formes(sum(k["retenu"] for k in hors_fragiles if k["retenu"] > 0))
    S |= formes(sum(k["retenu"] for k in hors_fragiles if k["retenu"] < 0))
    S |= formes(sum(k.get("montant_candidat") or 0 for k in K if k.get("categorie") == "non vérifiable floue"))
    return S


titres = [(k, l) for k, l in enumerate(T) if re.match(r"#{2,4} ", l)]
# Section « Quand un programme se contredit » (07/12/2026) : elle est générée depuis la table incoherences et cite les documents
# des candidats. Ses titres « ### <nom> » ne sont pas des fiches : ils sortent du contrôle des fiches, et chaque nombre de ses cas
# est cherché à la place dans les textes de la table incoherences (contrôle ajouté plus bas, bloquant).
_inc = [k for k, l in titres if l.startswith("## Quand un programme se contredit")]
INC = range(_inc[0], next((k for k, l in titres if k > _inc[0] and l.startswith("## ")), len(T))) if _inc else range(0)
titres_fiches = [(k, l) for k, l in titres if k not in INC]


def section(k0):
    niveau = len(T[k0]) - len(T[k0].lstrip("#"))
    for k, l in titres:
        if k > k0 and len(l) - len(l.lstrip("#")) <= niveau:
            return k0, k
    return k0, len(T)


def centieme(o, S):
    """Parts et taux du jeu (0,497) lus aussi en pourcentage (49,7)."""
    if isinstance(o, dict):
        for v in o.values():
            centieme(v, S)
    elif isinstance(o, list):
        for v in o:
            centieme(v, S)
    elif isinstance(o, float) and abs(o) <= 1.5:
        S |= formes(o * 100)
        if 0 <= o <= 1:   # taux de « Chiffres fiables ? », affiché à une décimale tronquée (règle d'affichage du 21/12/2026)
            S |= formes((int(round(o * 100000)) // 100) / 10)


PCT = re.compile(r"(%s) ?%%" % NUM)
EUR = re.compile(r"[+-]?(%s) €(?!/)" % NUM)
AUTRES = ("pourcentages", "euros")
socle_tout = set()
ramasse(jeu.get("situation_depart"), socle_tout)
# R87 (06/12/2026) : pour les montants en Md€, la situation de départ ne fournit que ses champs en milliards (clés en « mds ») et ses textes ;
# ses pourcentages (prélèvements obligatoires, 43,6 % du PIB) ne servent plus de référence à un montant en Md€ (une somme périmée de 43,6 Md€
# y trouvait sa référence par hasard). Les pourcentages et les euros gardent toute la situation de départ.
socle = set()


def _md(o, cle=""):
    if isinstance(o, dict):
        for k, v in o.items():
            _md(v, k if isinstance(k, str) and "mds" in k else cle)
    elif isinstance(o, list):
        for v in o:
            _md(v, cle)
    elif isinstance(o, str):
        socle.update(nombres(o))
    elif isinstance(o, (int, float)) and not isinstance(o, bool) and "mds" in cle:
        socle.update(formes(o))


_md(jeu.get("situation_depart") or {})
MONTANT = re.compile(r"((?:%s)(?: (?:à|et|ou) (?:%s))*) (?:Md€|milliards)" % (NUM, NUM))
ecarts, lus, vus_admis = [], 0, set()
ecarts_pe, lus_pe, vus_pe = [], 0, set()


def lectures_melenchon(g):
    """Quatre autres lectures de « Chiffres fiables ? » écrites dans la fiche de Jean-Luc Mélenchon (registre, A-2026-12-06-30, A-2026-12-06-31
    et A-2026-12-22-17) : recalculées sur la grille du jour, une seule ligne changeant à chaque fois. Rend {pourcentage tronqué : très enjolivés ?}."""
    v = g["il_dit_vrai"]
    li, e, m = {x["id"]: x for x in v["lignes"]}, v["ecarts_min"], v["montant_confronte"]
    renov, chauf, loc = li["M-renov"], li["M-chauffage"], li["M-location"]
    prive = 5.3                                             # isolation des logements privés, part de l'État (plan BTP, p. 16)
    repere = renov["montant"] + renov["ecart_min"]          # 700 000 rénovations moins celles de 2025, à l'aide moyenne de l'Anah
    repere_prive = repere * (550000 - 120306) / (700000 - 120306)
    q = {"550 000 logements privés": (e - renov["ecart_min"] + repere_prive - prive) / (m - renov["montant"] + prive),
         "chaudières non confrontées": (e - chauf["ecart_min"]) / (m - chauf["montant"]),
         "location, valeur unique": (e - loc["ecart_min"] + 0.35 * 1.4 / 1.02 - loc["montant"]) / m,
         "isolation seule": (e - renov["ecart_min"] + repere - prive) / (m - renov["montant"] + prive)}
    return {n: (f"{int(x * 1000) / 10:.1f}".replace(".", ","), x >= 0.5) for n, x in q.items()}


ecarts_lect = []
for c in jeu["candidats"]:
    nom, cid = c["nom"], c["id"]
    secs = [section(k) for k, l in titres_fiches if l.startswith("### " + nom) or l.startswith("#### " + nom) or l.startswith("### Annexe A · " + nom)]
    if not secs:
        continue
    ref = set(socle)
    ramasse(c, ref)
    # candidat retiré, fiche gelée : ses lignes ne sont plus que dans la grille du 16/11
    for g in (gr.get(cid), g612.get(cid) if not gr.get(cid, {}).get("composantes") else None):
        if g:
            ramasse(g, ref)
            ref |= sommes(g)
    phrases = []
    for a, b in secs:
        for k in range(a, b):
            if T[k].startswith("|"):
                ref |= nombres(T[k])
            else:
                phrases.append((k + 1, HORS.sub(" ", sans_histoire(T[k]))))
    ok = admis.get(cid, {})
    for k, l in phrases:
        for m in MONTANT.finditer(l):
            for x in re.findall(NUM, m.group(1)):
                x = x.replace(" ", "")
                lus += 1
                # un montant admis est compté vu avant d'être cherché dans les données : sinon, une valeur du jeu qui s'arrondit
                # au même entier (écart au milieu de 57,527 pour le 58 de l'Institut Montaigne, 06/12/2026) le ferait déclarer sans objet
                if x in ok:
                    vus_admis.add((cid, x))
                    continue
                if x in ref:
                    continue
                ecarts.append((nom, k, x, l[max(0, m.start() - 70):m.end() + 20].strip()))
    ref_p = set(ref) | socle_tout
    centieme(c, ref_p)
    for g in (gr.get(cid), g612.get(cid) if not gr.get(cid, {}).get("composantes") else None):
        if g:
            centieme(g, ref_p)
    if cid == "melenchon":
        lect = lectures_melenchon(gr[cid])
        ref_p |= {x for x, _ in lect.values()}
        corps = " ".join(l for _, l in phrases)
        bloc = re.search(r"Un choix ramènerait ses chiffres de « très enjolivés » à « enjolivés » : (.*?)\. Les autres lectures les laissent « très enjolivés » : (.*)", corps)
        for n, (x, tres) in lect.items():
            if gr[cid]["il_dit_vrai"]["taux"] < 0.5 or not bloc or f"({x} %)" not in bloc.group(2 if tres else 1):
                ecarts_lect.append((n, x, "très enjolivés" if tres else "enjolivés"))
    if cid == "lisnard":                                    # registre, A-2026-12-26-24 : les 30 Md€ des postes retirés en entier des organismes d'État
        v = gr[cid]["il_dit_vrai"]
        li = {x["id"]: x for x in v["lignes"]}
        x = (v["ecarts_min"] - li["L-fonct"]["montant"]) / (v["montant_confronte"] - li["L-fonct"]["montant"])
        n = f"{int(x * 1000) / 10:.1f}".replace(".", ",")
        ref_p.add(n)
        corps = " ".join(l for _, l in phrases)
        if f"elle serait de {n} % et ses chiffres seraient « {'enjolivés' if x < 0.5 else 'très enjolivés'} »" not in corps:
            ecarts_lect.append(("postes compris dans les organismes d'État", n, "enjolivés" if x < 0.5 else "très enjolivés"))
    # Axe « Et le déficit ? » (08/12/2026) : la part du chemin vers 3 % d'un solde publié de la grille (solde retenu, solde avec les mesures
    # fragiles, solde de chaque choix de calcul) est recalculée ici, avec la règle d'arrondi du registre (sans décimale, 99 au plus).
    _ref = json.load(open(gr_p, encoding="utf-8"))["meta"]["reference_md"]
    _g = gr.get(cid) or {}
    for _s in [_g.get("solde_2032"), _g.get("solde_avec_fragiles")] + [x for v in _g.get("variantes", []) for x in (v.get("solde"), v.get("solde_avec_fragiles"))]:
        if _s is not None and 0 < _s < _ref and math.floor(100 * _s / _ref + 0.5) >= 1:
            ref_p |= set(formes(float(min(math.floor(100 * _s / _ref + 0.5), 99))))
    for genre, motif, unite in (("pourcentages", PCT, "%"), ("euros", EUR, "€")):
        ok_pe = admis.get(genre, {}).get(cid, {})
        for k, l in phrases:
            for m in motif.finditer(l):
                x = m.group(1).replace(" ", "")
                lus_pe += 1
                if x in ok_pe:
                    vus_pe.add((genre, cid, x))
                    continue
                if x in ref_p:
                    continue
                ecarts_pe.append((nom, k, x, unite, l[max(0, m.start() - 70):m.end() + 20].strip()))
# ---------------------------------------------------------------- cinquième volet (R84) : montant écrit juste après le nom d'une ligne
# « 500 000 places d'accueil des jeunes enfants (-4,2 Md€ » : quand le texte qui précède un montant (depuis la dernière virgule, le dernier
# deux-points, la dernière parenthèse ouverte ou le dernier montant) nomme une seule ligne du candidat (deux mots d'au moins six lettres de son
# libellé), le montant doit être une valeur de cette ligne (retenu, bouts, milieu, montant du candidat) ou un nombre de son texte hors historique.
VIDES = {"ancien", "anciens", "autres", "contre", "depuis", "pendant", "chaque", "compte", "comptes", "compté", "comptée", "comptés", "millions",
         "milliards", "mesure", "mesures", "candidat", "programme", "document", "budget", "budgétaire", "public", "publics", "publique", "publiques",
         "national", "nationale", "annuel", "annuelle", "supplémentaire", "supplémentaires"}


def _norme(w):
    import unicodedata
    w = unicodedata.normalize("NFD", w.lower())
    return "".join(ch for ch in w if unicodedata.category(ch) != "Mn")


VIDES = {_norme(v) for v in VIDES}


def mots(s):
    return {_norme(w) for w in re.findall(r"[A-Za-zÀ-ÿ’']{6,}", s)} - VIDES


lus_l, ecarts_l = 0, []
for c in jeu["candidats"]:
    nom, cid = c["nom"], c["id"]
    g = gr.get(cid) or {}
    if not g.get("composantes"):
        continue
    comp = []
    for k in g["composantes"]:
        V = set()
        for f in ("retenu", "favorable", "defavorable", "milieu", "montant_candidat", "annonce_2032"):
            if isinstance(k.get(f), (int, float)) and not isinstance(k.get(f), bool):
                V |= formes(k[f])
        comp.append((k["id"], mots(k["libelle"]), V | nombres(k.get("traitement") or "") | nombres(k["libelle"])))
    ok = admis.get(cid, {})
    secs = [section(k) for k, l in titres_fiches if l.startswith("### " + nom) or l.startswith("#### " + nom) or l.startswith("### Annexe A · " + nom)]
    for a_, b_ in secs:
        for i in range(a_, b_):
            if T[i].startswith(("|", "#")):
                continue
            for cl in re.split(r" ; |\. ", HORS.sub(" ", sans_histoire(T[i]))):
                for m in MONTANT.finditer(cl):
                    pre = cl[:m.start()].rstrip(" (-+−")
                    cut = max([pre.rfind(s) + len(s) for s in (",", ";", ":", "(", "Md€", " et ", " dont ", " soit ") if pre.rfind(s) >= 0] or [0])
                    W = mots(pre[cut:][-90:])
                    lies = [(lid, V) for lid, kw, V in comp if len(kw) >= 2 and len(kw & W) >= 2]
                    if len(lies) != 1:
                        continue
                    for x in re.findall(NUM, m.group(1)):
                        x = x.replace(" ", "")
                        lus_l += 1
                        if x not in ok and x not in lies[0][1]:
                            ecarts_l.append((nom, i + 1, x, lies[0][0], cl[max(0, m.start() - 80):m.end() + 10].strip()))

inutiles = [(cid, x) for cid, d in admis.items() if cid not in AUTRES for x in d if (cid, x) not in vus_admis]
inutiles += [(f"{genre}, {cid}", x) for genre in AUTRES for cid, d in admis.get(genre, {}).items() for x in d if (genre, cid, x) not in vus_pe]

# ---------------------------------------------------------------- annexe D : effets sur les six cas-types, écrits en toutes lettres
# Chaque montant du jeu (minimum et maximum de l'effet d'un candidat sur un cas-type) doit figurer dans le passage que le tableau consacre à ce candidat.
court = {("Le Pen" if c["nom"].endswith("Le Pen") else "Villepin" if "Villepin" in c["nom"] else c["nom"].split()[-1]): c for c in jeu["candidats"]}


def euros(v):
    v = round(v)
    return "0" if v == 0 else ("+" if v > 0 else "-") + re.sub(r"\B(?=(\d{3})+(?!\d))", " ", str(abs(v)))


ecarts_d, lus_d = [], 0
i0 = next(k for k, l in enumerate(T) if l.startswith("| Cas-type et situation de référence"))
noms = "|".join(sorted(map(re.escape, court), key=len, reverse=True))
for rang, l in enumerate(T[i0 + 2:i0 + 8]):
    cas = f"C{rang + 1}"
    cellule = l.strip().strip("|").split(" | ")[1]
    coupes = [(m.start(), m.group(1)) for m in re.finditer(r"(?:^|; )(%s) : " % noms, cellule)]
    passage = {n: cellule[a:(coupes[i + 1][0] if i + 1 < len(coupes) else len(cellule))] for i, (a, n) in enumerate(coupes)}
    for n, c in court.items():
        x = [y for y in c.get("impact_cas_types", []) if y["cas_type"] == cas and y.get("min") is not None]
        if not x:
            continue
        for v in sorted({round(x[0]["min"]), round(x[0]["max"])}):
            lus_d += 1
            if n not in passage or not re.search(r"(?<![\d,+-])" + re.escape(euros(v)) + r"(?![\d,])", passage[n] if v else " " + passage[n]):
                ecarts_d.append((cas, n, euros(v)))
print(f"contrôle de l'annexe D (cas-types) : {lus_d} montants du jeu cherchés dans le tableau, {len(ecarts_d)} absent(s)")
for cas, n, v in ecarts_d:
    print(f"  ABSENT {cas}, {n} : {v} € (effet du jeu de données, introuvable dans le tableau de l'annexe D)")
print(f"contrôle des phrases rédigées : {lus} montants lus, {len(ecarts)} introuvable(s), {len(vus_admis)} admis avec motif")
for nom, k, x, ctx in ecarts:
    print(f"  INTROUVABLE {nom}, ligne {k} : {x} Md€ | … {ctx} …")
print(f"contrôle des pourcentages et des euros des phrases rédigées : {lus_pe} lus, {len(ecarts_pe)} introuvable(s), {len(vus_pe)} admis avec motif")
for nom, k, x, u, ctx in ecarts_pe:
    print(f"  INTROUVABLE {nom}, ligne {k} : {x} {u} | … {ctx} …")
print(f"contrôle des autres lectures de « Chiffres fiables ? » (Jean-Luc Mélenchon, David Lisnard) : 5 recalculées, {len(ecarts_lect)} en écart avec la phrase")
for n, x, mot in ecarts_lect:
    print(f"  LECTURE {n} : {x} %, « {mot} », absente ou mal rangée dans la fiche")
print(f"contrôle des montants écrits après le nom d'une ligne : {lus_l} lus, {len(ecarts_l)} incohérent(s)")
for nom, k, x, lid, ctx in ecarts_l:
    print(f"  INCOHÉRENT {nom}, ligne {k} : {x} Md€ n'est pas une valeur de la ligne {lid} | … {ctx} …")
for cid, x in inutiles:
    print(f"  ADMIS SANS OBJET {cid} : {x} (à retirer de controle_phrases_admis.json)")
import csv as _csv
_ti = " ".join(" ".join(v or "" for v in r.values()) for r in _csv.DictReader(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "donnees", "incoherences.csv"), encoding="utf-8")))
_socle_inc, ecarts_i, lus_i = nombres(_ti), [], 0
for k in INC:
    if T[k].lstrip().startswith("- "):
        for x in nombres(T[k]):
            lus_i += 1
            if x not in _socle_inc:
                ecarts_i.append((k + 1, x))
print(f"contrôle de la section des incohérences : {lus_i} nombres lus, {len(ecarts_i)} absent(s) de la table incoherences")
for k, x in ecarts_i:
    print(f"  ABSENT ligne {k} : {x}")
sys.exit(1 if ecarts or inutiles or ecarts_d or ecarts_pe or ecarts_l or ecarts_i or ecarts_lect else 0)
