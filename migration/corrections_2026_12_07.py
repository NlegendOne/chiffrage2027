# -*- coding: utf-8 -*-
"""Joué une fois le 07/12/2026 : la section « Corrections » quitte la table historique pour deux tables dédiées
(registre des arbitrages, page Corrections en rubriques, décision de Nicolas de 19 h 50).

- corrections : une ligne par paragraphe, ligne de tableau ou point de liste ; le texte est recopié mot pour mot depuis historique.
  Une entrée commence à un titre en gras (ou au premier paragraphe d'une ancienne section datée) ; sa date est celle que son titre
  écrit entre parenthèses (« (6 décembre 2026) », « (corrigé le 7 décembre 2026) », « (décision du 28 novembre 2026, … ») ou, à défaut,
  la date de sa ligne dans historique. Rubrique : classement de la production, entrée par entrée (RUBRIQUE ci-dessous).
- corrections_lettres : les seuls changements de lettre principale (« Ça tient ? », « Chiffres fiables ? ») qu'une entrée écrit en
  toutes lettres ; ni les variantes de calcul ni le solde avec les mesures juridiquement fragiles.
Les lignes d'introduction de la section (ordre 1 à 3) vont dans le gabarit du rapport, au même texte.
Usage : python3 -I migration/corrections_2026_12_07.py   (refuse de tourner si historique n'a plus de section corrections)"""
import os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from moteur import tables as TB

E, A, M = "erreur", "annonce", "methode"
# Classement : erreur = erreur, oubli ou texte inexact de notre part, données de contexte mises à jour ; annonce = document ou annonce
# d'un candidat lu (nouveau ou lu pour la première fois), candidatures ; methode = règle, repère, choix de calcul, présentation.
RUBRIQUE = {
    6: M, 15: E, 19: E, 23: E, 27: E, 58: E, 72: E, 80: E, 88: E, 101: M, 108: E, 114: E, 121: M, 123: M, 125: A, 127: A, 129: E,
    131: E, 133: A, 135: A, 137: M, 139: E, 141: A, 143: A, 145: A, 147: A, 149: M, 151: A, 153: M, 155: M, 157: M, 159: M, 161: A,
    163: M, 165: M, 167: A, 169: E, 171: A, 173: A, 175: A, 177: A, 179: E, 181: E, 183: M, 185: M, 187: M, 189: E, 191: M, 193: M,
    195: M, 197: M, 199: A, 201: M, 203: M, 205: E, 207: E, 209: A, 211: E, 213: E, 215: E, 217: E, 219: E, 221: E, 223: E, 225: E,
    227: E, 229: E, 231: E, 233: E, 235: E, 237: E, 239: E, 241: E, 243: M, 245: A, 252: M, 254: M, 256: A, 260: E, 262: E, 268: E,
    270: E, 274: E, 276: E, 281: E, 295: E, 300: A, 307: A, 309: E, 311: M, 315: M, 322: A, 324: M, 335: E, 351: M, 355: A, 357: A,
    359: E, 374: M, 376: E, 378: E, 380: E, 382: A, 384: E, 386: E, 388: E,
}
# (ordre de l'entrée, candidat, axe, avant, après) : recopiés des textes des entrées
LETTRES = [
    (359, "attal", "chiffres fiables", "trop peu de chiffres vérifiables", "D, très enjolivés"),
    (359, "le-pen", "chiffres fiables", "trop peu de chiffres vérifiables", "B, plutôt fiables"),
    (307, "roussel", "ça tient", "D (résultat indicatif)", "aucune (liste à part)"),
    (307, "roussel", "chiffres fiables", "trop peu de chiffres vérifiables", "aucune (liste à part)"),
    (245, "attal", "chiffres fiables", "D, très enjolivés", "C, enjolivés"),
    (151, "tondelier", "chiffres fiables", "trop peu de chiffres vérifiables", "B, plutôt fiables"),
    (153, "melenchon", "chiffres fiables", "C, enjolivés", "D, très enjolivés"),
    (159, "melenchon", "chiffres fiables", "D, très enjolivés", "C, enjolivés"),
]
MOIS = {"novembre": "11", "décembre": "12"}
DATE_TITRE = re.compile(r"\((?:corrigé le |décision du )?(\d{1,2}) (novembre|décembre) (2026)[,)]|\((\d{2})/(\d{2})/(\d{4})\)")

H = TB.lire("historique")
corr = sorted([h for h in H if h["section"] == "corrections"], key=lambda h: h["ordre"])
if not corr:
    sys.exit("historique n'a plus de section corrections : migration déjà jouée")
intro = [h["texte"] or "" for h in corr if h["ordre"] <= 3]
assert intro == ["", "Cette section date chaque correction apportée au rapport après sa première publication. Dernière mise à jour : 7 décembre 2026 (données au 7 décembre 2026).", ""], intro

entrees, cur, apres_titre = [], None, False
for h in corr:
    t = h["texte"] or ""
    if h["ordre"] <= 3:
        continue
    if t.startswith("### "):
        apres_titre, cur = True, None
        continue
    if not t.strip():
        continue
    if t.startswith("**") or apres_titre or cur is None:
        cur = {"ordre": h["ordre"], "date_ligne": h["date"], "lignes": []}
        entrees.append(cur)
    apres_titre = False
    cur["lignes"].append(t)
assert sorted(RUBRIQUE) == [e["ordre"] for e in entrees], set(RUBRIQUE) ^ {e["ordre"] for e in entrees}

lignes, ident = [], {}
for e in entrees:
    m = DATE_TITRE.search(e["lignes"][0].split("**")[1] if e["lignes"][0].startswith("**") else "")
    if m and m.group(1):
        d = f"{m.group(3)}-{MOIS[m.group(2)]}-{int(m.group(1)):02d}"
    elif m:
        d = f"{m.group(6)}-{m.group(5)}-{m.group(4)}"
    else:
        d = e["date_ligne"]
    assert re.match(r"2026-1[12]-\d\d$", d or ""), (e["ordre"], d)
    n = sum(1 for x in ident.values() if x.startswith(f"C-{d}-")) + 1
    cid = ident[e["ordre"]] = f"C-{d}-{n:02d}"
    for k, t in enumerate(e["lignes"], 1):
        lignes.append({"correction_id": cid, "ligne": k, "date": d, "rubrique": RUBRIQUE[e["ordre"]], "texte": t})
TB.ecrire("corrections", lignes)
TB.ecrire("corrections_lettres", [{"correction_id": ident[o], "candidat_id": c, "axe": a, "avant": av, "apres": ap} for o, c, a, av, ap in LETTRES])
TB.ecrire("historique", [h for h in H if h["section"] != "corrections"])
print(f"{len(entrees)} corrections, {len(lignes)} lignes ; {len(LETTRES)} changements de lettre ; "
      f"{sum(1 for h in H if h['section'] == 'corrections')} lignes retirées de historique")
