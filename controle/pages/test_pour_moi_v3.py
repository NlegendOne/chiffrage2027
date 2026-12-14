"""Tests de la page « Et pour moi ? » de la refonte éditoriale (16/11/2026), adaptés de test_pour_moi.py : chaque raccourci,
chaque curseur et chaque choix, en largeur mobile et ordinateur ; les montants affichés sont comparés au moteur Python.
Adaptations : choix d'entrée « Un profil type » ou « Ma situation », raccourcis repliés, date en toutes lettres (<time data-dt>),
niveaux de confiance et hypothèses des profils comparés au jeu de données, décompte des programmes, aucun texte de travail."""
import json, os, sys, math, re
import os as _os; _DEPOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))); sys.path.insert(0, _os.path.join(_DEPOT, "simulateur")); sys.path.insert(0, _os.path.join(_DEPOT, "controle"))
import moteur as M
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from controle_textes_travail import chercher as chercher_travail  # contrôle 7 renforcé (27/11/2026)
page_path = os.path.abspath(sys.argv[1]); shots = sys.argv[2]; os.makedirs(shots, exist_ok=True)
D = json.load(open(sys.argv[3] if len(sys.argv) > 3 else _os.path.join(_DEPOT, "sorties", "presidentielle2027_simulateur.json")))
errs, n_ok = [], 0
CM = {c["id"]: c for c in D["candidats"]}
norm = lambda t: t.replace("\u00a0", " ").replace("\u202f", " ")
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
TRAVAIL = re.compile(r"\bR\d{1,2} ?\(|\bR\d{1,2} :|[Ll]a v\d|\bv\d\.\d|[Vv]ersion \d|A_REPRENDRE|étape \d|calcul de contrôle|\(fiche\)|selon la fiche|bout favorable|journal des modifications")
POINT = re.compile(r"(?<!§ )(?<![\w/.,])-?\d+\.\d+(?![\w/.]|\d)")
rnd = lambda v: int(math.floor(v + 0.5)) if v >= 0 else -int(math.floor(-v + 0.5))
# règle du 16/11/2026 (soir) : dizaine du montant arrondi à l'euro, symétrique
d10 = lambda v: (-1 if v < 0 else 1) * int(math.floor(abs(rnd(v)) / 10 + 0.5))
def state(pg): return pg.evaluate("() => { const r = {}; document.querySelectorAll('#res article[data-cid]').forEach(a => { r[a.dataset.cid] = Array.from(a.querySelectorAll('.gain [data-g]')).map(x => +x.dataset.g); }); return r; }")
def form(pg):
    return pg.evaluate("""() => { const q = s => document.querySelector(s); const pr = k => { const b = document.querySelector('[data-k="'+k+'"][aria-pressed="true"]'); return b ? b.dataset.v : null; };
      return {situation: pr('situation'), couple: pr('couple') === 'true', enfants: +(pr('enfants') || 0), moins3: !!(q('#moins3') && q('#moins3').checked),
      revenu1: +q('#r1N').value, revenu2: (q('#cjr') && q('#cjr').checked && q('#r2N')) ? +q('#r2N').value : 0, age65: pr('age65') === 'true', carburant: pr('carburant'), litres: +q('#litN').value, facture: +q('#facN').value,
      moins30_1: !!(q('#y1') && q('#y1').checked), moins30_2: !!(q('#y2') && q('#y2').checked)}; }""")
def check(pg, tag):
    global n_ok
    f = form(pg); shown = state(pg)
    if not shown: errs.append((tag, "aucun résultat")); return
    R = M.simulate(dict(f))
    for cid, vals in shown.items():
        if not vals: continue
        exp = R["candidats"][cid]
        e = [rnd(exp["min"])] if d10(exp["min"]) == d10(exp["max"]) else [rnd(exp["min"]), rnd(exp["max"])]
        if any(abs(a - b) > 1 for a, b in zip(vals, e)) or len(vals) != len(e):
            errs.append((tag, cid, vals, e, f))
        else: n_ok += 1
