# -*- coding: utf-8 -*-
"""« Les mesures, une par une » : la liste unique de la page d'un candidat de la grille (choix de l'auteur du 09/12/2026 ; registre).

Une ligne par mesure de la grille : montant annoncé, montant compté dans le solde de 2032, façon de compter (table
facons_de_compter), verdict s'il en dit plus que « non vérifiable », et le détail publié à l'annexe A du rapport (repère et origine
de la partie 4, traitement de la partie 6), mot pour mot. Aucun montant n'est calculé ici : tout est lu dans la grille calculée et
dans le jeu. Écrit sorties/fiche_mesures.json ; rendre() en fait le HTML de la page (generation/site/construire_site.py).
Usage : python3 generation/fiche_mesures.py"""
import html as H, json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, "generation"))
SORTIE = os.path.join(RACINE, "sorties", "fiche_mesures.json")
N_PHARES = 5
INCLUSE = "incluse dans une autre ligne"
HORS_MESURE = ("neutre", "hors programme")
SANS_VERDICT = ("non vérifiable", "juridiquement fragile", "à risque")   # la façon de compter le dit déjà


def facon_de(k, facons):
    """Façon de compter d'une ligne : la ligne fragile d'abord, puis la règle, puis le signe du montant compté."""
    if k["fragile"]:
        return next(f for f in facons if f["condition"] == "fragile")
    if k["annonce_exclue"]:
        return next(f for f in facons if f["condition"] == "remplacée")
    if k["regle"] == "confrontée" and not k["compte_chiffres_fiables"]:   # réduction plafonnée au budget (méthode, § 3)
        return next(f for f in facons if f["condition"] == "plafond")
    r = k["retenu"] or 0
    for f in facons:
        if k["regle"] in (f["regles"] or []) and (f["condition"] == "toutes" or (f["condition"] == "creuse" and r < 0) or (f["condition"] == "réduit" and r > 0)):
            return f
    raise ValueError("ligne sans façon de compter : %s (règle « %s », montant compté %s)" % (k["ligne_id"], k["regle"], r))


def textes_publies(c, g):
    """Textes des parties 4 et 6 de l'annexe A, tels que le rapport les publie (retouches comprises), par identifiant de ligne.
    Les lignes des tableaux sont relues dans l'ordre où generation/rapport.py les écrit."""
    import rapport as R
    B = R.blocs_annexe_a(c, g)
    for r in R.retouches():
        if r["candidat"] == c["id"]:
            B[r["section"]][B[r["section"]].index(r["ligne_generee"])] = r["ligne_publiee"]

    def rangs(bloc):
        out = []
        for x in bloc:
            if x.startswith("| ") and not x.startswith(("| ---", "| Mesure |", "| Poste |", "| Ligne |", "| **Solde", "| Solde avec elles")):
                cases = x[2:-2].split(" | ")
                if len(cases) != 4:
                    raise ValueError("ligne de tableau de l'annexe A de forme inattendue : " + x[:80])
                out.append(cases)
        return out
    V = c["lignes_verifiees"]
    ids4 = [l["id"] for l in V if l.get("compte_pour_il_dit_vrai")] + [l["id"] for l in V if not l.get("compte_pour_il_dit_vrai")]
    K = [k for k in g["composantes"] if k["regle"] != INCLUSE]
    num = lambda v: isinstance(v, (int, float)) and v
    ids6 = ([k["ligne_id"] for k in K if not k["fragile"] and k["retenu"]] + [k["ligne_id"] for k in K if k["fragile"]]
            + [k["ligne_id"] for k in K if not k["fragile"] and not k["retenu"] and num(k["montant_candidat"])])
    r4, r6 = rangs(B["4"]), rangs(B["6"])
    if len(r4) != len(ids4) or len(r6) != len(ids6):
        raise ValueError("annexe A de %s : %d et %d lignes lues, %d et %d attendues" % (c["id"], len(r4), len(r6), len(ids4), len(ids6)))
    return {i: x[2] for i, x in zip(ids4, r4)}, {i: x[3] for i, x in zip(ids6, r6)}


