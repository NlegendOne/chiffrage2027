# -*- coding: utf-8 -*-
"""Axe « Et le déficit ? » dans la page « Le budget » (choix de l'auteur du 08/12/2026 ; règles au registre du même jour).
Passe jouée après la passe de design (build_pages_v3.py) et avant le tableau statique. Elle ne change que l'affichage de l'axe :
 - les libellés de sorties/axe_deficit.json sont embarqués tels quels (bloc JSON « axe ») et affichés sans être recomposés,
   chacun dans un élément [data-ax] que le contrôle de la page relit contre le fichier ;
 - les lettres A à D de l'axe ne sont plus affichées ; la grille se range par niveau (sous 3 %, réduit, inchangé, creuse) ;
 - une liste fermée de retouches (RETOUCHES), chacune exacte et présente le nombre de fois attendu.
Les blocs de données de la page (donnees, mesures, sources) restent identiques à l'octet près : contrôlé ici.
Usage : python3 generation/pages/axe_pages.py <axe_deficit.json> <le-budget.html>"""
import hashlib, json, re, sys

JS_AXE = r"""const AXE = JSON.parse(document.getElementById("axe").textContent), AX = id => AXE.candidats[id];
// Textes de l'axe « Et le déficit ? » : lus tels quels, jamais recomposés ; [data-ax] dit d'où vient chaque texte.
function ax(c, champ){ const v = champ.split(".").reduce((o, k) => o === null || o === undefined ? o : o[k], AX(c.id)); return v === null || v === undefined ? '' : '<span class="ax" data-ax="' + c.id + ':' + champ + '">' + esc(v) + '</span>'; }
function axRes(c){ return AX(c.id).reserves.map((r, i) => ' ' + ax(c, "reserves." + i + ".texte")).join(""); }
const NIV = [["sous 3 %", "Ramène le déficit sous 3 %"], ["réduit", "Réduit le déficit"], ["inchangé", "Laisse le déficit inchangé"], ["creuse", "Creuse le déficit"]];
"""

REPONSE = r"""(function(){
  const n = {}; NIV.forEach(x => { n[x[0]] = GRID.filter(c => AX(c.id).niveau === x[0]).length; });
  const k = l => '<span class="val" data-k="cnt:axe:' + l + '">' + n[l] + '</span>';
  const parts = [];
  if (n["réduit"]) parts.push(k("réduit") + (n["réduit"] > 1 ? " le réduisent" : " le réduit"));
  if (n["inchangé"]) parts.push(k("inchangé") + (n["inchangé"] > 1 ? " le laissent inchangé" : " le laisse inchangé"));
  if (n["creuse"]) parts.push(k("creuse") + (n["creuse"] > 1 ? " le creusent" : " le creuse"));
  const nAnn = GRID.filter(c => c.grille.ca_tient.annonce.solde_md !== null && c.grille.ca_tient.annonce.solde_md >= D.meta.grille.ca_tient.chemin_md).length;
  $("answer").innerHTML = 'Sur leurs propres chiffres, ' + (nAnn ? '<span class="val" data-k="cnt:annonce_a">' + nAnn + '</span>' + (nAnn > 1 ? " programmes ramèneraient" : " programme ramènerait") : "aucun programme ne ramènerait") + ' le déficit sous 3 % en 2032. Après vérification, ' + (n["sous 3 %"] ? k("sous 3 %") + (n["sous 3 %"] > 1 ? " programmes le ramènent" : " programme le ramène") : "aucun ne le ramène") + '.' + (parts.length ? ' ' + parts.join(", ") + '.' : '');
})();"""

