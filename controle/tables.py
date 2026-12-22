# -*- coding: utf-8 -*-
"""Contrôles bloquants des tables (architecture.md, § 3, points 1 à 4), joués avant tout calcul.
1. Schéma : colonnes, types, valeurs permises, identifiants uniques, références.
2. Sources : toute empreinte citée existe dans l'index des copies (travail/sources/archives/empreintes.csv) ; une source ajoutée après la
   migration (identifiant au-delà de la dernière source héritée) a sa copie archivée et son empreinte, ou dit pourquoi dans limites_lecture.
3. Aucun zéro là où la donnée est absente : une fourchette de repère est complète ou vide, jamais à moitié ; un repère unitaire a son
   paramètre de méthode, et chaque ligne qui l'utilise le paramètre publié par le candidat.
4. Repères : toute ligne chiffrée ou confrontée a un repère ou une lecture motivée ; aucun repère orphelin ; quand une mesure type a
   plusieurs repères, chacun dit son périmètre ; la liste des lignes d'une mesure type qui a un repère et qui n'en reçoivent pas est écrite
   dans sorties/controles/meme_repere.md pour relecture.
Plus : barèmes de la table menages_baremes identiques à ceux du simulateur ; aucune lecture sans nature ni motif.
Usage : python3 controle/tables.py"""
import csv, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from moteur import tables as TB, grille as GR, menages as MN

DERNIERE_SOURCE_HERITEE = 425      # sources reprises du jeu publié le 05/12/2026 : copies manquantes listées, non bloquantes
T = TB.tout()
err = list(TB.verifier(T))
info = []
# 2. sources
emp = {r["fichier"]: r["sha256"] for r in csv.DictReader(open(os.path.join(RACINE, "travail", "sources", "archives", "empreintes.csv"), encoding="utf-8"))}
sans = 0
for s in T["sources"]:
    n = int(s["source_id"][1:])
    if s["empreinte"]:
        if emp.get(s["archive"]) != s["empreinte"]:
            err.append(f"sources {s['source_id']} : empreinte absente de l'index des copies ou différente")
    else:
        sans += 1
        if n > DERNIERE_SOURCE_HERITEE and not s["limites_lecture"]:
            err.append(f"sources {s['source_id']} : source nouvelle sans copie archivée ni raison écrite (limites_lecture)")
info.append(f"sources : {len(T['sources'])}, dont {sans} héritées sans copie archivée rattachée")
# toute annonce en vigueur porte sa source et l'endroit où le montant se lit (registre, A-2026-12-22-21) ; restent hors de la règle les annonces
# remplacées ou exclues, gardées pour l'historique
for a in T["montants_annonces"]:
    if a["remplace_par"] is None and not a["exclue"] and not (a["source_id"] and a["page_ou_ancre"]):
        err.append(f"montants_annonces {a['annonce_id']} : annonce en vigueur sans source ou sans page")
info.append(f"montants annoncés : {len(T['montants_annonces'])}, dont {sum(1 for a in T['montants_annonces'] if not a['source_id'])} remplacés ou exclus sans source structurée")
# 3. fourchettes et paramètres
REP = {r["repere_id"]: r for r in T["reperes"]}
for r in T["reperes"]:
    if (r["valeur_min"] is None) != (r["valeur_max"] is None):
        err.append(f"reperes {r['repere_id']} : fourchette à moitié vide")
    if r["valeur_min"] is not None and r["valeur_min"] > r["valeur_max"]:
        err.append(f"reperes {r['repere_id']} : bas supérieur au haut")
    if r["unite"] != "Md€" and not r["parametre_methode"]:
        err.append(f"reperes {r['repere_id']} : repère unitaire sans paramètre de méthode")
    if r["valeur_min"] is None and not r["parametre_methode"]:
        err.append(f"reperes {r['repere_id']} : repère sans valeur")
lect = {}
for l in T["lectures"]:
    lect.setdefault(l["mesure_id"], set()).add(l["champ"])
    if not l["nature"] or l["nature"] == "à classer" or not l["motif"]:
        err.append(f"lectures {l['mesure_id']} ({l['champ']}) : sans nature ou sans motif")