def lignes(c, g, facons):
    import rapport as R
    V = {l["id"]: l for l in c.get("lignes_verifiees") or []}
    T4, T6 = textes_publies(c, g)
    out = []
    for rang, k in enumerate(g["composantes"]):
        l = V.get(k["ligne_id"])
        if k["regle"] == INCLUSE and not l:
            continue
        f = facon_de(k, facons)
        m = k["montant_candidat"]
        # Montant annoncé : son niveau de 2032, celui du solde annoncé (registre, 09/12/2026). Une annonce remplacée, qui
        # n'entre plus dans le solde annoncé, garde son montant d'origine, signé par le sens de la mesure.
        chiffre = m not in (None, "") or bool(k.get("annonce_2032"))
        sens = {"améliore": 1, "dégrade": -1}.get(k["sens"])
        if not chiffre:
            a32 = None
        elif k["annonce_exclue"] or k.get("annonce_2032") is None:
            a32 = (m * sens if sens else m) if isinstance(m, (int, float)) else None
        else:
            a32 = k["annonce_2032"]
        theme = R.THEMES.match(k["libelle"])
        # Détail : le texte de la partie 4 (repère et origine, ou motif), puis celui de la partie 6 (traitement), tels que publiés.
        # Une ligne que le rapport n'écrit dans aucun de ses deux tableaux (rien d'annoncé, rien de compté) donne son traitement publié.
        detail = [T4[k["ligne_id"]]] if k["ligne_id"] in T4 else []
        t = T6.get(k["ligne_id"]) or (R.cell(k["traitement_publie"]) if k["traitement_publie"] and not detail else "")
        if t and t != "non trouvé" and t not in detail:
            detail.append(("Dans le solde de 2032 : " + t) if detail else t)
        # Verdict court dans la ligne ; le verdict publié, quand il est plus long, est donné dans le détail, mot pour mot.
        verdict = re.split(r" \(| ; ", l["verdict"])[0] if l and (l.get("categorie") not in SANS_VERDICT or f["facon_id"] == "plafond") else None
        if verdict and f["facon_id"] == "plafond" and verdict.startswith("dans la limite"):   # la façon de compter le dit déjà
            verdict = None
        if verdict and l["verdict"] != verdict:
            detail.insert(0, "Verdict : " + l["verdict"] + ".")
        out.append({"id": k["ligne_id"], "rang": rang, "theme": theme.group(1) if theme else None, "libelle": R.lib(k["libelle"]),
                    "annonce_md": a32, "annonce": "non chiffré" if a32 is None else R.md(a32),
                    "compte_md": None if k["regle"] == INCLUSE else k["retenu"],
                    "compte": INCLUSE if k["regle"] == INCLUSE else R.md(k["retenu"] or 0), "fragile": bool(k["fragile"]),
                    "facon": f["facon_id"], "verdict": (verdict[:1].upper() + verdict[1:]) if verdict else None, "detail": detail,
                    "phare": False, "hors_annonce": bool(k["annonce_exclue"]), "hors_mesure": k["regle"] in HORS_MESURE})
    # Les annonces les plus lourdes : niveau de 2032 annoncé le plus grand en valeur absolue, hors lignes exclues du solde annoncé et hors
    # lignes qui ne sont pas une mesure du programme (règle « neutre » ou « hors programme ») ; à égalité, ordre de la table.
    cand = [x for x in out if x["annonce_md"] and not x["hors_annonce"] and not x["hors_mesure"]]
    for x in sorted(cand, key=lambda x: (-abs(x["annonce_md"]), x["rang"]))[:N_PHARES]:
        x["phare"] = True
    # Ordre d'affichage : celui de la table (des textes de détail renvoient à la ligne précédente ou suivante) ; les filtres trient.
    return out


def construire():
    import rapport as R
    T = R.TB.tout()
    G = R.GR.calculer(T)
    jeu = R.JE.construire(T, G)
    facons = sorted(T["facons_de_compter"], key=lambda f: f["ordre"])
    res = {"facons": [{"id": f["facon_id"], "libelle": f["libelle"], "definition": f["definition"]} for f in facons], "candidats": {}}
    for c in jeu["candidats"]:
        g = G.get(c["id"])
        if g and g.get("composantes") and c["grille"].get("liste_a_part") is False:
            res["candidats"][c["id"]] = lignes(c, g, facons)
    return res


