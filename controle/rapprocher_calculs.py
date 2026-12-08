# -*- coding: utf-8 -*-
"""Rapproche le calcul principal (sorties/grille.json) et le second calcul (sorties/second_calcul.json), écrit sans voir le premier.
Contrôle 5 de l'architecture (§ 3) : identiques à la tolérance fixée. Lettres égales ; lignes à 0,0005 Md€ près ; taux à 0,00002 près ;
soldes, postes et variantes (arrondis à deux décimales) à un centième près : le calcul principal arrondit le nombre binaire (fonction round),
le second calcul arrondit au demi exact, et une somme qui tombe sur un demi-centième peut donc différer d'un centième (rapprochement du
06/12/2026 : quatre cas, tous de cette forme).
Usage : python3 controle/rapprocher_calculs.py"""
import json, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.path.join(RACINE, "sorties", "grille.json"), encoding="utf-8"))["candidats"]
B = json.load(open(os.path.join(RACINE, "sorties", "second_calcul.json"), encoding="utf-8"))["candidats"]
ecarts, n = [], [0]


def cmp(chemin, a, b, tol=0.0101):
    n[0] += 1
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        if abs(a - b) > tol:
            ecarts.append(f"{chemin} : calcul principal {a}, second calcul {b}")
    elif a != b:
        ecarts.append(f"{chemin} : calcul principal {a!r}, second calcul {b!r}")


grille = {c for c, r in A.items() if r.get("composantes")}
cmp("candidats de la grille", sorted(grille), sorted(B))
for c in sorted(grille & set(B)):
    a, b = A[c], B[c]
    for k in ("solde_2032", "solde_2032_points", "solde_avec_fragiles", "solde_avec_fragiles_points", "ca_tient", "ca_tient_avec_fragiles"):
        cmp(f"{c}.{k}", a[k], b[k])
    ecv = {l["id"]: l for l in a["il_dit_vrai"]["lignes"]}
    for k in a["composantes"]:
        x = b["lignes"].get(k["id"])
        if x is None:
            ecarts.append(f"{c}.{k['id']} : ligne absente du second calcul")
            continue
        for ch in ("retenu", "favorable", "defavorable"):
            cmp(f"{c}.{k['id']}.{ch}", k[ch], x[ch], 0.0005)
        if k["id"] in ecv:
            cmp(f"{c}.{k['id']}.ecart_min", ecv[k["id"]]["ecart_min"], x["ecart_min"], 0.0005)
            cmp(f"{c}.{k['id']}.ecart_max", ecv[k["id"]]["ecart_max"], x["ecart_max"], 0.0005)
    v, w = a["il_dit_vrai"], b["il_dit_vrai"]
    cmp(f"{c}.il_dit_vrai.lignes_confrontees", v["lignes_confrontees"], w["lignes_confrontees"])
    cmp(f"{c}.il_dit_vrai.lettre", None if v["lettre"] == "rien à vérifier" else v["lettre"], w["lettre"])
    if v["lettre"] != "rien à vérifier":
        for k in ("montant_confronte", "ecarts_min", "ecarts_milieu", "ecarts_max"):
            cmp(f"{c}.il_dit_vrai.{k}", v[k], w[k], 0.0015)
        for k in ("taux", "taux_milieu", "taux_max"):
            cmp(f"{c}.il_dit_vrai.{k}", v[k], w[k], 0.00002)
        for k in ("lettre_milieu", "lettre_max"):
            cmp(f"{c}.il_dit_vrai.{k}", v[k], w[k])
    s, t = a["solde_annonce"], b["solde_annonce"]
    for k in ("solde_md", "annonces_chiffrees", "ecart_md"):
        cmp(f"{c}.solde_annonce.{k}", s[k], t[k])
    for p, x in (s["postes"] or {}).items():
        cmp(f"{c}.solde_annonce.postes.{p}", x, (t.get("postes") or {}).get(p))
    strict = next(x["solde"] for x in a["variantes"] if x["variante"].startswith("solde strict"))
    cmp(f"{c}.solde_strict", strict, b["solde_strict"])
    vb = {x["variante"]: x for x in b["variantes"]}
    for x in a["variantes"]:
        y = vb.get(x["variante"])
        if y is None:
            ecarts.append(f"{c}.variante « {x['variante'][:50]} » : absente du second calcul")
            continue
        for k in ("solde", "lettre", "solde_avec_fragiles", "lettre_avec_fragiles"):
            cmp(f"{c}.variante « {x['variante'][:50]} ».{k}", x[k], y[k])
print(f"rapprochement des deux calculs : {n[0]} comparaisons, {len(ecarts)} écart(s)")
for e in ecarts[:40]:
    print("  ", e)
sys.exit(1 if ecarts else 0)