GRILLE = r"""(function(){
  const cols = ["A", "B", "C", "D", "rien à vérifier"], rows = NIV.filter(x => x[0] !== "inchangé" || GRID.some(c => AX(c.id).niveau === "inchangé"));
  const inCase = (r, col) => GRID.filter(c => AX(c.id).niveau === r && vraiTxt(c.grille) === col);
  // part du chemin vers 3 % : jauge avec un repère à la moitié, et le texte de la part (programmes qui réduisent le déficit sans le ramener sous 3 %)
  const jauge = c => AX(c.id).niveau !== "réduit" ? '' : ' <span class="gj"><span class="gj-t" aria-hidden="true"><i style="width:' + (AX(c.id).part_du_chemin_pct || 1) + '%"></i></span>' + ax(c, "part_du_chemin_texte") + '</span>';
  const nom = c => '<a href="#g-' + c.id + '">' + esc(SHORT(c)) + '</a>' + (AX(c.id).montant_texte ? ' <span class="gm">' + ax(c, "montant_texte") + '</span>' : '') + jauge(c) + (AX(c.id).reserves.length ? ' <span class="gr">' + axRes(c).trim() + '</span>' : '') + (c.grille.indicatif ? ' <span class="ind">(indicatif)</span>' : '');
  $("gRows").innerHTML = rows.map(r => {
    const groups = cols.map(col => {
      const inC = inCase(r[0], col);
      return inC.length ? '<div class="ggroup"><span class="gv">' + (col === "rien à vérifier" ? "Trop peu de chiffres vérifiables" : mot(col)) + '</span><span class="gnames">' + inC.map(c => '<span class="gi">' + nom(c) + '</span>').join("") + '</span></div>' : '';
    }).join("");
    return '<li class="grow" data-niv="' + r[0] + '"><p class="ghead"><span class="gniv">' + r[1] + '</span>' + (groups ? '' : '<span class="gnone">aucun programme</span>') + '</p>' + groups + '</li>';
  }).join("");
  let h = '<table class="gtab"><caption>Position de chaque programme sur les deux axes (ordre aléatoire dans chaque case)</caption><thead><tr><th scope="col"><span class="sr">Et le déficit ? puis Chiffres fiables ?</span></th>' +
    cols.map(c => '<th scope="col">Chiffres<br><b>' + (c === "rien à vérifier" ? "Trop peu de chiffres vérifiables" : MOTS[c]) + '</b><br><span class="def">' + (c === "rien à vérifier" ? esc(GM.il_dit_vrai.rien_a_verifier) : 'enjolive ' + esc(GM.il_dit_vrai.seuils[c]) + ' des montants vérifiés') + '</span></th>').join("") + '</tr></thead><tbody>';
  rows.forEach(r => {
    h += '<tr data-niv="' + r[0] + '"><th scope="row"><b>' + r[1] + '</b></th>' + cols.map(col => {
      const inC = inCase(r[0], col);
      return '<td' + (inC.length ? '' : ' class="vide"') + '>' + inC.map(c => '<span class="gc">' + nom(c) + '</span>').join("") + '</td>';
    }).join("") + '</tr>';
  });
  $("gMatrix").innerHTML = h + '</tbody></table>';
  put($("gSens"), esc(AXE.meta.phrase_de_sens));
"""