# 4. repères
utilises, par_type = set(), {}
for m in T["mesures"]:
    r = REP.get(m["repere_id"]) if m["repere_id"] else None
    if r:
        utilises.add(m["repere_id"])
        if r["unite"] != "Md€" and m["parametre_min"] is None:
            err.append(f"mesures {m['mesure_id']} : repère unitaire sans paramètre du candidat")
        if r["mesure_type_id"] != m["mesure_type_id"]:
            err.append(f"mesures {m['mesure_id']} : repère d'une autre mesure type")
    if m["regle"] in GR.CHIFFREES and not r and "retenu" not in lect.get(m["mesure_id"], ()):
        err.append(f"mesures {m['mesure_id']} : ligne chiffrée sans repère")
    if m["regle"] == GR.CONFRONTEE and not r and not {"retenu", "ecart_min"} <= lect.get(m["mesure_id"], set()):
        err.append(f"mesures {m['mesure_id']} : ligne confrontée sans repère ni lecture motivée")
    if m["mesure_type_id"]:
        par_type.setdefault(m["mesure_type_id"], []).append(m)
for r in T["reperes"]:
    if r["repere_id"] not in utilises:
        err.append(f"reperes {r['repere_id']} : repère sans ligne")
lignes_rel = ["# Même mesure, même repère : relevé pour relecture", "",
              "Généré par controle/tables.py. Ce relevé ne contient aucun résultat : il liste, par mesure type, les repères et les lignes.", ""]
n_multi = n_sans = 0
for t, ms in sorted(par_type.items()):
    reps = sorted({m["repere_id"] for m in ms if m["repere_id"]})
    if len(reps) > 1:
        n_multi += 1
        per = [REP[r]["perimetre"] for r in reps]
        if any(not p for p in per) or len(set(per)) != len(per):
            err.append(f"mesures_types {t} : plusieurs repères sans périmètre distinct")
        lignes_rel += [f"## {t} : {len(reps)} repères", ""] + [f"- `{r}` ({REP[r]['perimetre']}) : " + ", ".join(m["mesure_id"] for m in ms if m["repere_id"] == r) for r in reps] + [""]
    if reps:
        sans_rep = [m for m in ms if not m["repere_id"] and m["regle"] not in GR.NULLES + GR.ABSENTES]
        if sans_rep:
            n_sans += len(sans_rep)
            lignes_rel += [f"## {t} : lignes sans repère alors que la mesure type en a un", ""] + [f"- `{m['mesure_id']}` ({m['regle']}) : {m['libelle'][:110]}" for m in sans_rep] + [""]
os.makedirs(os.path.join(RACINE, "sorties", "controles"), exist_ok=True)
open(os.path.join(RACINE, "sorties", "controles", "meme_repere.md"), "w", encoding="utf-8").write("\n".join(lignes_rel) + "\n")
info.append(f"mesures types : {len(T['mesures_types'])} ; {n_multi} avec plusieurs repères (périmètres distincts) ; {n_sans} ligne(s) sans repère dans une mesure type qui en a un (sorties/controles/meme_repere.md)")
# barèmes des ménages
bar = MN.baremes_du_moteur(MN.simulateur())
tab = {b["cle"]: b["valeur"] for b in T["menages_baremes"]}
if bar != tab:
    err.append("menages_baremes : la table diffère des barèmes du simulateur (simulateur/moteur.py) : " + ", ".join(sorted(k for k in set(bar) | set(tab) if bar.get(k) != tab.get(k)))[:200])
nat = {}
for l in T["lectures"]:
    nat[l["nature"]] = nat.get(l["nature"], 0) + 1
info.append("lectures : " + " ; ".join(f"{v} « {k} »" for k, v in sorted(nat.items())))
for i in info:
    print("  " + i)
print(f"contrôle des tables : {len(T)} tables, {sum(len(v) for v in T.values())} lignes, {len(err)} erreur(s)")
for e in err[:40]:
    print("  ERREUR", e)
sys.exit(1 if err else 0)
