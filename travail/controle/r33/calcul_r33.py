"""Contrôle de recalcul de R33 (05/12/2026). Ce n'est pas un second calcul à l'aveugle : il est écrit par la même session que le premier,
les changements se réduisant à une soustraction et à une valeur d'autre bout. Il ne lit ni synthese/arbitrages_r33.py ni ses textes : il part de la grille du 29/11
(synthese/grille_finale.json telle que commitée en 1185434, copiée ici sous grille_2026-11-29.json), du registre des arbitrages
(décisions seules) et de la revue IGF-IGAS, puis compare à la grille rejouée. Usage : python3 -I controle/r33/calcul_r33.py <grille rejouée>
"""
import json, sys, os

ICI = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(ICI, "grille_2026-11-29.json"), encoding="utf-8"))["candidats"]
B = json.load(open(sys.argv[1], encoding="utf-8"))["candidats"]
ASA = 0.067          # autorisations spéciales d'absence, trois versants (IGF-IGAS, proposition n° 8)
ASA_ETAT = 0.032     # dont État
err = []


def attendu(nom, a, b, tol=0.006):
    ok = abs(a - b) <= tol
    print(f"{'conforme' if ok else 'ÉCART  '}  {nom} : second calcul {a:.3f}, grille {b:.3f}")
    if not ok:
        err.append(nom)


# A-01 : les 0,067 sortent du solde de Retailleau ; rien d'autre ne bouge dans son solde
r0, r1 = A["retailleau"], B["retailleau"]
attendu("Retailleau, solde", r0["solde_2032"] - ASA, r1["solde_2032"])
attendu("Retailleau, solde avec fragiles", r0["solde_avec_fragiles"] - ASA, r1["solde_avec_fragiles"])
k = [x for x in r1["composantes"] if x["id"] == "F3-6"][0]
attendu("Retailleau, F3-6 retenu", 0.356 - ASA, k["retenu"], 0.0005)
attendu("Retailleau, F3-6 autre bout (État seul, carence)", 0.144 - ASA_ETAT, k["defavorable"], 0.0005)
assert r0["il_dit_vrai"] == r1["il_dit_vrai"], "la comparaison de « Chiffres fiables ? » ne devait pas bouger"
print("conforme  Retailleau, « Chiffres fiables ? » inchangé")
# A-02 : autre bout des franchises à 0 ; A-03, A-04, A-05 : aucune valeur ne change
m0, m1 = A["melenchon"], B["melenchon"]
attendu("Mélenchon, solde", m0["solde_2032"], m1["solde_2032"])
f = [x for x in m1["composantes"] if x["id"] == "M-franchises"][0]
attendu("Mélenchon, franchises, autre bout", 0.0, f["defavorable"], 0.0005)
v = lambda g: [x for x in g["variantes"] if x["variante"].startswith("chiffrages de l'auteur à l'autre bout")][0]["solde"]
attendu("Mélenchon, variante « chiffrages de l'auteur à l'autre bout »", v(m0) + 2.5, v(m1))
z0, z1 = A["zemmour"], B["zemmour"]
attendu("Zemmour, solde", z0["solde_2032"], z1["solde_2032"])
assert z0["variantes"] == z1["variantes"] and z0["il_dit_vrai"] == z1["il_dit_vrai"]
print("conforme  Zemmour, variantes et « Chiffres fiables ? » inchangés")
for c in A:
    if c in ("retailleau", "melenchon", "zemmour") or not A[c].get("composantes"):
        continue
    assert A[c].get("solde_2032") == B[c].get("solde_2032") and A[c].get("ca_tient") == B[c].get("ca_tient"), c
print("conforme  autres programmes : soldes et lettres inchangés")
for c in A:
    if A[c].get("ca_tient") != B[c].get("ca_tient") or (A[c].get("il_dit_vrai") or {}).get("lettre") != (B[c].get("il_dit_vrai") or {}).get("lettre"):
        err.append("lettre " + c)
print("aucune lettre ne change" if not [e for e in err if e.startswith("lettre")] else "LETTRES : " + str(err))
sys.exit(1 if err else 0)
