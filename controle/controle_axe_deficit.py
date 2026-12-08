# -*- coding: utf-8 -*-
"""Contrôle bloquant de l'axe « Et le déficit ? » (08/12/2026) : chaque libellé de sorties/axe_deficit.json est relu contre la
grille calculée, sans passer par le script qui l'a écrit.
 1. Cas d'école : les règles du registre, sur des soldes inventés (bords compris).
 2. Chaque programme qui a un solde a un libellé, et aucun autre ; le montant écrit dans le libellé, relu dans le texte, est le
    solde de la grille à 0,05 près ; le mot correspond au signe du solde ; le niveau correspond à la lettre de calcul.
 3. Une phrase de réserve existe si et seulement si un solde de sens contraire existe (variantes défavorables, mesures
    juridiquement fragiles), et son montant relu dans le texte est ce solde.
Usage : python3 controle/controle_axe_deficit.py <axe_deficit.json> <grille.json>"""
import json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "generation"))
MONTANT = re.compile(r"de (\d[\d ]*,\d) Md€")
LETTRES = {"creuse": {"D"}, "réduit": {"B", "C"}, "sous 3 %": {"A"}, "inchangé": {"C", "D"}}
DEFAVORABLES = ("écarts confrontés au maximum", "chiffrages de l'auteur à l'autre bout")
ECOLE = [  # (solde, chemin, libellé attendu)
    (-42.0, 72.48, "Creuse le déficit de 42,0 Md€"),
    (30.0, 72.48, "Réduit le déficit de 30,0 Md€, soit 41 % du chemin vers 3 %"),
    (0.3, 72.48, "Réduit le déficit de 0,3 Md€, soit moins de 1 % du chemin vers 3 %"),
    (72.3, 72.48, "Réduit le déficit de 72,3 Md€, soit 99 % du chemin vers 3 %"),
    (72.48, 72.48, "Ramène le déficit sous 3 % : le réduit de 72,5 Md€"),
    (1234.56, 72.48, "Ramène le déficit sous 3 % : le réduit de 1 234,6 Md€"),
    (0.04, 72.48, "Laisse le déficit inchangé"),
    (-0.04, 72.48, "Laisse le déficit inchangé"),
    (-0.05, 72.48, "Creuse le déficit de 0,1 Md€"),
]


def lu(texte):
    m = MONTANT.search(texte)
    return None if not m else float(m.group(1).replace(" ", "").replace(",", "."))


def signe(v):
    return 0 if abs(v) < 0.05 else (-1 if v < 0 else 1)


