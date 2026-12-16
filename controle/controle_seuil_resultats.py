"""Contrôle bloquant du tableau « Résultats qui ont changé », axe « Et le déficit ? » (choix de l'auteur du 14/12/2026).

Règle : un candidat entre au tableau quand le mot de l'axe change, ou quand son solde vérifié bouge d'au moins 5 Md€.
Le contrôle compare la grille du jour (sorties/grille.json) à la dernière grille publiée
(controle/reference/grille_publiee.json). Pour chaque candidat placé sur la grille des deux côtés dont le niveau de
l'axe change, ou dont le solde vérifié bouge d'au moins 5 Md€, il exige une ligne de la table corrections_lettres
(axe « et le déficit ») dont le champ « apres » est le libellé du jour, lu dans sorties/axe_deficit.json.
Une entrée ou une sortie de la grille est signalée sans bloquer : sa ligne s'écrit à la main, en mots.
Après la publication (releve_changements.py --publier), la référence est la grille du jour : le contrôle n'a plus rien à comparer.

Usage : python3 controle/controle_seuil_resultats.py [grille_de_reference.json]"""
import csv, json, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEUIL_MD = 5.0
ref_chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RACINE, "controle", "reference", "grille_publiee.json")
ref = json.load(open(ref_chemin, encoding="utf-8"))["candidats"]
jour = json.load(open(os.path.join(RACINE, "sorties", "grille.json"), encoding="utf-8"))["candidats"]
axe = json.load(open(os.path.join(RACINE, "sorties", "axe_deficit.json"), encoding="utf-8"))["candidats"]
with open(os.path.join(RACINE, "donnees", "corrections_lettres.csv"), encoding="utf-8", newline="") as f:
    lignes = [l for l in csv.DictReader(f) if l["axe"] == "et le déficit"]


def sur_la_grille(c):
    return c is not None and not c.get("liste_a_part") and c.get("solde_2032") is not None


erreurs, signales, vus = [], [], 0
for cid in sorted(set(ref) | set(jour)):
    a, b = ref.get(cid), jour.get(cid)
    if sur_la_grille(a) != sur_la_grille(b):
        signales.append(f"{cid} : {'entre sur' if sur_la_grille(b) else 'sort de'} la grille ; vérifier sa ligne du tableau « Résultats qui ont changé »")
        continue
    if not sur_la_grille(b):
        continue
    vus += 1
    bouge = round(abs(b["solde_2032"] - a["solde_2032"]), 2)
    niveau_change = a.get("ca_tient") != b.get("ca_tient")
    if not niveau_change and bouge < SEUIL_MD:
        continue
    attendu = axe[cid]["libelle"]
    if not any(l["candidat_id"] == cid and l["apres"] == attendu for l in lignes):
        cause = "le niveau de l'axe change" if niveau_change else f"le solde vérifié bouge de {str(bouge).replace('.', ',')} Md€"
        erreurs.append(f"{cid} : {cause} depuis la dernière version publiée, et aucune ligne « et le déficit » de corrections_lettres ne porte « {attendu} »")

for s in signales:
    print("  à vérifier (non bloquant) :", s)
print(f"contrôle du seuil des résultats qui ont changé : {vus} candidat(s) comparé(s) à la dernière version publiée, seuil de {SEUIL_MD:g} Md€, {len(erreurs)} écart(s)")
for e in erreurs:
    print("  ÉCART :", e)
sys.exit(1 if erreurs else 0)
