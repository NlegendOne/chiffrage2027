# -*- coding: utf-8 -*-
"""Porte de contrôle, partie grille : le moteur sur tables contre la grille publiée (état de référence).
Compare, pour chaque candidat : soldes 2032 avec et sans mesures fragiles, points de PIB, lettres, lignes (montants retenus, bouts,
écarts), axe « Il dit vrai » aux deux bouts, variantes, solde annoncé et ses cinq postes, solde strict.
Usage : python3 -I migration/porte_grille.py <dossier travail de référence>   (code de sortie 1 au premier écart)"""
import json, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from moteur import tables as TB, grille as GR

ref = json.load(open(os.path.join(sys.argv[1], "synthese", "grille_finale.json"), encoding="utf-8"))["candidats"]
T = TB.tout()
out = GR.calculer(T)
ecarts, n = [], 0


def cmp(chemin, a, b):
    global n
    n += 1
    if isinstance(a, float) or isinstance(b, float):
        ok = a is not None and b is not None and abs(a - b) < 1e-9
    else:
        ok = a == b
    if not ok:
        ecarts.append(f"{chemin} : publié {b!r}, moteur {a!r}")


dans_grille = {c for c, r in ref.items() if r.get("composantes")}
cmp("candidats de la grille", sorted(out), sorted(dans_grille))
for c in sorted(dans_grille & set(out)):
    o, r = out[c], ref[c]
    for k in ("solde_2032", "solde_2032_points", "solde_avec_fragiles", "solde_avec_fragiles_points", "ca_tient", "ca_tient_avec_fragiles"):
        cmp(f"{c}.{k}", o[k], r[k])
    K = {k["ligne_id"]: k for k in o["composantes"]}
    for k in r["composantes"]:
        x = K[k["id"]]
        for ch in ("retenu", "favorable", "defavorable", "fragile"):
            cmp(f"{c}.{k['id']}.{ch}", x[ch], k.get(ch))
        if k["categorie"] == "confrontée":
            cmp(f"{c}.{k['id']}.milieu", x["milieu"] if x["milieu"] is not None else x["retenu"], k.get("milieu", k.get("retenu")))
            cmp(f"{c}.{k['id']}.ecart_max_applique", x["ecart_max_applique"], k.get("ecart_max_applique"))
        cmp(f"{c}.{k['id']}.strict_sortie", x["strict_sortie"], k.get("strict_sortie"))
        cmp(f"{c}.{k['id']}.annonce_2032", None if x["annonce_exclue"] else x["annonce_2032"], k.get("annonce_2032"))
        cmp(f"{c}.{k['id']}.regle", x["regle"], k["categorie"])
    v, w = o["il_dit_vrai"], r["il_dit_vrai"]
    for k in ("lignes_confrontees", "lettre", "mention", "montant_confronte", "ecarts_min", "ecarts_milieu", "ecarts_max", "taux", "taux_milieu",
              "taux_max", "lettre_milieu", "lettre_max"):
        cmp(f"{c}.il_dit_vrai.{k}", v.get(k), w.get(k))
    cmp(f"{c}.il_dit_vrai.lignes", [(l["id"], l["montant"], l["ecart_min"], l["ecart_max"]) for l in v["lignes"]],
        [(l["id"], l["montant"], l["ecart_min"], l["ecart_max"]) for l in w["lignes"]])
    cmp(f"{c}.variantes (noms)", [x["variante"] for x in o["variantes"]], [x["variante"] for x in r["variantes"]])
    for x, y in zip(o["variantes"], r["variantes"]):
        for k in ("solde", "lettre", "solde_avec_fragiles", "lettre_avec_fragiles", "change_la_lettre", "change_la_lettre_avec_fragiles"):
            cmp(f"{c}.variante « {y['variante'][:50]} ».{k}", x[k], y[k])
    a, b = o["solde_annonce"], r["solde_annonce"]
    for k in ("solde_md", "annonces_chiffrees", "mention", "ecart_md", "dont_credite_au_seul_chiffre_du_candidat"):
        cmp(f"{c}.solde_annonce.{k}", a[k], b[k])
    for p in GR.POSTES:
        cmp(f"{c}.solde_annonce.postes.{p}", (a["postes"] or {}).get(p), (b["postes"] or {}).get(p))
print(f"porte de contrôle, grille : {n} comparaisons, {len(ecarts)} écart(s)")
for e in ecarts[:60]:
    print("  ", e)
sys.exit(1 if ecarts else 0)
