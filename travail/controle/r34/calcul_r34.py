"""Contrôle de recalcul de R34 (05/12/2026), à partir de la grille du 29/11 (controle/r33/grille_2026-11-29.json) et du registre
(décision A-2026-12-05-07) : la ligne A6 de Philippe (coût de 1 Md€) sort du solde et des annonces. Écrit par la même session que le
premier calcul (une soustraction) : ce n'est pas un second calcul à l'aveugle. Usage : python3 -I controle/r34/calcul_r34.py <grille rejouée>
"""
import json, sys, os

ICI = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(ICI, "..", "r33", "grille_2026-11-29.json"), encoding="utf-8"))["candidats"]
B = json.load(open(sys.argv[1], encoding="utf-8"))["candidats"]
err = []


def attendu(nom, a, b, tol=0.006):
    ok = abs(a - b) <= tol
    print(f"{'conforme' if ok else 'ÉCART  '}  {nom} : recalcul {a:.2f}, grille {b:.2f}")
    if not ok:
        err.append(nom)


p0, p1 = A["philippe"], B["philippe"]
attendu("Philippe, solde", p0["solde_2032"] + 1.0, p1["solde_2032"])
attendu("Philippe, solde avec fragiles", p0["solde_avec_fragiles"] + 1.0, p1["solde_avec_fragiles"])
attendu("Philippe, total annoncé", p0["solde_annonce"]["solde_md"] + 1.0, p1["solde_annonce"]["solde_md"])
assert p1["solde_annonce"]["annonces_chiffrees"] == p0["solde_annonce"]["annonces_chiffrees"] - 1
assert not [k for k in p1["composantes"] if k["id"] == "A6"]
for c in A:
    la, lb = A[c].get("ca_tient"), B[c].get("ca_tient")
    va, vb = (A[c].get("il_dit_vrai") or {}).get("lettre"), (B[c].get("il_dit_vrai") or {}).get("lettre")
    if la != lb or va != vb:
        err.append("lettre " + c)
    if c not in ("philippe", "retailleau") and A[c].get("composantes"):
        assert A[c]["solde_2032"] == B[c]["solde_2032"], c
print("aucune lettre ne change ; seuls les soldes de Philippe (R34) et de Retailleau (R33) bougent depuis le 29/11" if not err else err)
sys.exit(1 if err else 0)
