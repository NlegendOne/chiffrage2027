# -*- coding: utf-8 -*-
"""Génération du rapport et de sa version grand public à partir des gabarits (gabarits/rapport/) et des sorties.

Le gabarit porte le texte rédigé ; chaque bloc de résultats y est une ligne « [[bloc]] » que ce module remplit depuis le jeu de
données et la grille calculée : tableaux des deux soldes, tableau de synthèse, « gain contre facture », résultats de chaque fiche,
sections 4, 6 et 7 de l'annexe A, et sections datées de l'historique (table historique : une ligne garde la valeur de sa date).
Aucun nombre n'est écrit ici. Usage : python3 generation/rapport.py [<dossier de sortie>]"""
import csv, json, math, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from moteur import tables as TB, grille as GR, jeu as JE

GAB = os.path.join(RACINE, "gabarits", "rapport")
MOTS = {"A": "fiables", "B": "plutôt fiables", "C": "enjolivés", "D": "très enjolivés"}
RIEN = "trop peu de chiffres vérifiables"
# Axe « Et le déficit ? » (choix de l'auteur du 08/12/2026) : les libellés sont lus tels quels dans sorties/axe_deficit.json ; les lettres
# de l'axe ne sont plus écrites dans le rapport, sauf dans la correspondance de l'annexe B et dans les lignes datées.
AXE_DEFICIT = json.load(open(os.path.join(RACINE, "sorties", "axe_deficit.json"), encoding="utf-8"))
AX = AXE_DEFICIT["candidats"]
# Seuil de la méthode (§ 1) qu'une autre lecture ferait atteindre, dit en mots (registre, 08/12/2026, second lot, point 12).
SERAIT = {"A": "ramènerait le déficit sous 3 %", "B": "ferait plus de la moitié du chemin vers 3 %",
          "C": "ferait moins de la moitié du chemin vers 3 %", "D": "creuserait le déficit"}


def choix_axe(cid):
    return {x["variante"]: x for x in AX[cid]["choix"]}


def reserves_axe(cid):
    return "".join(" " + r["texte"] for r in AX[cid]["reserves"])
LIB_VAR = {"totaux non détaillés crédités": "totaux non détaillés crédités", "floues et totaux non détaillés crédités": "lignes floues et totaux non détaillés crédités",
           "floues créditées au montant du candidat": "lignes floues créditées au montant du candidat"}
COURT = {"économies et recettes non détaillées ou non créditées": "non détaillé ou non crédité", "mesures juridiquement fragiles": "juridiquement fragile",
         "chiffres corrigés par un repère": "corrigé par un repère", "mesures que le candidat ne chiffre pas": "non chiffré par le candidat",
         "autres lectures de l'auteur": "autres lectures", "hausse déjà votée, commune à tous": "déjà voté"}
VERDICT = {"cohérent": "Cohérent", "surestimé": "Surestimé", "sous-estimé": "Sous-estimé", "favorable au solde": "Favorable au solde"}