def set_slider(pg, sid, v):
    pg.evaluate("([id, v]) => { const a = document.getElementById(id); a.value = v; a.dispatchEvent(new Event('input', {bubbles: true})); }", [sid, v])
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for (w, h, tag) in ((360, 780, "mobile"), (1280, 900, "ordinateur")):
        pg = br.new_page(viewport={"width": w, "height": h}); logs = []
        pg.on("pageerror", lambda e: logs.append(str(e))); pg.on("console", lambda m: logs.append(m.text) if m.type == "error" else None)
        pg.on("request", lambda r: logs.append("APPEL RESEAU " + r.url) if not r.url.startswith(("file:", "data:", "blob:", "https://fonts.googleapis.com/css2?family=Archivo", "https://fonts.gstatic.com/")) else None)
        pg.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(status=200, content_type="text/css", body=""))  # polices inaccessibles d'ici : feuille vide, repli local
        pg.goto("file://" + page_path); pg.wait_for_timeout(200)
        if pg.is_visible("#situation") or not pg.is_visible("#profils"): errs.append((tag, "le panneau d'entrée n'est pas « Un profil type »"))
        pg.screenshot(path=f"{shots}/v2-pm-{tag}-haut.png")
        ow = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if ow > 0: errs.append((tag, "débordement à l'ouverture", ow))
        # en-tête : date en toutes lettres, décompte des programmes sans la personnalité non candidate
        dt = pg.evaluate("() => { const t = document.querySelector('#metaLine time[data-dt]'); return [t.dataset.dt, t.textContent, t.getAttribute('datetime')]; }")
        y, mo, j = D["meta"]["date_recherche"].split("-"); longue = f"{'1er' if int(j) == 1 else int(j)} {MOIS[int(mo) - 1]} {y}"
        if dt != [D["meta"]["date_recherche"], longue, D["meta"]["date_recherche"]]: errs.append((tag, "date d'état", dt, longue))
        else: n_ok += 1
        mes = json.loads(pg.evaluate("() => document.getElementById('mesures').textContent"))
        ncand = sum(1 for c in D["candidats"] if c["grille"].get("liste_a_part") is not None)
        att = f"{len(mes)} programmes sur {ncand} contiennent au moins une mesure chiffrable pour un ménage"
        if not pg.evaluate("() => document.getElementById('incompletTxt').textContent").startswith(att) or any(c["grille"].get("liste_a_part") is None for c in D["candidats"] if c["id"] in mes): errs.append((tag, "décompte des programmes", att))
        else: n_ok += 1
        # profils types : montants, niveaux de confiance, hypothèses et source de chaque ligne, contre le jeu de données
        for cas in ("C1", "C2", "C3", "C4", "C5"):
            pg.click(f"#synTabs [data-syn='{cas}']")
            rows = pg.evaluate("() => Array.from(document.querySelectorAll('#synChart article[data-cid]')).map(a => [a.dataset.cid, a.querySelector('.lvl').textContent, a.querySelector('.cr-detail').textContent])")
            for cid, lvl, det in rows:
                e = next(x for x in CM[cid]["impact_cas_types"] if x["cas_type"] == cas)
                e = dict(e, hypotheses=norm(e["hypotheses"]), niveau_confiance_detail=norm(e["niveau_confiance_detail"] or "")); det = norm(det)
                if lvl.lower() != e["niveau_confiance"]: errs.append((tag, "niveau de confiance", cas, cid, lvl, e["niveau_confiance"]))
                elif (e["niveau_confiance_detail"] or "") not in det or e["hypotheses"] not in det: errs.append((tag, "hypothèses du profil", cas, cid))
                else: n_ok += 1
        pg.click("#synTabs [data-syn='C1']")
        pg.click("#entree [data-mode='situation']")
        if not pg.is_visible("#situation") or pg.is_visible("#profils"): errs.append((tag, "bascule vers « Ma situation »"))
        pg.evaluate("() => { document.querySelector('details.presets').open = true; }")
        check(pg, tag + " ouverture")
        for cas in ("C1", "C2", "C3", "C4", "C5"):
            pg.click(f"#cases [data-cas='{cas}']"); check(pg, f"{tag} {cas}")
        if pg.locator("[data-syn='C6'], [data-cas='C6']").count(): errs.append((tag, "le profil de transmission est encore parmi les profils types"))
        tg = pg.evaluate("() => { const r = {}; document.querySelectorAll('#resT article[data-cid]').forEach(a => r[a.dataset.cid] = Array.from(a.querySelectorAll('[data-tg]')).map(x => +x.dataset.tg)); r.base = +document.querySelector('[data-tb]').textContent.replace(/\\s|\\u202f/g, ''); return r; }")
        T = M.transmission(2e6, 2)
        for cid, exp in (("zemmour", [T["zemmour"]]), ("lisnard", [T["zemmour"]]), ("philippe", [T["philippe"]]), ("retailleau", [T["retailleau_min"], T["retailleau_max"]]), ("villepin", [T["villepin"]] if T["villepin"] is not None else None)):
            if [rnd(x) for x in exp] != tg[cid]: errs.append((tag, "C6", cid, tg[cid], exp))
            else: n_ok += 1
        if abs(tg["base"] - T["base_droits"]) > 1: errs.append((tag, "C6 base", tg["base"]))
        # curseurs et choix
        pg.click("#cases [data-cas='C2']")
        for v in (1478, 1650, 2500, 3168, 4500, 6000): set_slider(pg, "r1", v); check(pg, f"{tag} r1={v}")
        for v in (1478, 2000, 6000): set_slider(pg, "r2", v); check(pg, f"{tag} r2={v}")
        for v in (0, 600, 3000): set_slider(pg, "lit", v); check(pg, f"{tag} litres={v}")
        for v in (0, 900, 5000): set_slider(pg, "fac", v); check(pg, f"{tag} facture={v}")
        for k in ("0", "1", "3", "2"): pg.click(f"[data-k='enfants'][data-v='{k}']"); check(pg, f"{tag} enfants={k}")
        pg.check("#moins3"); check(pg, f"{tag} moins3")
        if pg.get_attribute("#enDet", "open") is None: pg.click("#enDet > summary")
        pg.click("[data-k='carburant'][data-v='sp95e10']"); check(pg, f"{tag} sp95")
        if pg.get_attribute("#enDet", "open") is None: errs.append((tag, "bloc énergie refermé après un choix"))
        pg.check("#y1"); check(pg, f"{tag} moins de 30 ans")
        pg.check("#y2"); check(pg, f"{tag} deux moins de 30 ans")
        for v in (2500, 6000): set_slider(pg, "r1", v); check(pg, f"{tag} moins de 30 ans r1={v}")
        pg.uncheck("#cjr"); check(pg, f"{tag} conjoint sans revenu"); pg.check("#cjr")
        for s in ("salarie_cadre", "retraite", "independant", "salarie_non_cadre"):
            pg.click(f"[data-k='situation'][data-v='{s}']"); check(pg, f"{tag} {s}")
            if s == "retraite":
                pg.click("[data-k='age65'][data-v='false']"); check(pg, f"{tag} retraité moins de 65 ans")
                for v in (800, 1300, 2400, 4000): set_slider(pg, "r1", v); check(pg, f"{tag} pension={v}")
            if s == "independant":
                for v in (15000, 26000, 75000, 85000, 100000, 150000): set_slider(pg, "r1", v); check(pg, f"{tag} indep={v}")
            if s == "retraite" and pg.locator("#y1").count(): errs.append((tag, "case moins de 30 ans affichée pour un retraité"))
        pg.click("[data-k='couple'][data-v='false']"); check(pg, f"{tag} seul")
        # synthèse : chaque profil, comparé aux cas-types du JSON
        pg.click("#entree [data-mode='profil']")
        for cas in ("C1", "C2", "C3", "C4", "C5"):
            pg.click(f"#synTabs [data-syn='{cas}']")
            shown = pg.evaluate("() => { const r = {}; document.querySelectorAll('#synChart article[data-cid]').forEach(a => r[a.dataset.cid] = Array.from(a.querySelectorAll('[data-sg]')).map(x => +x.dataset.sg)); return r; }")
            for cand in D["candidats"]:
                if cand["grille"].get("retire"):  # candidat retiré : données gardées, hors des pages (décision du 23/11/2026, 23 h 32)
                    if cand["id"] in shown: errs.append((tag, "synthèse", cas, cand["id"], "candidat retiré affiché"))
                    continue
                e = next((x for x in cand["impact_cas_types"] if x["cas_type"] == cas), None)
                ok_e = e and e["min"] is not None and e["max"] is not None and (abs(e["min"]) >= 5 or abs(e["max"]) >= 5)
                if not ok_e:
                    if cand["id"] in shown: errs.append((tag, "synthèse", cas, cand["id"], "affiché sans valeur"))
                    continue
                exp = [rnd(e["min"])] if d10(e["min"]) == d10(e["max"]) else [rnd(e["min"]), rnd(e["max"])]
                if shown.get(cand["id"]) != exp: errs.append((tag, "synthèse", cas, cand["id"], shown.get(cand["id"]), exp))
                else: n_ok += 1
        pg.click("#synTabs [data-syn='C3']"); pg.click("#synOpen"); pg.wait_for_timeout(100)
        if form(pg)["situation"] != "salarie_cadre" or not pg.is_visible("#situation"): errs.append((tag, "synthèse vers simulateur"))
        else: n_ok += 1
        check(pg, f"{tag} synthèse C3 ouverte")
        # cascade
        pg.click("#cases [data-cas='C1']"); pg.click("[data-row='melenchon']"); pg.click("[data-casc='melenchon|smic']")
        net = pg.evaluate("() => +document.querySelector('[data-casc=\"melenchon|smic\"]').parentElement.querySelector('[data-net]').dataset.net")
        c = M.cascade(dict(form(pg)), "melenchon", "smic")
        if abs(net - c["net"]) > 1: errs.append((tag, "cascade", net, c))
        else: n_ok += 1
        # transmission : curseur et nombre d'enfants
        for i in (0, 20, 50, 76):
            set_slider(pg, "tp", i)
        pg.click("[data-k='tn'][data-v='4']")
        # aide au logement
        pg.check("#aideLog")
        if pg.eval_on_selector_all("#res article", "e => e.length") != 0 or "Résultat non calculé" not in pg.inner_text("#avertLog"): errs.append((tag, "aide au logement"))
        else: n_ok += 1
        pg.uncheck("#aideLog")
        # cascade de la part fiscale pleine (C2) et de l'exonération des moins de 30 ans
        pg.click("#cases [data-cas='C2']")
        if pg.locator("[data-casc='le-pen|part_entiere']").count():
            if pg.get_attribute("[data-row='le-pen']", "aria-expanded") != "true": pg.click("[data-row='le-pen']")
            pg.click("[data-casc='le-pen|part_entiere']")
            net = pg.evaluate("() => +document.querySelector('[data-casc=\"le-pen|part_entiere\"]').parentElement.querySelector('[data-net]').dataset.net")
            c = M.cascade(dict(form(pg)), "le-pen", "part_entiere")
            if abs(net - c["net"]) > 1: errs.append((tag, "cascade part pleine", net, c))
            else: n_ok += 1
        else: errs.append((tag, "pas de cascade pour la part pleine"))
        # partage : le lien se relit
        url = pg.input_value("#shareUrl"); h_ = url.split("#")[1]
        pg2 = br.new_page(viewport={"width": w, "height": h}); pg2.goto("file://" + page_path + "#" + h_); pg2.wait_for_timeout(150)
        if pg2.input_value("#shareUrl").split("#")[1] != h_: errs.append((tag, "lien de partage", h_))
        else: n_ok += 1
        pg2.close()
        # tout le texte de la page, replis et six profils compris
        body = ""
        pg.click("#entree [data-mode='profil']")
        for cas in ("C1", "C2", "C3", "C4", "C5"):
            pg.click(f"#synTabs [data-syn='{cas}']"); body += pg.evaluate("() => { const b = document.body.cloneNode(true); b.querySelectorAll('script,style,template').forEach(e => e.remove()); return b.textContent; }") + "\n"
        pg.click("#entree [data-mode='situation']")
        for bad in ("—", "–", "sondage", "Sondage", "évaluation indépendante", "undefined", "NaN", "__URL", "Données version", "sur 16"):
            if bad in body: errs.append((tag, "mention interdite", bad))
        for nom, ext in chercher_travail(re.sub(r"\s+", " ", body)):
            errs.append((tag, "contrôle 7, " + nom, ext))
        m = TRAVAIL.search(body) or POINT.search(body.replace("mesure 14.01", ""))
        if m: errs.append((tag, "texte de travail ou décimale à point", m.group(0), body[max(0, m.start() - 50):m.end() + 50]))
        ow = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if ow > 0: errs.append((tag, "débordement", ow))
        errs += [(tag, l) for l in logs]
        pg.click("#cases [data-cas='C2']")
        pg.locator("#situation").screenshot(path=f"{shots}/v2-pm-{tag}-situation.png")
        pg.close()
    br.close()
print(f"{n_ok} contrôles conformes ; {len(errs)} erreurs")

for e in errs[:20]: print("  ", e)
sys.exit(1 if errs else 0)
