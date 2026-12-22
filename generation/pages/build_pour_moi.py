# -*- coding: utf-8 -*-
"""Génère la page autonome « Et pour moi ? » (simulateur). Usage :
python3 build_pour_moi.py <json> <config_pages.json> <sortie.html>
Le moteur de calcul (simulateur/moteur.js, validé contre moteur.py et un second calculateur) est intégré tel quel."""
import json, sys, datetime, re
import style_commun

MESURES = {  # libellé, niveau (P publiés, L lecture, I illustration), sources
    "melenchon": {"smic": ("SMIC à 1 700 € net", "P", ["S83"]), "af10": ("Allocations familiales + 10 %", "P", ["S83"]),
                  "carburant": ("Carburant bloqué à 1,70 € le litre : écart avec le prix moyen de 2026, blocage supposé appliqué toute l'année", "P", ["S83", "S366"]),
                  "cantine": ("Cantine scolaire gratuite (144 repas à 3,80 € par enfant de 3 ans et plus)", "P", ["S83", "S159"]),
                  "pensions10": ("Pensions + 10 % (lecture littérale du document)", "L", ["S83", "S166"])},
    "ruffin": {"smic": ("SMIC à 1 600 € (net, lecture de l'auteur : le site ne précise pas)", "L", ["https://nouspresident.fr/plan-de-redressement/", "https://nouspresident.fr/statut-travailleurs-essentiels/"])},
    "glucksmann": {"smic": ("SMIC porté à 2 040,65 € brut et baisse de la CSG sur les salaires jusqu'à 4 000 € net par mois (simulateur du candidat) ; au-delà de 4 000 € net, aucune baisse (barème non publié, lecture de l'auteur)", "P", ["https://monsalaire.glucks2027.fr/"])},   # R30 (28/11/2026)
    "zemmour": {"csg": ("Suppression de la CSG sur les revenus d'activité", "P", ["https://www.ericzemmour.fr/priorites", "S88"]),
                "carburants": ("40 centimes de taxes en moins par litre de carburant", "P", ["https://www.ericzemmour.fr/priorites"])},
    "le-pen": {"tva_carburants": ("TVA à 5,5 % sur les carburants", "P", ["S331", "S157"]),
               "tva_elec_gaz": ("TVA à 5,5 % sur l'électricité et le gaz (bois et fioul, aussi visés, non chiffrés)", "P", ["S331", "S157"]),
               "part_entiere": ("Part fiscale pleine dès le deuxième enfant", "P", ["S183"]),
               "ir_moins30": ("Exonération d'impôt sur le revenu jusqu'à 30 ans, « jusqu'à quatre fois le Smic » (plafond brut ou net non précisé)", "L", ["S183"])},
    "attal": {"droit_au_brut": ("Droit au brut : CSG sur les salaires supprimée jusqu'à 3 000 € bruts par mois, « jusqu'à 270 € » (brochure du 02/12/2026) ; autre lecture : seulement sous 3 000 € bruts", "L", ["https://doc.parti.re/2026/Un%20temps%20d'avance.pdf"]),
              "pa": ("Année blanche 2028 : prime d'activité gelée (inflation de 1,8 %)", "P", ["S50"]),
              "af": ("Année blanche 2028 : allocations familiales gelées", "P", ["S50"]),
              "pensions": ("Année blanche 2028 : pensions gelées, sauf petites retraites (seuil non précisé)", "L", ["S50"])},
    "retailleau": {"revenu_familial": ("Revenu familial de 240 € par mois et par enfant, à la place des allocations familiales et du quotient familial", "P", ["https://www.avecretailleau.fr/api/media/file/LR_Famille.pdf"]),
                   "cotisations": ("Baisse des cotisations salariales : environ 500 € par an au salaire médian, appliquée en proportion du net", "L", ["https://www.avecretailleau.fr/api/media/file/Livret_Travail.pdf", "https://www.insee.fr/fr/statistiques/fichier/9087193/ip2132.pdf"]),
                   "ria": ("Revenu d'incitation à l'activité à la place de la prime d'activité : 550 € par mois moins 30 % du salaire, nul au-delà de 1 833 € ; autre lecture : 300 € en plus pour un conjoint sans revenu d'activité", "L", ["https://www.avecretailleau.fr/api/media/file/Livret_Travail.pdf"])},
    "philippe": {"ir_jeunes_parents": ("Réduction d'impôt « d'environ 3 000 € » pendant les trois premières années de l'enfant, exonération si l'impôt est inférieur (2 500 à 3 000 €)", "L", ["S87", "S190", "S191"])},
    "lisnard": {"salaire": ("Hausse du salaire net de 10 % (250 € sur 2 500 €) à 16 % (« près de 400 euros »), par baisse des cotisations, appliquée en proportion du net", "L", ["S84"]),
                "accise_elec": ("Part de l'État dans l'accise sur l'électricité supprimée, le même montant pour tous les foyers : calcul de l'auteur pour une consommation moyenne, ou 300 € par an, chiffre du candidat", "L", ["S518", "S548", "S549", "S356"])},  # v6.9 : un seul salaire de référence publié, lecture (methode.md § 5), comme Attal et Retailleau
    "villepin": {"salaire": ("Bascule des cotisations vers la CSG : plus de 100 € au SMIC, 200 € sur le salaire net moyen, à terme (dix ans)", "L", ["https://lafrancehumaniste.fr/programme/reussir-a-nouveau/"])},
    "tondelier": {"smic": ("SMIC à 2 000 € brut (programme, p. 55)", "P", ["https://lesecologistes.fr/document/3N4JsAEmq6vsx42IITGNZa/vdef-programme-1.pdf"]),
                  "abattement_pensions": ("Suppression de l'abattement de 10 % sur les pensions (programme, p. 66 à 68) ; au bord d'un plafond de CSG, quand aucun taux n'est stable, l'effet est donné aux deux taux", "P", ["https://lesecologistes.fr/document/3N4JsAEmq6vsx42IITGNZa/vdef-programme-1.pdf"])},   # R30 : Votons remplacé par le PDF public
    "dupont-aignan": {"smic": ("SMIC à 1 600 € net par une baisse des cotisations salariales, brut inchangé ; au-dessus de 1 600 € net, baisse dégressive non publiée, non chiffrée", "P", ["S466"]),
                      "carburants": ("Carburants : TVA supprimée sur l'accise seule (calcul de l'auteur), ou 40 centimes de moins par litre, objectif du candidat, non vérifié", "L", ["S466"]),
                      "energie": ("Gaz 20 % moins cher (minimum : toute la facture en gaz) et électricité à moitié prix (maximum : tout électrique), chiffres du candidat, non vérifiés", "L", ["S466", "S157"]),
                      "qf_af": ("Quotient familial « au niveau de 2012 » (plafond de 2 336 € par demi-part) ou à 3 000 € par demi-part (page « Famille »), et allocations familiales sans condition de ressources", "L", ["S466", "S471", "S491"])},
    # roussel : entré dans la grille le 19/12/2026 ; mesures du registre A-2026-12-21-07 à 10
    "roussel": {"smic": ("SMIC à 2 200 € brut par mois", "P", ["S559"]),
                "energie": ("TVA sur le gaz et l'électricité ramenée de 20 % à 5,5 % (calcul de l'auteur), ou baisse de 30 % des prix du gaz et de l'électricité, objectif du candidat", "L", ["S563", "S559", "S157"]),
                "carburant": ("Carburant plafonné à 1,60 € le litre : écart avec le prix moyen de 2026, plafond supposé appliqué toute l'année", "P", ["S559", "S366"])},
    "polony": {"salaire": ("Salaire net + 250 € par mois jusqu'à 4 500 € brut, à brut inchangé, par une bascule de cotisations vers une CSG à assiette élargie (hausse de CSG non publiée, non chiffrée)", "P", ["S508"])},  # A-2026-12-17-21
}
BAREMES_SRC = ["S172", "S150", "S153", "S154", "S152", "S160", "S161", "S157"]


