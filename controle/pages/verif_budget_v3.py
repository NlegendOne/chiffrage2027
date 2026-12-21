# -*- coding: utf-8 -*-
"""Contrôle de la page « Le budget » de la refonte éditoriale (16/11/2026), adapté de verif_budget.py.
Tout est déplié (fiches, détails, « Voir plus ») avant lecture. Vérifie :
 - chaque montant [data-k] contre le jeu de données (recalcul et mise en forme indépendants) ;
 - chaque texte [data-t] identique au jeu de données ;
 - les dates [data-dt] : date de recherche en toutes lettres (nouvel attribut), dates de programme en chiffres ;
 - la phrase-réponse, la phrase « En une phrase » et la règle des trois repères, recalculées ici ;
 - la place de chaque programme dans les deux formes de la grille ; les décomptes des cartes et des filtres ;
 - aucun texte de travail, aucun numéro de version, aucun tiret long, pas d'appel réseau, pas de défilement horizontal ;
 - chaque nombre du texte fixe de la page : présent dans le jeu de données, ou listé pour relecture.
Usage : python3 verif_budget_v2.py <json> <page.html> <dossier_captures>"""
import json, math, re, sys, os
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from controle_textes_travail import chercher as chercher_travail  # contrôle 7 renforcé (27/11/2026)

data = json.load(open(sys.argv[1], encoding="utf-8"))
page_path, shots = os.path.abspath(sys.argv[2]), sys.argv[3]
os.makedirs(shots, exist_ok=True)
C = {c["id"]: c for c in data["candidats"]}
GMC = data["meta"]["grille"]["ca_tient"]
# Axe « Et le déficit ? » (08/12/2026) : les textes affichés [data-ax] sont relus contre le fichier des libellés ; le niveau de chaque
# programme est recalculé ici depuis le solde du jeu, sans lire ce fichier.
AXE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sorties", "axe_deficit.json"), encoding="utf-8"))
NIVEAUX = ["sous 3 %", "réduit", "inchangé", "creuse"]
MOTS_AXE = {"sous 3 %": "Ramène le déficit sous 3 %", "réduit": "Réduit le déficit", "inchangé": "Laisse le déficit inchangé", "creuse": "Creuse le déficit"}


def niveau(c):
    v = c["grille"]["ca_tient"]["solde_2032_md"]
    if math.floor(abs(v) * 10 + 0.5) / 10 == 0:
        return "inchangé"
    return "creuse" if v < 0 else ("sous 3 %" if v >= GMC["chemin_md"] else "réduit")
GRID = [c for c in C.values() if c["grille"].get("liste_a_part") is False]
APART = [c for c in C.values() if c["grille"].get("liste_a_part") is True]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
TRAVAIL = re.compile(r"\bR\d{1,2} ?\(|\bR\d{1,2} :|[Ll]a v\d|\bv\d\.\d|[Vv]ersion \d|A_REPRENDRE|étape \d|calcul de contrôle|\(fiche\)|selon la fiche|bout favorable|journal des modifications|Données version")


def get(o, path):
    for k in path.split("."):
        if o is None:
            return None
        o = o[int(k)] if isinstance(o, list) else o.get(k)
    return o


def fmt(v, dec, sign=False):
    p = 10 ** dec
    r = math.floor(abs(v) * p + 0.5) / p
    i, _, d = f"{r:.{dec}f}".partition(".")
    s = re.sub(r"\B(?=(\d{3})+(?!\d))", " ", i) + ("," + d if d else "")
    if r == 0:
        return s
    if v < 0:
        return "-" + s
    return ("+" if sign else "") + s


