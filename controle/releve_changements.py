# -*- coding: utf-8 -*-
"""Relevé des changements (architecture.md, § 4, point 6) : compare la grille calculée (sorties/grille.json) à la dernière grille
publiée (controle/reference/grille_publiee.json) et écrit sorties/releve_changements.md : lignes ajoutées ou retirées, montants comptés
qui changent, repères remplacés, soldes et lettres qui bougent, chacun avec les lignes qui en sont la cause.
Après une publication : python3 controle/releve_changements.py --publier  (la grille du jour devient la référence).
Usage : python3 controle/releve_changements.py [--publier]"""
import json, os, shutil, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW = os.path.join(RACINE, "sorties", "grille.json")
REF = os.path.join(RACINE, "controle", "reference", "grille_publiee.json")
if "--publier" in sys.argv:
    shutil.copyfile(NEW, REF)
    print("référence du relevé des changements : grille du jour")
    sys.exit(0)
A = json.load(open(REF, encoding="utf-8"))["candidats"]
B = json.load(open(NEW, encoding="utf-8"))["candidats"]
fr = lambda v: "non calculé" if v is None else (f"{v:+.2f}".replace(".", ","))
L = ["# Relevé des changements", "", f"Grille du jour comparée à la dernière grille publiée (données du {json.load(open(REF, encoding='utf-8'))['meta']['date']}).", ""]
n = 0
for c in sorted(set(A) | set(B)):
    a, b = A.get(c, {}), B.get(c, {})
    lc = []
    if bool(a.get("composantes")) != bool(b.get("composantes")):
        lc.append(f"- entre dans la grille ou en sort : {('grille' if b.get('composantes') else b.get('raison'))}")
    ka = {k["id"]: k for k in a.get("composantes") or []}
    kb = {k["id"]: k for k in b.get("composantes") or []}
    for i in kb:
        if i not in ka:
            lc.append(f"- ligne ajoutée : {kb[i]['libelle']} (comptée {fr(kb[i]['retenu'])} Md€)")
    for i in ka:
        if i not in kb:
            lc.append(f"- ligne retirée : {ka[i]['libelle']} (elle comptait {fr(ka[i]['retenu'])} Md€)")
    for i in kb:
        if i in ka:
            x, y = ka[i], kb[i]
            d = []
            for ch, nom in (("retenu", "compté"), ("defavorable", "autre bout"), ("montant_candidat", "montant du candidat"), ("categorie", "règle"),
                            ("fragile", "fragilité"), ("repere", "repère")):
                if x.get(ch) != y.get(ch):
                    d.append(f"{nom} : {x.get(ch)} devient {y.get(ch)}")
            if d:
                lc.append(f"- {y['libelle'][:90]} : " + " ; ".join(d))
    for ch, nom in (("solde_2032", "solde 2032"), ("solde_avec_fragiles", "solde avec les mesures fragiles")):
        if a.get(ch) != b.get(ch):
            lc.append(f"- {nom} : {fr(a.get(ch))} devient {fr(b.get(ch))} Md€")
    for ch, nom in (("ca_tient", "lettre « Ça tient ? »"), ("ca_tient_avec_fragiles", "lettre avec les mesures fragiles")):
        if a.get(ch) != b.get(ch):
            lc.append(f"- **{nom} : {a.get(ch)} devient {b.get(ch)}** (cause : les lignes ci-dessus)")
    va, vb = (a.get("il_dit_vrai") or {}), (b.get("il_dit_vrai") or {})
    if va.get("lettre") != vb.get("lettre"):
        lc.append(f"- **« Chiffres fiables ? » : {va.get('lettre')} devient {vb.get('lettre')}** (cause : les lignes ci-dessus)")
    elif va.get("taux") != vb.get("taux"):
        lc.append(f"- part des montants confrontés qui enjolivent : {va.get('taux')} devient {vb.get('taux')}")
    xa = {v["variante"]: v for v in a.get("variantes") or []}
    for v in b.get("variantes") or []:
        w = xa.get(v["variante"])
        if w is None:
            lc.append(f"- variante ajoutée : {v['variante']}")
        elif (w["solde"], w["lettre"], w["solde_avec_fragiles"], w["lettre_avec_fragiles"]) != (v["solde"], v["lettre"], v["solde_avec_fragiles"], v["lettre_avec_fragiles"]):
            lc.append(f"- variante « {v['variante'][:70]} » : {fr(w['solde'])} ({w['lettre']}) devient {fr(v['solde'])} ({v['lettre']}) ; avec les mesures fragiles, {fr(w['solde_avec_fragiles'])} ({w['lettre_avec_fragiles']}) devient {fr(v['solde_avec_fragiles'])} ({v['lettre_avec_fragiles']})")
    if lc:
        n += len(lc)
        L += [f"## {c}", ""] + lc + [""]
if n == 0:
    L.append("Aucun changement : la grille du jour est celle qui est publiée.")
open(os.path.join(RACINE, "sorties", "releve_changements.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"relevé des changements : {n} changement(s) (sorties/releve_changements.md)")
