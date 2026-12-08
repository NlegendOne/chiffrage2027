# -*- coding: utf-8 -*-
"""Relevé des changements entre deux grilles (avant, après). Usage : python3 releve_changements.py avant.json apres.json > releve.md"""
import json, sys
A = json.load(open(sys.argv[1], encoding="utf-8"))["candidats"]; B = json.load(open(sys.argv[2], encoding="utf-8"))["candidats"]
f = lambda x: "non calculé" if x is None else f"{x:+.1f}".replace(".", ",")
def etat(r):
    if r.get("retire"): return "retiré"
    if r.get("liste_a_part"): return "liste à part"
    return f"{f(r['solde_2032'])} Md€, lettre {r['ca_tient']} ; avec mesures fragiles {f(r['solde_avec_fragiles'])}, lettre {r['ca_tient_avec_fragiles']} ; chiffres : {r['il_dit_vrai'].get('lettre')}"
print("| Candidat | Avant (v6.12, 16/11) | Après (23/11) | Lettre |\n|---|---|---|---|")
for c in B:
    a, b = A[c], B[c]
    if etat(a) == etat(b): continue
    la = a.get("ca_tient"); lb = b.get("ca_tient")
    print(f"| {c} | {etat(a)} | {etat(b)} | {'change : ' + str(la) + ' vers ' + str(lb) if la != lb else 'inchangée'} |")
print("\nInchangés : " + ", ".join(c for c in B if etat(A[c]) == etat(B[c])) + ".\n")
for c in B:
    a, b = A[c], B[c]
    if etat(a) == etat(b) and json.dumps(a.get("composantes"), sort_keys=True) == json.dumps(b.get("composantes"), sort_keys=True): continue
    print(f"### {c}\n")
    if b.get("retire"): print(b["raison"] + "\n"); continue
    ca = {k["id"]: k for k in a.get("composantes", [])}; cb = {k["id"]: k for k in b.get("composantes", [])}
    print("| Ligne | Avant | Après | Fragile | Cause |\n|---|---|---|---|---|")
    for i in list(dict.fromkeys(list(ca) + list(cb))):
        x, y = ca.get(i), cb.get(i)
        if x and y and x.get("retenu") == y.get("retenu") and x.get("favorable") == y.get("favorable") and x.get("defavorable") == y.get("defavorable"): continue
        lib = (y or x)["libelle"]
        cause = "ligne retirée (programme remplacé)" if not y else (y.get("traitement") or "").split(" ; R13")[0][-0:] 
        cause = cause if len(cause) < 330 else cause[:327] + "..."
        print(f"| {lib} | {f(x['retenu']) if x else 'absente'} | {f(y['retenu']) if y else 'retirée'} | {'oui' if (y or x).get('fragile') else 'non'} | {cause} |")
    va = a.get("il_dit_vrai", {}); vb = b.get("il_dit_vrai", {})
    if va.get("lettre") != vb.get("lettre") or va.get("taux") != vb.get("taux") or va.get("taux_max") != vb.get("taux_max"):
        print(f"\nChiffres fiables : avant {va.get('lettre')} ({va.get('lignes_confrontees')} montants confrontés, taux {va.get('taux')}, au plus {va.get('taux_max')}) ; après {vb.get('lettre')} ({vb.get('lignes_confrontees')}, taux {vb.get('taux')}, au plus {vb.get('taux_max')}).")
    ch = [v for v in b.get("variantes", []) if v.get("change_la_lettre")]
    if ch: print("\nChoix qui changeraient la lettre : " + " ; ".join(f"{v['variante']} : {f(v['solde'])}, lettre {v['lettre']}" for v in ch) + ".")
    print()
