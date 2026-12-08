"""R62 : rapprochement de l'effet des décisions A-2026-12-05-41 à 44 (registre_arbitrages.md) avec les sorties de la chaîne.
Ce calcul ne lit ni synthese/exactitude_r62.py ni la grille d'arrivée pour prévoir : il part de la version publiée le 05/12/2026 à 19 h 41
(jeu de données et grille d'avant) et des seuls chiffres écrits au registre, puis compare ce qu'il attend à ce que la chaîne a produit.
Usage : python3 -I controle/r62/rapprochement_r62.py <jeu_avant.json> <grille_avant.json> <jeu_apres.json> <grille_apres.json>
"""
import json, sys

ja, ga, jb, gb = [json.load(open(p, encoding="utf-8")) for p in sys.argv[1:5]]
lp = lambda j: [c for c in j["candidats"] if c["id"] == "le-pen"][0]["grille"]
A, B = lp(ja), lp(jb)
GA, GB = ga["candidats"]["le-pen"]["il_dit_vrai"], gb["candidats"]["le-pen"]["il_dit_vrai"]

# registre : (annoncé, sens, compté avant, autre bout avant, compté après, autre bout après, fragile, confrontée avant)
REG = {
    "RN24-21": (12.2, +1, 6.7, 1.6, 3.0, 0.6, True, True),      # A-41
    "RN25-06": (3.9, -1, 3.9, 3.9, 3.9, 8.3, False, False),     # A-42 corrigée par A-47 (30,8 moins 22,5 de hausse des taux)
    "RN25-04": (0.5, -1, 0.5, 0.5, 1.0, 1.13, False, False),    # A-43
    "RN24-22": (1.3, +1, 0.7, 0.7, 1.1, 0.7, False, True),      # A-44
}
d_solde = d_frag = d_e0 = d_e1 = d_m = 0.0
for i, (m, s, c0, a0, c1, a1, frag, conf) in REG.items():
    ecart = lambda x: (m - x) if s > 0 else (x - m)          # économie surestimée, ou coût sous-estimé
    if frag:
        d_frag += s * (c1 - c0)
    else:
        d_solde += s * (c1 - c0)
    d_e0 += ecart(c1) - (ecart(c0) if conf else 0)
    d_e1 += ecart(a1) - (ecart(a0) if conf else 0)
    d_m += 0 if conf else m
att = dict(solde=A["ca_tient"]["solde_2032_md"] + d_solde,
           avec_fragiles=A["ca_tient"]["solde_avec_fragiles_md"] + d_solde + d_frag,
           strict=A["ca_tient"]["solde_strict_md"] + d_solde,
           ecarts=A["il_dit_vrai"]["ecarts_md"] + d_e0, montant=A["il_dit_vrai"]["montant_confronte_md"] + d_m,
           ecarts_autre_bout=GA["ecarts_max"] + d_e1, lignes=A["il_dit_vrai"]["lignes_confrontees"] + sum(1 for v in REG.values() if not v[7]))
obt = dict(solde=B["ca_tient"]["solde_2032_md"], avec_fragiles=B["ca_tient"]["solde_avec_fragiles_md"], strict=B["ca_tient"]["solde_strict_md"],
           ecarts=B["il_dit_vrai"]["ecarts_md"], montant=B["il_dit_vrai"]["montant_confronte_md"], ecarts_autre_bout=GB["ecarts_max"], lignes=B["il_dit_vrai"]["lignes_confrontees"])
lettre = lambda t: "A" if t < 0.10 else "B" if t < 0.25 else "C" if t <= 0.50 else "D"
ko = 0
for k in att:
    ok = abs(att[k] - obt[k]) < 0.0051
    ko += not ok
    print(f"{'conforme' if ok else 'ÉCART   '} {k:18s} attendu {att[k]:9.3f}  obtenu {obt[k]:9.3f}")
t0, t1 = att["ecarts"] / att["montant"], att["ecarts_autre_bout"] / att["montant"]
for nom, t, l in (("part, bout retenu", t0, B["il_dit_vrai"]["lettre"]), ("part, autre bout", t1, GB["lettre_max"])):
    ok = lettre(t) == l
    ko += not ok
    print(f"{'conforme' if ok else 'ÉCART   '} {nom:18s} attendu {t * 100:6.2f} % ({lettre(t)})  lettre obtenue {l}")
print(f"avant : part {A['il_dit_vrai']['ecarts_md'] / A['il_dit_vrai']['montant_confronte_md'] * 100:.2f} % ({A['il_dit_vrai']['lettre']}), autre bout {GA['taux_max'] * 100:.2f} % ({GA['lettre_max']})")
# aucun autre candidat ne bouge
autres = [c["id"] for c, c2 in zip(ja["candidats"], jb["candidats"]) if c["id"] != "le-pen" and c["grille"] != c2["grille"]]
print("autres candidats dont la grille change :", autres or "aucun")
ko += bool(autres)
print(f"R62 : {'tout est conforme' if not ko else str(ko) + ' écart(s)'}")
sys.exit(1 if ko else 0)
