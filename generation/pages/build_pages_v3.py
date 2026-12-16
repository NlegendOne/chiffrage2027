# -*- coding: utf-8 -*-
"""Passe de design du 16/11/2026 (variante « Registre », touche de signal turquoise).
Part des pages de out/pages_v2/ (contrôlées, données 6.9) et n'y change que :
 - la feuille de style, remplacée par design/css/ (tokens + commun + page), limitée au conteneur .p27 ;
 - le chargement des polices (Google Fonts) et le conteneur racine ;
 - une liste fermée de retouches de balisage et de libellés (RETOUCHES), chacune exacte et unique.
Les blocs de données (donnees, mesures, tsrc, bsrc, config) restent identiques à l'octet près : contrôlé ici.
Usage : python3 -I build_pages_v3.py <dossier pages_v2> <dossier de sortie>"""
import re, sys, hashlib

import os
DEPOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # racine du dépôt (fin des chemins en dur, 06/12/2026)
CSS = os.path.join(DEPOT, "gabarits", "css") + "/"
RACINE = ".p27"
NOM = "Nicolas Langlois d'Estaintot"
POLICES = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
           '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
           '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&amp;family=Libre+Franklin:ital,wght@0,400..700;1,400..700&amp;display=swap">\n')
HORS = "/* page autonome seulement (hors conteneur) : à laisser au site hôte lors de l'intégration */\nhtml{-webkit-text-size-adjust:100%}\nbody{margin:0}\n"
IA = ("Analyse et calculs réalisés avec l'assistance d'une IA, sous la direction de l'auteur. "
      "Les nombres affichés sont contrôlés automatiquement avant chaque publication ; la méthode, les choix et les limites sont publiés.")
MENTION_AV = '<p class="mention">Outil d\'information, pas une consigne de vote.</p>'
IA_COURTE = "Réalisé avec l'assistance d'une IA (lecture des documents, calculs, rédaction). L'auteur a fixé la méthode, tranche ce qui engage son nom et répond des chiffres et des verdicts."
IA_PAGE = {"le-budget": IA_COURTE, "et-pour-moi": IA_COURTE}


def mention(nom):
    return ('<p class="mention">Présidentielle 2027, par ' + NOM + '. Outil d\'information, pas une consigne de vote.</p>\n'
            '  <p class="ia">' + IA_PAGE[nom] + '</p>')


TYPO_JS = r"""(function(){ const R = document.getElementById("p27"); if (!R) return;
  const fix = s => s.replace(/(\d) (?=\d{3}(?!\d))/g, "$1\u202f").replace(/ (?=[;:?!»%€]|Md€|M€)/g, "\u00a0").replace(/« /g, "«\u00a0").replace(/(\d) (?=(?:postes|emplois|ans|points?|milliards?|millions?|enfants?)(?![a-zà-ÿ]))/g, "$1\u00a0");
  const pass = n => { if (!n) return; if (n.nodeType === 3) n = n.parentNode; if (!n || n.nodeType !== 1) return; const w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT); let t; while ((t = w.nextNode())) { if (t.parentElement && t.parentElement.closest("script,style,textarea")) continue; const v = fix(t.nodeValue); if (v !== t.nodeValue) t.nodeValue = v; } };
  new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(pass))).observe(R, {childList: true, subtree: true});
  pass(R);
})();"""
BARRES_JS = r"""function barres(m){
  const ch = m.chiffre_candidat_md, lo = m.repere_min_md, hi = m.repere_max_md;
  // 16/11/2026 (soir) : piste tracée seulement pour les montants confrontés (comptés pour « Chiffres fiables ? »)
  if (!m.compte_pour_il_dit_vrai) return '';
  if (ch === null || ch === undefined || lo === null || lo === undefined || ch < 0) return '';
  const mx = Math.max(ch, hi); if (!(mx > 0)) return '';
  const f = v => String(Math.round(v * 100) / 100).replace(".", ","), w = v => (v / mx * 100).toFixed(2);
  return '<div class="cmpb" data-rb="' + [ch, lo, hi].join("|") + '"><p class="cmpb-v"><span>Chiffre du candidat <b>' + f(ch) + ' Md€</b>' + (m.nature ? ' (' + esc(m.nature) + ')' : '') + '</span><span>Repère <b>' + (hi > lo ? f(lo) + ' à ' + f(hi) : f(lo)) + ' Md€</b></span></p>' +
    '<span class="cmpb-t" aria-hidden="true"><i class="br" style="width:' + w(lo) + '%"></i>' + (hi > lo ? '<i class="bh" style="left:' + w(lo) + '%;width:' + w(hi - lo) + '%"></i>' : '') + '<i class="bc" style="left:clamp(2px,' + w(ch) + '%,calc(100% - 2px))"></i></span>' +
    '<p class="cmpb-k" aria-hidden="true"><span><i class="kc"></i>chiffre du candidat</span><span><i class="kr"></i>repère</span>' + (hi > lo ? '<span><i class="kh"></i>fourchette du repère</span>' : '') + '</p></div>';
}
"""


def pied(src):
    return ('<p class="bloc-pied"><span class="bloc-src">' + src + '</span><span class="bloc-sig">' + NOM + '</span></p>')


