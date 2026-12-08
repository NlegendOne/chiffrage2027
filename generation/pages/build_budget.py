# -*- coding: utf-8 -*-
"""Génère la page autonome « Le budget » à partir du JSON du simulateur.
Usage : python3 build_budget.py <json> <config_pages.json> <sortie.html>
Une nouvelle version du JSON se republie sans toucher au code : relancer ce script."""
import json, re, sys, datetime
import style_commun


def build(json_path, config_path, out_path):
    data = json.load(open(json_path, encoding="utf-8"))
    cfg = json.load(open(config_path, encoding="utf-8"))
    cfg["date_generation"] = data["meta"]["date_mise_a_jour"]   # date des données, jamais celle de l'horloge : un rejeu redonne les mêmes fichiers
    # Courbe de dette : seulement si au moins trois candidats publient une trajectoire de dette

    def js(o):
        # codes de règles internes en fin de clause (« ; R93 », « ; R83, R89 ») retirés des textes affichés (relecture du 07/12/2026)
        t = re.sub(r" ; R\d{1,3}(?:, R\d{1,3})*(?= ;|\")", "", json.dumps(o, ensure_ascii=False))
        return t.replace("</", "<\\/")

    html = TEMPLATE.replace("/*CSS*/", style_commun.CSS) \
        .replace("/*DATA*/", js(data)).replace("/*CFG*/", js(cfg))
    for bad in ("—", "–"):
        assert bad not in html, "tiret interdit dans la page"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("page écrite :", out_path, len(html) // 1024, "Ko")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Présidentielle 2027 : le budget</title>
<style>/*CSS*/
.mx{overflow-x:auto;-webkit-overflow-scrolling:touch}
.gtab{border-collapse:collapse;width:100%;min-width:520px;font-size:.84rem}
.gtab caption{text-align:left;font-size:.8rem;color:var(--muted);padding-bottom:4px}
.gtab th,.gtab td{border:1px solid var(--line);padding:6px;vertical-align:top;text-align:left}
.gtab thead th,.gtab tbody th{background:var(--track);font-weight:400;font-size:.76rem;color:var(--ink-2)}
.gtab th b{font-size:1rem;color:var(--ink)}
.gtab td a{display:block;color:var(--ink);text-decoration:underline;text-underline-offset:2px;padding:3px 0;min-height:28px}
.gtab td.vide{background:var(--surface)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.gcards{display:grid;gap:12px}
.gc h4{margin:8px 0 2px;font-size:.92rem}
.lts{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.88rem}
.lt{display:inline-block;min-width:1.8em;text-align:center;font-weight:700;border:1.5px solid var(--ink);border-radius:6px;padding:0 5px;margin-left:3px}
.lt.rien{font-weight:400;border-style:dashed}
.note{border-left:3px solid var(--warn);padding-left:8px}
.track .ring{position:absolute;top:8px;width:14px;height:14px;margin-left:-7px;border-radius:50%;border:2px solid var(--ink);background:var(--surface);box-sizing:border-box}
.k-ring{display:inline-block;width:12px;height:12px;border-radius:50%;border:2px solid var(--ink);box-sizing:border-box;vertical-align:-1px;margin-right:6px}
</style>
</head>
<body>
<div class="hero"><header class="top wrap">
  <p class="kicker">Présidentielle 2027 · Programmes économiques</p>
  <h1>Le budget : ce qui est annoncé, ce qui tient</h1>
  <p class="lede">Déficit, dette, promesses chiffrées : chaque programme est confronté aux données officielles. Pour l'effet sur votre foyer, voir la page « Et pour moi ? ».</p>
  <div class="meta-line" id="metaLine"></div>
  <div class="notice" id="incomplet" role="note">
    <p id="incompletTxt"></p>
    <button class="btn" type="button" id="incompletOk">Compris</button>
  </div>
  <div class="strip" id="strip"></div>
</header></div>
<nav class="sections" aria-label="Sections de la page">
  <ul>
    <li><a href="#situation">Point de départ</a></li>
    <li><a href="#qualite">Qualité du chiffrage</a></li>
    <li><a href="#annonce">Annonce et vérification</a></li>
    <li><a href="#vrai">Vrai ou exagéré ?</a></li>
  </ul>
</nav>
<main class="wrap">
  <section class="panel" id="situation" aria-labelledby="h-situation">
    <h2 id="h-situation"><span class="n">1</span>Le point de départ</h2>
    <p class="lede">Les quatre chiffres que tout programme doit affronter. Touchez un chiffre pour voir sa source.</p>
    <div class="tiles" id="tiles"></div>
  </section>

  <section class="panel" id="qualite" aria-labelledby="h-qualite">
    <h2 id="h-qualite"><span class="n">2</span>Qualité du chiffrage : la grille</h2>
    <p class="lede"><strong>La grille juge le chiffrage, pas les mesures ni les candidats : ce qui tient en 2032 après vérification, et si les chiffres vérifiés enjolivent le programme. Elle ne dit pas quel programme est préférable.</strong></p>
    <div class="explain" id="gExplain"></div>
    <div class="mx" id="gMatrix"></div>
    <div class="explain" id="gApart"></div>
    <h3>Le détail, candidat par candidat</h3>
    <p class="small muted">Ordre tiré au hasard à chaque visite.</p>
    <div class="gcards" id="gCards"></div>
  </section>

  <section class="panel" id="annonce" aria-labelledby="h-annonce">
    <h2 id="h-annonce"><span class="n">3</span>Ce qui tient en 2032</h2>
    <p class="lede">Le point plein montre le solde des mesures en 2032 après vérification <span id="tipAnnonce"></span>, sans les mesures juridiquement fragiles ; le rond vide, le même solde avec elles. Un solde positif réduit le déficit. Les montants sont convertis en points de PIB 2026.</p>
    <p class="takeaway">Comment lire : à gauche du zéro, le programme creuse le déficit (lettre D). Les traits marquent la moitié du chemin vers 3 % (lettre B) et le chemin entier (lettre A), soit <span id="needTxt"></span>.</p>
    <p class="calc" id="convGen"></p>
    <div class="legend" aria-hidden="true"><span><span class="k-dot"></span>Sans les mesures fragiles</span><span><span class="k-ring"></span>Avec les mesures fragiles</span><span><span class="k-line" style="border-left-color:var(--mark-2)"></span>Zéro</span><span><span class="k-dash"></span>Moitié du chemin et chemin entier vers 3 %</span></div>
    <div class="chart" id="chartAnnonce"></div>
    <h3>Signe du solde non établi (liste à part)</h3>
    <div class="nc-list" id="ncAnnonce"></div>
  </section>

  <section class="panel" id="vrai" aria-labelledby="h-vrai">
    <h2 id="h-vrai"><span class="n">4</span>Vrai ou exagéré ?</h2>
    <p class="lede">Chaque carte reprend une ligne du fact-check des fiches du rapport : le chiffre du candidat, le repère avec son origine et son année, le verdict et la façon dont la ligne compte dans le solde 2032.</p>
    <div class="distrib" id="distrib" role="group" aria-label="Répartition des verdicts, touchez pour filtrer"></div>
    <div class="dl" id="distribLeg" aria-hidden="true"></div>
    <div class="filters">
      <div class="chips" id="fCand" role="group" aria-label="Filtrer par candidat"></div>
      <div class="chips" id="fVerd" role="group" aria-label="Filtrer par verdict"></div>
    </div>
    <p class="count" id="cardCount" aria-live="polite"></p>
    <div class="cards" id="cards"></div>
  </section>

</main>
<footer class="foot wrap" id="pied">
  <div><h3>Méthode</h3><ol id="methode"></ol></div>
  <div><h3>Limites</h3><ul id="limites"></ul></div>
  <div class="small" id="version"></div>
  <div><h3>Liens</h3><ul id="liens"></ul>
    <details><summary>Toutes les sources citées sur cette page</summary><div class="srclist" id="srcList"></div></details>
  </div>
  <p class="mention">Outil d'information, pas une consigne de vote.</p>
</footer>
<div class="sheet-back" id="sheetBack" hidden>
  <div class="sheet" role="dialog" aria-modal="true" aria-labelledby="sheetTitle" id="sheet">
    <h3 id="sheetTitle">Source</h3>
    <div id="sheetBody"></div>
    <button class="btn" type="button" id="sheetClose">Fermer</button>
  </div>
</div>
<script type="application/json" id="donnees">/*DATA*/</script>
<script type="application/json" id="config">/*CFG*/</script>
<script>
(function(){
"use strict";
const D = JSON.parse(document.getElementById("donnees").textContent);
const CFG = JSON.parse(document.getElementById("config").textContent);
const PIB = D.meta.reference_pib.valeur_md;
const SRC = {}; D.sources.forEach(s => SRC[s.id] = s);
const USED = new Set();
const $ = id => document.getElementById(id);

/* ---------- utilitaires ---------- */
function esc(s){ return String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c])); }
function shuffle(a){ a = a.slice(); for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function fmt(v, dec, sign){
  const p = Math.pow(10, dec);
  const r = Math.floor(Math.abs(v) * p + 0.5) / p;
  let parts = r.toFixed(dec).split(".");
  let s = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, " ") + (parts[1] ? "," + parts[1] : "");
  if (r === 0) return s;
  if (v < 0) return "-" + s;
  return (sign ? "+" : "") + s;
}
function dfr(iso){ if (!iso) return null; const m = /^(\d{4})-(\d{2})(?:-(\d{2}))?$/.exec(iso); if (!m) return iso; return m[3] ? m[3] + "/" + m[2] + "/" + m[1] : m[2] + "/" + m[1]; }
function srcAttr(ids){ ids = (ids || []).filter(Boolean); ids.forEach(i => USED.add(i)); return ids.length ? ' data-src="' + ids.join(" ") + '"' : ""; }
function num(v, dec, o){
  o = o || {};
  if (v === null || v === undefined || Number.isNaN(v)) return nul(o.nul || "nc");
  const calc = o.calc ? ' data-calc="' + esc(o.calc) + '"' : "";
  const lab = esc((o.label ? o.label + " : " : "") + fmt(v, dec, o.sign) + (o.unit ? " " + o.unit : "") + ". Voir la source.");
  return '<button type="button" class="num" aria-label="' + lab + '" data-k="' + esc(o.k) + '" data-d="' + dec + '" data-s="' + (o.sign ? 1 : 0) + '"' + srcAttr(o.src) + calc + '>' + fmt(v, dec, o.sign) + '</button>' + (o.unit ? " " + o.unit : "");
}
const NUL = {nc: "Non chiffré par le candidat", calc: "Non calculable", verif: "Non vérifiable", pub: "Aucune cible publiée"};
function nul(kind){ return '<span class="nul">' + NUL[kind] + '</span>'; }
function t(str, path){ return '<span data-t="' + esc(path) + '">' + esc(str) + '</span>'; }
function srcBtn(ids, label){ ids = (ids || []).filter(Boolean); if (!ids.length) return ""; return '<button type="button" class="src"' + srcAttr(ids) + '>' + esc(label || "Sources") + '</button>'; }
function pts(md){ return md / PIB * 100; }
function get(o, path){ return path.split(".").reduce((a, k) => (a === null || a === undefined) ? a : a[k], o); }
function tip(id){
  return '<span class="tip"><button type="button" class="tip-btn" aria-expanded="false" aria-controls="' + id + '" aria-label="Que veut dire « après vérification » ?">i</button>' +
    '<span class="tip-body" id="' + id + '" hidden role="note">Calcul de l\'auteur du rapport : chaque mesure est comptée à son niveau de 2032, chaque chiffre du candidat confronté à un repère dont l\'origine et l\'année sont données.<br>Ce n\'est ni un chiffrage officiel ni une prévision : un calcul statique, sans gain de croissance.<br>Les mesures juridiquement fragiles sont comptées à part.</span></span>';
}
const STATUT = {declare: "Candidature déclarée", primaire: "Candidature conditionnelle", potentiel: "Candidature non confirmée"};
function who(c, tag){
  const dv = c.date_version_programme || {};
  const d = dv.date ? 'programme du <span data-dt="c:' + c.id + ':date_version_programme.date">' + dfr(dv.date) + '</span>' : "version non datée";
  const id = "v-" + c.id + "-" + tag;
  return '<div class="who"><strong>' + t(c.nom, "c:" + c.id + ":nom") + '</strong><span class="ver"><button type="button" class="num" data-sheet="' + id + '">' + d + '</button> · ' + esc(STATUT[c.statut] || c.statut) + '</span></div>' +
    '<template id="' + id + '"><p>' + t(dv.libelle || "", "c:" + c.id + ":date_version_programme.libelle") + '</p></template>';
}

/* ---------- en-tête ---------- */
const CANDS = shuffle(D.candidats.filter(c => c.grille && c.grille.liste_a_part !== null));
const GRID = CANDS.filter(c => c.grille.liste_a_part === false), APART = CANDS.filter(c => c.grille.liste_a_part === true);
const HORS = D.candidats.filter(c => !c.grille || (c.grille.liste_a_part === null && !c.grille.retire));
const nTot = CANDS.length, nGrid = GRID.length, nApart = APART.length;
const nConf = GRID.reduce((a, c) => a + c.grille.il_dit_vrai.lignes_confrontees, 0);
const nFrag = GRID.reduce((a, c) => a + c.grille.ca_tient.mesures_fragiles.length, 0);
$("metaLine").innerHTML = '<span>Analyse du <span data-dt="r:meta.date_recherche">' + dfr(D.meta.date_recherche) + '</span></span><span>Données version ' + t(D.meta.version.split(" ")[0], "r:meta.version:0") + '</span><span><a href="' + esc(CFG.url_rapport) + '">Rapport complet</a></span><span>' + (CFG.url_et_pour_moi ? '<a href="' + esc(CFG.url_et_pour_moi) + '">Et pour moi ?</a>' : 'Et pour moi ? (bientôt)') + '</span>';
$("incompletTxt").innerHTML = '<strong>Données incomplètes.</strong> Sur ' + num(nTot, 0, {k: "cnt:total"}) + ' candidats analysés, ' + num(nGrid, 0, {k: "cnt:grille"}) + ' ont un solde 2032 reconstitué mesure par mesure ; ' + num(nApart, 0, {k: "cnt:apart"}) + ' sont en liste à part, faute de montants suffisants. Plusieurs programmes sont incomplets ou non officialisés : chaque fiche le dit.';
$("incompletOk").addEventListener("click", () => { $("incomplet").hidden = true; });
$("strip").innerHTML = [[nTot, "cnt:total", "candidats analysés"], [nGrid, "cnt:grille", "placés sur la grille"], [nConf, "cnt:conf", "montants confrontés à un repère"], [nFrag, "cnt:frag", "mesures juridiquement fragiles"]]
  .map(x => '<div class="st"><b>' + num(x[0], 0, {k: x[1]}) + '</b><span>' + x[2] + '</span></div>').join("");

/* ---------- 1. tuiles ---------- */
(function(){
  const P = D.situation_depart.precisions;
  function per(x){ return x && x.periode ? (/^\d{4}-\d{2}-\d{2}$/.test(x.periode) ? "au " + dfr(x.periode) : x.periode) : ""; }
  const tiles = [
    {lab: "Déficit public", v: P.deficit_pct_pib, k: "r:situation_depart.precisions.deficit_pct_pib.valeur", dec: 1, unit: "% du PIB",
     sub: 'Prévision 2026 : ' + num(P.deficit_2026_prevision_pct_pib.valeur, 1, {k: "r:situation_depart.precisions.deficit_2026_prevision_pct_pib.valeur", unit: "%", src: [P.deficit_2026_prevision_pct_pib.source]}),
     exp: "Ce que l'État, la Sécurité sociale et les collectivités dépensent de plus qu'ils ne perçoivent en un an, rapporté à la richesse produite.",
     mini: gauge(P.deficit_pct_pib.valeur, 7, D.meta.engagement_europeen.deficit_cible_pct_pib, 'Repère : ' + num(D.meta.engagement_europeen.deficit_cible_pct_pib, 0, {k: "r:meta.engagement_europeen.deficit_cible_pct_pib", unit: "%", src: D.meta.engagement_europeen.sources}) + ' (engagement européen, trait pointillé)')},
    {lab: "Dette publique", v: P.dette_pct_pib, k: "r:situation_depart.precisions.dette_pct_pib.valeur", dec: 1, unit: "% du PIB",
     sub: 'Soit ' + num(P.dette_mds.valeur, 1, {k: "r:situation_depart.precisions.dette_mds.valeur", unit: "Md€", src: [P.dette_mds.source]}),
     exp: "Le stock des déficits passés. Il baisse en proportion du PIB seulement si le déficit passe sous le niveau qui la stabilise.",
     mini: gauge(P.dette_pct_pib.valeur, 140, P.dette_2027_prevision_pct_pib.valeur, 'Prévision 2027 : ' + num(P.dette_2027_prevision_pct_pib.valeur, 1, {k: "r:situation_depart.precisions.dette_2027_prevision_pct_pib.valeur", unit: "%", src: [P.dette_2027_prevision_pct_pib.source]}) + ' (trait pointillé)')},
    {lab: "Charge de la dette", v: P.charge_dette_mds, k: "r:situation_depart.precisions.charge_dette_mds.valeur", dec: 0, unit: "Md€",
     sub: 'Prévue en 2027 : ' + num(P.charge_dette_2027_mds.valeur, 0, {k: "r:situation_depart.precisions.charge_dette_2027_mds.valeur", unit: "Md€", src: [P.charge_dette_2027_mds.source]}),
     exp: "Les intérêts versés chaque année aux prêteurs. Elle augmente quand la dette grossit ou quand les taux montent.",
     mini: pair([["2026", P.charge_dette_mds.valeur, "r:situation_depart.precisions.charge_dette_mds.valeur", P.charge_dette_mds.source, 0, "Md€"], ["2027", P.charge_dette_2027_mds.valeur, "r:situation_depart.precisions.charge_dette_2027_mds.valeur", P.charge_dette_2027_mds.source, 0, "Md€"]])},
    {lab: "Taux d'emprunt à 10 ans (OAT)", v: P.taux_oat10, k: "r:situation_depart.precisions.taux_oat10.valeur", dec: 2, unit: "%",
     sub: 'Écart avec l\'Allemagne : ' + num(P.ecart_oat_bund_pb.valeur, 1, {k: "r:situation_depart.precisions.ecart_oat_bund_pb.valeur", unit: "points de base", src: [P.ecart_oat_bund_pb.source]}),
     exp: "Le taux auquel l'État emprunte sur dix ans. Il fixe le coût des nouvelles dettes ; l'écart avec l'Allemagne sert de repère du risque perçu par les prêteurs.",
     mini: pair([["France", P.taux_oat10.valeur, "r:situation_depart.precisions.taux_oat10.valeur", P.taux_oat10.source, 2, "%"], ["Allemagne", P.taux_bund10.valeur, "r:situation_depart.precisions.taux_bund10.valeur", P.taux_bund10.source, 2, "%"]])}
  ];
  function gauge(v, max, mk, cap){ return '<div class="mini"><div class="gauge" aria-hidden="true"><span class="fill" style="width:' + Math.min(100, v / max * 100) + '%"></span><span class="mk" style="left:' + (mk / max * 100) + '%"></span></div><span>' + cap + '</span></div>'; }
  function pair(rows){ const mx = Math.max(...rows.map(r => r[1])); return '<div class="mini pair">' + rows.map((r, i) => '<span>' + r[0] + '</span><i class="' + (i ? "alt" : "") + '" style="width:' + (r[1] / mx * 100) + '%" aria-hidden="true"></i><span>' + num(r[1], r[4], {k: r[2], unit: r[5], src: [r[3]]}) + '</span>').join("") + '</div>'; }
  $("tiles").innerHTML = tiles.map(x => '<div class="card tile"><span class="lab">' + x.lab + '</span><span class="big">' + num(x.v.valeur, x.dec, {k: x.k, src: [x.v.source], label: x.lab}) + '</span><span class="small">' + x.unit + '</span><span class="per">' + esc(per(x.v)) + ' · ' + srcBtn([x.v.source], "Source " + x.v.source) + '</span><span class="per">' + x.sub + '</span>' + x.mini + '<p class="exp">' + x.exp + '</p></div>').join("");
})();

/* ---------- échelle commune ---------- */
function scale(values){
  let lo = Math.floor(Math.min(0, ...values)), hi = Math.ceil(Math.max(0, ...values));
  if (hi - lo < 2) hi = lo + 2;
  return {lo: lo, hi: hi, x: v => (v - lo) / (hi - lo) * 100};
}
function axisRow(sc, cap){
  const step = (sc.hi - sc.lo) > 8 ? 2 : 1;
  let h = '<div class="axis-row"><div class="axis" aria-hidden="true">';
  for (let v = sc.lo; v <= sc.hi; v++) if (v % step === 0) h += '<span style="left:' + sc.x(v) + '%">' + (v > 0 ? "+" : "") + (v < 0 ? "-" + Math.abs(v) : v) + '</span>';
  return h + '</div></div><p class="axis-cap">' + cap + '</p>';
}
function ticks(sc){ let h = ""; for (let v = sc.lo; v <= sc.hi; v++) h += v === 0 ? '<span class="zero" style="left:calc(' + sc.x(0) + '% - 1px)"></span>' : '<span class="tick" style="left:' + sc.x(v) + '%"></span>'; return h; }

const GM = D.meta.grille, CH = GM.ca_tient, PT = CH.point_de_pib_md, CHEMIN = CH.chemin_md;
const SHORT = c => c.nom.replace(/^\S+\s/, "");
function lettre(l, cls){ return '<span class="lt' + (cls ? " " + cls : "") + '">' + esc(l) + '</span>'; }
function ptu(v){ return Math.abs(v) >= 1.95 ? "points de PIB" : "point de PIB"; }
function vraiTxt(g){ return g.il_dit_vrai.rien_a_verifier ? "rien à vérifier" : g.il_dit_vrai.lettre; }

/* ---------- 2. la grille ---------- */
(function(){
  const S = CH.seuils, V = GM.il_dit_vrai.seuils;
  $("gExplain").innerHTML =
    '<p><strong>Ça tient</strong> : le solde des mesures en 2032, après vérification, comparé au chemin entre le déficit de 2026 et 3 % du PIB en 2032, soit ' + num(CHEMIN, 2, {k: "r:meta.grille.ca_tient.chemin_md"}) + ' Md€ (2,4 points de PIB à ' + num(PT, 1, {k: "r:meta.grille.ca_tient.point_de_pib_md"}) + ' Md€ le point). A : ' + esc(S.A) + ' ; B : ' + esc(S.B) + ' ; C : ' + esc(S.C) + ' ; D : ' + esc(S.D) + '. ' + esc(CH.fragiles) + '</p>' +
    '<p><strong>Il dit vrai</strong> : ' + esc(GM.il_dit_vrai.definition.charAt(0).toLowerCase() + GM.il_dit_vrai.definition.slice(1)) + ' A : ' + esc(V.A) + ' ; B : ' + esc(V.B) + ' ; C : ' + esc(V.C) + ' ; D : ' + esc(V.D) + '. Avec ' + esc(GM.il_dit_vrai.rien_a_verifier) + ' : « rien à vérifier ».</p>' +
    '<details><summary>Les règles de calcul</summary><ul>' + GM.regles.map(r => '<li>' + esc(r) + '</li>').join("") + '</ul><p class="small">' + esc(GM.transparence) + ' ' + esc(GM.decisions) + '</p></details>';
  const cols = ["A", "B", "C", "D", "rien à vérifier"], rows = ["A", "B", "C", "D"];
  let h = '<table class="gtab"><caption>Position de chaque programme sur les deux axes (ordre aléatoire dans chaque case)</caption><thead><tr><th scope="col"><span class="sr">Ça tient, puis Il dit vrai</span></th>' +
    cols.map(c => '<th scope="col">Il dit vrai<br><b>' + (c === "rien à vérifier" ? "Rien à vérifier" : c) + '</b></th>').join("") + '</tr></thead><tbody>';
  rows.forEach(r => {
    h += '<tr><th scope="row">Ça tient<br><b>' + r + '</b></th>' + cols.map(col => {
      const inC = GRID.filter(c => c.grille.ca_tient.lettre === r && vraiTxt(c.grille) === col);
      return '<td' + (inC.length ? '' : ' class="vide"') + '>' + inC.map(c => '<a href="#g-' + c.id + '">' + esc(SHORT(c)) + (c.grille.indicatif ? '<sup>*</sup>' : '') + '</a>').join("") + '</td>';
    }).join("") + '</tr>';
  });
  h += '</tbody></table>';
  const ind = GRID.filter(c => c.grille.indicatif);
  if (ind.length) h += '<p class="small">* ' + ind.map(c => esc(SHORT(c)) + ' : ' + t(c.grille.indicatif, "g:" + c.id + ":indicatif")).join(" ; ") + '.</p>';
  $("gMatrix").innerHTML = h;
  $("gApart").innerHTML = '<p><strong>Liste à part</strong> (signe du solde non établi : moins de trois mesures chiffrées ou chiffrables) : ' + APART.map(c => esc(c.nom) + ' (' + t(c.grille.motif || "", "g:" + c.id + ":motif") + ')').join(" ; ") + '.' +
    (HORS.length ? ' Hors grille : ' + HORS.map(c => esc(c.nom) + ' (' + t(c.grille ? c.grille.motif : "", "g:" + c.id + ":motif") + ')').join(", ") + '.' : '') + '</p>';
  const md = (c, path, dec, o) => num(get(c.grille, path), dec, Object.assign({k: "g:" + c.id + ":" + path}, o || {}));
  function card(c){
    const g = c.grille, ct = g.ca_tient, vr = g.il_dit_vrai, tr = g.transparence, K = "g:" + c.id + ":";
    let h = '<article class="card gc" id="g-' + c.id + '">' + who(c, "g");
    if (c.mention_programme) h += '<p class="small note">' + t(c.mention_programme, "c:" + c.id + ":mention_programme") + '</p>';
    h += '<div class="lts"><span>Ça tient ' + lettre(ct.lettre) + '</span><span>Il dit vrai ' + lettre(vraiTxt(g), vr.rien_a_verifier ? "rien" : "") + '</span><span>Transparence ' + num(tr.oui, 0, {k: K + "transparence.oui"}) + ' sur ' + num(tr.sur, 0, {k: K + "transparence.sur"}) + '</span></div>';
    h += '<h4>Ça tient</h4><p>Solde des mesures en 2032, après vérification : ' + md(c, "ca_tient.solde_2032_md", 1, {sign: true, unit: "Md€", calc: "somme des lignes de la fiche, mesures fragiles exclues (calcul de l\'auteur)"}) + ', soit ' + md(c, "ca_tient.solde_2032_points", 1, {sign: true, unit: ptu(ct.solde_2032_points), calc: fmt(ct.solde_2032_md, 2) + " ÷ " + fmt(PT, 1) + " = " + fmt(ct.solde_2032_points, 2)}) +
      (ct.part_du_chemin !== null ? ', ' + num(ct.part_du_chemin * 100, 0, {k: "gpc:" + c.id + ":ca_tient.part_du_chemin", unit: "%", calc: fmt(ct.solde_2032_md, 2) + " ÷ " + fmt(CHEMIN, 2)}) + ' du chemin vers 3 %' : '') + '.';
    if (ct.mesures_fragiles.length) h += ' Avec les mesures juridiquement fragiles : ' + md(c, "ca_tient.solde_avec_fragiles_md", 1, {sign: true, unit: "Md€"}) + ', lettre ' + lettre(ct.lettre_avec_fragiles) + '.</p><p class="small">Mesures fragiles : ' + ct.mesures_fragiles.map((f, i) => t(f.mesure, K + "ca_tient.mesures_fragiles." + i + ".mesure") + ' (' + md(c, "ca_tient.mesures_fragiles." + i + ".montant_md", 1, {unit: "Md€"}) + ')').join(" ; ") + '.</p>';
    else h += ' Aucune mesure juridiquement fragile.</p>';
    if (ct.variantes_qui_changent_la_lettre.length) h += '<p class="small"><strong>Choix qui changent la lettre</strong> : ' + ct.variantes_qui_changent_la_lettre.map((v, i) => t(v.variante, K + "ca_tient.variantes_qui_changent_la_lettre." + i + ".variante") + ', ' + md(c, "ca_tient.variantes_qui_changent_la_lettre." + i + ".solde_md", 1, {sign: true, unit: "Md€"}) + ' et lettre ' + lettre(v.lettre) + (ct.mesures_fragiles.length ? ' (avec les mesures fragiles : ' + lettre(v.lettre_avec_fragiles) + ')' : '')).join(" ; ") + '.</p>';
    h += '<h4>Il dit vrai</h4>';
    h += vr.rien_a_verifier ? '<p>Rien à vérifier : ' + md(c, "il_dit_vrai.lignes_confrontees", 0) + ' montant' + (vr.lignes_confrontees > 1 ? 's' : '') + ' confronté' + (vr.lignes_confrontees > 1 ? 's' : '') + ' à un repère, moins de 3.</p>'
      : '<p>Écarts qui enjolivent le programme : ' + md(c, "il_dit_vrai.ecarts_md", 2, {unit: "Md€"}) + ' sur ' + md(c, "il_dit_vrai.montant_confronte_md", 1, {unit: "Md€"}) + ' confrontés (' + md(c, "il_dit_vrai.lignes_confrontees", 0) + ' lignes), soit ' + num(vr.taux * 100, 1, {k: "gpc:" + c.id + ":il_dit_vrai.taux", unit: "%", calc: vr.calcul}) + '.</p>';
    h += '<details><summary>Transparence : ' + tr.oui + ' critère' + (tr.oui > 1 ? 's' : '') + ' sur ' + tr.sur + '</summary><ul class="chk">' + tr.criteres.map((x, i) => '<li><span class="yn' + (x.oui ? '' : ' no') + '">' + (x.oui ? 'Oui' : 'Non') + '</span> <strong>' + t(x.critere, K + "transparence.criteres." + i + ".critere") + '</strong> : ' + t(x.justification || "", K + "transparence.criteres." + i + ".justification") + '</li>').join("") + '</ul></details>';
    if (g.remarques.length) h += '<p class="small muted">' + g.remarques.map((r, i) => t(r, K + "remarques." + i)).join(" ") + '</p>';
    h += '<p class="small">' + srcBtn(g.documents_lus, "Documents lus") + ' <a href="' + esc(CFG.url_rapport) + '">Fiche complète dans le rapport</a></p></article>';
    return h;
  }
  $("gCards").innerHTML = GRID.map(card).join("");
})();

/* ---------- 3. ce qui tient en 2032 ---------- */
(function(){
  $("tipAnnonce").innerHTML = tip("tip-annonce");
  $("convGen").innerHTML = 'Conversion : montant en Md€ ÷ ' + num(PT, 1, {k: "r:meta.grille.ca_tient.point_de_pib_md"}) + ' Md€ (un point de PIB 2026) = points de PIB.';
  const half = CHEMIN / 2 / PT, full = CHEMIN / PT;
  $("needTxt").innerHTML = num(full, 1, {k: "need:full", unit: "points de PIB", calc: fmt(CHEMIN, 2) + " ÷ " + fmt(PT, 1) + " = " + fmt(full, 2)}) + ' (de 5,4 % du PIB en 2026 à 3 % en 2032)';
  const vals = [full];
  GRID.forEach(c => vals.push(c.grille.ca_tient.solde_2032_points, c.grille.ca_tient.solde_avec_fragiles_points));
  const sc = scale(vals);
  let h = axisRow(sc, "Points de PIB 2026, solde des mesures en 2032");
  GRID.forEach(c => {
    const ct = c.grille.ca_tient, a = ct.solde_2032_points, b = ct.solde_avec_fragiles_points, K = "g:" + c.id + ":";
    const tr = '<div class="track">' + ticks(sc) +
      '<span class="need" style="left:' + sc.x(full) + '%" aria-hidden="true"></span><span class="need pi" style="left:' + sc.x(half) + '%" aria-hidden="true"></span>' +
      (b !== a ? '<span class="ring" style="left:' + sc.x(b) + '%" aria-hidden="true"></span>' : '') +
      '<span class="dot" style="left:' + sc.x(a) + '%" aria-hidden="true"></span></div>';
    h += '<div class="row card">' + who(c, "a") + tr +
      '<dl class="vals"><div><dt>Sans les mesures fragiles</dt><dd>' + num(ct.solde_2032_md, 1, {k: K + "ca_tient.solde_2032_md", sign: true, unit: "Md€"}) + ' = ' + num(a, 1, {k: K + "ca_tient.solde_2032_points", sign: true, unit: ptu(a)}) + ', lettre ' + lettre(ct.lettre) + '</dd></div>' +
      '<div><dt>Avec les mesures fragiles</dt><dd>' + num(ct.solde_avec_fragiles_md, 1, {k: K + "ca_tient.solde_avec_fragiles_md", sign: true, unit: "Md€"}) + ' = ' + num(b, 1, {k: K + "ca_tient.solde_avec_fragiles_points", sign: true, unit: ptu(b)}) + ', lettre ' + lettre(ct.lettre_avec_fragiles) + '</dd></div></dl>' +
      (c.mention_programme ? '<p class="small note">' + t(c.mention_programme, "c:" + c.id + ":mention_programme") + '</p>' : '') + '</div>';
  });
  $("chartAnnonce").innerHTML = h;
  $("ncAnnonce").innerHTML = APART.map(c => '<div class="card row">' + who(c, "b") + '<p class="small">' + t(c.grille.motif || "", "g:" + c.id + ":motif") + '. Solde : ' + nul("calc") + '.</p>' + (c.grille.documents_lus && c.grille.documents_lus.length ? '<p class="small">' + srcBtn(c.grille.documents_lus, "Documents lus") + '</p>' : '') + '</div>').join("");
})();

/* ---------- 4. vrai ou exagéré ? ---------- */
(function(){
  const VERD = [["cohérent", "✓", "v-coherent", "c-ok"], ["favorable au solde", "+", "v-coherent", "c-ok"], ["surestimé", "▲", "v-surestime", "c-over"], ["sous-estimé", "▼", "v-sous-estime", "c-under"], ["à risque", "!", "v-a-risque", "c-risk"], ["non vérifiable", "?", "v-non-verifiable", "c-nv"]];
  const VM = {}; VERD.forEach(v => VM[v[0]] = v);
  const items = [];
  CANDS.forEach(c => (c.lignes_verifiees || []).forEach((m, i) => items.push({c: c, m: m, i: i})));
  const cands = CANDS.filter(c => (c.lignes_verifiees || []).length);
  let fc = "tous", fv = "tous";
  const cap = s => esc(s.charAt(0).toUpperCase() + s.slice(1));
  function chips(el, list, cur, attr){
    el.innerHTML = list.map(x => '<button type="button" class="chip" data-' + attr + '="' + esc(x[0]) + '" aria-pressed="' + (x[0] === cur) + '">' + x[1] + '</button>').join("");
  }
  function cardHtml(o){
    const c = o.c, m = o.m, p = "lv:" + c.id + ":" + o.i + ":", vm = VM[m.categorie];
    const orig = m.origine_comparaison ? t(m.origine_comparaison, p + "origine_comparaison") + (m.annee_comparaison ? ', ' + t(m.annee_comparaison, p + "annee_comparaison") : '') : '';
    return '<article class="card s-' + vm[2].slice(2) + '">' + who(c, "c" + o.i) + '<p class="mes">' + t(m.mesure, p + "mesure") + '</p><dl>' +
      '<div><dt>Chiffre du candidat</dt><dd>' + (m.chiffre_candidat_md !== null && m.chiffre_candidat_md !== undefined ? num(m.chiffre_candidat_md, 1, {k: p + "chiffre_candidat_md", unit: "Md€"}) + (m.nature ? ' (' + t(m.nature, p + "nature") + ')' : '') : nul("nc")) + '</dd></div>' +
      '<div><dt>Repère</dt><dd>' + (m.repere ? t(m.repere, p + "repere") : '<span class="nul">Aucun repère public</span>') + (orig ? '<br><small>Origine : ' + orig + '</small>' : '') + '</dd></div>' +
      '<div><dt>Verdict</dt><dd><span class="verdict ' + vm[2] + '"><span class="sym" aria-hidden="true">' + vm[1] + '</span>' + cap(m.verdict) + '</span>' + (m.fragile ? ' <span class="badge">juridiquement fragile</span>' : '') + '</dd></div>' +
      '<div><dt>Dans le solde 2032</dt><dd>' + (m.traitement_solde_2032 ? t(m.traitement_solde_2032, p + "traitement_solde_2032") : '') + '</dd></div></dl>' +
      (c.mention_programme ? '<p class="small muted">' + t(c.mention_programme, "c:" + c.id + ":mention_programme") + '</p>' : '') + '</article>';
  }
  function render(){
    const sel = items.filter(o => (fc === "tous" || o.c.id === fc) && (fv === "tous" || o.m.categorie === fv));
    $("cards").innerHTML = sel.map(cardHtml).join("");
    $("cardCount").textContent = sel.length + (sel.length > 1 ? " lignes affichées" : " ligne affichée") + (fc === "tous" && fv === "tous" ? ", tous candidats confondus" : "");
    const base = items.filter(o => fc === "tous" || o.c.id === fc);
    $("distrib").innerHTML = VERD.map(v => { const n = base.filter(o => o.m.categorie === v[0]).length; return n ? '<button type="button" class="' + v[3] + '" style="flex:' + n + '" data-v="' + v[0] + '" aria-pressed="' + (fv === v[0]) + '" aria-label="' + esc(v[0] + " : " + n) + '"><span aria-hidden="true">' + v[1] + " " + n + '</span></button>' : ""; }).join("");
    $("distribLeg").innerHTML = VERD.map(v => '<span><i class="' + v[3] + '"></i>' + cap(v[0]) + '</span>').join("");
    chips($("fCand"), [["tous", "Tous les candidats"]].concat(cands.map(c => [c.id, esc(c.nom)])), fc, "c");
    chips($("fVerd"), [["tous", "Tous les verdicts"]].concat(VERD.map(v => [v[0], '<span aria-hidden="true">' + v[1] + '</span> ' + cap(v[0]) + ' (' + items.filter(o => o.m.categorie === v[0] && (fc === "tous" || o.c.id === fc)).length + ')'])), fv, "v");
  }
  $("fCand").addEventListener("click", e => { const b = e.target.closest("[data-c]"); if (b){ fc = b.getAttribute("data-c"); render(); } });
  $("distrib").addEventListener("click", e => { const b = e.target.closest("[data-v]"); if (b){ fv = (fv === b.getAttribute("data-v")) ? "tous" : b.getAttribute("data-v"); render(); } });
  $("fVerd").addEventListener("click", e => { const b = e.target.closest("[data-v]"); if (b){ fv = b.getAttribute("data-v"); render(); } });
  render();
})();

/* ---------- pied de page ---------- */
$("methode").innerHTML = [
  "Sources : documents des candidats lus en entier ou page par page (liste par fiche dans le rapport), données officielles (Insee, Haut Conseil des finances publiques, Cour des comptes, lois de finances) et chiffrages de tiers, chacun avec son année.",
  "Chaque mesure est comptée à son niveau de 2032 ; chaque montant du candidat est confronté à un repère quand il en existe un, et l'écart retenu est le plus favorable au candidat.",
  "Lignes floues et totaux non détaillés non crédités ; coûts annoncés sans financement comptés en entier ; mesures juridiquement fragiles comptées à part.",
  "Conversion en points de PIB : montant en Md€ ÷ " + fmt(PT, 1) + " Md€ (un point de PIB 2026).",
  "Calcul statique : ni gain de croissance, ni effet sur les comportements, ni effet sur les taux d'intérêt."
].map(x => "<li>" + esc(x) + "</li>").join("");
$("limites").innerHTML = [
  "Le repère commun (3 % de déficit en 2032) est un parti pris : il juge chaque programme à l'aune de l'engagement européen, pas de ses propres objectifs.",
  "Plusieurs programmes sont incomplets, non officialisés ou anciens (Zemmour, Roussel) : la fiche le signale.",
  "Les verdicts et les chiffrages de l'auteur sont la part subjective du travail ; une relecture indépendante est prévue.",
  "Les choix du 15/11/2026 ont été arbitrés après avoir vu les résultats : ils sont datés, et la lettre obtenue avec l'autre choix est donnée quand elle diffère.",
  "Les programmes évoluent : chaque fiche indique la version analysée."
].map(x => "<li>" + esc(x) + "</li>").join("");
$("version").innerHTML = 'Données : ' + t(D.meta.version, "r:meta.version") + '. Page générée le <span data-dt="cfg:date_generation">' + dfr(CFG.date_generation) + '</span>.';
$("liens").innerHTML = '<li>' + (CFG.url_et_pour_moi ? '<a href="' + esc(CFG.url_et_pour_moi) + '">Et pour moi ? Effet des programmes sur votre foyer</a>' : 'Et pour moi ? Effet des programmes sur votre foyer (bientôt)') + '</li><li><a href="' + esc(CFG.url_rapport) + '">Rapport complet</a></li>';
$("srcList").innerHTML = Array.from(USED).sort((a, b) => parseInt(a.slice(1)) - parseInt(b.slice(1))).map(id => { const s = SRC[id]; return s ? '<p><strong>' + id + '</strong> · ' + esc(s.titre) + ' · ' + esc(s.auteur) + ' · ' + esc(dfr(s.date) || s.date) + ' · <a href="' + esc(s.url) + '">lien</a></p>' : ""; }).join("");

/* ---------- source en un geste ---------- */
let lastFocus = null;
function openSheet(title, html){
  lastFocus = document.activeElement;
  $("sheetTitle").textContent = title; $("sheetBody").innerHTML = html; $("sheetBack").hidden = false; $("sheetClose").focus();
}
function closeSheet(){ $("sheetBack").hidden = true; if (lastFocus) lastFocus.focus(); }
$("sheetClose").addEventListener("click", closeSheet);
$("sheetBack").addEventListener("click", e => { if (e.target === $("sheetBack")) closeSheet(); });
document.addEventListener("keydown", e => { if (e.key === "Escape" && !$("sheetBack").hidden) closeSheet(); });
document.addEventListener("click", e => {
  const tb = e.target.closest(".tip-btn");
  if (tb){ const b = $(tb.getAttribute("aria-controls")); b.hidden = !b.hidden; tb.setAttribute("aria-expanded", String(!b.hidden)); return; }
  document.querySelectorAll(".tip-body:not([hidden])").forEach(x => { x.hidden = true; const bt = document.querySelector('[aria-controls="' + x.id + '"]'); if (bt) bt.setAttribute("aria-expanded", "false"); });
  const sh = e.target.closest("[data-sheet]");
  if (sh){ openSheet("Version analysée", $(sh.getAttribute("data-sheet")).innerHTML); return; }
  const el = e.target.closest("[data-src],[data-calc]");
  if (!el || el.closest(".sheet")) return;
  let html = "";
  if (el.dataset.calc) html += '<p class="s-calc">Calcul : ' + esc(el.dataset.calc) + '</p>';
  (el.dataset.src || "").split(" ").filter(Boolean).forEach(id => { const s = SRC[id]; if (s) html += '<div class="s-item"><strong>' + id + ' · ' + esc(s.titre) + '</strong><span class="small muted">' + esc(s.auteur) + ' · ' + esc(dfr(s.date) || s.date) + '</span><a href="' + esc(s.url) + '">Ouvrir la source</a></div>'; });
  if (!html) html = '<p>Calcul ou donnée de l\'auteur, sans source externe.</p>';
  openSheet(el.dataset.src ? "Source" : "Calcul", html);
});
})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2], sys.argv[3])