# (ancien, nouveau, nombre d'occurrences attendu)
RETOUCHES = [
    # textes fixes
    ("La lettre « Ça tient ? » décrit ce qui est documenté à ce jour", "Le résultat « Et le déficit ? » décrit ce qui est documenté à ce jour", 1),
    ("Les lettres et les mots", "Les mots de la grille", 3),
    ("<p class=\"ghint\">À gauche « Ça tient ? »", "<p class=\"gsens\" id=\"gSens\"></p>\n    <p class=\"ghint\">En tête de ligne « Et le déficit ? »", 1),
    (". Lettres : calcul de l'auteur.</span>", ". Soldes et niveaux : calcul de l'auteur.</span>", 1),
    (". Soldes et lettres : calcul de l'auteur.</span>", ". Soldes : calcul de l'auteur.</span>", 1),
    ("à gauche du zéro, le programme creuse le déficit (lettre D). Le trait en tirets marque la moitié du chemin vers 3 % (lettre B), le trait plein le chemin entier (lettre A), soit",
     "à gauche du zéro, le programme creuse le déficit. Le trait en tirets marque la moitié du chemin vers 3 %, le trait plein le chemin entier, soit", 1),
    ("ils sont datés, et la lettre obtenue avec l'autre choix est donnée quand elle diffère.", "ils sont datés, et le résultat obtenu avec l'autre choix est donné quand il diffère.", 1),
    # fiche : résultat en détail
    ("  return lettre(ct.lettre) + ' : ' + md(c, \"ca_tient.solde_2032_md\"", "  return ax(c, \"libelle\") + ' : ' + md(c, \"ca_tient.solde_2032_md\"", 1),
    (" +\n    (ct.part_du_chemin !== null ? ', ' + num(ct.part_du_chemin * 100, 0, {k: \"gpc:\" + c.id + \":ca_tient.part_du_chemin\", unit: \"%\", calc: fmt(ct.solde_2032_md, 2) + \" ÷ \" + fmt(CHEMIN, 2)}) + ' du chemin vers 3 %' : '');",
     " + '.' + axRes(c);", 1),
    (" d\\'économies et de recettes créditées au seul chiffre du candidat, faute de repère ou de calcul possible (sans lettre)'", " d\\'économies et de recettes créditées au seul chiffre du candidat, faute de repère ou de calcul possible'", 1),
    ("return ct.mesures_fragiles.length ? lettre(ct.lettre_avec_fragiles) + ' : ' + md(c, \"ca_tient.solde_avec_fragiles_md\"", "return ct.mesures_fragiles.length ? ax(c, \"avec_fragiles.libelle\") + ' : ' + md(c, \"ca_tient.solde_avec_fragiles_md\"", 1),
    (" + ', ' + md(c, \"ca_tient.variantes_qui_changent_la_lettre.\" + i + \".solde_md\", 1, {sign: true, unit: \"Md€\"}) + ' et lettre ' + lettre(v.lettre) + (ct.mesures_fragiles.length ? ' (avec les mesures fragiles : ' + lettre(v.lettre_avec_fragiles) + ')' : '')).join(\" ; \") : 'Aucun choix de calcul ne change la lettre';",
     " + ' : ' + ax(c, \"choix.\" + i + \".libelle_en_phrase\") + (ct.mesures_fragiles.length ? ' (avec les mesures fragiles : ' + ax(c, \"choix.\" + i + \".avec_fragiles.libelle_en_phrase\") + ')' : '')).join(\" ; \") : 'Aucun choix de calcul ne fait franchir un seuil';", 1),
    # fiche : en-tête, « En une phrase », libellés des lignes
    ("'<span>Ça tient ? ' + lettre(g.ca_tient.lettre) + '</span><span>Chiffres ' + mot(vraiTxt(g)) + '</span>'", "'<span class=\"f-ax\">' + ax(c, \"libelle\") + '</span><span>Chiffres ' + mot(vraiTxt(g)) + '</span>'", 1),
    ("    let s = 'Après vérification, ses mesures ' + (v > 0 ? 'réduiraient le déficit de ' + fmt(v, 1) + ' Md€' : v < 0 ? 'creuseraient le déficit de ' + fmt(v, 1).replace(/^-/, \"\") + ' Md€' : 'ne changeraient pas le déficit') + ' en 2032';\n"
     "    if (ct.part_du_chemin !== null) s += ', soit ' + fmt(ct.part_du_chemin * 100, 0) + ' % du chemin vers 3 %';\n",
     "    let s = 'Après vérification, le programme ' + ax(c, \"libelle_en_phrase\");\n", 1),
    ("' % des montants vérifiés enjolivent le programme.');", "' % des montants vérifiés enjolivent le programme.') + axRes(c);", 1),
    ("[\"Ça tient ? ce que nous avons pu vérifier\", rCaTient]", "[\"Et le déficit ? Ce que nous avons pu vérifier\", rCaTient]", 2),
    ("'<p><strong>Mesures juridiquement fragiles</strong>, sorties du calcul de la lettre « Ça tient ? » : '", "'<p><strong>Mesures juridiquement fragiles</strong>, sorties du calcul du solde : '", 1),
    ("'<p><strong>Choix qui changent la lettre</strong> :<br>'", "'<p><strong>Choix de calcul qui déplacent le résultat</strong> :<br>'", 1),
    ("'<p>Aucun choix de calcul ne change la lettre.</p>'", "'<p>Aucun choix de calcul ne fait franchir un seuil.</p>'", 1),
    ("[\"Choix qui changent la lettre\", rChoix]", "[\"Choix de calcul qui déplacent le résultat\", rChoix]", 1),
    # graphique des soldes : plus de lettre à côté des montants
    (" + ', lettre ' + lettre(ct.lettre) + '</dd></div>'", " + '</dd></div>'", 1),
    (" + ', lettre ' + lettre(ct.lettre_avec_fragiles) + '</dd></div></dl>'", " + '</dd></div></dl>'", 1),
    # les deux axes et le glossaire
    ("'<p><strong>Ça tient ?</strong> une fois les chiffres vérifiés, le programme réduit-il assez le déficit pour revenir à 3 % en 2032 ?</p>'",
     "'<p><strong>Et le déficit ?</strong> Une fois les chiffres vérifiés, le programme réduit-il le déficit, ou le creuse-t-il, et de combien ?</p>'", 1),
    ("'<details class=\"fold\" open><summary>Les lettres A à D</summary><div class=\"explain\">' +\n"
     "    '<p><strong>Ça tient ?</strong> le solde des mesures en 2032, après vérification, comparé au chemin entre le déficit de 2026 et 3 % du PIB en 2032, soit '",
     "'<details class=\"fold\" open><summary>Les deux axes</summary><div class=\"explain\">' +\n"
     "    '<p><strong>Et le déficit ?</strong> ' + esc(AXE.meta.phrase_de_sens) + ' Le résultat se lit en un mot et un montant : le programme creuse le déficit, le réduit, ou le ramène sous 3 %. Quand il le réduit sans le ramener sous 3 %, on dit quelle part du chemin il fait : le chemin est l\\'écart entre le déficit de 2026 et 3 % du PIB en 2032, soit '", 1),
    (" Md€ le point). A : ' + esc(S.A) + ' ; B : ' + esc(S.B) + ' ; C : ' + esc(S.C) + ' ; D : ' + esc(S.D) + '. ' + esc(CH.fragiles) + '</p>'",
     " Md€ le point). ' + esc(CH.fragiles) + '</p>'", 1),
    ("la mesure sort du calcul de la lettre « Ça tient ? », la lettre obtenue avec elle est donnée à côté.", "la mesure sort du calcul du solde ; le résultat obtenu avec elle est donné à côté.", 1),
]