ETAT = '<span class="js-etat"></span>'
SRC_B = "Sources : programmes des candidats, données officielles et chiffrages de tiers (détail dans les fiches), état au " + ETAT + ". "
RETOUCHES = {
    "le-budget": [
        # conteneur racine et bandeau de signature (la ligne « État au … » y est déplacée, inchangée)
        ('<body>\n<a class="skip" href="#grille">Aller à la grille</a>\n<header class="top wrap" id="haut">',
         '<body>\n<div class="p27" id="p27">\n<a class="skip" href="#grille">Aller à la grille</a>\n<div class="sig"><div class="wrap"><span class="sig-nom">' + NOM + '</span><p class="meta-line" id="metaLine"></p></div></div>\n<header class="top wrap" id="haut">'),
        ('  <p class="meta-line" id="metaLine"></p>\n  <p class="answer" id="answer"></p>', '  <p class="answer" id="answer"></p>'),
        ('\n</body>', '\n</div>\n</body>'),
        # pieds de bloc : source et signature sous les trois résultats clés
        ('<div class="apart-txt" id="gApart"></div>', '<div class="apart-txt" id="gApart"></div>\n    ' + pied(SRC_B + "Lettres : calcul de l'auteur.")),
        ('<div class="chart" id="chartAnnonce"></div>', '<div class="chart" id="chartAnnonce"></div>\n    ' + pied(SRC_B + "Soldes et lettres : calcul de l'auteur.")),
        ('<div class="tiles" id="tiles"></div>', '<div class="tiles" id="tiles"></div>\n    ' + pied("Sources : une par chiffre, à ouvrir en sélectionnant le chiffre. État au " + ETAT + ".")),
        ('<a href="\' + esc(CFG.url_et_pour_moi) + \'">Et pour moi ?</a>\';',
         '<a href="\' + esc(CFG.url_et_pour_moi) + \'">Et pour moi ?</a>\';\n'
         'document.querySelectorAll(".js-etat").forEach(e => { e.textContent = dLong(D.meta.date_recherche); e.setAttribute("data-dt", "r:meta.date_recherche"); });'),
        # libellés validés par Nicolas le 16/11/2026
        ('Touchez un nom pour ouvrir sa fiche.', 'Sélectionnez un nom pour ouvrir sa fiche.'),
        ('Touchez un identifiant « S » pour ouvrir la source.', 'Sélectionnez un identifiant « S » pour ouvrir la source.'),
        ('Touchez un chiffre pour voir sa source.', 'Sélectionnez un chiffre pour voir sa source.'),
        ('<summary>Règles de calcul (texte du jeu de données)</summary>', '<summary>Règles de calcul</summary>'),
        ("(g.remarques && g.remarques.length ? '<details class=\"fold\"><summary>Détail du calcul (texte du jeu de données)</summary>", "(g.remarques && g.remarques.length ? '<details class=\"fold\"><summary>Détail du calcul</summary>"),
        ("(m.traitement_solde_2032 ? '<details class=\"fold\"><summary>Détail du calcul (texte du jeu de données)</summary>", "(m.traitement_solde_2032 ? '<details class=\"fold\"><summary>Détail du calcul</summary>"),
        (MENTION_AV, mention("le-budget")),
        # 16/11/2026 (15 h 55) : comparaison graphique du chiffre du candidat et du repère numérique, sur une même échelle
        ("  return '<dl class=\"ldl\">' +\n", "  return barres(m) + '<dl class=\"ldl\">' +\n"),
        ("function lineDl(c, m, i){", BARRES_JS + "function lineDl(c, m, i){"),
        # arbitrages du 16/11/2026 (15 h) : chiffres clés au premier écran, sens écrit sur le graphique, deux volets ouverts
        ('%">3 %</span></div></div>\';', '%">3 %</span></div></div>\';\n  h += \'<div class="axis-row"><div class="axis sens" aria-hidden="true"><span style="left:\' + sc.x(0) + \'%">creuse le déficit</span><span style="left:\' + sc.x(0) + \'%">le réduit</span></div></div>\';'),
        ('<details class="fold"><summary>Les lettres A à D', '<details class="fold" open><summary>Les lettres A à D'),
        ('<details class="fold"><summary>Les mots utilisés', '<details class="fold" open><summary>Les mots utilisés'),
    ],
    "et-pour-moi": [
        ('<a class="skip" href="#main">Aller au simulateur</a>\n<div class="hero"><header class="top wrap">',
         '<div class="p27" id="p27">\n<a class="skip" href="#main">Aller au simulateur</a>\n<div class="sig"><div class="wrap"><span class="sig-nom">' + NOM + '</span><div class="meta-line" id="metaLine"></div></div></div>\n<div class="hero"><header class="top wrap">'),
        ('  <div class="meta-line" id="metaLine"></div>\n', ''),
        ('\n</body>', '\n</div>\n</body>'),
        # les deux titres de section existaient pour les lecteurs d'écran : ils deviennent visibles (texte inchangé)
        ('<h2 id="h-syn" class="sr">Six profils types</h2>', '<h2 id="h-syn">Six profils types</h2>'),
        ('<h2 id="h-sim" class="sr">Votre situation, programme par programme</h2>', '<h2 id="h-sim">Votre situation, programme par programme</h2>'),
        ('<div class="card" id="synBox"></div>', '<div class="card" id="synBox"></div>\n    ' + pied("Sources : programmes des candidats et barèmes 2026 (liste en bas de page), état au " + ETAT + ". Montants : calcul de l'auteur.")),
        ('<div class="res" id="res"></div>', '<div class="res" id="res"></div>\n        ' + pied("Sources : programmes des candidats et barèmes 2026 (liste en bas de page), état au " + ETAT + ". Montants : calcul de l'auteur.")),
        ('<div class="res" id="resT"></div></div>', '<div class="res" id="resT"></div></div>\n    ' + pied("Sources : programmes des candidats et barème 2026 des droits de succession (liste en bas de page), état au " + ETAT + ". Montants : calcul de l'auteur.")),
        ('<a href="\' + esc(CFG.url_budget) + \'">Le budget</a>\';',
         '<a href="\' + esc(CFG.url_budget) + \'">Le budget</a>\';\n'
         'document.querySelectorAll(".js-etat").forEach(e => { e.textContent = dateLongue(D.meta.date_recherche); e.setAttribute("data-dt", D.meta.date_recherche); });'),
        # libellés validés par Nicolas le 16/11/2026
        ('<p class="kicker">Présidentielle 2027 · Simulateur</p>', '<p class="kicker">Présidentielle 2027 · Le simulateur</p>'),
        ('<strong>Données incomplètes</strong> : ce qu\'il faut savoir', '<strong>Données incomplètes</strong> : ce qui est chiffré, ce qui ne l\'est pas'),
        ('<p class="entree-lab" id="entreeLab">Par où commencer ?</p>', '<p class="entree-lab" id="entreeLab">Deux façons de lire</p>'),
        ('<span>Six foyers déjà calculés</span>', '<span>Six exemples de foyers</span>'),
        ('<span>À régler vous-même</span>', '<span>Votre foyer, à renseigner</span>'),
        ('Touchez une mesure pour voir ce qui reste vraiment', 'Sélectionnez une mesure pour voir ce qui reste vraiment'),
        ('Touchez un nom pour le détail.', 'Sélectionnez un nom pour le détail.'),
        (MENTION_AV, mention("et-pour-moi")),
    ],
}
GLOBAUX = {
    "le-budget": [
        # « Rien à vérifier » se lisait comme un satisfecit : libellé affiché changé, clé interne inchangée
        ("function lettre(l, cls){ return '<span class=\"lt' + (cls ? \" \" + cls : \"\") + '\">' + esc(l) + '</span>'; }",
         "function lettre(l, cls){ return '<span class=\"lt' + (cls ? \" \" + cls : \"\") + '\">' + esc(l === \"rien à vérifier\" ? \"trop peu de chiffres vérifiables\" : l) + '</span>'; }", 1),
        ('? "Rien à vérifier" :', '? "Trop peu de chiffres vérifiables" :', 2),
        ("<strong>Rien à vérifier</strong>", "<strong>Trop peu de chiffres vérifiables</strong>", 1),
        (": « rien à vérifier ».</p>", ": « trop peu de chiffres vérifiables ».</p>", 1),
        # 16/11/2026 (16 h 59) : la seconde échelle s'affiche en mots (« Chiffres fiables ? »), pour ne plus porter les mêmes lettres que « Ça tient »
        ("function vraiTxt(g){", 'const MOTS = {A: "fiables", B: "plutôt fiables", C: "enjolivés", D: "très enjolivés"};\nfunction mot(l){ return l === "rien à vérifier" ? lettre(l, "rien") : \'<span class="lt mot">\' + (MOTS[l] || esc(l)) + \'</span>\'; }\nfunction vraiTxt(g){', 1),
        ("'Il dit vrai : ' + lettre(col)", "mot(col)", 1),
        ("Ça tient, puis Il dit vrai</span>", "Ça tient, puis Chiffres fiables ?</span>", 1),
        ("'<th scope=\"col\">Il dit vrai<br><b>' + (c === \"rien à vérifier\" ? \"Trop peu de chiffres vérifiables\" : c) + '</b></th>'",
         "'<th scope=\"col\">Chiffres<br><b>' + (c === \"rien à vérifier\" ? \"Trop peu de chiffres vérifiables\" : MOTS[c]) + '</b><br><span class=\"def\">' + (c === \"rien à vérifier\" ? esc(GM.il_dit_vrai.rien_a_verifier) : 'enjolive ' + esc(GM.il_dit_vrai.seuils[c]) + ' des montants vérifiés') + '</span></th>'", 1),
        ("<strong>Ça tient</strong> : après vérification, le solde des mesures du programme en 2032 couvre-t-il le chemin vers 3 % de déficit ?", "<strong>Ça tient</strong> : une fois les chiffres vérifiés, le programme réduit-il assez le déficit pour revenir à 3 % en 2032 ?", 1),
        ("<strong>Il dit vrai</strong> : quelle part des montants vérifiés enjolive le programme (coût sous-estimé, économie ou recette surestimée) ?", "<strong>Chiffres fiables ?</strong> Les montants annoncés sont-ils proches des chiffrages indépendants, ou enjolivés ?", 1),
        ("'<p><strong>Il dit vrai</strong> : ' + esc(GM.il_dit_vrai.definition", "'<p><strong>Chiffres fiables ?</strong> : ' + esc(GM.il_dit_vrai.definition", 1),
        ("' A : ' + esc(V.A) + ' ; B : ' + esc(V.B) + ' ; C : ' + esc(V.C) + ' ; D : ' + esc(V.D) + '. Avec '", "' « Fiables » : ' + esc(V.A) + ' ; « plutôt fiables » : ' + esc(V.B) + ' ; « enjolivés » : ' + esc(V.C) + ' ; « très enjolivés » : ' + esc(V.D) + '. Avec '", 1),
        ("<span>Il dit vrai ' + lettre(vraiTxt(g), g.il_dit_vrai.rien_a_verifier ? \"rien\" : \"\")", "<span>Chiffres ' + mot(vraiTxt(g))", 1),
        ('["Il dit vrai", rVrai]', '["Chiffres fiables ?", rVrai]', 2),
        (": lettre(vr.lettre) + ' : ' + num(vr.taux", ": mot(vr.lettre) + ' : ' + num(vr.taux", 1),
        ("devant les noms « Il dit vrai ».</p>", "devant les noms «\u00a0Chiffres fiables\u00a0?\u00a0».</p>", 1),
        # fiche : résultat détaillé replié, transparence citée une seule fois, un choix par ligne
        ("h += '<table class=\"f-tab\"><caption>Résultat <span", "h += '<details class=\"fold\"><summary>Le résultat en détail</summary><table class=\"f-tab\"><caption>Résultat <span", 1),
        (', ["Chiffres fiables ?", rVrai], ["Transparence", rTransp]].map(r => \'<tr><th scope="row">\' + r[0] + \'</th><td>\' + r[1](c) + \'</td></tr>\').join("") + \'</tbody></table>\';',
         ', ["Chiffres fiables ?", rVrai]].map(r => \'<tr><th scope="row">\' + r[0] + \'</th><td>\' + r[1](c) + \'</td></tr>\').join("") + \'</tbody></table></details>\';', 1),
        ("'<p><strong>Choix qui changent la lettre</strong> : ' + rChoix(c) + '.</p>'", "'<p><strong>Choix qui changent la lettre</strong> :<br>' + rChoix(c).split(\" ; \").join(\" ;<br>\") + '.</p>'", 1),
    ],
    "et-pour-moi": [
        # la facture au même corps que le gain
        ("'<span class=\"cr-fac\">' + esc(facCourt(c)) + '</span>'", "'<span class=\"cr-fac\">' + esc(facCourt(c)).replace(/( de )(.+? €)/, \"$1<b>$2</b>\") + '</span>'", 2),
    ],
}
BLOCS = {"le-budget": ["donnees", "config"], "et-pour-moi": ["donnees", "mesures", "tsrc", "config", "bsrc"]}


