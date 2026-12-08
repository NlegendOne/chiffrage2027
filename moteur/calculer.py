# -*- coding: utf-8 -*-
"""Calcule la grille et le jeu de données depuis les tables et écrit les sorties : sorties/grille.json (lignes calculées, soldes,
lettres, variantes, solde annoncé, par candidat) et sorties/presidentielle2027_simulateur.json (jeu publié).
Usage : python3 moteur/calculer.py"""
import json, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from moteur import tables as TB, grille as GR, jeu as JE


def grille_publique(tables, G):
    """Grille au format des sorties : une entrée par candidat, mêmes noms de champs que la grille publiée jusqu'au 05/12/2026."""
    P = GR.parametres(tables["parametres_methode"])
    out = {}
    for c in sorted(tables["candidats"], key=lambda c: c["ordre"]):
        cid, st = c["candidat_id"], c["grille_statut"]
        if st == "hors grille":
            continue
        if st != "grille":
            out[cid] = {"liste_a_part": st == "liste à part", "retire": st == "retiré", "raison": c["grille_motif"]}
            continue
        g = G[cid]
        comps = []
        for k in g["composantes"]:
            if k["regle"] == "incluse dans une autre ligne":
                continue
            x = {"id": k["ligne_id"], "mesure_id": k["mesure_id"], "libelle": k["libelle"], "nature": k["nature"],
                 "montant_candidat": k["montant_candidat"] if k["montant_candidat"] is not None else k["montant_texte"],
                 "categorie": k["regle"], "traitement": k["traitement"], "retenu": k["retenu"], "favorable": k["favorable"],
                 "defavorable": k["defavorable"], "milieu": k["milieu"] if k["milieu"] is not None else k["retenu"], "fragile": k["fragile"],
                 "annonce_2032": None if k["annonce_exclue"] else k["annonce_2032"], "mesure_type": k["mesure_type_id"], "repere": k["repere_id"]}
            for ch in ("ecart_max_applique", "strict_sortie", "si_floues_creditees"):
                if k[ch] is not None:
                    x[ch] = k[ch]
            comps.append(x)
        out[cid] = {"liste_a_part": False, "solde_2032": g["solde_2032"], "solde_2032_points": g["solde_2032_points"],
                    "solde_avec_fragiles": g["solde_avec_fragiles"], "solde_avec_fragiles_points": g["solde_avec_fragiles_points"],
                    "ca_tient": g["ca_tient"], "ca_tient_avec_fragiles": g["ca_tient_avec_fragiles"], "composantes": comps,
                    "il_dit_vrai": g["il_dit_vrai"], "variantes": g["variantes"],
                    "remarques": [r["texte"] for r in sorted(tables["remarques"], key=lambda r: r["ordre"]) if r["candidat_id"] == cid],
                    "solde_annonce": g["solde_annonce"]}
    cadre = json.load(open(os.path.join(RACINE, "gabarits", "jeu_cadre.json"), encoding="utf-8"))
    return {"meta": {"date": cadre["meta"]["date_mise_a_jour"],
                     "pib_point_md": P["point_pib_md"], "reference_md": P["chemin_md"]}, "candidats": out}


def main():
    tables = TB.tout()
    err = TB.verifier(tables)
    if err:
        print("\n".join(err[:40]))
        raise SystemExit(f"schéma : {len(err)} erreur(s)")
    G = GR.calculer(tables)
    jeu = JE.construire(tables, G)
    os.makedirs(os.path.join(RACINE, "sorties"), exist_ok=True)
    json.dump(grille_publique(tables, G), open(os.path.join(RACINE, "sorties", "grille.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    JE.ecrire(jeu, os.path.join(RACINE, "sorties", "presidentielle2027_simulateur.json"))
    for cid, g in G.items():
        v = g["il_dit_vrai"]
        print(f"{cid:11s} lignes {len(g['composantes']):3d} | ça tient {g['ca_tient']} | avec fragiles {g['ca_tient_avec_fragiles']} | chiffres fiables {v.get('lettre')}")
    print("sorties écrites : sorties/grille.json, sorties/presidentielle2027_simulateur.json")


if __name__ == "__main__":
    main()