def tronq(v, dec=1):
    """Taux de « Chiffres fiables ? », en pour cent : décimale tronquée, jamais arrondie (règle d'affichage du 21/12/2026)."""
    return (int(round(v * 1000)) // 10 ** (3 - dec)) / 10 ** dec


def expected(k):
    p = k.split(":")
    if p[0] == "c":
        return get(C[p[1]], p[2])
    if p[0] == "g":
        return get(C[p[1]]["grille"], p[2])
    if p[0] == "gpc":
        return get(C[p[1]]["grille"], p[2]) * 100
    if p[0] == "lv":
        return C[p[1]]["lignes_verifiees"][int(p[2])][p[3]]
    if p[0] == "r":
        return get(data, p[1])
    if k == "need:full":
        return GMC["chemin_md"] / GMC["point_de_pib_md"]
    if p[0] == "cnt" and p[1] == "axe":
        return sum(1 for c in GRID if niveau(c) == p[2])
    if k == "cnt:annonce_a":
        return sum(1 for c in GRID if (c["grille"]["ca_tient"]["annonce"]["solde_md"] or -1e9) >= GMC["chemin_md"])
    if p[0] == "cnt":
        return {"total": len(GRID) + len(APART), "grille": len(GRID), "apart": len(APART),
                "conf": sum(c["grille"]["il_dit_vrai"]["lignes_confrontees"] for c in GRID),
                "frag": sum(len(c["grille"]["ca_tient"]["mesures_fragiles"]) for c in GRID)}[p[1]]
    raise KeyError(k)


def sp(s):
    """Espace insécable (normale ou fine) affichée = espace du jeu de données : typographie posée à l'affichage (16/11/2026)."""
    return s.replace("\u202f", " ").replace("\u00a0", " ")


def spr(o):
    return sp(o) if isinstance(o, str) else [spr(x) for x in o] if isinstance(o, (list, tuple)) else {k: spr(v) for k, v in o.items()} if isinstance(o, dict) else o


SANS_CODES = re.compile(r" ; R\d{1,3}(?:, R\d{1,3})*(?= ;|$)")   # codes de règles internes retirés à l'affichage (build_budget.py, relecture du 07/12/2026)


def expected_text(k):
    t = _expected_text(k)
    return SANS_CODES.sub("", t) if isinstance(t, str) else t


def _expected_text(k):
    p = k.split(":")
    if p[0] == "c":
        return get(C[p[1]], p[2])
    if p[0] == "g":
        return get(C[p[1]]["grille"], p[2])
    if p[0] == "lv":
        return C[p[1]]["lignes_verifiees"][int(p[2])][p[3]]
    if p[0] == "r":
        return get(data, p[1])
    raise KeyError(k)


def dfr(iso):
    m = re.match(r"^(\d{4})-(\d{2})(?:-(\d{2}))?$", iso)
    return f"{m[3]}/{m[2]}/{m[1]}" if m[3] else f"{m[2]}/{m[1]}"


def dlong(iso):
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", iso)
    j = int(m[3])
    return f"{'1er' if j == 1 else j} {MOIS[int(m[2]) - 1]} {m[1]}"


def reponse():
    n = {l: sum(1 for c in GRID if niveau(c) == l) for l in NIVEAUX}
    parts = []
    if n["réduit"]:
        parts.append(f"{n['réduit']} {'le réduisent' if n['réduit'] > 1 else 'le réduit'}")
    if n["inchangé"]:
        parts.append(f"{n['inchangé']} {'le laissent inchangé' if n['inchangé'] > 1 else 'le laisse inchangé'}")
    if n["creuse"]:
        parts.append(f"{n['creuse']} {'le creusent' if n['creuse'] > 1 else 'le creuse'}")
    na = sum(1 for c in GRID if (c["grille"]["ca_tient"]["annonce"]["solde_md"] or -1e9) >= GMC["chemin_md"])
    ann = (f"{na} {'programmes ramèneraient' if na > 1 else 'programme ramènerait'}" if na else "aucun programme ne ramènerait")
    tete = (f"{n['sous 3 %']} {'programmes le ramènent' if n['sous 3 %'] > 1 else 'programme le ramène'}" if n["sous 3 %"] else "aucun ne le ramène")
    return "Sur leurs propres chiffres, " + ann + " le déficit sous 3 % en 2032. Après vérification, " + tete + "." + (" " + ", ".join(parts) + "." if parts else "")


def phrase(c):
    g = c["grille"]
    if g["liste_a_part"]:
        return "Liste à part : " + (g.get("motif") or "") + "."
    ct, vr = g["ca_tient"], g["il_dit_vrai"]
    v = ct["solde_2032_md"]
    s = "Après vérification, le programme " + AXE["candidats"][c["id"]]["libelle_en_phrase"]
    return s + (" ; trop peu de chiffres pour être vérifiés." if vr["rien_a_verifier"] else f" ; {fmt(tronq(vr['taux'] * 100), 1)} % des montants vérifiés enjolivent le programme.") + "".join(" " + r["texte"] for r in AXE["candidats"][c["id"]]["reserves"])


def trois_reperes(c):
    L = [(i, m) for i, m in enumerate(c.get("lignes_verifiees") or []) if m.get("compte_pour_il_dit_vrai")]
    L.sort(key=lambda o: (-(o[1]["chiffre_candidat_md"] if o[1].get("chiffre_candidat_md") is not None else -math.inf), o[0]))
    return [i for i, _ in L[:3]], len(L)


# nombres présents dans le jeu de données (textes et valeurs), pour le contrôle du texte fixe
def jetons(s):
    return set(x.replace(" ", "").replace(" ", "").replace(" ", "") for x in re.findall(r"\d[\d   ]*(?:,\d+)?", s))


CONNUS = set()


def _collecte(o):
    if isinstance(o, dict):
        for v in o.values():
            _collecte(v)
    elif isinstance(o, list):
        for v in o:
            _collecte(v)
    elif isinstance(o, str):
        CONNUS.update(jetons(o))
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        for dec in (0, 1, 2, 3):
            CONNUS.add(fmt(o, dec).lstrip("-").replace(" ", ""))
        CONNUS.add(fmt(o * 100, 0).lstrip("-").replace(" ", "")); CONNUS.add(fmt(o * 100, 1).lstrip("-").replace(" ", ""))
        if 0 <= o <= 1:   # taux de « Chiffres fiables ? », affiché à une décimale tronquée
            CONNUS.add(fmt(tronq(o * 100), 1).replace(" ", ""))


_collecte(data)
errors, n_num, n_txt, n_regles, libres = [], 0, 0, 0, []
OUVRIR = """() => { document.querySelectorAll('details').forEach(d => d.open = true); }"""
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for (w, h, tag) in ((390, 844, "mobile"), (1280, 900, "ordinateur")):
        pg = br.new_page(viewport={"width": w, "height": h})
        # 16/11/2026 (soir) : tout texte lu dans la page est comparé espaces insécables ramenées à des espaces (voir sp)
        for _n in ("eval_on_selector_all", "eval_on_selector", "evaluate", "inner_text", "text_content"):
            setattr(pg, _n, (lambda _o: lambda *a_, **k_: spr(_o(*a_, **k_)))(getattr(pg, _n)))
        logs = []
        pg.on("console", lambda m: logs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: logs.append(str(e)))
        pg.on("request", lambda r: logs.append("APPEL RESEAU " + r.url) if not r.url.startswith(("file:", "data:", "blob:", "https://fonts.googleapis.com/css2?family=Archivo", "https://fonts.gstatic.com/")) else None)
        pg.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(status=200, content_type="text/css", body=""))  # polices inaccessibles d'ici : feuille vide, repli local
        pg.goto("file://" + page_path)
        pg.wait_for_timeout(300)
        pg.screenshot(path=f"{shots}/v2-budget-{tag}-haut.png")
        ow = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if ow > 0:
            errors.append(f"[{tag}] débordement horizontal de {ow} px (page fermée)")
        # état initial : fiches fermées, 10 cartes
        if pg.eval_on_selector_all("details.fiche[open]", "e => e.length") != 0:
            errors.append(f"[{tag}] des fiches sont ouvertes au chargement")
        if pg.eval_on_selector_all("#cards article", "e => e.length") != 10:
            errors.append(f"[{tag}] la liste ne commence pas à 10 cartes")
        if tag == "mobile":
            # la source s'ouvre en un geste et se referme
            fid = next(c["id"] for c in GRID if c["grille"].get("documents_lus"))
            pg.evaluate("id => { document.getElementById('g-' + id).open = true; }", fid)
            pg.click(f"#g-{fid} .f-prog .src[data-src]")
            if not pg.is_visible("#sheetBack") or "Ouvrir la source" not in pg.inner_text("#sheet"):
                errors.append("la source ne s'ouvre pas en un geste")
            pg.click("#sheetClose")
            # filtres
            total = sum(len(c["lignes_verifiees"]) for c in GRID + APART)
            # depuis la fenêtre de présentation du 07/12/2026 : lignes confrontées à un repère d'abord, les autres à un clic, leur nombre affiché
            conf = sum(1 for c in GRID + APART for m in c["lignes_verifiees"] if m.get("compte_pour_il_dit_vrai"))
            if not pg.inner_text("#cardCount").startswith(f"{conf} lignes confrontées à un repère, tous candidats confondus") or f"{total - conf} autres lignes masquées" not in pg.inner_text("#cardCount"):
                errors.append("décompte des cartes (lignes confrontées) : " + pg.inner_text("#cardCount"))
            pg.click("#cardTout")
            if not pg.inner_text("#cardCount").startswith(f"{total} lignes, tous candidats confondus"):
                errors.append("décompte des cartes : " + pg.inner_text("#cardCount"))
            pg.click("#cardTout")
            pg.click("#fVerd [data-v='à risque']")
            nb = sum(1 for c in GRID + APART for m in c["lignes_verifiees"] if m["categorie"] == "à risque")
            if not pg.inner_text("#cardCount").startswith(f"{nb} ligne"):
                errors.append(f"filtre verdict : {pg.inner_text('#cardCount')!r} / {nb}")
            pg.click("#fVerd [data-v='tous']")
            cid = next(c["id"] for c in GRID if len(c["lignes_verifiees"]) > 10)
            pg.select_option("#fCand", cid)
            nconf = sum(1 for m in C[cid]["lignes_verifiees"] if m.get("compte_pour_il_dit_vrai"))
            if not pg.inner_text("#cardCount").startswith(f"{nconf} ligne") or f"{len(C[cid]['lignes_verifiees']) - nconf} autre" not in pg.inner_text("#cardCount"):
                errors.append("filtre candidat : " + pg.inner_text("#cardCount"))
            pg.select_option("#fCand", "tous")
            # comparer
            a, b = GRID[0]["id"], APART[0]["id"]
            pg.select_option("#cmp1", a); pg.select_option("#cmp2", b)
            if pg.eval_on_selector_all("#cmpOut .cmp-row", "e => e.length") != 10:
                errors.append("comparaison : pas dix lignes")
        # tout déplier : toutes les lignes, pas seulement les lignes confrontées (les nombres de chaque carte restent contrôlés)
        if pg.evaluate("() => document.getElementById('cardTout').getAttribute('aria-pressed')") == "false":
            pg.evaluate("() => document.getElementById('cardTout').click()")
        for _ in range(40):
            if pg.evaluate("() => document.getElementById('cardMore').hidden"):
                break
            pg.evaluate("() => document.getElementById('cardMore').click()")
        pg.evaluate(OUVRIR)
        pg.wait_for_timeout(100)
        nb0 = pg.eval_on_selector_all("#cards article", "e => e.length")
        if nb0 != sum(len(c["lignes_verifiees"]) for c in GRID + APART):
            errors.append(f"[{tag}] cartes affichées : {nb0}")
        errors += [f"[{tag}] {l}" for l in logs]
        ow = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if ow > 0:
            errors.append(f"[{tag}] débordement horizontal de {ow} px (tout déplié)")
        if tag == "ordinateur":
            pg.close(); continue
        for k, txt, d, s, oppose, tronque in pg.eval_on_selector_all("[data-k]", "els => els.map(e => [e.dataset.k, e.textContent, +(e.dataset.d || 0), e.dataset.s === '1', e.dataset.oppose === '1', e.dataset.tronque === '1'])"):
            n_num += 1
            try:
                v = expected(k)
            except Exception as ex:
                errors.append(f"clé inconnue {k} ({ex})"); continue
            if tronque != k.endswith(":il_dit_vrai.taux"):
                errors.append(f"montant {k} : marque de troncature {'en trop' if tronque else 'absente'}")
            if tronque and v is not None:   # taux de « Chiffres fiables ? » : décimale tronquée
                v = tronq(v, d)
            if oppose and v is not None:   # poste de l'écart affiché par son effet sur le solde : signe opposé à celui du jeu
                v = -v
            if v is None or fmt(v, d, s) != txt.replace("\u202f", " ").replace("\u00a0", " "):
                errors.append(f"montant {k} : page {txt!r} / jeu {None if v is None else fmt(v, d, s)!r}")
        for k, txt in pg.eval_on_selector_all("[data-t]", "els => els.map(e => [e.dataset.t, e.textContent])"):
            n_txt += 1
            if sp(str(expected_text(k) or "")) != sp(txt):
                errors.append(f"texte {k} : {txt[:60]!r}")
        for k, txt in pg.eval_on_selector_all("[data-dt]", "els => els.map(e => [e.dataset.dt, e.textContent])"):
            v = expected_text(k)
            att = dlong(v) if k == "r:meta.date_recherche" else dfr(v)
            n_txt += 1
            if att != txt:
                errors.append(f"date {k} : {txt!r} / {att!r}")
        if not pg.inner_text("#metaLine").startswith("État au " + dlong(data["meta"]["date_recherche"])):
            errors.append("ligne d'état : " + pg.inner_text("#metaLine"))
        # règles d'affichage recalculées
        if pg.inner_text("#answer").strip() != reponse():
            errors.append(f"phrase-réponse : {pg.inner_text('#answer')!r} / {reponse()!r}")
        n_regles += 1
        for c in GRID + APART:
            sel = f"#g-{c['id']}"
            if pg.locator(sel).count() != 1:
                errors.append(f"fiche absente : {c['id']}"); continue
            ph = pg.eval_on_selector(sel + " .f-phrase", "e => e.textContent").replace("En une phrase. ", "", 1)
            if ph != phrase(c):
                errors.append(f"en une phrase {c['id']} : {ph!r} / {phrase(c)!r}")
            ids = pg.eval_on_selector_all(sel + " ul.reps > li > p.mes [data-t]", "els => els.map(e => +e.dataset.t.split(':')[2])")
            att, n = trois_reperes(c)
            if ids != att:
                errors.append(f"trois repères {c['id']} : {ids} / {att}")
            intro = "Ses trois montants confrontés les plus élevés :" if n >= 3 else "Ses deux seuls montants confrontés :" if n == 2 else "Son seul montant confronté :" if n == 1 else "Aucun montant confronté à un repère."
            if intro not in pg.inner_text(sel):
                errors.append(f"intitulé des repères {c['id']}")
            tr = c["grille"].get("transparence")
            if tr is None or f"Transparence : {tr['oui']} critère{'s' if tr['oui'] > 1 else ''} sur {tr['sur']}" not in pg.inner_text(sel):
                errors.append(f"transparence {c['id']}")
            n_regles += 3
        titres = pg.eval_on_selector_all("#gCards h4", "els => els.map(e => e.textContent)")
        if sum(1 for x in titres if x.startswith("Ce que dit le programme")) != len(GRID + APART) or any("Ce que dit le candidat" in x for x in titres):
            errors.append("intitulé « Ce que dit le programme » : " + str(sorted(set(titres))))
        # la grille, sous ses deux formes
        for c in GRID:
            g = c["grille"]; col = "trop peu de chiffres vérifiables" if g["il_dit_vrai"]["rien_a_verifier"] else {"A": "fiables", "B": "plutôt fiables", "C": "enjolivés", "D": "très enjolivés"}[g["il_dit_vrai"]["lettre"]]  # seconde échelle en mots depuis le 16/11/2026
            ok = pg.evaluate("""([id, r, titre, col]) => { const a = document.querySelector('#gMatrix a[href="#g-' + id + '"]'); if (!a) return false;
              const td = a.closest('td'), tr = td.parentElement; const i = Array.from(tr.children).indexOf(td);
              const head = document.querySelectorAll('#gMatrix thead th')[i].textContent.toLowerCase();
              const b = document.querySelector('#gRows a[href="#g-' + id + '"]'); if (!b) return false;
              const li = b.closest('li'), gv = b.closest('.ggroup').querySelector('.gv').textContent.toLowerCase();
              const net = x => x.replace(/[\u00a0\u202f]/g, ' ').trim();
              return tr.dataset.niv === r && net(tr.querySelector('th b').textContent) === titre && head.replace(/^chiffres/, '').startsWith(col.toLowerCase())
                && li.dataset.niv === r && net(li.querySelector('.gniv').textContent) === titre && gv.trim() === col.toLowerCase(); }""", [c["id"], niveau(c), MOTS_AXE[niveau(c)], col])
            if not ok:
                errors.append(f"grille : {c['id']} mal placé")
            n_regles += 1
        if pg.eval_on_selector_all("#gMatrix td a", "e => e.length") != len(GRID) or pg.eval_on_selector_all("#gRows a", "e => e.length") != len(GRID):
            errors.append("grille : nombre de noms")
        # axe « Et le déficit ? » : chaque texte [data-ax] est celui du fichier des libellés ; le niveau du fichier est celui recalculé ici ;
        # le montant de chaque programme figure dans les deux formes de la grille ; plus aucune lettre de l'axe à l'écran
        def lire_axe(cle):
            cid, champ = cle.split(":", 1)
            return get(AXE["candidats"][cid], champ)
        n_ax = 0
        for cle, txt in pg.eval_on_selector_all("[data-ax]", "els => els.map(e => [e.dataset.ax, e.textContent])"):
            n_ax += 1
            if txt.replace("\u00a0", " ").replace("\u202f", " ") != lire_axe(cle):
                errors.append(f"axe : texte affiché différent du fichier des libellés ({cle}) : {txt!r}")
        for c in GRID:
            a = AXE["candidats"][c["id"]]
            if a["niveau"] != niveau(c):
                errors.append(f"axe : niveau du fichier des libellés différent du solde du jeu ({c['id']})")
            for sel, nb in ((f'#gMatrix [data-ax="{c["id"]}:libelle_court"]', 1), (f'#gRows [data-ax="{c["id"]}:libelle_court"]', 1), (f'#g-{c["id"]} summary [data-ax="{c["id"]}:libelle"]', 1)):
                if pg.eval_on_selector_all(sel, "e => e.length") != nb:
                    errors.append(f"axe : {sel} absent ou en double")
        lignes_grille = pg.eval_on_selector_all("#gMatrix tbody tr", "els => els.map(e => e.dataset.niv)")
        voulues = [x for x in NIVEAUX if x != "inchangé" or any(niveau(c) == "inchangé" for c in GRID)]
        if lignes_grille != voulues or pg.eval_on_selector_all("#gRows > li", "els => els.map(e => e.dataset.niv)") != voulues:
            errors.append(f"axe : lignes de la grille {lignes_grille}, attendues {voulues}")
        if pg.inner_text("#gSens").replace("\u00a0", " ").replace("\u202f", " ").strip() != AXE["meta"]["phrase_de_sens"]:
            errors.append("axe : phrase de sens absente ou modifiée sous la grille")
        if pg.eval_on_selector_all(".lt", "els => els.filter(e => /^[A-D]$/.test(e.textContent.trim())).length"):
            errors.append("axe : une lettre A à D est encore affichée")
        n_regles += n_ax
        body = pg.evaluate("() => document.body.innerText")
        if "Ça tient" in body.replace("\u00a0", " "):
            errors.append("axe : l'ancien nom « Ça tient ? » est encore affiché")
        for bad in ("—", "–", "sondage", "Sondage", "évaluation indépendante", "undefined", "NaN", "classement", "note sur 100", "__URL"):
            if bad in body:
                errors.append(f"mention interdite trouvée : {bad!r}")
        if re.search(r"\bnull\b", body):
            errors.append("mention interdite trouvée : null")
        m = TRAVAIL.search(body)
        if m:
            errors.append(f"texte de travail à l'écran : {body[max(0, m.start() - 60):m.end() + 60]!r}")
        for nom, ext in chercher_travail(re.sub(r"\s+", " ", body)):
            errors.append(f"contrôle 7, {nom} : {ext!r}")
        if re.search(r"(?<!§ )(?<![\w/.,])-?\d+\.\d+(?![\w/.]|\d)", body.replace("mesure 14.01", "")):
            mm = re.search(r"(?<!§ )(?<![\w/.,])-?\d+\.\d+(?![\w/.]|\d)", body.replace("mesure 14.01", ""))
            errors.append(f"décimale à point à l'écran : {body[max(0, mm.start() - 60):mm.end() + 40]!r}")
        # nombres du texte fixe (hors éléments tracés) : présents dans le jeu, sinon listés
        fixe = pg.evaluate("""() => { const b = document.body.cloneNode(true);
          b.querySelectorAll('[data-k],[data-t],[data-dt],[data-ax],.axis,template,script,style,#srcList,select').forEach(e => e.remove());
          return b.textContent; }""")
        for j in sorted(jetons(fixe), key=lambda x: (len(x), x)):
            if j not in CONNUS:
                libres.append(j)
        for sid in ("grille", "fiches", "vrai"):
            pg.evaluate("() => document.querySelectorAll('details').forEach(d => d.open = false)")
        pg.evaluate("() => { window.scrollTo(0, 0); }")
        pg.close()
    br.close()

print(f"{n_num} montants, {n_txt} textes et dates, {n_regles} règles d'affichage contrôlés contre le jeu de données")
print("nombres du texte fixe absents du jeu de données (à relire) :", libres)
print("ERREURS :" if errors else "aucune erreur", *errors[:40], sep="\n  ")
sys.exit(1 if errors else 0)