def rendre(D, cid, e=H.escape):
    """HTML de la section pour un candidat de la grille ; chaîne vide pour les autres."""
    L = D["candidats"].get(cid)
    if not L:
        return ""
    F = {f["id"]: f for f in D["facons"]}
    presentes = [f for f in D["facons"] if any(x["facon"] == f["id"] for x in L)]
    phares = sorted([x for x in L if x["phare"]], key=lambda x: (-abs(x["annonce_md"]), x["rang"]))
    themes = []
    for x in sorted(L, key=lambda x: x["rang"]):
        if x["theme"] and x["theme"] not in themes:
            themes.append(x["theme"])

    def facon(x):
        return '<span class="facon f-%s">%s</span>' % (x["facon"], e(F[x["facon"]]["libelle"]))

    def compte(x):
        return e(x["compte"]) + (" à part" if x["fragile"] and x["compte_md"] else "")

    h = ['<h2 id="mesures">Les mesures, une par une</h2>',
         '<p>Une ligne par mesure : ce que le programme annonce, ce que nous comptons dans le solde de 2032, et comment. '
         'Montants en Md€ ; « + » réduit le déficit, « - » le creuse. Le montant annoncé est celui du programme, ramené à l\'année 2032 comme dans le solde annoncé : '
         'une enveloppe sur plusieurs années est divisée par sa durée, une mesure d\'une seule année vaut zéro en 2032. '
         'Le montant d\'origine et sa période sont dans le détail de la ligne.</p>']
    if phares:
        h += ['<h3 id="mesures-lourdes">Les annonces les plus lourdes</h3>',
              '<p>Les montants les plus élevés que le programme annonce lui-même, cinq au plus, avec ce que nous en comptons.</p>', '<ul class="lourdes">']
        for x in phares:
            h.append('<li><span class="m">%s</span> <span class="a">annoncé : <b>%s</b></span> <span class="c">compté : <b>%s</b></span> %s</li>'
                     % (e(x["libelle"]), e(x["annonce"]), compte(x), facon(x)))
        h.append('</ul>')
    h += ['<h3 id="mesures-toutes">Toutes les mesures (%d)</h3>' % len(L), '<p>Chaque mesure est rangée selon la façon dont nous la comptons :</p>',
          '<ul class="facons">']
    for f in presentes:
        h.append('<li><span class="facon f-%s">%s.</span> %s</li>' % (f["id"], e(f["libelle"]), e(f["definition"])))
    h.append('</ul>')
    h.append('<p class="filtres" data-filtre="facon"><span>Filtrer par façon de compter :</span> <button type="button" data-v="" aria-pressed="true">Toutes <b>%d</b></button>' % len(L)
             + "".join('<button type="button" data-v="%s" aria-pressed="false">%s <b>%d</b></button>' % (f["id"], e(f["libelle"]), sum(1 for x in L if x["facon"] == f["id"])) for f in presentes) + '</p>')
    if len(themes) > 1:
        h.append('<p class="filtres" data-filtre="theme"><span>Filtrer par thème :</span> <button type="button" data-v="" aria-pressed="true">Tous les thèmes</button>'
                 + "".join('<button type="button" data-v="%s" aria-pressed="false">%s <b>%d</b></button>' % (e(t), e(t), sum(1 for x in L if x["theme"] == t)) for t in themes) + '</p>')
    h.append('<details class="toutes"><summary><span class="ferme">Afficher les %d mesures, une par ligne ; ouvrez une ligne pour lire le détail</span><span class="ouvert">Replier la liste</span></summary>' % len(L))
    h.append('<p class="mesures-tete" aria-hidden="true"><span>Mesure</span><span>Annoncé (Md€)</span><span>Compté en 2032 (Md€)</span><span>Façon de compter et verdict</span></p>')
    h.append('<ul class="mesures">')
    for x in L:
        tete = ('<span class="m">%s%s</span><span class="a"><i>Annoncé : </i>%s</span><span class="c"><i>Compté : </i>%s</span><span class="f">%s%s</span>'
                % ('<small>%s</small> ' % e(x["theme"]) if x["theme"] else "", e(x["libelle"]), e(x["annonce"]), compte(x), facon(x),
                   ' <span class="v">%s</span>' % e(x["verdict"]) if x["verdict"] else ""))
        attrs = ' data-facon="%s" data-theme="%s"' % (x["facon"], e(x["theme"] or ""))
        if x["detail"]:
            h.append('<li%s><details><summary>%s</summary>%s</details></li>' % (attrs, tete, "".join("<p>%s</p>" % e(p) for p in x["detail"])))
        else:
            h.append('<li%s><div class="sans-detail">%s</div></li>' % (attrs, tete))
    h.append('</ul></details>')
    return "\n".join(h)


if __name__ == "__main__":
    D = construire()
    json.dump(D, open(SORTIE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("mesures une par une :", ", ".join("%s %d" % (k, len(v)) for k, v in D["candidats"].items()))