def decoupe(css):
    """Découpe une feuille en blocs de premier niveau : (prélude, corps) ; les commentaires sont gardés tels quels."""
    out, i, n = [], 0, len(css)
    while i < n:
        if css[i].isspace(): i += 1; continue
        if css.startswith("/*", i):
            j = css.index("*/", i) + 2; out.append(("/*", css[i:j])); i = j; continue
        j = css.index("{", i); prof, k = 1, j + 1
        while prof:
            if css.startswith("/*", k): k = css.index("*/", k) + 2; continue
            prof += {"{": 1, "}": -1}.get(css[k], 0); k += 1
        out.append((css[i:j].strip(), css[j + 1:k - 1])); i = k
    return out


def virgules(sel):
    parts, prof, cur = [], 0, ""
    for ch in sel:
        if ch == "(": prof += 1
        if ch == ")": prof -= 1
        if ch == "," and prof == 0: parts.append(cur); cur = ""
        else: cur += ch
    return [p.strip() for p in parts + [cur] if p.strip()]


def prefixe(css):
    """Limite chaque règle au conteneur racine : « & » désigne le conteneur lui-même."""
    out = []
    for pre, corps in decoupe(css):
        if pre == "/*": out.append(corps)
        elif pre.startswith("@media"): out.append(pre + "{\n" + prefixe(corps) + "}")
        elif pre.startswith("@"): out.append(pre + "{" + corps + "}")
        else:
            sels = [RACINE + s[1:] if s.startswith("&") else RACINE + " " + s for s in virgules(pre)]
            assert not any(s.split()[-1] in ("html", "body", ":root") for s in sels), pre
            out.append(",".join(sels) + "{" + " ".join(corps.split()) + "}")
    return "\n".join(out) + "\n"


def bloc(html, nom):
    m = re.findall(r'<script type="application/json" id="%s">(.*?)</script>' % nom, html, re.S)
    assert len(m) == 1, nom
    return m[0]