def blocs_json(s):
    return re.findall(r'<script type="application/json" id="([^"]+)">(.*?)</script>', s, flags=re.S)


def appliquer(page, axe):
    avant = {i: hashlib.sha256(t.encode()).hexdigest() for i, t in blocs_json(page)}
    # 1. phrase-réponse et grille : deux blocs entiers, remplacés
    a = page.index("(function(){\n  const n = {A: 0, B: 0, C: 0, D: 0};")
    b = page.index("})();", a) + len("})();")
    page = page[:a] + REPONSE + page[b:]
    a = page.index("(function(){\n  const SENS = {A: ")
    b = page.index("  const ind = GRID.filter(c => c.grille.indicatif), horsV = shuffle(HORS);", a)
    page = page[:a] + GRILLE + page[b:]
    # 2. retouches exactes
    for ancien, nouveau, n in RETOUCHES:
        if page.count(ancien) != n:
            raise SystemExit(f"axe_pages : « {ancien[:70]} » trouvé {page.count(ancien)} fois, attendu {n}")
        page = page.replace(ancien, nouveau)
    # 3. bloc de données de l'axe et ses fonctions de lecture, avant la première utilisation
    ancre = "const nTot = CANDS.length, nGrid = GRID.length, nApart = APART.length;"
    if page.count(ancre) != 1:
        raise SystemExit("axe_pages : ancre des fonctions de l'axe introuvable")
    page = page.replace(ancre, JS_AXE + ancre)
    bloc = '<script type="application/json" id="axe">' + json.dumps(axe, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>\n"
    ancre = '<script type="application/json" id="donnees">'
    if page.count(ancre) != 1:
        raise SystemExit("axe_pages : bloc de données introuvable")
    page = page.replace(ancre, bloc + ancre)
    # 4. garde-fous : les autres blocs de données n'ont pas bougé ; plus aucune lettre de l'axe dans le code affiché
    apres = {i: hashlib.sha256(t.encode()).hexdigest() for i, t in blocs_json(page) if i != "axe"}
    if apres != avant:
        raise SystemExit("axe_pages : un bloc de données a changé")
    code = re.sub(r'<script type="application/json".*?</script>', "", page, flags=re.S)
    code = re.sub(r"/\*.*?\*/", "", code, flags=re.S)
    restes = [m for m in ("Ça tient", "lettre(ct.", "lettre(g.ca_tient", "lettre(v.lettre", "ca_tient.lettre", "lettre_avec_fragiles") if m in code]
    if restes:
        raise SystemExit(f"axe_pages : il reste une lettre de l'axe dans la page : {restes}")
    return page


if __name__ == "__main__":
    axe = json.load(open(sys.argv[1], encoding="utf-8"))
    page = open(sys.argv[2], encoding="utf-8").read()
    open(sys.argv[2], "w", encoding="utf-8").write(appliquer(page, axe))
    print("axe « Et le déficit ? » posé dans", sys.argv[2], ":", len(RETOUCHES), "retouches, grille par niveau")
