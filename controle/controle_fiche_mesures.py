# -*- coding: utf-8 -*-
"""Contrôle de « Les mesures, une par une » (sorties/fiche_mesures.json) contre la grille calculée et le jeu publié.
Chaque ligne de la grille y est une fois et une seule, avec ses montants ; la somme des montants comptés redonne les deux soldes ;
les annonces les plus lourdes sont bien les plus grands montants annoncés. Bloquant.
Usage : python3 controle/controle_fiche_mesures.py <fiche_mesures.json> <grille.json> <jeu.json>"""
import json, sys

D, G, J = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:4])
G = G["candidats"]
ecarts, n = [], 0


def v(ok, quoi):
    global n
    n += 1
    if not ok:
        ecarts.append(quoi)


facons = {f["id"] for f in D["facons"]}
v(len(facons) == len(D["facons"]) and all(f["libelle"] and f["definition"] for f in D["facons"]), "façons de compter : identifiant en double ou texte vide")
grille = [c["id"] for c in J["candidats"] if c["grille"].get("liste_a_part") is False]
v(sorted(grille) == sorted(D["candidats"]), "candidats de la grille : %s attendus, %s présents" % (sorted(grille), sorted(D["candidats"])))
for c in J["candidats"]:
    cid = c["id"]
    if cid not in D["candidats"]:
        continue
    L, K = D["candidats"][cid], {k["id"]: k for k in G[cid]["composantes"]}
    ids = [x["id"] for x in L]
    v(len(ids) == len(set(ids)), cid + " : une ligne est en double")
    v(not set(K) - set(ids), cid + " : lignes de la grille absentes : %s" % sorted(set(K) - set(ids)))
    verifiees = {l["id"] for l in c["lignes_verifiees"]}
    v(set(ids) - set(K) <= verifiees, cid + " : lignes hors grille sans ligne vérifiée : %s" % sorted(set(ids) - set(K) - verifiees))
    for x in L:
        k = K.get(x["id"])
        v(x["facon"] in facons, "%s %s : façon inconnue" % (cid, x["id"]))
        if not k:
            v(x["compte_md"] is None, "%s %s : montant compté hors grille" % (cid, x["id"]))
            continue
        v(x["compte_md"] == k["retenu"], "%s %s : compté %s, grille %s" % (cid, x["id"], x["compte_md"], k["retenu"]))
        mc = k["montant_candidat"]
        if mc in (None, "") and not k.get("annonce_2032"):
            m = None
        elif k.get("annonce_2032") is None:
            # annonce remplacée : montant d'origine, signé par le sens de la mesure (la valeur absolue est contrôlée)
            m = abs(mc) if isinstance(mc, (int, float)) else None
            x = dict(x, annonce_md=abs(x["annonce_md"]) if x["annonce_md"] is not None else None)
        else:
            m = k["annonce_2032"]
        v(x["annonce_md"] == m, "%s %s : annoncé %s, grille %s" % (cid, x["id"], x["annonce_md"], m))
        v(x["fragile"] == bool(k["fragile"]) and (x["facon"] == "fragile") == x["fragile"], "%s %s : mesure fragile mal rangée" % (cid, x["id"]))
        v(not (x["annonce"].startswith("+-") or x["annonce"].startswith("--")), "%s %s : signe du montant annoncé « %s »" % (cid, x["id"], x["annonce"]))
        v(all(p.strip() and not p.startswith("non trouvé") and p.count("(") >= p.count(")") for p in x["detail"]), "%s %s : détail vide, « non trouvé » ou parenthèse orpheline" % (cid, x["id"]))
        v(not x["verdict"] or "non vérifiable" not in x["verdict"].lower(), "%s %s : verdict « non vérifiable » écrit" % (cid, x["id"]))
    s = sum(x["compte_md"] or 0 for x in L if not x["fragile"])
    sf = sum(x["compte_md"] or 0 for x in L)
    v(abs(s - G[cid]["solde_2032"]) < 0.011, "%s : somme des montants comptés %.3f, solde vérifié %s" % (cid, s, G[cid]["solde_2032"]))
    v(abs(sf - G[cid]["solde_avec_fragiles"]) < 0.011, "%s : somme avec les mesures fragiles %.3f, solde %s" % (cid, sf, G[cid]["solde_avec_fragiles"]))
    cand = sorted((x for x in L if x["annonce_md"] and not x["hors_annonce"] and not x["hors_mesure"]), key=lambda x: (-abs(x["annonce_md"]), x["rang"]))
    v([x["id"] for x in cand[:5]] == [x["id"] for x in sorted((x for x in L if x["phare"]), key=lambda x: (-abs(x["annonce_md"]), x["rang"]))],
      cid + " : les annonces les plus lourdes ne sont pas les cinq plus grands montants annoncés")
print("contrôle des mesures une par une : %d vérifications, %d écart(s)" % (n, len(ecarts)))
for x in ecarts:
    print("  ECART", x)
sys.exit(1 if ecarts else 0)