def construire(nom, entree, sortie):
    src = open(f"{entree}/{nom}.html", encoding="utf-8").read()
    tokens = open(CSS + "tokens.css", encoding="utf-8").read()
    feuille = prefixe(tokens) + prefixe(open(CSS + "commun.css", encoding="utf-8").read()) + prefixe(open(CSS + f"{nom}.css", encoding="utf-8").read())
    m = re.findall(r"<style>.*?</style>", src, re.S)
    assert len(m) == 1, "une seule feuille attendue"
    out = src.replace(m[0], POLICES + "<style>\n" + HORS + feuille + "</style>")
    for a, c in RETOUCHES[nom]:
        assert out.count(a) == 1, (nom, a, out.count(a))
        out = out.replace(a, c)
    if nom == "le-budget":
        # arbitrage du 16/11/2026 (15 h 32) : « Ce qui tient en 2032 » remonte en deuxième section, avant « Comment lire »
        m = re.search(r'  <section class="panel" id="annonce".*?</section>\n', out, re.S); assert m
        out = out[:m.start()] + out[m.end():]
        k = '  <section class="panel" id="lire"'; assert out.count(k) == 1
        out = out.replace(k, m.group(0) + "\n" + k)
        li, g = '<li><a href="#annonce">Ce qui tient en 2032</a></li>', '<li><a href="#grille">La grille</a></li>'
        assert out.count(li) == 2 and out.count(g) == 2
        out = re.sub(r"\s*" + re.escape(li), "", out).replace(g, g + li)
        # titre du 16/11/2026 (16 h 18), à confirmer par Nicolas
        assert out.count("Ce qui tient en 2032") == 3
        out = out.replace("Ce qui tient en 2032", "Qui réduit le déficit, qui le creuse")
    for x, y, n in GLOBAUX[nom]:
        assert out.count(x) == n, (nom, x, out.count(x))
        out = out.replace(x, y)
    if nom == "le-budget":
        # 16/11/2026 (soir), décisions de Nicolas (23 h 13) : section renommée, lien entre verdicts et « enjolivés » écrit en tête ;
        # verdict « à risque » affiché « juridiquement fragile » (clé de catégorie inchangée), une seule définition du mot
        for x, y, k in (
            ('<li><a href="#vrai">Vrai ou exagéré ?</a></li>', '<li><a href="#vrai">Les chiffres, un par un</a></li>', 2),
            ('<h2 id="h-vrai">Vrai ou exagéré ?</h2>\n    <p class="lede">', '<h2 id="h-vrai">Les chiffres, un par un</h2>\n    <p class="lede">Une recette surestimée ou un coût sous-estimé enjolive le programme. ', 1),
            ("' (' + base.filter(o => o.m.categorie === v[0]).length + ')'", "' (' + base.filter(o => o.m.categorie === v[0]).length + ')'", 1),
            ("cap(v[0]) + ' (' + base.filter", "cap(v[0] === \"à risque\" ? \"juridiquement fragile\" : v[0]) + ' (' + base.filter", 1),
            ("(m.fragile ? ' <span class=\"badge\">juridiquement fragile</span>'", "(m.fragile && m.categorie !== \"à risque\" ? ' <span class=\"badge\">juridiquement fragile</span>'", 1),
            ("    '<li><strong>À risque</strong> : verdict donné à une ligne qui bute sur un obstacle juridique documenté.</li>' +\n", "", 1),
            ("la lettre obtenue avec elle est donnée à côté.</li>' +", "la lettre obtenue avec elle est donnée à côté. Son montant reste confronté à un repère quand il en existe un pour la même mesure ; « juridiquement fragile » n\\'est le verdict d\\'une ligne que faute d\\'un tel repère.</li>' +", 1)):
            assert out.count(x) == k, (x, out.count(x))
            out = out.replace(x, y)
        # liste à part : une puce par programme au lieu d'un paragraphe (relecture de design, mobile)
        x = "a += '<p><strong>Liste à part</strong> (signe du solde non établi : moins de trois mesures chiffrées ou chiffrables) : ' + APART.map(c => '<a href=\"#g-' + c.id + '\">' + esc(c.nom) + '</a> (' + tS(c.grille.motif || \"\", \"g:\" + c.id + \":motif\") + ')').join(\" ; \") + '.' +\n    (horsV.length ? ' Hors grille : ' + horsV.map(c => esc(c.nom) + ' (' + t(c.grille ? c.grille.motif : \"\", \"g:\" + c.id + \":motif\") + ')').join(\", \") + '.' : '') + '</p>';"
        assert out.count(x) == 1, out.count(x)
        out = out.replace(x, "a += '<p><strong>Liste à part</strong> (signe du solde non établi : moins de trois mesures chiffrées ou chiffrables) :</p><ul class=\"apart\">' + APART.map(c => '<li><a href=\"#g-' + c.id + '\">' + esc(c.nom) + '</a> : ' + tS(c.grille.motif || \"\", \"g:\" + c.id + \":motif\") + '</li>').join(\"\") + '</ul>' +\n    (horsV.length ? '<p><strong>Hors grille</strong> : ' + horsV.map(c => esc(c.nom) + ' (' + t(c.grille ? c.grille.motif : \"\", \"g:\" + c.id + \":motif\") + ')').join(\", \") + '.</p>' : '');")
    if nom == "et-pour-moi":
        # 16/11/2026 (soir), relecture de design : la facture reçoit une barre à la même échelle que le gain, tracée vers la gauche
        # (ce qui reste à financer), sauf pour la transmission (droits, pas un revenu annuel)
        for x, y, k in (
            ("const OPEN = new Set();", "function facVals(c){ const sv = solde(c); if (!sv) return null; const mn = Math.min(sv[0], sv[1]), mx = Math.max(sv[0], sv[1]); if (mn >= 0) return null; const n = D.meta.nombre_menages.valeur; return [Math.max(0, -mx) * 1e9 / n, -mn * 1e9 / n]; }\nfunction ftrack(c, dom){ const f = facVals(c); if (!f) return ''; const X = v => (v - dom[0]) / (dom[1] - dom[0]) * 100; let h = '<span class=\"cr-track cr-ftrack\" aria-hidden=\"true\">'; const bar = (a, b, cls) => { const l = Math.min(X(a), X(b)), w = Math.abs(X(b) - X(a)); if (w > 0.05) h += '<span class=\"cr-bar ' + cls + '\" style=\"left:' + l.toFixed(2) + '%;width:' + w.toFixed(2) + '%\"></span>'; }; bar(-f[0], 0, \"fac\"); bar(-f[1], -f[0], \"fac lt\"); return h + '<span class=\"cr-zero\" style=\"left:' + X(0).toFixed(2) + '%\"></span></span>'; }\nconst OPEN = new Set();", 1),
            ("track(mn, mx, dom) + '<span class=\"cr-fac\">'", "track(mn, mx, dom) + ftrack(c, dom) + '<span class=\"cr-fac\">'", 1),
            ("track(e.min, e.max, dom) + '<span class=\"cr-fac\">'", "track(e.min, e.max, dom) + (syn === \"C6\" ? '' : ftrack(c, dom)) + '<span class=\"cr-fac\">'", 1),
            ("const dom = domainOf(rows.reduce((a, r) => a.concat([r[1].min, r[1].max]), []));", "const dom = domainOf(rows.reduce((a, r) => a.concat([r[1].min, r[1].max]), []).concat(syn === \"C6\" ? [] : rows.map(r => facVals(CM[r[0]])).filter(Boolean).map(f => -f[1])));", 1),
            ("const dom = domainOf(rows.reduce((a, r) => a.concat([r.tot.min, r.tot.max]), []));", "const dom = domainOf(rows.reduce((a, r) => a.concat([r.tot.min, r.tot.max]), []).concat(rows.map(r => facVals(CM[r.id])).filter(Boolean).map(f => -f[1])));", 1),
            ("Sous chaque barre, le déficit non financé du programme ramené à un ménage", "Sous la barre du gain, une barre tracée vers la gauche, à la même échelle : le déficit non financé du programme ramené à un ménage", 1)):
            assert out.count(x) == k, (x[:60], out.count(x))
            out = out.replace(x, y)
        x = "les illustrations sont signalées comme telles"; assert out.count(x) == 1, out.count(x)
        out = out.replace(x, "une mesure dont les modalités ne sont pas publiées n'est pas chiffrée")
    # 16/11/2026 (soir) : espaces insécables posées à l'affichage (nombres, ponctuation haute, guillemets, unités) ; les textes
    # du jeu de données ne sont pas modifiés, seule l'espace affichée change
    assert out.count("</body>") == 1
    out = out.replace("</body>", "<script>" + TYPO_JS + "</script>\n</body>")
    if nom == "et-pour-moi":
        # 16/11/2026 (soir) : programme non officialisé ou ancien signalé aussi sur les lignes du simulateur (méthode, § 4)
        x = """esc(facCourt(c)).replace(/( de )(.+? €)/, "$1<b>$2</b>") + '</span>'"""; assert out.count(x) == 2, out.count(x)
        out = out.replace(x, x + " + (c.mention_programme ? '<span class=\"cr-note\">' + esc(c.mention_programme) + '</span>' : '')")
    if nom == "et-pour-moi":
        # droits « en moins » : plus de signe « + » devant le montant (ligne du gabarit des cartes de transmission)
        m = re.search(r"  const row = \(id, txt, mn, mx, L, src\) => .*? de droits en moins</p>'", out); assert m
        ligne = m.group(0); assert ligne.count("eur10(mn)") == 2 and ligne.count("eur10(mx)") == 1
        out = out.replace(ligne, ligne.replace("eur10(mn)", 'eur10(mn).replace(/^\\+/, "")').replace("eur10(mx)", 'eur10(mx).replace(/^\\+/, "")'))
        # 16/11/2026 (soir) : « environ » retiré devant des droits de succession donnés à la dizaine d'euros
        x = "? 'environ <span data-tg=\""; assert out.count(x) == 1
        out = out.replace(x, "? '<span data-tg=\"")
        # 16/11/2026 (soir) : une seule règle d'arrondi à la dizaine, sur le montant arrondi à l'euro (celui du jeu de données),
        # symétrique pour les montants négatifs ; avant, une même valeur donnait deux dizaines selon qu'elle venait du jeu ou du moteur
        n10 = len(re.findall(r"Math\.round\(([\w.]+) / 10\)", out)); assert n10 == 15, n10
        out = re.sub(r"Math\.round\(([\w.]+) / 10\)", r"d10(\1)", out)
        k = "function eur10(v){"; assert out.count(k) == 1
        out = out.replace(k, "function d10(v){ const e = Math.floor(Math.abs(v) + 0.5); return (v < 0 ? -1 : 1) * Math.floor(e / 10 + 0.5); }\n" + k)
    if nom == "le-budget":
        # arbitrages du 16/11/2026 (16 h 48) : les deux définitions montent au-dessus de la grille ; le reste de « Comment lire »
        # descend après les fiches sous le titre « Les lettres et les mots »
        ax = '    <div class="axes" id="gAxes"></div>\n'; assert out.count(ax) == 1
        out = out.replace(ax, "").replace('<h2 id="h-grille">La grille</h2>\n', '<h2 id="h-grille">La grille</h2>\n' + ax)
        m = re.search(r'  <section class="panel" id="lire".*?</section>\n', out, re.S); assert m
        out = out[:m.start()] + out[m.end():]
        k = '  <section class="panel" id="comparer"'; assert out.count(k) == 1
        out = out.replace(k, m.group(0) + "\n" + k)
        li, g = '<li><a href="#lire">Comment lire</a></li>', '<li><a href="#fiches">Fiches des candidats</a></li>'
        assert out.count(li) == 2 and out.count(g) == 2
        out = re.sub(r"\s*" + re.escape(li), "", out).replace(g, g + li)
        assert out.count("Comment lire</") == 3
        out = out.replace("Comment lire</", "Les lettres et les mots</")
        # Fenêtre de présentation du 07/12/2026 (registre : décisions de 17 h 16). Règles d'affichage, aucune donnée ne change.
        for x, y in (
            # écart entre solde annoncé et solde vérifié relié par un trait
            ("(ct.annonce.solde_points !== null ? '<span class=\"ann\" style=\"left:' + sc.x(ct.annonce.solde_points) + '%\" aria-hidden=\"true\"></span>' : '') +",
             "(ct.annonce.solde_points !== null ? '<span class=\"lien\" style=\"left:' + Math.min(sc.x(ct.annonce.solde_points), sc.x(a)) + '%;width:' + Math.abs(sc.x(ct.annonce.solde_points) - sc.x(a)) + '%\" aria-hidden=\"true\"></span>' : '') +\n"
             "      (ct.annonce.solde_points !== null ? '<span class=\"ann\" style=\"left:' + sc.x(ct.annonce.solde_points) + '%\" aria-hidden=\"true\"></span>' : '') +"),
            # la décomposition de l'écart reste collée au graphique (condition posée par l'auteur)
            ("lettre(ct.lettre_avec_fragiles) + '</dd></div></dl>' +\n      (c.mention_programme ? '<p class=\"small note\">'",
             "lettre(ct.lettre_avec_fragiles) + '</dd></div></dl>' +\n      '<p class=\"small ecart\"><strong>D\\'où vient l\\'écart</strong> : ' + rEcart(c) + '.</p>' +\n      (c.mention_programme ? '<p class=\"small note\">'"),
            ('<span><span class="k-ann"></span>Ce que le programme annonce</span>',
             '<span><span class="k-ann"></span>Ce que le programme annonce</span><span><span class="k-lien"></span>Écart entre annoncé et vérifié</span>'),
            # intitulé du solde annoncé (choix P3) et sens du trait
            ('Le losange montre ce que le programme annonce, sur les chiffres du candidat. Le point plein',
             'Le losange montre ce que le programme annonce : la somme, faite par l\'auteur, des annonces chiffrées du candidat, qui peut différer du total qu\'il affiche. '
             'Le trait relie cette annonce à ce que nous avons pu vérifier ; sous chaque ligne, l\'écart est décomposé en postes. Le point plein'),
            # graphique des soldes : marqueurs simples, le rond vide « avec les mesures fragiles » sort du graphique (registre, 07/12/2026, 19 h 15) ;
            # le solde avec les mesures fragiles et sa lettre restent écrits à droite de chaque ligne
            ("      (b !== a ? '<span class=\"ring\" style=\"left:' + sc.x(b) + '%\" aria-hidden=\"true\"></span>' : '') +\n", ""),
            ('<span><span class="k-dot"></span>Sans les mesures fragiles</span><span><span class="k-ring"></span>Avec les mesures fragiles</span>',
             '<span><span class="k-dot"></span>Ce que nous avons pu vérifier, sans les mesures fragiles</span>'),
            ('sans les mesures juridiquement fragiles ; le rond vide, le même solde avec elles.',
             'sans les mesures juridiquement fragiles ; le même solde avec elles est écrit à droite de chaque ligne.'),
            # « Les chiffres, un par un » : lignes confrontées à un repère d'abord, les autres à un clic (et choix P5 : « ligne examinée »)
            ('Chaque carte reprend une ligne vérifiée des fiches du rapport : le chiffre du candidat, le repère avec son origine et son année, le verdict.',
             'Chaque carte reprend une ligne examinée des fiches du rapport : le chiffre du candidat, le repère avec son origine et son année, le verdict. '
             'Les lignes confrontées à un repère, celles qui comptent pour « Chiffres fiables ? », sont affichées d\'abord ; les autres restent à un clic.'),
            ('    <p class="count" id="cardCount" aria-live="polite"></p>\n',
             '    <p class="count" id="cardCount" aria-live="polite"></p>\n    <button class="btn vtout" type="button" id="cardTout" aria-pressed="false">Afficher toutes les lignes</button>\n'),
            ('const sel = () => items.filter(o => (fc === "tous" || o.c.id === fc) && (fv === "tous" || o.m.categorie === fv));',
             'let tout = false;\n  const base0 = () => items.filter(o => (fc === "tous" || o.c.id === fc) && (fv === "tous" || o.m.categorie === fv));\n'
             '  /* un verdict choisi montre toutes ses lignes : le lecteur l\'a demandé */\n  const sel = () => base0().filter(o => tout || fv !== "tous" || o.m.compte_pour_il_dit_vrai);'),
            ('$("cardCount").textContent = n + (n > 1 ? " lignes" : " ligne") + (fc === "tous" && fv === "tous" ? ", tous candidats confondus" : "") + (n > shown ? " ; " + shown + " affichées" : "") + ".";',
             'const masq = base0().length - n;\n'
             '    $("cardCount").textContent = n + (n > 1 ? " lignes" : " ligne") + (tout || fv !== "tous" ? "" : (n > 1 ? " confrontées à un repère" : " confrontée à un repère")) + (fc === "tous" && fv === "tous" ? ", tous candidats confondus" : "") + (n > shown ? " ; " + shown + " affichées" : "") + (masq > 0 ? " ; " + masq + (masq > 1 ? " autres lignes masquées" : " autre ligne masquée") : "") + ".";\n'
             '    $("cardTout").textContent = tout ? "Afficher seulement les lignes confrontées à un repère" : "Afficher toutes les lignes"; $("cardTout").setAttribute("aria-pressed", String(tout));'),
            ('  $("fCand").addEventListener("change", () => { fc = $("fCand").value; shown = STEP; render(); });',
             '  $("cardTout").addEventListener("click", () => { tout = !tout; shown = STEP; render(); });\n'
             '  $("fCand").addEventListener("change", () => { fc = $("fCand").value; shown = STEP; render(); });')):
            assert out.count(x) == 1, (x[:70], out.count(x))
            out = out.replace(x, y)
    if nom == "et-pour-moi":
        # Fenêtre de présentation du 07/12/2026 (choix P6, P7, P23 et P25 du dossier, acceptés le 06/12/2026). Règles d'affichage, aucune donnée ne change.
        m = re.search(r"function ftrack\(c, dom\)\{.*?\n", out); assert m and out.count("function ftrack(c, dom){") == 1
        for x, y in (
            # P6 : la barre de la facture quitte l'axe du gain ; elle se lit sur sa propre échelle (la plus forte facture = toute la largeur)
            (m.group(0),
             "function fmax(){ return window.__fmax || (window.__fmax = Math.max(1, ...D.candidats.map(c => { const f = facVals(c); return f ? f[1] : 0; }))); }\n"
             "function ftrack(c, dom){ const f = facVals(c); if (!f) return ''; const W = v => Math.min(100, v / fmax() * 100); "
             "let h = '<span class=\"cr-track cr-ftrack\" aria-hidden=\"true\"><span class=\"cr-bar fac\" style=\"left:0;width:' + W(f[0]).toFixed(2) + '%\"></span>'; "
             "if (W(f[1]) - W(f[0]) > 0.05) h += '<span class=\"cr-bar fac lt\" style=\"left:' + W(f[0]).toFixed(2) + '%;width:' + (W(f[1]) - W(f[0])).toFixed(2) + '%\"></span>'; return h + '</span>'; }\n"),
            ('.concat(syn === "C6" ? [] : rows.map(r => facVals(CM[r[0]])).filter(Boolean).map(f => -f[1])));', ');'),
            ('.concat(rows.map(r => facVals(CM[r.id])).filter(Boolean).map(f => -f[1])));', ');'),
            ("Sous la barre du gain, une barre tracée vers la gauche, à la même échelle : le déficit non financé du programme ramené à un ménage",
             "Sous la barre du gain, une barre noire sur sa propre échelle, qui ne se lit pas sur l\\'axe du gain (la plus longue correspond au plus fort déficit) : le déficit non financé du programme ramené à un ménage"),
            # P7, en partie : un effet calculé et nul est dit « ne change rien » ; les données ne distinguent pas encore, pour une valeur vide,
            # « aucune mesure ne touche ce profil » de « mesure non chiffrable » : le libellé d'origine est gardé pour ce cas (dette notée au journal)
            ("rows = [], none = [];\n  ordre().forEach(", "rows = [], none = [], nuls = [];\n  ordre().forEach("),
            ("(Math.abs(e.min) >= 5 || Math.abs(e.max) >= 5)) rows.push([id, e]); else none.push(id); });",
             "(Math.abs(e.min) >= 5 || Math.abs(e.max) >= 5)) rows.push([id, e]); else if (e && e.min !== null && e.max !== null) nuls.push(id); else none.push(id); });"),
            ("if (none.length) h += '<p class=\"small\"><strong>Aucun effet chiffrable pour ce profil :</strong> ' + none.map(id => esc(CM[id].nom)).join(\", \") + '.</p>';",
             "if (nuls.length) h += '<p class=\"small\"><strong>Ne change rien pour ce profil (moins de 5 € par an) :</strong> ' + nuls.map(id => esc(CM[id].nom)).join(\", \") + '.</p>';\n"
             "  if (none.length) h += '<p class=\"small\"><strong>Aucun effet chiffrable pour ce profil :</strong> ' + none.map(id => esc(CM[id].nom)).join(\", \") + '.</p>';"),
            # P25 : tri sur le milieu de la fourchette, et non sur son haut
            ("ordre().slice().sort((a, b) => ((R.candidats[b] || {max: -1e9}).max - (R.candidats[a] || {max: -1e9}).max))",
             "ordre().slice().sort((a, b) => { const mil = id => { const r = R.candidats[id]; return r ? (r.min + r.max) / 2 : -1e9; }; return mil(b) - mil(a); })"),
            ('"Trier par gain maximal, à ma demande"', '"Trier par gain, à ma demande"'),
            ('"par gain maximal (borne haute de chaque fourchette), à votre demande"', '"par gain, sur le milieu de chaque fourchette, à votre demande"'),
            # P23 : un candidat retiré est dit absent du simulateur (nom et date lus dans les données)
            ('$("lireBody").innerHTML = legendTxt();',
             '$("lireBody").innerHTML = legendTxt();\n'
             '(function(){ const r = D.candidats.filter(c => c.statut === "retire").sort((a, b) => String(a.statut_date).localeCompare(String(b.statut_date))), el = document.querySelector(".def-fac"); if (!r.length || !el) return; '
             'const p = document.createElement("p"); p.className = "small"; p.id = "retires"; '
             'p.textContent = r.map(c => c.nom + " (" + STATUT.retire.toLowerCase() + " le " + dateLongue(c.statut_date) + ")").join(", ") + " : " + (r.length > 1 ? "absents du simulateur, leurs fiches restent dans le rapport." : "absent du simulateur, sa fiche reste dans le rapport."); el.after(p); })();')):
            assert out.count(x) == 1, (x[:70], out.count(x))
            out = out.replace(x, y)
    if nom == "et-pour-moi":
        # Lot 2 du simulateur (choix de l'auteur du 14/12/2026, sur maquette) : l'effet du programme sur le déficit se lit en texte sous le gain,
        # sans barre, et dans les deux sens (un programme qui réduit le déficit a son montant) ; le profil de transmission quitte les profils types ;
        # David Lisnard a sa carte dans le bloc « Transmission », comme tout candidat dont la mesure y est chiffrée. Aucun calcul du moteur ne change.
        GARDE = {"creuse": "Ce n\\'est pas la part de votre foyer : ce chiffre ne dit pas qui paiera ce déficit (impôts, économies ou dette), et il ne se retranche pas de votre gain.",
                 "reduit": "Ce n\\'est pas un gain pour votre foyer : ce chiffre ne dit pas à qui profitera cette réduction, et il ne s\\'ajoute pas à votre gain.",
                 "entre": "Ce n\\'est ni la part ni le gain de votre foyer : ce chiffre ne se combine pas avec votre gain."}
        EFFET = ("function effetDeficit(c){ const sv = solde(c); if (!sv) return null; const n = D.meta.nombre_menages.valeur, mn = Math.min(sv[0], sv[1]) * 1e9 / n, mx = Math.max(sv[0], sv[1]) * 1e9 / n; "
                 "if (mx <= 0) return {sens: \"creuse\", a: -mx, b: -mn}; if (mn >= 0) return {sens: \"reduit\", a: mn, b: mx}; return {sens: \"entre\", a: -mn, b: mx}; }\n")
        FIN = {"avant": "Ces gains sont-ils financés ? Voir l\\'effet de chaque programme sur le déficit, sous la liste.",
               "titre": "Ces gains sont-ils financés ?",
               "sous": "Effet de chaque programme sur le déficit public en 2032, après vérification, en euros par ménage et par an, moyenne nationale.",
               "chapeau": "Ce n\\'est pas la facture de votre foyer. C\\'est ce que le programme ajoute au déficit public, ou lui retire, divisé par le nombre de ménages. Personne ne sait aujourd\\'hui qui le paiera : ne le retranchez pas de votre gain."}
        POURQUOI = ("Quand un programme baisse des impôts ou augmente des prestations sans les financer entièrement, l\\'argent que reçoivent les ménages est une partie de ce qu\\'il ajoute au déficit. "
                    "Ramenés à un ménage, les deux chiffres sont alors du même ordre. Mais ils ne mesurent pas la même chose : votre gain est calculé pour votre foyer, sur les barèmes de 2026 ; "
                    "l\\'effet sur le déficit est une moyenne nationale, en 2032. Un déficit se paiera plus tard, par des impôts, des économies ou de la dette, et personne ne sait aujourd\\'hui qui le paiera. "
                    "C\\'est pourquoi on ne retranche pas l\\'un de l\\'autre.")
        # Choix de l'auteur du 15/12/2026 : dans la ligne d'un programme, un rappel sans chiffre ; les montants dans un bloc à part, sous la liste, sans barre.
        COURT = (EFFET + "function facCourt(c){\n  const f = effetDeficit(c);\n  if (!f) return \"Déficit public : signe du solde non établi (liste à part)\";\n"
                 "  if (f.sens === \"creuse\") return \"Déficit public : en hausse\";\n"
                 "  if (f.sens === \"reduit\") return \"Déficit public : en baisse\";\n"
                 "  return \"Déficit public : en hausse ou en baisse, selon les mesures comptées\";\n}\n"
                 "function finTxt(c){\n  const f = effetDeficit(c);\n  if (!f) return \"Signe du solde non établi (liste à part)\";\n"
                 "  if (f.sens === \"creuse\") return \"Déficit supplémentaire : \" + plage(f.a, f.b) + \" €\";\n"
                 "  if (f.sens === \"reduit\") return \"Déficit réduit : \" + plage(f.a, f.b) + \" €\";\n"
                 "  return \"Entre un déficit supplémentaire et un déficit réduit : \" + plage(f.a, f.a) + \" € en plus à \" + plage(f.b, f.b) + \" € en moins\";\n}\n"
                 "function blocFin(ids){ return '<section class=\"card fin\"><h3>" + FIN["titre"] + "</h3><p class=\"small muted\">" + FIN["sous"] + "</p><p class=\"small\">" + FIN["chapeau"] + "</p><ul class=\"fin-liste\">' + "
                 "ids.map(id => '<li data-fid=\"' + id + '\"><strong>' + esc(CM[id].nom) + '</strong> <span>' + esc(finTxt(CM[id])) + '</span></li>').join(\"\") + "
                 "'</ul><p class=\"small\"><strong>Pourquoi les deux chiffres se ressemblent souvent ?</strong> " + POURQUOI + "</p></section>'; }\n")
        DETAIL = ("function facture(c){\n  const f = effetDeficit(c), n = D.meta.nombre_menages.valeur;\n"
                  "  const head = '<strong>Déficit supplémentaire du programme, en moyenne par ménage.</strong> ';\n"
                  "  if (!f) return '<div class=\"facture\">' + head + 'Signe du solde non établi (liste à part) : déficit par ménage non calculable.</div>';\n"
                  "  const lien = ' <a href=\"' + esc(CFG.url_budget) + '#g-' + c.id + '\">Voir la grille</a>';\n"
                  "  const calc = ' (solde des mesures en 2032 après vérification, avec et sans les mesures juridiquement fragiles, ÷ ' + fmt(n / 1e6, 1) + ' millions de ménages ' + srcBtnA(D.meta.nombre_menages.sources, \"Source\", \"Source du nombre de ménages\") + ' ; calcul de l\\'auteur). ';\n"
                  "  const fin = ' € par ménage et par an, en moyenne nationale';\n"
                  "  if (f.sens === \"creuse\") return '<div class=\"facture\">' + head + 'Déficit supplémentaire du programme en 2032 : ' + plage(f.a, f.b) + fin + calc + '" + GARDE["creuse"] + "' + lien + '</div>';\n"
                  "  if (f.sens === \"reduit\") return '<div class=\"facture\">' + head + 'Déficit réduit par le programme en 2032 : ' + plage(f.a, f.b) + fin + calc + '" + GARDE["reduit"] + "' + lien + '</div>';\n"
                  "  return '<div class=\"facture\">' + head + 'Effet du programme sur le déficit en 2032 : entre ' + plage(f.a, f.a) + ' € en plus et ' + plage(f.b, f.b) + ' € en moins, par ménage et par an, en moyenne nationale' + calc + '" + GARDE["entre"] + "' + lien + '</div>';\n}\n")
        for motif, neuf in ((r"function facCourt\(c\)\{\n.*?\n\}\n", COURT), (r"function facture\(c\)\{\n.*?\n\}\n", DETAIL)):
            assert len(re.findall(motif, out, flags=re.S)) == 1, motif
            out = re.sub(motif, lambda m, neuf=neuf: neuf, out, count=1, flags=re.S)
        for x, y in (
            ("track(mn, mx, dom) + ftrack(c, dom) + '<span class=\"cr-fac\">'", "track(mn, mx, dom) + '<span class=\"cr-fac\">'"),
            ("track(e.min, e.max, dom) + (syn === \"C6\" ? '' : ftrack(c, dom)) + '<span class=\"cr-fac\">'", "track(e.min, e.max, dom) + '<span class=\"cr-fac\">'"),
            ("Sous la barre du gain, une barre noire sur sa propre échelle, qui ne se lit pas sur l\\'axe du gain (la plus longue correspond au plus fort déficit) : le déficit non financé du programme ramené à un ménage : solde",
             "Sous chaque gain, un rappel sans chiffre : le programme fait monter ou baisser le déficit public. Les montants sont sous la liste, dans « Ces gains sont-ils financés ? » : solde"),
            ("  h += axisTxt(dom) + '<div class=\"chart\" id=\"synChart\">' + rows.map(r => synRow(r[0], r[1], dom)).join(\"\") + '</div>';",
             "  h += '<p class=\"small\">" + FIN["avant"] + "</p>';\n  h += axisTxt(dom) + '<div class=\"chart\" id=\"synChart\">' + rows.map(r => synRow(r[0], r[1], dom)).join(\"\") + '</div>';\n  if (rows.length) h += blocFin(rows.map(r => r[0]));"),
            ("let h = rows.length ? axisTxt(dom) + '<div class=\"chart\">'", "let h = rows.length ? '<p class=\"small\">" + FIN["avant"] + "</p>' + axisTxt(dom) + '<div class=\"chart\">'"),
            ("  if (none.length) h += '<div class=\"card none\">", "  if (rows.length) h += blocFin(rows.map(r => r.id));\n  if (none.length) h += '<div class=\"card none\">"),
            ("Son déficit supplémentaire : le déficit qu'il ajoute en 2032 après vérification, divisé entre tous les ménages.", "Son effet sur le déficit : ce qu'il ajoute au déficit, ou lui retire, en 2032 après vérification, divisé entre tous les ménages."),
            ("$(\"cases\").innerHTML = D.cas_types.map(", "$(\"cases\").innerHTML = D.cas_types.filter(c => c.id !== \"C6\").map("),
            ("$(\"synTabs\").innerHTML = D.cas_types.map(", "$(\"synTabs\").innerHTML = D.cas_types.filter(c => c.id !== \"C6\").map("),
            ('<div class="chips" id="synTabs" role="group" aria-label="Choisissez un profil type"></div>',
             '<div class="chips" id="synTabs" role="group" aria-label="Choisissez un profil type"></div>\n    <p class="small muted">Transmission d\'un patrimoine : somme versée une fois, au décès, calculée à part. <a href="#transmission">Ouvrir le calcul de transmission</a></p>'),
            ("et effet des mesures publiées.</p>", "et effet des mesures publiées. <strong>Montant versé une fois, pas chaque année.</strong></p>"),
            ('const rows = [["zemmour", "Suppression des droits de succession", T.zemmour, T.zemmour, "P", TSRC.zemmour],',
             'const rows = [["zemmour", "Suppression des droits de succession", T.zemmour, T.zemmour, "P", TSRC.zemmour],\n    ["lisnard", "Suppression des droits de succession en ligne directe", T.zemmour, T.zemmour, "P", TSRC.lisnard],'),
            ("David Lisnard supprime lui aussi les droits de succession en ligne directe : même montant que pour Éric Zemmour. Autres candidats", "Autres candidats")):
            assert out.count(x) == 1, (x[:70], out.count(x))
            out = out.replace(x, y)
        assert "ftrack(c, dom) +" not in out
    # Fenêtre de présentation du 07/12/2026, choix A1 (arbitré le 28/11/2026) : l'axe s'écrit « Ça tient ? » partout, comme « Chiffres fiables ? ».
    # Hors blocs de données : les textes du jeu suivent les tables et les gabarits du rapport.
    def _interro(s):
        s = re.sub(r"Ça tient(?![  ]\?)", "Ça tient ?", s)
        return s.replace("Ça tient ?</strong> :", "Ça tient ?</strong>").replace("Ça tient ? :", "Ça tient ?").replace("Ça tient ?, puis", "Ça tient ? puis")
    morceaux = re.split(r'(<script type="application/json" id="[a-z]+">.*?</script>)', out, flags=re.S)
    out = "".join(m if m.startswith('<script type="application/json"') else _interro(m) for m in morceaux)
    for b in BLOCS[nom]:
        assert bloc(out, b) == bloc(src, b), (nom, b)
    assert "—" not in out and "–" not in out
    assert "jeu de données)" not in out and "Touchez" not in out.split('id="donnees"')[0]
    open(f"{sortie}/{nom}.html", "w", encoding="utf-8").write(out)
    print(f"{nom} : {len(out)} caractères, sha256 {hashlib.sha256(out.encode()).hexdigest()[:12]} ; retouches : {len(RETOUCHES[nom])} ; variables : sha256 {hashlib.sha256(prefixe(tokens).encode()).hexdigest()[:12]}")
    return prefixe(tokens)


if __name__ == "__main__":
    a = construire("le-budget", sys.argv[1], sys.argv[2])
    b = construire("et-pour-moi", sys.argv[1], sys.argv[2])
    assert a == b and a in open(f"{sys.argv[2]}/le-budget.html", encoding="utf-8").read() and b in open(f"{sys.argv[2]}/et-pour-moi.html", encoding="utf-8").read()
    print("jeu de variables identique dans les deux pages")