def controler(axe, grille):
    from axe_deficit import libelle
    e = []
    for s, ch, attendu in ECOLE:
        vu = libelle(s, ch)["libelle"]
        if vu != attendu:
            e.append(f"cas d'école, solde {s} : « {vu} » au lieu de « {attendu} »")
    attendus = {cid for cid, c in grille["candidats"].items() if c.get("solde_2032") is not None}
    if set(axe["candidats"]) != attendus:
        e.append(f"programmes avec libellé différents des programmes avec solde : {sorted(set(axe['candidats']) ^ attendus)}")
    n = 0
    for cid in sorted(attendus & set(axe["candidats"])):
        c, a = grille["candidats"][cid], axe["candidats"][cid]
        s, t = c["solde_2032"], a["libelle"]
        n += 1
        if a["lettre_de_calcul"] != c["ca_tient"] or c["ca_tient"] not in LETTRES[a["niveau"]]:
            e.append(f"{cid} : niveau « {a['niveau']} » incompatible avec la lettre de calcul")
        if signe(s) == 0:
            if t != "Laisse le déficit inchangé":
                e.append(f"{cid} : solde nul à l'arrondi, libellé « {t} »")
        else:
            if lu(t) is None or abs(lu(t) - abs(s)) > 0.0500001:
                e.append(f"{cid} : montant du libellé différent du solde de la grille")
            if t.startswith("Creuse") != (s < 0):
                e.append(f"{cid} : le mot du libellé ne correspond pas au signe du solde")
            if ("du chemin vers 3 %" in t) != (0 < s < grille["meta"]["reference_md"]):
                e.append(f"{cid} : part du chemin présente ou absente à tort")
        # autres soldes publiés : même règle, relue ici sur le texte (montant, mot, niveau) ; liste des choix identique à la grille
        autres = [("avec les mesures fragiles", a.get("avec_fragiles"), c.get("solde_avec_fragiles"))]
        vg = [v for v in c.get("variantes", []) if v.get("change_la_lettre") or v.get("change_la_lettre_avec_fragiles")]
        if [x["variante"] for x in a.get("choix", [])] != [v["variante"] for v in vg]:
            e.append(f"{cid} : liste des choix de calcul différente de celle de la grille")
        else:
            autres += [("choix « " + v["variante"] + " »", x, v["solde"]) for x, v in zip(a["choix"], vg)]
            autres += [("choix « " + v["variante"] + " », avec les mesures fragiles", x.get("avec_fragiles"), v["solde_avec_fragiles"]) for x, v in zip(a["choix"], vg)]
        for nom, x, y in autres:
            if y is None or x is None:
                if (x is None) != (y is None):
                    e.append(f"{cid}, {nom} : libellé présent ou absent à tort")
                continue
            n += 1
            tx = x["libelle"]
            if x["libelle_en_phrase"] != tx[0].lower() + tx[1:] or abs(x["solde_md"] - y) > 1e-9:
                e.append(f"{cid}, {nom} : forme en phrase ou solde recopié différents")
            if signe(y) == 0:
                if tx != "Laisse le déficit inchangé":
                    e.append(f"{cid}, {nom} : solde nul à l'arrondi, libellé « {tx} »")
            elif lu(tx) is None or abs(lu(tx) - abs(y)) > 0.0500001 or tx.startswith("Creuse") != (y < 0) or \
                    (x["niveau"] == "sous 3 %") != (y >= grille["meta"]["reference_md"]):
                e.append(f"{cid}, {nom} : libellé différent du solde de la grille")
        court = "inchangé" if signe(s) == 0 else ("creuse de " if s < 0 else "réduit de ") + MONTANT.search(t).group(1) + " Md€"
        if a.get("libelle_court") != court:
            e.append(f"{cid} : forme courte « {a.get('libelle_court')} », attendue « {court} »")
        if a.get("libelle_en_phrase") != t[0].lower() + t[1:]:
            e.append(f"{cid} : forme en phrase différente du libellé")
        contraires = [v["solde"] for v in c.get("variantes", []) if v["variante"] in DEFAVORABLES and signe(v["solde"]) * signe(s) < 0]
        sf = c.get("solde_avec_fragiles")
        voulu = ([("résultat serré", min(contraires))] if contraires else []) + \
                ([("mesures juridiquement fragiles", sf)] if sf is not None and signe(sf) * signe(s) < 0 else [])
        if [r["type"] for r in a["reserves"]] != [x[0] for x in voulu]:
            e.append(f"{cid} : phrases de réserve {[r['type'] for r in a['reserves']]}, attendues {[x[0] for x in voulu]}")
            continue
        for r, (_, y) in zip(a["reserves"], voulu):
            n += 1
            if lu(r["texte"]) is None or abs(lu(r["texte"]) - abs(y)) > 0.0500001 or (("creuse de" in r["texte"]) != (y < 0)):
                e.append(f"{cid} : phrase « {r['type']} » différente du solde de la grille")
            if "—" in r["texte"]:
                e.append(f"{cid} : tiret cadratin")
    return n, e


if __name__ == "__main__":
    axe = json.load(open(sys.argv[1], encoding="utf-8"))
    grille = json.load(open(sys.argv[2], encoding="utf-8"))
    n, e = controler(axe, grille)
    for x in e:
        print("ECART axe « Et le déficit ? » :", x)
    print(f"contrôle de l'axe « Et le déficit ? » : {len(ECOLE)} cas d'école, {n} libellé(s) et phrase(s) relus, {len(e)} écart(s)")
    sys.exit(1 if e else 0)