def build(json_path, cfg_path, out_path):
    data = json.load(open(json_path, encoding="utf-8"))
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    cfg["date_generation"] = data["meta"]["date_mise_a_jour"]   # date des données, jamais celle de l'horloge : un rejeu redonne les mêmes fichiers
    import os
    moteur = open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "simulateur", "moteur.js"), encoding="utf-8").read()
    ids = {x["id"]: x for x in data["sources"]}
    u2id = {x["url"]: x["id"] for x in data["sources"]}
    mes = {}
    for cid, mm in MESURES.items():
        assert cid in {c["id"] for c in data["candidats"]}, cid
        if next(c for c in data["candidats"] if c["id"] == cid)["grille"].get("retire"):
            continue  # candidat retiré : hors de la page (décision du 23/11/2026, 23 h 32) ; ses données restent dans le jeu
        mes[cid] = {}
        for k, (lib, niv, srcs) in mm.items():
            res = [u2id[x] if x.startswith("http") else x for x in srcs]
            for sid in res:
                assert sid in ids, (cid, k, sid)
            mes[cid][k] = (lib, niv, res)
    TU = {"zemmour": ["https://www.ericzemmour.fr/priorites", "S104", "https://www.lejdd.fr/politique/eric-zemmour-au-jdd-tout-faire-pour-que-notre-avenir-soit-francais-188724"], "lisnard": ["https://www.unenouvelleenergie.fr/changer-de-logiciel-fiscal/"], "villepin": ["https://lafrancehumaniste.fr/programme/reussir-a-nouveau/"]}
    tsrc = {c: [u2id[x] if x.startswith("http") else x for x in v] for c, v in TU.items()}

    def js(o):
        # codes de règles internes en fin de clause retirés des textes embarqués (relecture du 07/12/2026)
        return re.sub(r" ; R\d{1,3}(?:, R\d{1,3})*(?= ;|\")", "", json.dumps(o, ensure_ascii=False)).replace("</", "<\\/")
    html = (TEMPLATE.replace("/*CSS*/", style_commun.CSS + EXTRA_CSS).replace("/*MOTEUR*/", moteur)
            .replace("/*DATA*/", js(data)).replace("/*MES*/", js(mes)).replace("/*TSRC*/", js(tsrc)).replace("/*CFG*/", js(cfg))
            .replace("/*BSRC*/", js(BAREMES_SRC)))
    for bad in ("—", "–"):
        assert bad not in html, "tiret interdit"
    open(out_path, "w", encoding="utf-8").write(html)
    print("page écrite :", out_path, len(html) // 1024, "Ko")


EXTRA_CSS = r"""
.mentions{display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
.mentions span{font-size:.78rem;background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:3px 10px;color:var(--ink-2)}
.form{display:grid;gap:14px}
.field{display:grid;gap:6px}
.field > label,.field > .lab{font-weight:600;font-size:.92rem}
.seg{display:flex;flex-wrap:wrap;gap:6px}
.seg button{font:inherit;font-size:.86rem;border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:6px 12px;cursor:pointer;min-height:36px}
.seg button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.rangebox{display:grid;grid-template-columns:1fr auto;gap:10px;align-items:center}
input[type=range]{width:100%;accent-color:var(--accent);min-height:32px}
input[type=number]{font:inherit;width:8.5em;padding:6px 8px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink);font-variant-numeric:tabular-nums}
.chk{display:flex;gap:8px;align-items:center;font-size:.92rem}
.chk input{width:20px;height:20px;accent-color:var(--accent)}
.hint{font-size:.8rem;color:var(--muted)}
.res{display:grid;gap:12px}
.cand .gain{font-family:var(--font-display);font-size:1.45rem;line-height:1.15}
.cand .gain.neg{color:var(--v-risk)}
.cand .gain.pos{color:var(--v-ok)}
.lvl{display:inline-block;font-size:.75rem;font-weight:600;border-radius:999px;padding:2px 9px}
.lvl.P{background:var(--v-ok-t);color:var(--v-ok)} .lvl.L{background:var(--v-over-t);color:var(--v-over)} .lvl.I{background:var(--v-under-t);color:var(--v-under)}
.mes{display:grid;gap:6px;margin:0;padding:0;list-style:none}
.mes li{border-top:1px solid var(--line);padding-top:6px}
.mbtn{font:inherit;text-align:left;width:100%;background:none;border:0;color:var(--ink);cursor:pointer;display:grid;grid-template-columns:1fr auto;gap:8px;padding:2px 0}
.mbtn .v{font-variant-numeric:tabular-nums;font-weight:600}
.cascade{display:grid;gap:4px;font-size:.88rem;background:var(--track);border-radius:8px;padding:8px 10px;margin-top:6px}
.cascade div{display:grid;grid-template-columns:1fr auto;gap:8px}
.cascade div.tot{border-top:1px solid var(--line);padding-top:4px;font-weight:700}
.pastilles{display:flex;flex-wrap:wrap;gap:6px}
.pastille{font-size:.76rem;border:1px dashed var(--mark-2);border-radius:999px;padding:3px 9px;color:var(--ink-2)}
.facture{font-size:.86rem;border-left:4px solid var(--warn);background:var(--warn-tint);border-radius:0 8px 8px 0;padding:8px 10px;display:grid;gap:4px}
.outside{border-left:4px solid var(--mark-2)}
.note{border-left:3px solid var(--warn);padding-left:8px}
.sharebox{display:grid;gap:8px}
.sharebox input{font:inherit;font-size:.82rem;width:100%;padding:6px 8px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink)}
.cases{display:flex;gap:6px;overflow-x:auto;padding-bottom:4px}
.presets{display:grid;gap:6px;margin-bottom:12px}
.presets .lab{font-weight:600;font-size:.92rem}
details.en{border:1px solid var(--line);border-radius:10px;padding:8px 10px;display:block}
details.en > summary{cursor:pointer;list-style:none;display:grid;gap:2px}
details.en > summary::-webkit-details-marker{display:none}
details.en > summary .lab{font-weight:600;font-size:.92rem}
details.en > summary .lab::after{content:" ▾";color:var(--muted);font-weight:400}
details.en[open] > summary .lab::after{content:" ▴"}
details.en[open] > .en-body{display:grid;gap:14px;margin-top:10px}
.chart{display:grid;gap:8px;margin:6px 0}
.crow{border-bottom:1px solid var(--line);padding-bottom:8px}
.cr-grid{display:grid;grid-template-columns:1fr auto;gap:4px 10px;align-items:center;width:100%}
button.cr-grid{font:inherit;text-align:left;background:none;border:0;color:var(--ink);cursor:pointer;padding:4px 2px;border-radius:8px}
button.cr-grid:hover{background:var(--track)}
.cr-nm{font-weight:600;font-size:.95rem;line-height:1.3}
.cr-nm .lvl{margin-left:4px;vertical-align:1px}
.cr-val{font-variant-numeric:tabular-nums;font-weight:700;text-align:right;white-space:nowrap;font-size:1rem}
.cr-val.pos{color:var(--accent)} .cr-val.neg{color:var(--v-risk)}
.cr-track{grid-column:1/-1;position:relative;height:12px;background:var(--track);border-radius:6px;display:block}
.cr-bar{position:absolute;top:0;bottom:0;border-radius:4px;display:block}
.cr-bar.pos{background:var(--accent)} .cr-bar.neg{background:var(--v-risk)}
.cr-bar.lt{opacity:.38}
.cr-zero{position:absolute;top:-3px;bottom:-3px;width:2px;margin-left:-1px;background:var(--ink-2);display:block}
.cr-fac{grid-column:1/-1;font-size:.78rem;color:var(--muted)}
.cr-more{grid-column:1/-1;font-size:.78rem;color:var(--accent);font-weight:600}
.cr-detail{display:grid;gap:10px;padding:8px 2px 4px}
.cr-detail[hidden]{display:none}
#synBox > p,#synBox > details,#res > p{margin:8px 0}
.axisrow{padding:0 2px}
.cr-axis{grid-column:1/-1;display:flex;justify-content:space-between;font-size:.74rem;color:var(--muted);font-variant-numeric:tabular-nums}
.none details{border-top:1px solid var(--line);padding:6px 0}
.none summary{cursor:pointer;font-weight:600;font-size:.92rem}
.basecard{margin-bottom:10px}
.mob-only{justify-self:start}
@media (min-width:760px){
  .twocol{display:grid;grid-template-columns:minmax(300px,380px) 1fr;gap:24px;align-items:start}
  .mob-only{display:none}
}
@media (min-width:1024px){
  .cr-grid{grid-template-columns:190px 1fr 180px}
  .cr-track{grid-column:auto;grid-row:1}
  .cr-nm{grid-column:1;grid-row:1}
  .cr-val{grid-column:3;grid-row:1}
  .cr-fac,.cr-more{grid-column:2/4}
  .cr-axis{grid-column:2}
}
"""

TEMPLATE = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Présidentielle 2027 : et pour moi ?</title>
<style>/*CSS*/</style>
</head>
<body>
<div class="hero"><header class="top wrap">
  <p class="kicker">Présidentielle 2027 · Simulateur</p>
  <h1>Et pour moi ? Ce que les programmes changeraient pour votre foyer</h1>
  <p class="lede">Choisissez votre situation : le simulateur applique les mesures chiffrables de chaque programme aux barèmes 2026. Pour le budget de l'État, voir la page « Le budget ».</p>
  <div class="mentions" aria-label="Conventions du calcul"><span>Barèmes 2026</span><span>Calcul statique</span><span>En année pleine</span><span>Sans effet sur l'emploi ni sur les prix</span></div>
  <div class="meta-line" id="metaLine"></div>
  <div class="notice" id="incomplet" role="note"><p id="incompletTxt"></p><button class="btn" type="button" id="incompletOk">Compris</button></div>
</header></div>
<main class="wrap">
  <section class="panel" aria-labelledby="h-syn">
    <h2 id="h-syn"><span class="n">1</span>En bref : six profils types</h2>
    <p class="lede">Ce que chaque programme changerait, par an, pour six foyers de référence du rapport, calculés à l'avance. Choisissez un profil ; pour votre propre situation, voir la section 2.</p>
    <div class="chips" id="synTabs" role="group" aria-label="Profils types"></div>
    <div class="card" id="synBox"></div>
  </section>
  <section class="panel" aria-labelledby="h-sim">
    <h2 id="h-sim"><span class="n">2</span>Votre situation, programme par programme</h2>
    <div class="presets"><span class="lab">Partir d'un profil type</span><div class="cases chips" id="cases" role="group" aria-label="Profils types à préremplir"></div></div>
    <div class="twocol">
      <form class="form card" id="form" onsubmit="return false" aria-label="Réglages de votre situation"></form>
      <div id="resTop">
        <div class="explain" id="avertLog"></div>
        <div id="baseLine"></div>
        <div class="legend" id="tri"></div>
        <div class="res" id="res" aria-live="polite"></div>
      </div>
    </div>
  </section>
  <section class="panel" aria-labelledby="h-trans">
    <h2 id="h-trans"><span class="n">3</span>Transmission d'un patrimoine</h2>
    <p class="lede">Bloc séparé : droits de succession pour un patrimoine transmis par un parent à ses enfants, hors assurance-vie, et effet des mesures publiées.</p>
    <div class="twocol"><form class="form card" id="formT" onsubmit="return false" aria-label="Réglages de la transmission"></form><div class="res" id="resT" aria-live="polite"></div></div>
  </section>
  <section class="panel" aria-labelledby="h-hors">
    <h2 id="h-hors"><span class="n">4</span>Ce que le simulateur ne calcule pas</h2>
    <div class="card outside"><ul id="hors"></ul></div>
  </section>
  <section class="panel" aria-labelledby="h-part">
    <h2 id="h-part"><span class="n">5</span>Partager</h2>
    <div class="sharebox card"><p class="small">Le lien contient vos réglages <strong>arrondis</strong> (situation, foyer, revenus arrondis, énergie). Rien n'est enregistré ni envoyé : seule la personne à qui vous donnez le lien les verra.</p>
      <div class="seg"><button type="button" class="btn" id="shareBtn">Partager</button><button type="button" class="btn" id="copyBtn">Copier le lien</button></div>
      <input type="text" readonly id="shareUrl" aria-label="Lien avec vos réglages arrondis"><p class="small muted" id="shareMsg" aria-live="polite"></p></div>
  </section>
</main>
<footer class="foot wrap">
  <div><h3>Méthode</h3><ol id="methode"></ol></div>
  <div><h3>Limites</h3><ul id="limites"></ul></div>
  <div class="small" id="version"></div>
  <div><h3>Liens</h3><ul id="liens"></ul><details><summary>Sources des barèmes et des mesures</summary><div class="srclist" id="srcList"></div></details></div>
  <p class="mention">Outil d'information, pas une consigne de vote.</p>
</footer>
<div class="sheet-back" id="sheetBack" hidden><div class="sheet" role="dialog" aria-modal="true" aria-labelledby="sheetTitle"><h3 id="sheetTitle">Source</h3><div id="sheetBody"></div><button class="btn" type="button" id="sheetClose">Fermer</button></div></div>
<script>/*MOTEUR*/</script>
<script type="application/json" id="donnees">/*DATA*/</script>
<script type="application/json" id="mesures">/*MES*/</script>
<script type="application/json" id="tsrc">/*TSRC*/</script>
<script type="application/json" id="config">/*CFG*/</script>
<script type="application/json" id="bsrc">/*BSRC*/</script>
<script>
(function(){
"use strict";
const D = JSON.parse(document.getElementById("donnees").textContent);
const TSRC = JSON.parse(document.getElementById("tsrc").textContent);
const MES = JSON.parse(document.getElementById("mesures").textContent);
const CFG = JSON.parse(document.getElementById("config").textContent);
const BSRC = JSON.parse(document.getElementById("bsrc").textContent);
const SRC = {}; D.sources.forEach(s => SRC[s.id] = s);
const CM = {}; D.candidats.forEach(c => CM[c.id] = c);
const $ = id => document.getElementById(id);
const USED = new Set();
function esc(s){ return String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c])); }
function shuffle(a){ a = a.slice(); for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function grp(i){ return String(i).replace(/\B(?=(\d{3})+(?!\d))/g, " "); }
function fmt(v, dec){ const p = Math.pow(10, dec || 0), r = Math.floor(Math.abs(v) * p + 0.5) / p; const s = r.toFixed(dec || 0).split("."); const o = grp(s[0]) + (s[1] ? "," + s[1] : ""); return (v < 0 && r !== 0 ? "-" : "") + o; }
function eur10(v){ const r = Math.round(v / 10) * 10; return r === 0 ? "0" : (r > 0 ? "+" : "-") + grp(Math.abs(r)); }
function dfr(iso){ const m = /^(\d{4})-(\d{2})(?:-(\d{2}))?$/.exec(iso || ""); return m ? (m[3] ? m[3] + "/" + m[2] + "/" + m[1] : m[2] + "/" + m[1]) : (iso || ""); }
function srcBtn(ids, label){ ids = (ids || []).filter(i => SRC[i]); ids.forEach(i => USED.add(i)); return ids.length ? '<button type="button" class="src" data-src="' + ids.join(" ") + '">' + esc(label || "Sources") + '</button>' : ""; }
const LVL = {P: "Paramètres publiés", L: "Hypothèse de lecture", I: "Illustration"};
const STATUT = {declare: "Candidature déclarée", primaire: "Candidature conditionnelle", potentiel: "Candidature non confirmée", retire: "Candidature retirée"};

/* ---------- état ---------- */
const SIT = [["salarie_non_cadre", "Salarié non cadre"], ["salarie_cadre", "Salarié cadre"], ["retraite", "Retraité"], ["independant", "Indépendant au réel"]];
const RANGE = {salarie_non_cadre: [Moteur.P.smic_net, 6000, 10, "Salaire net mensuel", "€ par mois"], salarie_cadre: [Moteur.P.smic_net, 6000, 10, "Salaire net mensuel", "€ par mois"],
  retraite: [800, 4000, 10, "Pension brute mensuelle", "€ par mois"], independant: [15000, 150000, 500, "Revenu professionnel annuel, avant cotisations", "€ par an"]};
const pf = Moteur.prefill("gazole");
let st = {situation: "salarie_non_cadre", couple: false, enfants: 0, moins3: false, y1: false, y2: false, revenu1: 2238, revenu2: 0, conjointRevenu: true, age65: true, carburant: "gazole", litres: pf.litres, facture: pf.facture, aideLog: false, tri: false};
let tr = {P: 2000000, n: 2};
const CAS = {
  C1: {y1: false, y2: false, situation: "salarie_non_cadre", couple: false, enfants: 0, moins3: false, revenu1: Moteur.P.smic_net, revenu2: 0, conjointRevenu: false},
  C2: {y1: false, y2: false, situation: "salarie_non_cadre", couple: true, enfants: 2, moins3: false, revenu1: 2238, revenu2: 2238, conjointRevenu: true},
  C3: {y1: false, y2: false, situation: "salarie_cadre", couple: false, enfants: 0, moins3: false, revenu1: Math.round(Moteur.sal_net_de_brut(80000 / 12, true, Moteur.P)[0] * 100) / 100, revenu2: 0, conjointRevenu: false},
  C4: {y1: false, y2: false, situation: "retraite", couple: false, enfants: 0, moins3: false, revenu1: 1600, revenu2: 0, conjointRevenu: false, age65: true},
  C5: {y1: false, y2: false, situation: "independant", couple: false, enfants: 0, moins3: false, revenu1: 75000, revenu2: 0, conjointRevenu: false},
  C6: null
};
function inp(){ return {situation: st.situation, couple: st.couple, enfants: st.couple ? st.enfants : 0, moins3: st.couple && st.enfants > 0 && st.moins3,
  revenu1: st.revenu1, revenu2: st.couple && st.conjointRevenu ? st.revenu2 : 0, age65: st.age65, carburant: st.carburant, litres: st.litres, facture: st.facture,
  moins30_1: st.situation !== "retraite" && st.y1, moins30_2: st.situation !== "retraite" && st.couple && st.conjointRevenu && st.y2}; }

/* ---------- en-tête ---------- */
$("metaLine").innerHTML = '<span>Analyse du ' + dfr(D.meta.date_recherche) + '</span><span>Données version ' + esc(D.meta.version.split(" ")[0]) + '</span><span><a href="' + esc(CFG.url_budget) + '">Le budget</a></span><span><a href="' + esc(CFG.url_rapport) + '">Rapport complet</a></span>';
const nChiff = Object.keys(MES).length, nTot = D.candidats.length;
$("incompletTxt").innerHTML = '<strong>Données incomplètes.</strong> ' + nChiff + ' programmes sur ' + nTot + ' contiennent au moins une mesure chiffrable pour un ménage ; les autres mesures annoncées apparaissent en pastilles « Annoncé, non chiffrable ». Plusieurs montants dépendent d\'une lecture du texte : ils sont affichés en fourchette.';
$("incompletOk").addEventListener("click", () => { $("incomplet").hidden = true; });

/* ---------- cas-types ---------- */
const SHORT = {C1: "Seul au SMIC", C2: "Couple, 2 enfants", C3: "Cadre, 80 000 € brut", C4: "Retraité, 1 600 €", C5: "Indépendant, 75 000 €", C6: "Patrimoine de 2 M€"};
const NIV = {"paramètres publiés": "P", "hypothèse de lecture": "L", "illustration": "I"};
$("cases").innerHTML = D.cas_types.map(c => '<button type="button" class="chip" data-cas="' + c.id + '" title="' + esc(c.libelle) + '">' + esc(SHORT[c.id] || c.libelle) + '</button>').join("");
function ordre(){ return window.__ordre || (window.__ordre = shuffle(D.candidats.filter(c => !c.grille || c.grille.liste_a_part !== null).map(c => c.id))); }
function domainOf(vals){ let lo = 0, hi = 0; vals.forEach(v => { lo = Math.min(lo, v); hi = Math.max(hi, v); }); if (hi - lo < 1) hi = lo + 1; return [lo, hi]; }
function valTxt(mn, mx, a){
  if (Math.round(mn / 10) === Math.round(mx / 10)) return '<span ' + a + '="' + Math.round(mn) + '">' + eur10(mn) + '</span> €';
  return '<span ' + a + '="' + Math.round(mn) + '">' + eur10(mn) + '</span> à <span ' + a + '="' + Math.round(mx) + '">' + eur10(mx) + '</span> €';
}
function track(mn, mx, dom){
  const X = v => (v - dom[0]) / (dom[1] - dom[0]) * 100;
  let h = '<span class="cr-track" aria-hidden="true">';
  const bar = (a, b, cls) => { const l = Math.min(X(a), X(b)), w = Math.abs(X(b) - X(a)); if (w > 0.05) h += '<span class="cr-bar ' + cls + '" style="left:' + l.toFixed(2) + '%;width:' + w.toFixed(2) + '%"></span>'; };
  if (mn >= 0) { bar(0, mn, "pos"); bar(mn, mx, "pos lt"); }
  else if (mx <= 0) { bar(0, mx, "neg"); bar(mx, mn, "neg lt"); }
  else { bar(mn, 0, "neg lt"); bar(0, mx, "pos lt"); }
  return h + '<span class="cr-zero" style="left:' + X(0).toFixed(2) + '%"></span></span>';
}
function axisTxt(dom){ return '<div class="cr-grid axisrow" aria-hidden="true"><span class="cr-axis"><span>' + (dom[0] < 0 ? eur10(dom[0]) + " €" : "0 €") + '</span><span>' + eur10(dom[1]) + ' €</span></span></div>'; }
function plage(lo, hi){ const a = Math.round(lo / 10) * 10, b = Math.round(hi / 10) * 10; return a === b ? grp(a) : (a === 0 ? "0" : grp(a)) + " à " + grp(b); }
function solde(c){ const g = c.grille; return g && g.liste_a_part === false ? [g.ca_tient.solde_avec_fragiles_md, g.ca_tient.solde_2032_md] : null; }
function facCourt(c){
  const sv = solde(c), n = D.meta.nombre_menages.valeur;
  if (!sv) return "Facture : signe du solde non établi (liste à part)";
  const mn = Math.min(sv[0], sv[1]), mx = Math.max(sv[0], sv[1]);
  if (mn >= 0) return "Facture : en 2032, après vérification, le programme réduit le déficit";
  const lo = Math.max(0, -mx) * 1e9 / n, hi = -mn * 1e9 / n;
  return "Facture : déficit non financé de " + plage(lo, hi) + " € par ménage et par an en 2032";
}
const OPEN = new Set();
function rowHtml(id, mn, mx, L, dom, attr, detail){
  const c = CM[id];
  const inner = '<span class="cr-nm">' + esc(c.nom) + ' <span class="lvl ' + L + '">' + LVL[L] + '</span></span><span class="cr-val gain' + (mx < -5 ? " neg" : mn > 5 ? " pos" : "") + '">' + valTxt(mn, mx, attr) + '</span>' + track(mn, mx, dom) + '<span class="cr-fac">' + esc(facCourt(c)) + '</span>';
  if (!detail) return '<article class="crow" data-cid="' + id + '"><div class="cr-grid">' + inner + '</div></article>';
  const open = OPEN.has(id);
  return '<article class="crow" data-cid="' + id + '"><button type="button" class="cr-grid" data-row="' + id + '" aria-expanded="' + open + '">' + inner + '<span class="cr-more">' + (open ? "Masquer le détail" : "Voir le détail et le calcul") + '</span></button><div class="cr-detail"' + (open ? "" : " hidden") + '>' + detail + '</div></article>';
}
function legendTxt(){ return '<p class="small muted"><strong>Lecture.</strong> Barre foncée : borne basse ; partie claire : écart entre les lectures possibles du texte. <strong>Gain contre facture.</strong> Sous chaque barre, le déficit non financé du programme ramené à un ménage (solde après vérification ÷ ' + fmt(D.meta.nombre_menages.valeur / 1e6, 1) + ' millions de ménages). Ce gain ne dit pas qui paiera ce déficit (impôts, économies ou dette).</p>'; }
let syn = "C2";
function renderSyn(){
  $("synTabs").innerHTML = D.cas_types.map(c => '<button type="button" class="chip" data-syn="' + c.id + '" aria-pressed="' + (c.id === syn) + '">' + esc(SHORT[c.id] || c.libelle) + '</button>').join("");
  const ct = D.cas_types.find(c => c.id === syn), rows = [], none = [];
  ordre().forEach(id => { const e = (CM[id].impact_cas_types || []).find(x => x.cas_type === syn); if (e && e.min !== null && e.max !== null && (Math.abs(e.min) >= 5 || Math.abs(e.max) >= 5)) rows.push([id, e]); else none.push(id); });
  const dom = domainOf(rows.reduce((a, r) => a.concat([r[1].min, r[1].max]), []));
  let h = '<p><strong>' + esc(ct.libelle) + '</strong></p><details class="small"><summary>Hypothèses de ce profil</summary><p>' + esc(ct.description) + '</p></details>';
  h += '<p class="small muted">' + (syn === "C6" ? "Droits de succession en moins pour les deux enfants, en euros." : "Variation du revenu disponible du foyer, en euros par an.") + ' Ordre des candidats tiré au hasard.</p>';
  h += axisTxt(dom) + '<div class="chart" id="synChart">' + rows.map(r => rowHtml(r[0], r[1].min, r[1].max, NIV[r[1].niveau_confiance] || "L", dom, "data-sg", null)).join("") + '</div>';
  if (none.length) h += '<p class="small"><strong>Aucun effet chiffrable pour ce profil :</strong> ' + none.map(id => esc(CM[id].nom)).join(", ") + '.</p>';
  h += legendTxt();
  h += '<p class="small muted">Profils du rapport : quand une mesure dépend d\'un détail absent du profil (un enfant de moins de trois ans, par exemple), la fourchette couvre les deux cas.</p>';
  h += '<button type="button" class="btn" id="synOpen">' + (syn === "C6" ? "Ouvrir le calcul de transmission" : "Personnaliser ce profil dans le simulateur") + '</button>';
  $("synBox").innerHTML = h;
}
$("synTabs").addEventListener("click", e => { const b = e.target.closest("[data-syn]"); if (!b) return; syn = b.dataset.syn; renderSyn(); });
$("synBox").addEventListener("click", e => { if (e.target.id === "synOpen") { const b = document.querySelector('#cases [data-cas="' + syn + '"]'); if (b) b.click(); if (syn !== "C6") $("h-sim").scrollIntoView({behavior: "smooth"}); } });
$("cases").addEventListener("click", e => {
  const b = e.target.closest("[data-cas]"); if (!b) return;
  const id = b.dataset.cas;
  document.querySelectorAll("#cases .chip").forEach(x => x.setAttribute("aria-pressed", String(x === b)));
  if (id === "C6") { tr = {P: 2000000, n: 2}; renderT(); $("h-trans").scrollIntoView({behavior: "smooth"}); return; }
  Object.assign(st, CAS[id], {aideLog: false, carburant: "gazole", litres: pf.litres, facture: pf.facture});
  renderForm(); compute();
});

/* ---------- formulaire ---------- */
function seg(name, opts, cur){ return '<div class="seg" role="group" aria-label="' + esc(name) + '">' + opts.map(o => '<button type="button" data-k="' + name + '" data-v="' + o[0] + '" aria-pressed="' + (String(o[0]) === String(cur)) + '">' + esc(o[1]) + '</button>').join("") + '</div>'; }
function slider(id, label, v, lo, hi, step, unit){ return '<div class="field"><label for="' + id + '">' + esc(label) + '</label><div class="rangebox"><input type="range" id="' + id + '" min="' + lo + '" max="' + hi + '" step="any" data-step="' + step + '" value="' + v + '"><input type="number" id="' + id + 'N" min="' + lo + '" max="' + hi + '" step="any" value="' + v + '" aria-label="' + esc(label) + ' (' + unit + ')"></div><span class="hint">' + unit + ', de ' + fmt(lo) + ' à ' + fmt(hi) + '</span></div>'; }
function renderForm(){
  const R = RANGE[st.situation];
  st.revenu1 = Math.min(Math.max(st.revenu1, R[0]), R[1]);
  if (st.revenu2) st.revenu2 = Math.min(Math.max(st.revenu2, R[0]), R[1]); else st.revenu2 = R[0];
  let h = '<div class="field"><span class="lab">Situation</span>' + seg("situation", SIT, st.situation) + '</div>';
  h += '<div class="field"><span class="lab">Foyer</span>' + seg("couple", [["false", "Seul"], ["true", "En couple, marié ou pacsé"]], String(st.couple)) + '</div>';
  if (st.couple) {
    h += '<div class="field"><span class="lab">Enfants à charge</span>' + seg("enfants", [[0, "0"], [1, "1"], [2, "2"], [3, "3"]], st.enfants) + '</div>';
    if (st.enfants > 0) h += '<label class="chk"><input type="checkbox" id="moins3"' + (st.moins3 ? " checked" : "") + '> Un enfant a moins de 3 ans</label>';
  } else h += '<p class="hint">Personne seule sans enfant : le parent isolé est hors du périmètre de cette version.</p>';
  h += slider("r1", R[3] + (st.couple ? " (vous)" : ""), st.revenu1, R[0], R[1], R[2], R[4]);
  if (st.couple) {
    h += '<label class="chk"><input type="checkbox" id="cjr"' + (st.conjointRevenu ? " checked" : "") + '> Le conjoint a aussi ' + (st.situation === "retraite" ? "une pension" : st.situation === "independant" ? "un revenu d'indépendant" : "un salaire") + ' (même situation)</label>';
    if (st.conjointRevenu) h += slider("r2", R[3] + " (conjoint)", st.revenu2, R[0], R[1], R[2], R[4]);
  }
  if (st.situation === "retraite") h += '<div class="field"><span class="lab">Âge</span>' + seg("age65", [["false", "Moins de 65 ans"], ["true", "65 ans ou plus"]], String(st.age65)) + '</div>';
  else {
    h += '<label class="chk"><input type="checkbox" id="y1"' + (st.y1 ? " checked" : "") + '> ' + (st.couple ? "Vous avez" : "J'ai") + ' moins de 30 ans</label>';
    if (st.couple && st.conjointRevenu) h += '<label class="chk"><input type="checkbox" id="y2"' + (st.y2 ? " checked" : "") + '> Le conjoint a moins de 30 ans</label>';
  }
  h += '<details class="en" id="enDet"' + (st.enOpen ? " open" : "") + '><summary><span class="lab">Énergie</span><span class="hint" id="enSum"></span></summary><div class="en-body">';
  h += '<div class="field"><span class="lab">Carburant</span>' + seg("carburant", [["gazole", "Gazole"], ["sp95e10", "Essence SP95-E10"]], st.carburant) + '</div>';
  h += slider("lit", "Carburant consommé par an", st.litres, 0, 3000, 10, "litres");
  h += slider("fac", "Facture annuelle d'électricité et de gaz, TTC", st.facture, 0, 5000, 10, "€ par an");
  h += '<p class="hint">Volumes et facture préremplis avec la moyenne des ménages (SDES 2024) ; carburant au prix moyen de 2026. <button type="button" class="src" id="moy">Revenir aux moyennes</button></p></div></details>';
  h += '<label class="chk"><input type="checkbox" id="aideLog"' + (st.aideLog ? " checked" : "") + '> Je touche une aide au logement (APL, ALS ou ALF)</label>';
  h += '<button type="button" class="btn mob-only" id="goRes">Voir les résultats</button>';
  $("form").innerHTML = h;
  $("enDet").addEventListener("toggle", () => { st.enOpen = $("enDet").open; });
  enSum();
  bindSlider("r1", v => st.revenu1 = v); bindSlider("r2", v => st.revenu2 = v);
  bindSlider("lit", v => st.litres = v); bindSlider("fac", v => st.facture = v);
}
function enSum(){
  const e = $("enSum"); if (!e) return;
  const p = Moteur.prefill(st.carburant), moy = Math.round(st.litres) === Math.round(p.litres) && Math.round(st.facture) === Math.round(p.facture);
  e.textContent = grp(Math.round(st.litres)) + " L de " + (st.carburant === "gazole" ? "gazole" : "SP95-E10") + " et " + grp(Math.round(st.facture)) + " € d'électricité et de gaz par an" + (moy ? " (moyennes des ménages)" : "") + ". Modifier";
}
function bindSlider(id, set){
  const a = $(id), b = $(id + "N"); if (!a) return;
  const lo = +a.min, hi = +a.max;
  a.addEventListener("input", () => { const st_ = +a.dataset.step; let v = +a.value; if (v > lo && v < hi) v = Math.min(Math.max(Math.round(v / st_) * st_, lo), hi); b.value = v; set(v); compute(); });
  b.addEventListener("change", () => { let v = Math.min(Math.max(+b.value || lo, lo), hi); b.value = v; a.value = v; set(v); compute(); });
}
$("form").addEventListener("click", e => {
  const b = e.target.closest("[data-k]");
  if (b) {
    const k = b.dataset.k, v = b.dataset.v;
    if (k === "situation") { if (st.situation !== v) { st.situation = v; st.revenu1 = {salarie_non_cadre: 2238, salarie_cadre: 3500, retraite: 1600, independant: 60000}[v]; st.revenu2 = st.revenu1; } }
    else if (k === "couple") { st.couple = v === "true"; if (!st.couple) { st.enfants = 0; st.moins3 = false; } }
    else if (k === "enfants") { st.enfants = +v; if (!st.enfants) st.moins3 = false; }
    else if (k === "age65") st.age65 = v === "true";
    else if (k === "carburant") { st.carburant = v; }
    renderForm(); compute(); return;
  }
  if (e.target.id === "moy") { const p = Moteur.prefill(st.carburant); st.litres = p.litres; st.facture = p.facture; renderForm(); compute(); }
  if (e.target.id === "goRes") $("resTop").scrollIntoView({behavior: "smooth"});
});
$("form").addEventListener("change", e => {
  if (e.target.id === "moins3") { st.moins3 = e.target.checked; compute(); }
  if (e.target.id === "y1") { st.y1 = e.target.checked; compute(); }
  if (e.target.id === "y2") { st.y2 = e.target.checked; compute(); }
  if (e.target.id === "cjr") { st.conjointRevenu = e.target.checked; renderForm(); compute(); }
  if (e.target.id === "aideLog") { st.aideLog = e.target.checked; compute(); }
});

/* ---------- résultats ---------- */
function gainTxt(mn, mx){
  if (Math.round(mn / 10) === Math.round(mx / 10)) return 'environ <span data-g="' + Math.round(mn) + '">' + eur10(mn) + '</span> € par an';
  return 'de <span data-g="' + Math.round(mn) + '">' + eur10(mn) + '</span> à <span data-g="' + Math.round(mx) + '">' + eur10(mx) + '</span> € par an';
}
function facture(c){
  const sv = solde(c), n = D.meta.nombre_menages.valeur;
  const head = '<strong>Gain contre facture.</strong> ';
  if (!sv) return '<div class="facture">' + head + 'Signe du solde non établi (liste à part) : déficit par ménage non calculable.</div>';
  const mn = Math.min(sv[0], sv[1]), mx = Math.max(sv[0], sv[1]);
  const lien = ' <a href="' + esc(CFG.url_budget) + '#g-' + c.id + '">Voir la grille</a>';
  if (mn >= 0) return '<div class="facture">' + head + 'En 2032, après vérification (calcul de l\'auteur), le programme réduit le déficit : pas de déficit supplémentaire par ménage.' + lien + '</div>';
  const lo = Math.max(0, -mx) * 1e9 / n, hi = -mn * 1e9 / n;
  return '<div class="facture">' + head + 'Déficit non financé du programme en 2032 : ' + plage(lo, hi) + ' € par ménage et par an, en moyenne nationale (solde des mesures en 2032 après vérification, avec et sans les mesures juridiquement fragiles, ÷ ' + fmt(n / 1e6, 1) + ' millions de ménages ; calcul de l\'auteur). Ce gain ne dit pas qui paiera ce déficit (impôts, économies ou dette).' + lien + '</div>';
}
function compute(){
  const x = inp();
  enSum();
  if (st.aideLog) {
    $("avertLog").innerHTML = '<div class="card outside"><p><strong>Résultat non calculé.</strong> Avec une aide au logement, la prime d\'activité et l\'aide elle-même réagissent à chaque euro de revenu (forfait logement, barème des aides au logement), ce que cette version ne modélise pas. Un chiffre serait trompeur : nous préférons ne pas en afficher. Décochez la case pour voir le calcul sans aide au logement.</p></div>';
    $("res").innerHTML = ""; $("tri").innerHTML = ""; $("baseLine").innerHTML = ""; updateShare(); return;
  }
  $("avertLog").innerHTML = "";
  const R = Moteur.simulate(x);
  const order = st.tri ? ordre().slice().sort((a, b) => ((R.candidats[b] || {max: -1e9}).max - (R.candidats[a] || {max: -1e9}).max)) : ordre();
  $("tri").innerHTML = '<button type="button" class="btn" id="triBtn">' + (st.tri ? "Revenir à l'ordre aléatoire" : "Trier par gain") + '</button><span class="small">Ordre ' + (st.tri ? "par gain maximal, à votre demande" : "tiré au hasard à chaque visite") + '.</span>';
  $("triBtn").onclick = () => { st.tri = !st.tri; compute(); };
  const b = R.base;
  $("baseLine").innerHTML = '<div class="card small basecard"><strong>Votre situation aujourd\'hui</strong> (barèmes 2026, par an) : revenu disponible <span data-b="dispo">' + grp(Math.round(b.dispo)) + '</span> € = revenus nets ' + grp(Math.round(b.net)) + ' € + prime d\'activité ' + grp(Math.round(b.pa)) + ' € + allocations familiales ' + grp(Math.round(b.af)) + ' € - impôt sur le revenu ' + grp(Math.round(b.ir)) + ' €. ' + srcBtn(BSRC, "Barèmes") + '</div>';
  const rows = [], none = [];
  for (const id of order) {
    const c = CM[id], ms = MES[id], nc = c.mesures_menages_non_chiffrables || [];
    const pas = nc.length ? '<div class="pastilles">' + nc.map(n => '<span class="pastille">Annoncé, non chiffrable : ' + esc(n) + '</span>').join("") + '</div>' : "";
    const dv = c.date_version_programme || {};
    const ver = '<p class="small muted">' + (dv.date ? "Programme du " + dfr(dv.date) : "Version non datée") + ' · ' + esc(STATUT[c.statut] || c.statut) + '</p>' + (c.mention_programme ? '<p class="small note">' + esc(c.mention_programme) + '</p>' : '');
    if (!ms) { none.push([id, ver + '<p class="small">Aucune mesure chiffrable pour un ménage dans ce programme.</p>' + pas]); continue; }
    let lvl = null, any = false;
    const items = Object.keys(ms).map(k => {
      const v = R.mesures[id][k]; const nz = Math.abs(v.min) > 0.5 || Math.abs(v.max) > 0.5;
      if (nz) { any = true; const L = ms[k][1]; if (!lvl || "PLI".indexOf(L) > "PLI".indexOf(lvl)) lvl = L; }
      return {k: k, v: v, nz: nz, lab: ms[k][0], L: ms[k][1], src: ms[k][2]};
    });
    if (!any) { none.push([id, ver + '<p class="small">Mesures chiffrables sans effet pour ce foyer : ' + items.map(it => esc(it.lab)).join(" ; ") + '.</p>' + pas]); continue; }
    const tot = R.candidats[id];
    let det = ver;
    const sMin = items.reduce((s, it) => s + it.v.min, 0), sMax = items.reduce((s, it) => s + it.v.max, 0);
    det += '<ul class="mes">' + items.map(it => '<li><button type="button" class="mbtn" data-casc="' + id + '|' + it.k + '" aria-expanded="false"><span>' + esc(it.lab) + ' <span class="lvl ' + it.L + '">' + LVL[it.L] + '</span></span><span class="v">' + (it.nz ? (Math.round(it.v.min / 10) === Math.round(it.v.max / 10) ? eur10(it.v.min) : eur10(it.v.min) + " à " + eur10(it.v.max)) + " €" : "sans effet") + '</span></button><div class="casc" hidden></div> ' + srcBtn(it.src) + '</li>').join("") + '</ul>';
    if (Math.abs(sMin - tot.min) > 10 || Math.abs(sMax - tot.max) > 10) det += '<p class="small muted" data-joint="1">Total calculé en appliquant les mesures ensemble : il diffère de la somme des lignes, car les mesures agissent sur les mêmes impôts ou prestations (par exemple, un impôt déjà annulé ne peut pas baisser une seconde fois).</p>';
    det += '<p class="small muted">Touchez une mesure pour voir ce qui reste vraiment après prime d\'activité, allocations et impôt.</p>' + pas + facture(c);
    rows.push({id: id, tot: tot, lvl: lvl, det: det});
  }
  const dom = domainOf(rows.reduce((a, r) => a.concat([r.tot.min, r.tot.max]), []));
  let h = rows.length ? axisTxt(dom) + '<div class="chart">' + rows.map(r => rowHtml(r.id, r.tot.min, r.tot.max, r.lvl, dom, "data-g", r.det)).join("") + '</div>' + legendTxt() : '<p class="small">Aucun programme n\'a de mesure chiffrable pour cette situation.</p>';
  if (none.length) h += '<div class="card none"><p class="small"><strong>Sans effet chiffrable pour votre situation</strong> : mesures annoncées mais non chiffrables, ou sans effet sur ce foyer. Touchez un nom pour le détail.</p>' + none.map(n => '<details data-nid="' + n[0] + '"><summary>' + esc(CM[n[0]].nom) + '</summary>' + n[1] + '</details>').join("") + '</div>';
  $("res").innerHTML = h;
  updateShare();
}
$("res").addEventListener("click", e => {
  const rb = e.target.closest("[data-row]");
  if (rb) {
    const id = rb.dataset.row, box = rb.parentElement.querySelector(".cr-detail"), op = box.hidden;
    box.hidden = !op; rb.setAttribute("aria-expanded", String(op)); rb.querySelector(".cr-more").textContent = op ? "Masquer le détail" : "Voir le détail et le calcul";
    if (op) OPEN.add(id); else OPEN.delete(id);
    return;
  }
  const b = e.target.closest("[data-casc]"); if (!b) return;
  const box = b.parentElement.querySelector(".casc"), [id, k] = b.dataset.casc.split("|");
  if (!box.hidden) { box.hidden = true; b.setAttribute("aria-expanded", "false"); return; }
  const x = inp();
  if (id === "attal") {
    const v = Moteur.simulate(x).mesures.attal[k];
    box.innerHTML = '<div class="cascade"><div><span>Effet de l\'inflation de 1,8 % non compensée</span><span>' + eur10(v.min) + (Math.round(v.min / 10) !== Math.round(v.max / 10) ? " à " + eur10(v.max) : "") + ' €</span></div><div class="tot"><span>Ce qui reste vraiment</span><span>' + eur10(v.min) + (Math.round(v.min / 10) !== Math.round(v.max / 10) ? " à " + eur10(v.max) : "") + ' €</span></div></div>';
  } else {
    const n = Moteur.lectures(x, id, k);
    let html = "";
    for (let i = 0; i < n; i++) {
      const c = Moteur.cascade(x, id, k, i);
      html += '<div class="cascade" data-lecture="' + i + '">' + (n > 1 ? '<div><span><em>Lecture ' + (i + 1) + ' sur ' + n + '</em></span><span></span></div>' : "") +
        '<div><span>Effet brut annoncé</span><span>' + eur10(c.brut) + ' €</span></div>' +
        '<div><span>Prime d\'activité</span><span>' + eur10(c.pa) + ' €</span></div>' +
        '<div><span>Allocations familiales</span><span>' + eur10(c.af) + ' €</span></div>' +
        '<div><span>Impôt sur le revenu (effet sur votre revenu)</span><span>' + eur10(c.ir) + ' €</span></div>' +
        '<div class="tot"><span>Ce qui reste vraiment</span><span data-net="' + Math.round(c.net) + '">' + eur10(c.net) + ' €</span></div></div>';
    }
    box.innerHTML = html;
  }
  box.hidden = false; b.setAttribute("aria-expanded", "true");
});

/* ---------- transmission ---------- */
const TSTEPS = []; for (let v = 100000; v <= 1000000; v += 25000) TSTEPS.push(v); for (let v = 1100000; v <= 5000000; v += 100000) TSTEPS.push(v);
function renderT(){
  let i = TSTEPS.reduce((b, v, k) => Math.abs(v - tr.P) < Math.abs(TSTEPS[b] - tr.P) ? k : b, 0);
  $("formT").innerHTML = '<div class="field"><label for="tp">Patrimoine transmis</label><input type="range" id="tp" min="0" max="' + (TSTEPS.length - 1) + '" step="1" value="' + i + '"><span class="small" id="tpv"></span></div><div class="field"><span class="lab">Nombre d\'enfants</span>' + seg("tn", [[1, "1"], [2, "2"], [3, "3"], [4, "4"]], tr.n) + '</div>';
  $("tp").addEventListener("input", () => { tr.P = TSTEPS[+$("tp").value]; computeT(); });
  computeT();
}
$("formT").addEventListener("click", e => { const b = e.target.closest("[data-k='tn']"); if (b) { tr.n = +b.dataset.v; renderT(); } });
function computeT(){
  $("tpv").textContent = grp(tr.P) + " €";
  const T = Moteur.transmission(tr.P, tr.n);
  const row = (id, txt, mn, mx, L, src) => '<article class="card cand" data-cid="' + id + '"><div class="who"><strong>' + esc(CM[id].nom) + '</strong></div><p class="small">' + esc(txt) + ' <span class="lvl ' + L + '">' + LVL[L] + '</span></p><p class="gain ' + (mx > 5 ? "pos" : "") + '">' + (Math.round(mn / 10) === Math.round(mx / 10) ? 'environ <span data-tg="' + Math.round(mn) + '">' + eur10(mn) + '</span> €' : 'de <span data-tg="' + Math.round(mn) + '">' + eur10(mn) + '</span> à <span data-tg="' + Math.round(mx) + '">' + eur10(mx) + '</span> €') + ' de droits en moins</p>' + srcBtn(src) + '</article>';
  let h = '<div class="card small"><strong>Droits de succession aujourd\'hui</strong> : <span data-tb="1">' + grp(Math.round(T.base_droits)) + '</span> € au total pour ' + tr.n + ' enfant' + (tr.n > 1 ? "s" : "") + ' (abattement de 100 000 € par enfant, barème en ligne directe). ' + srcBtn(["S160"]) + '</div>';
  const rows = [["zemmour", "Suppression des droits de succession en ligne directe", T.zemmour, T.zemmour, "P", TSRC.zemmour],
    ["lisnard", "Suppression des droits de succession en ligne directe (même calcul)", T.zemmour, T.zemmour, "P", TSRC.lisnard],
    ["philippe", "Abattement sur les donations doublé pendant trois ans (200 000 € par parent et par enfant), si le parent donne de son vivant", T.philippe, T.philippe, "P", ["S87"]],
    ["retailleau", "Donations de 150 000 € par parent et par enfant de moins de 30 ans sans impôt pendant trois ans : remplace ou s'ajoute aux abattements actuels", T.retailleau_min, T.retailleau_max, "L", ["S100"]]];
  if (T.villepin !== null) rows.push(["villepin", "Successions en ligne directe exonérées jusqu'à 1 M€ par enfant (lecture de l'auteur ; au-delà, barème non publié)", T.villepin, T.villepin, "L", TSRC.villepin]);
  h += shuffle(rows).map(r => row(...r)).join("");
  if (T.villepin === null) h += '<p class="small"><strong>' + esc(CM.villepin.nom) + '</strong> : successions en ligne directe exonérées jusqu\'à 1 M€ par enfant ; au-delà, barème non publié, non chiffrable. ' + srcBtn(TSRC.villepin) + '</p>';
  h += '<p class="small muted">David Lisnard supprime lui aussi les droits de succession en ligne directe : même montant que pour Éric Zemmour. Autres candidats : aucune mesure chiffrable sur les successions et donations.</p>';
  $("resT").innerHTML = h;
}

/* ---------- hors périmètre, partage, pied ---------- */
$("hors").innerHTML = ["Aides au logement (APL, ALS, ALF) et forfait logement de la prime d'activité", "Parent isolé (majorations et demi-part)", "Plus de trois enfants", "Couple dont l'un est salarié et l'autre retraité", "Micro-entreprise", "Revenus du capital (épargne, loyers, dividendes)", "Complément familial et prestations de la petite enfance", "Majoration des allocations familiales pour les enfants de 14 ans et plus", "Décalage de deux ans des ressources prises en compte pour les allocations familiales (revenus stables supposés)", "Effets sur l'emploi, les salaires et les prix"].map(x => "<li>" + esc(x) + "</li>").join("");
function code(){
  const s = {salarie_non_cadre: "snc", salarie_cadre: "sc", retraite: "re", independant: "in"}[st.situation];
  const step = st.situation === "independant" ? 1000 : 50;
  const r = v => Math.round(v / step) * step;
  return "c-" + s + "-" + (st.couple ? "k" : "s") + "-e" + (st.couple ? st.enfants : 0) + "-m" + (st.moins3 ? 1 : 0) + "-a" + r(st.revenu1) + "-b" + (st.couple && st.conjointRevenu ? r(st.revenu2) : 0) + "-g" + (st.age65 ? 1 : 0) + "-" + (st.carburant === "gazole" ? "go" : "e10") + "-l" + Math.round(st.litres / 50) * 50 + "-f" + Math.round(st.facture / 50) * 50 + "-y" + (st.y1 ? 1 : 0) + (st.y2 ? 1 : 0);
}
function base(){ return (CFG.url_et_pour_moi || location.href.split("#")[0]); }
function updateShare(){ $("shareUrl").value = base() + "#" + code(); }
function readHash(){
  const m = /^#c-(snc|sc|re|in)-(k|s)-e(\d)-m(\d)-a(\d+)-b(\d+)-g(\d)-(go|e10)-l(\d+)-f(\d+)(?:-y([01])([01]))?$/.exec(location.hash || "");
  if (!m) return;
  st.situation = {snc: "salarie_non_cadre", sc: "salarie_cadre", re: "retraite", in: "independant"}[m[1]];
  st.couple = m[2] === "k"; st.enfants = st.couple ? Math.min(+m[3], 3) : 0; st.moins3 = st.enfants > 0 && m[4] === "1";
  st.revenu1 = +m[5]; st.revenu2 = +m[6]; st.conjointRevenu = st.couple && +m[6] > 0; st.age65 = m[7] === "1";
  st.carburant = m[8] === "go" ? "gazole" : "sp95e10"; st.litres = Math.min(+m[9], 3000); st.facture = Math.min(+m[10], 5000);
  st.y1 = m[11] === "1"; st.y2 = m[12] === "1";
}
$("shareBtn").addEventListener("click", async () => {
  const url = $("shareUrl").value;
  try { if (navigator.share) { await navigator.share({title: document.title, url: url}); $("shareMsg").textContent = "Partage ouvert."; return; } } catch (e) {}
  try { await navigator.clipboard.writeText(url); $("shareMsg").textContent = "Partage natif indisponible ici : lien copié."; } catch (e) { $("shareUrl").select(); $("shareMsg").textContent = "Copiez le lien affiché ci-dessus."; }
});
$("copyBtn").addEventListener("click", async () => { try { await navigator.clipboard.writeText($("shareUrl").value); $("shareMsg").textContent = "Lien copié."; } catch (e) { $("shareUrl").select(); $("shareMsg").textContent = "Copiez le lien affiché ci-dessus."; } });
$("methode").innerHTML = ["Barèmes 2026 officiels : impôt sur le revenu (quotient familial, décote), prime d'activité, allocations familiales, cotisations, CSG et CRDS, CSG des retraités selon le revenu fiscal de référence, droits de succession, TVA et accises.",
  "Seules les mesures dont les paramètres sont publiés sont calculées ; une mesure qui admet plusieurs lectures est calculée pour chacune et affichée en fourchette ; les illustrations sont signalées comme telles.",
  "Chaque mesure est appliquée puis la prime d'activité, les allocations et l'impôt sont recalculés : « ce qui reste vraiment » est le gain net.",
  "Le moteur retrouve les cas-types du rapport et des exemples officiels, et donne les mêmes résultats qu'un second calculateur écrit séparément sur 6 000 situations.",
  "Montants arrondis à 10 €, en année pleine, sans effet sur l'emploi ni sur les prix."].map(x => "<li>" + esc(x) + "</li>").join("");
$("limites").innerHTML = ["Le revenu disponible ne tient pas compte des aides au logement, des revenus du capital ni des dépenses contraintes.", "Les ressources prises en compte par la Caf sont celles de deux ans plus tôt : le calcul utilise vos revenus actuels.", "Les gains d'énergie supposent une baisse de taxe entièrement répercutée dans les prix. Carburant : volumes moyens de 2024 (SDES) au prix moyen de 2026 (gazole 2,06 €/L, SP95-E10 1,94 €/L, provisoire). Électricité et gaz : facture moyenne de 2024 par défaut ; saisissez la vôtre.", "La moyenne nationale du déficit par ménage ne dit rien de la répartition réelle de son financement."].map(x => "<li>" + esc(x) + "</li>").join("");
$("version").textContent = "Données : " + D.meta.version + ". Page générée le " + dfr(CFG.date_generation) + ".";
$("liens").innerHTML = '<li><a href="' + esc(CFG.url_budget) + '">Le budget : annonce, vérification et qualité du chiffrage</a></li><li><a href="' + esc(CFG.url_rapport) + '">Rapport complet</a></li>';

/* ---------- source en un geste ---------- */
let lastF = null;
function openSheet(t, h){ lastF = document.activeElement; $("sheetTitle").textContent = t; $("sheetBody").innerHTML = h; $("sheetBack").hidden = false; $("sheetClose").focus(); }
function closeSheet(){ $("sheetBack").hidden = true; if (lastF) lastF.focus(); }
$("sheetClose").addEventListener("click", closeSheet);
$("sheetBack").addEventListener("click", e => { if (e.target === $("sheetBack")) closeSheet(); });
document.addEventListener("keydown", e => { if (e.key === "Escape" && !$("sheetBack").hidden) closeSheet(); });
document.addEventListener("click", e => {
  const el = e.target.closest("[data-src]"); if (!el || el.closest(".sheet")) return;
  let h = ""; el.dataset.src.split(" ").forEach(id => { const s = SRC[id]; if (s) h += '<div class="s-item"><strong>' + id + ' · ' + esc(s.titre) + '</strong><span class="small muted">' + esc(s.auteur) + ' · ' + esc(dfr(s.date)) + '</span><a href="' + esc(s.url) + '">Ouvrir la source</a></div>'; });
  openSheet("Source", h);
});

readHash(); renderSyn(); renderForm(); compute(); renderT();
$("srcList").innerHTML = Array.from(USED).sort((a, b) => parseInt(a.slice(1)) - parseInt(b.slice(1))).map(id => { const s = SRC[id]; return '<p><strong>' + id + '</strong> · ' + esc(s.titre) + ' · ' + esc(s.auteur) + ' · <a href="' + esc(s.url) + '">lien</a></p>'; }).join("");
})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2], sys.argv[3])