def tronq(v, dec=1):
    """Taux de « Chiffres fiables ? », en pour cent : décimale tronquée, jamais arrondie (règle d'affichage du 21/12/2026)."""
    return (int(round(v * 1000)) // 10 ** (3 - dec)) / 10 ** dec


def fmt(v, dec=1, sign=False):
    p = 10 ** dec
    r = math.floor(abs(v) * p + 0.5) / p
    i, _, d = f"{r:.{dec}f}".partition(".")
    t = re.sub(r"\B(?=(\d{3})+(?!\d))", " ", i) + ("," + d if d else "")
    return t if r == 0 else ("-" + t if v < 0 else ("+" if sign else "") + t)


def md(v, sign=True):
    return fmt(v, 2 if abs(v) < 1 and round(abs(v) * 10) != abs(v) * 10 else 1, sign)


def f1(v):
    return "non calculé" if v is None else fmt(v, 1, True)


# ---- mise en forme des textes de ligne pour l'annexe A : retire les renvois de travail, sans toucher aux nombres
SUBS = [(r"choix C5 \(a\), retenu par défaut le 23/11 : ", ""), (r"même lecture que C5", "même lecture que pour la TICPE"), (r" \(choix C1, lignes? [^)]*\)", ""),
        (r", ouverte par le second calcul", ""), (r" \(R\d{1,2}, point \d+\)", ""), (r" \(calcul de contrôle\)", ""),
        (r"\bchez (Tondelier|Retailleau|Zemmour|Lisnard|Glucksmann|Attal|Roussel|Ruffin)\b", r"pour le programme de \1"),
        (r"de (Glucksmann|Tondelier|Zemmour) et d'Attal", r"des programmes de \1 et d'Attal")]
CLAUSE = re.compile(r"premier calcul|second calcul|calcul de contrôle|rapproch|ligne inchangée|ancienne ligne|\bR\d{1,2} ?[\(:]|\bLP-\w+|^\s*R\d{1,3}(?:\s*,\s*R\d{1,3})*\s*$")   # clause réduite à des codes de règles (relecture du 07/12/2026)
THEMES = re.compile(r"^(Compétitivité|Fraude|Immigration|Pouvoir d'achat|Programme présidentiel|Rationalisation des dépenses|Sécurité sociale|Union européenne|"
                    r"Collectivités territoriales|Justice fiscale et sociale|Retraites|Énergie|État|Santé|Logement|Agriculture|Famille|Défense|Sécurité|Éducation|"
                    r"Écologie|Outre-mer|Culture|Fiscalité)[^:]* : ")


def propre(t):
    for a, b in SUBS:
        t = re.sub(a, b, t)
    return " ; ".join(x for x in t.split(" ; ") if not CLAUSE.search(x))


def cell(t):
    t = propre((t or "").replace("|", "/").replace("\n", " ").strip())
    return t[:1].upper() + t[1:] if t else "non trouvé"


def lib(k):
    return cell(re.sub(r"^[^:]{3,40} : ", "", k) if THEMES.match(k) else k)


# ---- blocs de résultats
def grille_candidats(jeu):
    return [c for c in jeu["candidats"] if c["grille"].get("liste_a_part") is False]


def tri_nom(G):
    return sorted(G, key=lambda c: c["nom"].split(" ")[-1].replace("É", "E"))


def tri_deux_soldes(G):
    G = sorted(G, key=lambda c: c["nom"].split()[-1] if c["id"] != "villepin" else "Villepin")
    return sorted(G, key=lambda c: {"le-pen": "Le Pen"}.get(c["id"], c["nom"].split()[-1]).replace("é", "e").replace("É", "E"))


def vrai_synth(vr):
    if vr["rien_a_verifier"]:
        n = vr["lignes_confrontees"]
        return f"{RIEN} ({n} montant{'s' if n > 1 else ''} confronté{'s' if n > 1 else ''})"
    return f"{MOTS[vr['lettre']]} ({fmt(tronq(vr['taux'] * 100), 1)} % : {fmt(vr['ecarts_md'], 2)} Md€ sur {fmt(vr['montant_confronte_md'], 1)}, {vr['lignes_confrontees']} montants)"


def sans_strict(V):
    """Le solde strict est publié à part, sans lettre (glossaire ; relecture du 07/12/2026) : il ne figure pas parmi les choix qui changeraient la lettre."""
    return [v for v in V if not v["variante"].lower().startswith("solde strict")]


def variantes(ct, cid):
    out = []
    ch = choix_axe(cid)
    for v in sans_strict(ct["variantes_qui_changent_la_lettre"]):
        l = v["variante"]
        x = ch[l]
        l = LIB_VAR.get(l, l if l[1:2].isupper() else l[:1].lower() + l[1:])   # sigle : « CSG » garde sa majuscule
        if v["lettre"] != ct["lettre"]:
            out.append(f"{l} : {x['libelle_en_phrase']}")
        else:
            out.append(f"{l} : {x['libelle_en_phrase']} (avec les mesures fragiles : {x['avec_fragiles']['libelle_en_phrase']})")
    return " ; ".join(out) or "aucun"


def autres_lectures(c):
    """Choix P2 (fenêtre de présentation du 07/12/2026) : les lettres que donneraient les lectures publiées, quand elles diffèrent."""
    g = c["grille"]; ct, vr = g["ca_tient"], g["il_dit_vrai"]
    out = []
    vs = [v for v in ct["variantes_qui_changent_la_lettre"] if v["lettre"] != ct["lettre"] and not v["variante"].lower().startswith("solde strict")]   # le solde strict est publié sans lettre
    ls = sorted({v["lettre"] for v in vs})
    if ls:
        mots = [SERAIT[x] for x in ls]
        out.append(("selon d'autres lectures publiées, le programme " if len(vs) > 1 else "selon une autre lecture publiée, le programme ")
                   + (", ".join(mots[:-1]) + " ou " + mots[-1] if len(mots) > 1 else mots[0]))
    # autre lecture de « Chiffres fiables ? » : hors de la phrase de tête tant qu'elle n'est structurée que pour un candidat (registre, 07/12/2026)
    return out


def phrase(c, gr, courte=False):
    """Phrase-réponse d'une fiche. gr : le candidat dans la grille (sorties/grille.json), pour le pourcentage à l'autre bout."""
    g = c["grille"]; ct, vr = g["ca_tient"], g["il_dit_vrai"]; v = ct["solde_2032_md"]
    debut = "Après vérification" if vr["lignes_confrontees"] else "Selon le calcul de l'auteur"
    s = debut + ", le programme " + AX[c["id"]]["libelle_en_phrase"]
    if vr["rien_a_verifier"]:
        s += " ; trop peu de montants confrontés à un repère pour juger de leur fiabilité"
    else:
        tm = (gr.get("il_dit_vrai") or {}).get("taux_max")
        s += f" ; les montants vérifiés sont enjolivés de {fmt(tronq(vr['taux'] * 100), 1)} %"
        if not courte and tm is not None and fmt(tronq(tm * 100), 1) != fmt(tronq(vr["taux"] * 100), 1):
            s += f" ({fmt(tronq(tm * 100), 1)} % à l'autre bout de nos fourchettes)"
    for a in ([] if courte else autres_lectures(c)):
        s += " ; " + a
    return s + "." + reserves_axe(c["id"])


def bloc_synthese(jeu):
    out = []
    for c in tri_nom(grille_candidats(jeu)):
        g = c["grille"]
        ct, vr, tr = g["ca_tient"], g["il_dit_vrai"], g["transparence"]
        fr = "aucune mesure fragile" if not ct["mesures_fragiles"] else AX[c["id"]]["avec_fragiles"]["libelle"]
        out.append(f"| {c['nom']} | {fmt(ct['solde_2032_md'], 1, True)} Md€ ({fmt(ct['solde_2032_points'], 2, True)} pt) | {AX[c['id']]['mot']} | {fr} | {vrai_synth(vr)} | {tr['oui']}/{tr['sur']} | {variantes(ct, c['id'])} |")
    return out


def bloc_facture(jeu):
    men = jeu["meta"]["nombre_menages"]["valeur"]
    eur = lambda x: fmt(x * 1e9 / men, 0, True) + " €"
    out = []
    for c in tri_nom(grille_candidats(jeu)):
        ct = c["grille"]["ca_tient"]
        out.append(f"| {c['nom']} | {fmt(ct['solde_2032_md'], 1, True)} Md€ | {eur(ct['solde_2032_md'])} | {'identique' if not ct['mesures_fragiles'] else eur(ct['solde_avec_fragiles_md'])} |")
    return out


def bloc_fiche(c, quoi, gr):
    g = c["grille"]
    ct, vr, tr = g["ca_tient"], g["il_dit_vrai"], g["transparence"]
    if quoi == "phrase":
        return ["**En une phrase.** " + phrase(c, gr)]
    if quoi == "ca_tient":
        pc = f", soit {fmt(ct['part_du_chemin'] * 100, 0)} % du chemin vers 3 %" if ct["part_du_chemin"] is not None else ""
        pts = fmt(ct["solde_2032_points"], 1, True)
        an = ct["annonce"]
        ann = (f"| Ce que le programme annonce | {fmt(an['solde_md'], 1, True)} Md€ en 2032 (total des {an['annonces_chiffrees']} annonces chiffrées du candidat, calcul de l'auteur) |"
               if an.get("solde_md") is not None else "| Ce que le programme annonce | Trop peu d'annonces chiffrées pour un total |")
        # Le libellé de l'axe dit déjà le montant (sorties/axe_deficit.json) : il n'est pas suivi du solde signé (doublon relevé le 09/12/2026, retiré le 11/12/2026).
        return [ann, f"| Et le déficit ? | **{AX[c['id']]['libelle']}** en 2032 ({pts} point{'s' if abs(ct['solde_2032_points']) >= 2 else ''} de PIB).{reserves_axe(c['id'])} |"]
    if quoi == "fragiles":
        strict = (f"| Solde strict | {fmt(ct['solde_strict_md'], 1, True)} Md€ : sans les {fmt(ct['credite_au_seul_chiffre_md'], 1)} Md€ d'économies et de recettes créditées au seul chiffre du candidat |"
                  if ct.get("credite_au_seul_chiffre_md") else "| Solde strict | Identique : aucune économie ni recette créditée au seul chiffre du candidat |")
        return ["| Avec les mesures juridiquement fragiles | Aucune mesure fragile |" if not ct["mesures_fragiles"] else
                f"| Avec les mesures juridiquement fragiles | **{AX[c['id']]['avec_fragiles']['libelle']}** en 2032 |", strict]
    if quoi == "fiables":
        if vr["rien_a_verifier"]:
            n = vr["lignes_confrontees"]
            return [f"| Chiffres fiables ? | {RIEN.capitalize()} ({n} montant{'s' if n > 1 else ''} confronté{'s' if n > 1 else ''}) |"]
        return [f"| Chiffres fiables ? | **{MOTS[vr['lettre']].capitalize()}** : {fmt(tronq(vr['taux'] * 100), 1)} % ({fmt(vr['ecarts_md'], 2)} Md€ d'écarts sur "
                f"{fmt(vr['montant_confronte_md'], 1)} Md€ confrontés, {vr['lignes_confrontees']} montants) |"]
    if quoi == "transparence":
        return [f"| Transparence | {tr['oui']} critère{'s' if tr['oui'] > 1 else ''} sur {tr['sur']} |"]
    raise ValueError(quoi)


def bloc_deux_soldes_essentiel(jeu):
    G = tri_deux_soldes(grille_candidats(jeu))
    chemin = jeu["meta"]["grille"]["ca_tient"]["chemin_md"]
    # L'écart est une distance, donnée sans signe ; un poste est donné par son effet sur le solde, comme sur les fiches (choix de l'auteur du 16/12/2026).
    rows = ["| Candidat | Ce que le programme annonce (Md€, 2032) | Ce que nous avons pu vérifier (Md€, 2032) | Écart | Premier poste de l'écart |", "| --- | --- | --- | --- | --- |"]
    for c in G:
        ct = c["grille"]["ca_tient"]
        an = ct["annonce"]
        gros = max(an["postes"] or [{"poste": "", "montant_md": 0}], key=lambda x: abs(x["montant_md"]))
        rows.append(f"| {c['nom']} | {f1(an['solde_md']) if an['solde_md'] is not None else 'trop peu d' + chr(39) + 'annonces chiffrées'} | {f1(ct['solde_2032_md'])} | "
                    f"{fmt(an['ecart_md'], 1) if an['ecart_md'] is not None else 'sans objet'} | {COURT.get(gros['poste'], '') + (' ' + f1(-gros['montant_md']) if gros['poste'] else '')} |")
    na = sum(1 for c in G if (c["grille"]["ca_tient"]["annonce"]["solde_md"] or -1e9) >= chemin)
    rows += ["", f"Sur leurs propres chiffres, {na} programme{'s' if na > 1 else ''} ramèneraient le déficit sous 3 % en 2032 (calcul de l'auteur : total des annonces chiffrées "
                 "de chaque candidat, au niveau de 2032, sans correction par un repère). Le détail de l'écart, poste par poste, est en annexe A."]
    return rows


def bloc_deux_soldes_annexe(jeu):
    G = tri_deux_soldes(grille_candidats(jeu))
    rows = ["| Candidat | Annoncé | Annonces chiffrées | Non détaillé ou non crédité | Juridiquement fragile | Corrigé par un repère | Non chiffré par le candidat | Autres lectures | Déjà voté | Vérifié | Solde strict |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for c in G:
        ct = c["grille"]["ca_tient"]
        an = ct["annonce"]
        po = {x["poste"]: x["montant_md"] for x in an["postes"] or []}
        rows.append(f"| {c['nom']} | {f1(an['solde_md'])} | {an['annonces_chiffrees']} | " +
                    " | ".join(f1(-po[p] if po.get(p) else 0.0) if an["ecart_md"] is not None else "sans objet" for p in GR.POSTES) +
                    f" | {f1(ct['solde_2032_md'])} | {f1(ct['solde_strict_md'])} |")
    rows += ["", "", "**Bilans publiés dans les programmes.** Quand un programme publie lui-même un total en euros, il est donné ici, avec l'écart à notre total des annonces "
                 "et sa cause. Les autres programmes ne donnent qu'une cible en pourcentage du PIB, ou aucun total.", ""]
    for c in G:
        b = c["grille"]["ca_tient"]["annonce"].get("bilan_candidat")
        if b:
            e = b["ecart_md"]
            rows.append(f"- {c['nom']} : {b['texte']} ({b['source']}). " + ("Notre total retrouve ce chiffre." if abs(e) < 0.05 else
                        f"Écart avec notre total : {f1(e)} Md€ (calcul de l'auteur)" + (f" : {b['pourquoi']}." if b.get("pourquoi") else ".")))
    return rows


# Choix P20 (fenêtre de présentation du 07/12/2026) : la règle appliquée à chaque poste, en une phrase, avec son renvoi à la méthode.
# Mêmes groupes que donnees/LISEZ-MOI.md (« Règles de calcul d'une ligne »).
_R_CANDIDAT = ("non vérifiable précise", "coût du candidat", "enveloppe", "enveloppe ou coût du candidat", "à risque", "ajustement",
               "chiffrage du candidat hors total", "lecture du candidat")
_R_NON = ("non vérifiable floue", "non rattaché", "non créditée (mécanisme)")
_R_NULLE = ("neutre", "ponctuelle", "croissance", "hors programme", "non chiffrée", "incluse dans une autre ligne")
_R_AUTEUR = ("chiffrage de l'auteur", "calcul de l'auteur", "chiffrage d'un tiers")


def regle_appliquee(k):
    r = k["regle"]
    if r in _R_CANDIDAT:
        t = "Comptée au chiffre du candidat (méthode, § 2)"
    elif r == "autofinancement non crédité":
        t = "Coût compté au chiffre du candidat, autofinancement annoncé non crédité (méthode, § 2)"
    elif r in _R_NON:
        t = "Non comptée : levier, liste ou mécanisme non décrit par le candidat (méthode, § 2)"
    elif r == "retour mécanique non crédité":
        t = "Non comptée : retour attendu sur d'autres recettes, non crédité (méthode, § 2)"
    elif r in _R_NULLE:
        t = "Sans effet sur le solde de 2032 (méthode, § 2)"
    elif r in _R_AUTEUR:
        qui = "Chiffrée " + ("par un tiers" if r == "chiffrage d'un tiers" else "par l'auteur")
        ret, fav, dfv = (k.get(c) for c in ("retenu", "favorable", "defavorable"))
        proche = lambda x, y: x is not None and y is not None and abs(x - y) < 5e-4
        if fav is None or dfv is None or proche(fav, dfv):
            t = qui + " (méthode, § 2)"
        elif proche(ret, fav):
            t = qui + ", bout favorable au candidat retenu (méthode, § 2)"
        else:
            t = qui + ", valeur retenue et autre hypothèse dans le détail (méthode, § 2)"
    elif r == "hausse déjà votée":
        t = "Déjà votée : comptée de la même façon à tous les candidats (méthode, § 2, règle 21)"
    elif r == "confrontée":
        t = "Montant du candidat confronté à un repère de la même mesure (méthode, § 3)"
    elif r == "non trouvé":
        t = "Donnée introuvable : rien n'est compté"
    else:
        raise ValueError("règle sans phrase : " + r)
    return t + (" ; juridiquement fragile, hors du solde principal" if k.get("fragile") else "")


def blocs_annexe_a(c, g):
    """Sections 4, 6 et 7 de l'annexe A d'un candidat de la grille. c : candidat du jeu ; g : sorties de la grille (lignes calculées)."""
    ct = c["grille"]["ca_tient"]
    K = [k for k in g["composantes"] if k["regle"] != "incluse dans une autre ligne"]
    txt = lambda k: k["traitement_publie"] or ""
    conf = [l for l in c["lignes_verifiees"] if l.get("compte_pour_il_dit_vrai")]
    autres = [l for l in c["lignes_verifiees"] if not l.get("compte_pour_il_dit_vrai")]
    s4 = ["#### 4. Lignes vérifiées", ""]
    if conf:
        s4 += [f"Montants confrontés à un repère de la même mesure ({len(conf)} lignes), comptés dans « Chiffres fiables ? » :", "",
               "| Mesure | Montant annoncé | Chiffre de comparaison (origine, année) | Verdict |", "| --- | --- | --- | --- |"]
        for l in conf:
            v = l["verdict"]
            v = v[:1].upper() + v[1:]
            m = l["chiffre_candidat_md"]
            s4.append(f"| {lib(l['mesure'])} | {fmt(m, 2 if m % 1 and round(m * 10) != m * 10 else 1)} Md€ | "
                      f"{cell(l.get('repere'))} Origine : {l.get('origine_comparaison') or 'non trouvé'}, {l.get('annee_comparaison') or 'année non trouvée'}. | {v} |")
    else:
        s4 += ["Aucun montant du programme n'a pu être confronté à un repère de la même mesure.", ""]
    if autres:
        s4 += ["", "Autres lignes, non comptées dans « Chiffres fiables ? » (juridiquement fragiles ou non vérifiables) :", "",
               "| Mesure | Montant annoncé | Pourquoi | Verdict |", "| --- | --- | --- | --- |"]
        for l in autres:
            m = l.get("chiffre_candidat_md")
            s4.append(f"| {lib(l['mesure'])} | {(md(m, False) + ' Md€') if isinstance(m, (int, float)) else 'non chiffré'} | {cell(l.get('traitement_solde_2032') or l.get('repere'))} | {cell(l['verdict'])} |")
    pts, ptf = ct["solde_2032_points"], ct["solde_avec_fragiles_points"]
    tete = f"**Solde après vérification en 2032 : {fmt(ct['solde_2032_md'], 1, True)} Md€, soit {fmt(pts, 1, True)} point{'s' if abs(pts) >= 2 else ''} de PIB, sans les mesures juridiquement fragiles"
    frag = [k for k in K if k["fragile"]]
    tete += (f" ; {fmt(ct['solde_avec_fragiles_md'], 1, True)} Md€ ({fmt(ptf, 1, True)} point{'s' if abs(ptf) >= 2 else ''}) avec elles.**" if frag else ". Aucune mesure juridiquement fragile.**")
    s6 = ["#### 6. Solde 2032 après vérification", "", tete + " Calcul de l'auteur, poste par poste :", "", "| Poste | Md€ | Règle appliquée | Traitement |", "| --- | --- | --- | --- |"]
    for k in K:
        if not k["fragile"] and k["retenu"]:
            s6.append(f"| {lib(k['libelle'])} | {md(k['retenu'])} | {regle_appliquee(k)} | {cell(txt(k))} |")
    s6.append(f"| **Solde sans les mesures juridiquement fragiles** | **{fmt(ct['solde_2032_md'], 1, True)}** |  |  |")
    for k in frag:
        s6.append(f"| {lib(k['libelle'])} | {md(k['retenu'])} | {regle_appliquee(k)} | {cell(txt(k))} |")
    if frag:
        s6.append(f"| Solde avec elles | {fmt(ct['solde_avec_fragiles_md'], 1, True)} |  |  |")
    zero = [k for k in K if not k["fragile"] and not k["retenu"] and isinstance(k["montant_candidat"], (int, float)) and k["montant_candidat"]]
    if zero:
        s6 += ["", "Lignes annoncées avec un montant et non comptées dans le solde :", "", "| Ligne | Annoncé | Règle appliquée | Pourquoi |", "| --- | --- | --- | --- |"]
        for k in zero:
            s6.append(f"| {lib(k['libelle'])} | {md(k['montant_candidat'], False)} Md€ | {regle_appliquee(k)} | {cell(txt(k))} |")
    V = sans_strict(ct["variantes_qui_changent_la_lettre"])
    if V:
        s6 += ["", "Choix de calcul qui changeraient le résultat :", ""]
        ch = choix_axe(c["id"])
        for v in V:
            t = v["variante"]
            t = t[:1].upper() + t[1:]
            if v["lettre"] != ct["lettre"]:
                s6.append(f"- {t} : {ch[v['variante']]['libelle_en_phrase']}.")
            else:
                s6.append(f"- {t} : {ch[v['variante']]['libelle_en_phrase']} ; avec les mesures fragiles, {ch[v['variante']]['avec_fragiles']['libelle_en_phrase']}.")
    rem = c["grille"].get("remarques") or []
    if rem:
        s6 += ["", "Remarques de calcul :", ""] + [f"- {cell(r)}" for r in rem]
    tr = c["grille"]["transparence"]
    s7 = ["#### 7. Transparence : les 7 critères", "", f"{tr['oui']} critère{'s' if tr['oui'] > 1 else ''} sur {tr['sur']}.", "", "| Critère | Oui ou non | Justification |", "| --- | --- | --- |"]
    for x in tr["criteres"]:
        s7.append(f"| {x['critere']} | {'Oui' if x['oui'] else 'Non'} | {cell(x.get('justification'))} |")
    return {"4": s4 + [""], "6": s6 + [""], "7": s7 + [""]}


def retouches():
    """Lignes de l'annexe A dont le texte publié diffère du texte des tables (retouches faites dans le seul rapport avant la migration).
    Chaque retouche a son motif ; la liste doit se vider à mesure que les textes des tables sont alignés."""
    p = os.path.join(GAB, "retouches.csv")
    if not os.path.exists(p):
        return []
    return list(csv.DictReader(open(p, encoding="utf-8", newline="")))


def bloc_grand_public(jeu, G):
    out = []
    for c in tri_deux_soldes(grille_candidats(jeu)):
        g = c["grille"]
        ct, vr = g["ca_tient"], g["il_dit_vrai"]
        an = ct["annonce"]
        out.append(f"| {c['nom']} | {(f1(an['solde_md']) + ' Md€') if an['solde_md'] is not None else 'trop peu d' + chr(39) + 'annonces chiffrées'} | {AX[c['id']]['libelle']} | "
                   f"{RIEN if vr['rien_a_verifier'] else MOTS[vr['lettre']]} | {phrase(c, G.get(c['id']) or {}, courte=True)} |")
    return out


# ---- phrases de synthèse : nombres et noms générés depuis la grille (registre, A-2026-12-07-54)
EN_LETTRES = ["aucun", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze",
              "seize", "dix-sept", "dix-huit", "dix-neuf", "vingt"]


def lettres(n, maj=False):
    t = EN_LETTRES[n] if 0 <= n < len(EN_LETTRES) else str(n)
    return t[:1].upper() + t[1:] if maj else t


def comptes(jeu):
    G = grille_candidats(jeu)
    chemin = jeu["meta"]["grille"]["ca_tient"]["chemin_md"]
    lettre = {k: [c for c in G if c["grille"]["ca_tient"]["lettre"] == k] for k in "ABCD"}
    na = sum(1 for c in G if c["grille"]["ca_tient"]["annonce"]["solde_md"] is not None and c["grille"]["ca_tient"]["annonce"]["solde_md"] >= chemin)
    def premier(c):
        p = c["grille"]["ca_tient"]["annonce"]["postes"] or []
        return max(p, key=lambda x: abs(x["montant_md"]))["poste"] if p else None
    nd = sum(1 for c in G if premier(c) == "économies et recettes non détaillées ou non créditées")
    verif = [c for c in G if not c["grille"]["il_dit_vrai"]["rien_a_verifier"]]
    return G, lettre, na, nd, verif


def ramene(n):
    return "aucun ne le ramène" if n == 0 else f"{lettres(n)} le ramène{'nt' if n > 1 else ''}"


def bloc_essentiel(jeu):
    G, L, na, nd, _ = comptes(jeu)
    n = {k: sum(1 for c in G if AX[c["id"]]["niveau"] == k) for k in ("sous 3 %", "réduit", "inchangé", "creuse")}
    reduit = "un seul le réduit" if n["réduit"] == 1 else ("aucun ne le réduit" if n["réduit"] == 0 else f"{lettres(n['réduit'])} le réduisent")
    inch = "" if not n["inchangé"] else (", un le laisse inchangé" if n["inchangé"] == 1 else f", {lettres(n['inchangé'])} le laissent inchangé")
    creuse = "un seul le creuse" if n["creuse"] == 1 else ("aucun ne le creuse" if n["creuse"] == 0 else f"{lettres(n['creuse'])} le creusent")
    return [f"Sur leurs propres chiffres, {lettres(na)} programme{'s' if na > 1 else ''} ramènerai{'en' if na > 1 else ''}t le déficit sous 3 % du PIB en 2032. "
            f"Après vérification mesure par mesure, {ramene(n['sous 3 %'])} : {reduit}{inch} et {creuse} (calcul de l'auteur). "
            f"Chez {lettres(nd)} des {lettres(len(G))} programmes comparables, la plus grosse part de l'écart vient d'économies et de recettes annoncées sans le détail "
            "qui permettrait de les vérifier. Le résultat « Et le déficit ? » décrit ce qui est documenté à ce jour, pas l'effet certain d'un programme : un candidat qui publie "
            "le détail de ses économies voit son solde vérifié évoluer."]


def bloc_grand_public_point(jeu, quoi):
    G, L, na, nd, verif = comptes(jeu)
    if quoi == "sous-trois":
        return [f"5. Sur leurs propres chiffres, {lettres(na)} programme{'s' if na > 1 else ''} ramènerai{'en' if na > 1 else ''}t le déficit sous 3 % en 2032. "
                f"Nous avons vérifié les programmes mesure par mesure, avec les mêmes règles pour tous : après vérification, {ramene(len(L['A']))}."]
    if quoi == "chemin":
        net = sorted(L["A"] + L["B"], key=lambda c: -c["grille"]["ca_tient"]["solde_2032_md"])
        pc = lambda c: fmt(c["grille"]["ca_tient"]["part_du_chemin"] * 100, 0)
        if not net:
            t = "6. Aucun programme ne réduit nettement le déficit."
        elif len(net) == 1:
            t = f"6. Un seul programme réduit nettement le déficit : celui de {net[0]['nom']}, qui fait {pc(net[0])} % du chemin."
        else:
            t = f"6. {lettres(len(net), True)} programmes réduisent nettement le déficit : " + ", ".join(f"celui de {c['nom']} ({pc(c)} % du chemin)" for c in net) + "."
        nc, ndf = len(L["C"]), len(L["D"])
        if nc == 0:
            t += f" {'Les ' + lettres(ndf) + ' autres le creusent' if ndf > 1 else ('L' + chr(39) + 'autre le creuse' if ndf == 1 else '')}."
        else:
            t += (f" {L['C'][0]['nom']} le réduit de moins de la moitié du chemin ; {lettres(ndf)} programmes le creusent." if nc == 1 and ndf > 1 else f" {lettres(nc, True)} le rédui{'sen' if nc > 1 else ''}t de moins de la moitié du chemin ; {lettres(ndf)} le creuse{'nt' if ndf > 1 else ''}.")
        return [t]
    if quoi == "enjolives":
        tx = lambda c: c["grille"]["il_dit_vrai"]["taux"]
        bas, haut = min(verif, key=tx), max(verif, key=tx)
        nr = len(G) - len(verif)
        return [f"8. Les chiffres annoncés sont souvent enjolivés : sur ce que nous avons pu vérifier, de {fmt(tronq(tx(bas) * 100), 1)} % ({bas['nom']}) à "
                f"{fmt(tronq(tx(haut) * 100), 1)} % ({haut['nom']}), avec les estimations les plus favorables aux candidats. "
                f"{lettres(nr, True)} programme{'s' if nr > 1 else ''} donne{'nt' if nr > 1 else ''} trop peu de chiffres pour être vérifié{'s' if nr > 1 else ''}."]
    raise ValueError(quoi)


# ---------------------------------------------------------------- « Six messages clés » (fenêtre de présentation du 07/12/2026)
# Le texte reste rédigé dans le gabarit ; ses nombres, ses décomptes et la liste du message 3 sont lus dans les données
# ({{...}}), et chaque affirmation qui dépend d'un résultat est vérifiée ici : si les données la contredisent, la chaîne
# s'arrête et le message est à récrire. Aucun nombre n'y est plus écrit à la main.
def _chemin(o, ch):
    for k in ch.split("."):
        o = o[k]
    return o


def _fmt_code(v, code):
    if code.startswith("p"):
        return fmt(v * 100, int(code[1:]))
    return fmt(v, int(code.rstrip("+")), code.endswith("+"))


def _famille(nom):
    n = nom.split(" ", 1)[1]
    return n[3:] if n.startswith("de ") else n


def messages_cles(jeu, G):
    C = {c["id"]: c for c in jeu["candidats"]}
    grille = tri_nom(grille_candidats(jeu))
    ct = {c["id"]: c["grille"]["ca_tient"] for c in grille}
    vr = {c["id"]: c["grille"]["il_dit_vrai"] for c in grille}

    def var(cid, debut):
        return [v for v in ct[cid]["variantes_qui_changent_la_lettre"] if v["variante"].startswith(debut)]

    def verifie(cond, quoi):
        if not cond:
            raise AssertionError("Six messages clés : " + quoi + " ; le message est à récrire (gabarits/rapport/rapport.md)")
    # message 1
    pos = [cid for cid in ct if ct[cid]["solde_2032_md"] > 0]
    verifie(pos == ["retailleau"], "un seul programme réduit le déficit, Bruno Retailleau (" + ", ".join(pos) + ")")
    verifie(ct["retailleau"]["lettre"] == "C" and [v["lettre"] for v in var("retailleau", "Sans la hausse de la défense")] == ["B"], "moins de la moitié du chemin, plus de la moitié sans la hausse votée")
    plein = [c["id"] for c in grille if c["grille"]["transparence"]["oui"] == c["grille"]["transparence"]["sur"]]
    verifie(plein == ["retailleau"], "seul plan qui remplit les sept critères (" + ", ".join(plein) + ")")
    verifie(ct["retailleau"]["credite_au_seul_chiffre_md"] > 0 and ct["retailleau"]["solde_strict_md"] < 0, "son solde strict « tombe » sous zéro")
    # message 4
    ft = "floues et totaux non détaillés crédités"
    attendu4 = {"philippe": "A", "retailleau": "A", "zemmour": "A", "le-pen": "C", "polony": "C"}
    vu4 = {cid: [v["lettre"] for v in ct[cid]["variantes_qui_changent_la_lettre"] if v["variante"] == ft and v["lettre"] != ct[cid]["lettre"]] for cid in ct}
    verifie({cid: l[0] for cid, l in vu4.items() if l} == attendu4, "lettres en créditant les totaux et les lignes floues : " + str({k: v for k, v in vu4.items() if v}))
    verifie(ct["attal"]["lettre"] == "D" and [v["lettre"] for v in var("attal", "Les trois étages")] == ["B"], "Gabriel Attal resterait en D, ou passerait en B")
    verifie(ct["villepin"]["lettre"] == "D" and not var("villepin", "Budget de décarbonation"), "Dominique de Villepin creuse le déficit dans les deux lectures")
    verifie(not any("zucman" in v["variante"].lower() for cid in ct for v in ct[cid]["variantes_qui_changent_la_lettre"]), "la taxe Zucman ne change plus aucune lettre")
    # message 5
    g = lambda cid: G[cid]["il_dit_vrai"]
    verifie(vr["attal"]["lettre"] == "D" and 0.50 < vr["attal"]["taux"] <= 0.55, "Gabriel Attal « très enjolivé », juste au-dessus du seuil")
    verifie(g("le-pen")["lettre"] == "B" and g("le-pen")["lettre_max"] == "D", "Marine Le Pen « plutôt fiable » au bas, « très enjolivée » à l'autre bout")
    verifie((g("melenchon")["lettre"], g("melenchon")["lettre_milieu"], g("melenchon")["lettre_max"]) == ("D", "D", "D") and 0.50 <= g("melenchon")["taux"] < 0.55, "Jean-Luc Mélenchon « très enjolivé » d'un bout à l'autre, juste au-dessus du seuil au bas")
    verifie(all((g(c)["lettre"], g(c)["lettre_milieu"], g(c)["lettre_max"]) == ("B", "C", "C") for c in ("zemmour",)), "Éric Zemmour")
    verifie((g("retailleau")["lettre"], g("retailleau")["lettre_milieu"], g("retailleau")["lettre_max"]) == ("C", "C", "C"), "Bruno Retailleau « enjolivé » d'un bout à l'autre")
    verifie(g("lisnard")["lettre"] == "D" and 0.50 <= g("lisnard")["taux"] < 0.55, "David Lisnard « très enjolivé », juste au-dessus du seuil")
    # valeurs
    creusent = sorted((c for c in grille if ct[c["id"]]["solde_2032_md"] < 0), key=lambda c: -ct[c["id"]]["solde_2032_md"])
    stricts = [c for c in grille if ct[c["id"]].get("credite_au_seul_chiffre_md")]
    lst = [f"{c['nom']} (de {fmt(ct[c['id']]['solde_2032_md'], 1, True)} à {fmt(ct[c['id']]['solde_strict_md'], 1, True)} Md€)" for c in stricts]
    rien = [c for c in grille if vr[c["id"]]["rien_a_verifier"]]
    val = {"compte:creusent:maj": lettres(len(creusent), True), "compte:strict": lettres(len(stricts)), "compte:rien:maj": lettres(len(rien), True),
           "creuse:min": f"{fmt(ct[creusent[0]['id']]['solde_2032_md'], 1)} Md€ ({_famille(creusent[0]['nom'])})",
           "creuse:max": f"{fmt(ct[creusent[-1]['id']]['solde_2032_md'], 1)} Md€ ({_famille(creusent[-1]['nom'])})",
           "liste:strict": ", ".join(lst[:-1]) + " et " + lst[-1]}

    def resoudre(m):
        k = m.group(1)
        if k in val:
            return val[k]
        src, cid, *reste = k.split(":")
        if src == "g" and reste[0].startswith("il_dit_vrai.taux") and reste[1] in ("p1", "p2"):   # taux tronqué, comme partout (méthode, § 9, règle 3)
            dec = int(reste[1][1])
            return fmt(tronq(_chemin(G[cid], reste[0]) * 100, dec), dec)
        if src == "g":
            return _fmt_code(_chemin(G[cid], reste[0]), reste[1])
        if src == "j":
            return _fmt_code(_chemin(C[cid]["grille"], reste[0]), reste[1])
        if src == "cas":
            e = next(x for x in C[cid]["impact_cas_types"] if x["cas_type"] == reste[0])
            verifie(e["min"] == e["max"], f"cas-type {reste[0]} de {cid} : un seul montant attendu")
            return fmt(e["min"], 0, True)
        raise ValueError("valeur inconnue dans les messages clés : " + k)
    return resoudre


def remplir(texte, jeu, G):
    if "{{" not in texte:
        return texte
    r = messages_cles(jeu, G)
    out = re.sub(r"\{\{([^{}]+)\}\}", r, texte)
    assert "{{" not in out and "}}" not in out
    return out


# Ordre d'affichage (choix de l'auteur du 14/12/2026) : ce qu'un lecteur cherche d'abord, les annonces des candidats, puis la méthode, puis les erreurs.
RUBRIQUES = (("annonce", "Annonces et programmes des candidats"), ("methode", "Méthode, choix de calcul et présentation"),
             ("erreur", "Erreurs corrigées et données mises à jour"))
# Tableau « Résultats qui ont changé » : après cette date, « avant » et « après » s'écrivent en mots, sans la lettre du niveau.
DATE_SANS_LETTRE = "2026-12-14"
_LETTRE_NIVEAU = re.compile(r"^\s*[A-D]\s*(,|\(|$)")
AXES = {"ça tient": "« Ça tient ? »", "et le déficit": "« Et le déficit ? »", "chiffres fiables": "« Chiffres fiables ? »"}
_MOIS = ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre")


def _jour(d):
    a, m, j = d.split("-")
    return f"{int(j)} {_MOIS[int(m) - 1]} {a}"


def _bloc_texte(lignes):
    """Lignes d'une correction : une ligne vide entre deux paragraphes, aucune à l'intérieur d'une liste ou d'un tableau."""
    out = []
    for t in lignes:
        if out and not (t[:2] == out[-1][:2] and t[:2] in ("- ", "| ")):
            out.append("")
        out.append(t)
    return out


def bloc_corrections(tables):
    """Section « Corrections » (table corrections, depuis le 07/12/2026) : tableau des résultats qui ont changé, puis trois rubriques,
    la plus récente d'abord, un titre par jour ; dans un jour, l'ordre des identifiants. Les textes sont recopiés tels quels."""
    ent = {}
    for r in sorted(tables["corrections"], key=lambda r: (r["correction_id"], r["ligne"])):
        e = ent.setdefault(r["correction_id"], {"date": r["date"], "rubrique": r["rubrique"], "lignes": []})
        if (e["date"], e["rubrique"]) != (r["date"], r["rubrique"]) or not r["correction_id"].startswith("C-" + r["date"] + "-"):
            raise ValueError(f"correction {r['correction_id']} : date ou rubrique différente d'une ligne à l'autre, ou identifiant hors de sa date")
        if r["ligne"] != len(e["lignes"]) + 1:
            raise ValueError(f"correction {r['correction_id']} : lignes non numérotées de 1 à n")
        if r["ligne"] == 1:
            e["resume"] = r.get("resume")
            if r["date"] > "2026-12-07" and not r.get("resume"):
                raise ValueError(f"correction {r['correction_id']} : résumé manquant (obligatoire après le 07/12/2026 ; registre)")
        elif r.get("resume"):
            raise ValueError(f"correction {r['correction_id']} : résumé ailleurs que sur la première ligne")
        e["lignes"].append(r["texte"])
    noms = {c["candidat_id"]: c["nom"] for c in tables["candidats"]}
    out = ["", "### Résultats qui ont changé", "",
           "Les changements de résultat de la grille que les corrections ci-dessous décrivent, du plus récent au plus ancien. "
           "Chaque ligne garde le texte de sa date, y compris les lettres qui notaient alors les niveaux ; les lignes postérieures au 14 décembre 2026 s'écrivent en mots, sans lettre. "
           "Depuis le 14 décembre 2026, « Et le déficit ? » y figure quand son mot change ou quand le solde vérifié bouge d'au moins 5 Md€ (choix de l'auteur du 14/12/2026). "
           "Les variantes de calcul et le solde avec les mesures juridiquement fragiles n'y figurent pas.", "",
           "| Date | Candidat | Axe | Avant | Après | Correction |", "| --- | --- | --- | --- | --- | --- |"]
    for l in sorted(tables["corrections_lettres"], key=lambda l: l["correction_id"], reverse=True):   # tri stable : ordre de la table dans une correction
        e = ent.get(l["correction_id"])
        if not e:
            raise ValueError(f"corrections_lettres : correction {l['correction_id']} absente de la table corrections")
        if e["date"] > DATE_SANS_LETTRE and (_LETTRE_NIVEAU.match(l["avant"]) or _LETTRE_NIVEAU.match(l["apres"])):
            raise ValueError(f"corrections_lettres : {l['correction_id']} écrit un niveau avec sa lettre ; depuis le 15/12/2026, en mots seulement")
        m = re.match(r"\*\*(.+?)\.?\*\*", e["lignes"][0])
        titre = m.group(1) if m else e["lignes"][0][:60]
        rub = dict(RUBRIQUES)[e["rubrique"]].lower()
        out.append(f"| {_jour(e['date'])} | {noms[l['candidat_id']]} | {AXES[l['axe']]} | {l['avant']} | {l['apres']} | « {titre} » ({rub}) |")
    for code, titre in RUBRIQUES:
        ids = sorted(sorted(i for i, e in ent.items() if e["rubrique"] == code), key=lambda i: ent[i]["date"], reverse=True)
        out += ["", "### " + titre]
        jour = None
        for i in ids:
            if ent[i]["date"] != jour:
                jour = ent[i]["date"]
                out += ["", "#### " + _jour(jour)]
            out += ["", f"<!--c:{i}-->", ""] + ([f"*En bref : {ent[i]['resume']}*", ""] if ent[i].get("resume") else []) + _bloc_texte(ent[i]["lignes"])
    return out + [""]


NATURE_INC = {"montant": "deux montants", "perimetre": "deux périmètres", "calendrier": "deux calendriers", "total": "un total qui ne retombe pas sur ses lignes"}


def bloc_incoherences(jeu, tables):
    """Section « Quand un programme se contredit » (décision de Nicolas du 07/12/2026 ; grille travail/incoherences/grille.md) :
    candidat par candidat, dans l'ordre alphabétique, sans classement ni décompte ; générée depuis la table incoherences."""
    I = {}
    for r in tables["incoherences"]:
        I.setdefault(r["candidat_id"], []).append(r)
    out = ["Nous avons relu les documents de chaque candidat de la grille pour repérer les endroits où ils se contredisent : deux montants "
           "différents pour une même mesure, deux périmètres, deux calendriers, ou un total qui ne retombe pas sur la somme de ses lignes. "
           "La grille a été fixée le 7 décembre 2026, avant toute lecture, et appliquée de la même façon à tous ; chaque candidat a été relu "
           "deux fois, de façon indépendante. Seuls comptent les documents publiés par le candidat, sa campagne ou son parti en son nom. "
           "Ne sont pas retenus : un écart de 3 % ou moins, une annonce explicitement remplacée par une plus récente, une variante de "
           "formulation, une omission dans une synthèse, un chiffre donné comme approximation du détail qui l'accompagne, un point sans portée budgétaire.", "",
           "À lire avec prudence : un candidat qui publie beaucoup de documents chiffrés se contredit plus souvent qu'un candidat qui en "
           "publie peu. Le nombre de cas ne mesure pas la qualité d'un programme. Ces cas ne changent ni les soldes ni les résultats de la grille : ils "
           "décrivent les documents.", ""]
    for c in tri_nom(grille_candidats(jeu)):
        out += ["### " + c["nom"], ""]
        L = sorted(I.get(c["id"], []), key=lambda r: r["incoherence_id"])
        if not L:
            out += ["Aucune incohérence retenue dans les documents lus.", ""]
            continue
        for r in L:
            out.append(f"- **{r['mesure'][:1].upper() + r['mesure'][1:]}** ({NATURE_INC[r['nature']]}). {r['constat']}")
            out.append(f"  - « {r['citation_a']} » ({r['source_a']}, {r['endroit_a']})")
            out.append(f"  - « {r['citation_b']} » ({r['source_b']}, {r['endroit_b']})")
        out.append("")
    # Un candidat retiré garde ses lignes dans la table (fiche gelée) ; la section ne couvre que la grille (16/12/2026).
    retires = {c["id"] for c in jeu["candidats"] if c["grille"].get("retire")}
    autres = set(I) - {c["id"] for c in grille_candidats(jeu)} - retires
    if autres:
        raise ValueError(f"incohérences pour des candidats hors de la grille : {sorted(autres)}")
    return out


def bloc_organismes(tables):
    """Tête de l'annexe G (décision de Nicolas du 07/12/2026) : qui sont les organismes non publics que nous citons, d'après leurs
    propres documents ; la même description pour chacun, sans jugement. Table organismes, ordre alphabétique."""
    O = sorted(tables["organismes"], key=lambda o: o["nom"].lower().replace("é", "e").replace("É", "E"))
    out = ["### Qui sont les organismes cités", "",
           "Nous citons des groupes de réflexion, des associations, des syndicats et des organismes paritaires. Pour que chacun puisse "
           "juger de leurs éventuels biais, voici ce que chacun dit de lui-même : sa forme, son financement, sa présentation et, quand il "
           "l'affiche, son orientation. Les institutions publiques et les centres de recherche universitaires ne figurent pas ici.", "",
           "| Organisme | Forme et création | Financement | Comment il se présente | Orientation ou rattachement affiché | Source |",
           "| --- | --- | --- | --- | --- | --- |"]
    for o in O:
        forme = " ; ".join(x for x in (o["forme_juridique"], o["creation"]) if x) or "non trouvé"
        src = " ; ".join(f"[{t.strip() or 'page de l’organisme'}]({u.strip()})" for u, t in zip((o["source_url"] or "").split(";"), ((o["source_titre"] or "") + ";" * 9).split(";")) if u.strip())
        # une barre verticale dans une cellule (titre de page recopié) couperait la ligne du tableau : elle est échappée (08/12/2026)
        cellules = [o["nom"], forme, o["financement"] or "non trouvé", o["presentation"] or "non trouvé", o["orientation"] or "aucune affichée", src]
        out.append("| " + " | ".join(c.replace("|", "\\|") for c in cellules) + " |")
    return out + ["", "### Les sources", ""]


def rendre(gabarit, jeu, G, hist):
    """Remplace chaque ligne [[bloc]] du gabarit par son contenu. G : sorties de la grille ; hist : {section: [lignes]}."""
    C = {c["id"]: c for c in jeu["candidats"]}
    ret = retouches()
    annexes = {}
    out = []
    for l in gabarit.split("\n"):
        m = re.match(r"^\[\[([a-z\-]+)(?::([a-z_\-]+))?(?::([a-z_0-9]+))?\]\]$", l)
        if not m:
            out.append(l)
            continue
        bloc, a, b = m.groups()
        if bloc == "deux-soldes":
            out += bloc_deux_soldes_essentiel(jeu) if a == "essentiel" else bloc_deux_soldes_annexe(jeu)
        elif bloc == "synthese":
            out += bloc_synthese(jeu)
        elif bloc == "facture":
            out += bloc_facture(jeu)
        elif bloc == "fiche":
            out += bloc_fiche(C[a], b, G.get(a) or {})
        elif bloc == "annexe-a":
            if a not in annexes:
                annexes[a] = blocs_annexe_a(C[a], G[a])
                for r in ret:
                    if r["candidat"] != a:
                        continue
                    lst = annexes[a][r["section"]]
                    n = lst.count(r["ligne_generee"])
                    if n != 1:
                        raise ValueError(f"retouche de l'annexe A sans objet ou ambiguë ({n} fois) : {a}, section {r['section']} : {r['ligne_generee'][:80]}")
                    lst[lst.index(r["ligne_generee"])] = r["ligne_publiee"]
            out += annexes[a][b]
        elif bloc == "historique":
            out += hist[a]
        elif bloc == "corrections":
            out += hist["corrections"]
        elif bloc == "incoherences":
            out += hist["incoherences"]
        elif bloc == "organismes":
            out += hist["organismes"]
        elif bloc == "grand-public":
            out += bloc_grand_public(jeu, G)
        elif bloc == "essentiel":
            out += bloc_essentiel(jeu)
        elif bloc == "grand-public-point":
            out += bloc_grand_public_point(jeu, a)
        else:
            raise ValueError(f"bloc inconnu : {l}")
    return remplir("\n".join(out), jeu, G)


def generer(sortie=None, tables=None, G=None, jeu=None):
    tables = tables or TB.tout()
    G = G if G is not None else GR.calculer(tables)
    jeu = jeu or JE.construire(tables, G)
    hist = {}
    for h in sorted(tables["historique"], key=lambda h: (h["section"], h["ordre"])):
        hist.setdefault(h["section"], []).append(h["texte"] or "")
    hist["corrections"] = bloc_corrections(tables)
    hist["incoherences"] = bloc_incoherences(jeu, tables)
    hist["organismes"] = bloc_organismes(tables)
    sortie = sortie or os.path.join(RACINE, "sorties", "rapport")
    os.makedirs(sortie, exist_ok=True)
    res = {}
    for nom in ("rapport", "grand_public"):
        t = rendre(open(os.path.join(GAB, nom + ".md"), encoding="utf-8").read(), jeu, G, hist)
        open(os.path.join(sortie, nom + ".md"), "w", encoding="utf-8").write(t)
        res[nom] = t
    return res


if __name__ == "__main__":
    r = generer(sys.argv[1] if len(sys.argv) > 1 else None)
    print("rapport généré :", ", ".join(f"{k} ({len(v)} caractères)" for k, v in r.items()))
