"""Contrôle de l'historique du rapport (R74, 06/12/2026 ; registre_arbitrages.md, A-2026-12-06-14).
Les lignes des annexes F (historique des versions), « Annonces modifiées par les candidats » et « Corrections » racontent ce qui a été fait à une date :
leurs nombres ne doivent pas changer d'un rejeu à l'autre. Pour chaque ligne de la référence (même section, mêmes 80 premiers caractères), les nombres de
la référence doivent se retrouver, dans le même ordre, parmi ceux de la ligne d'aujourd'hui (une ligne peut gagner une précision, jamais perdre ni
changer un nombre). Une ligne de la référence absente arrête aussi la chaîne. Les lignes nouvelles sont admises.
Usage : python3 -I controle_historique.py <rapport.md> <reference.json>            (contrôle ; code 1 en cas d'écart)
        python3 -I controle_historique.py <rapport.md> <reference.json> --ecrire   (réécrit la référence, après un changement voulu de l'historique)
"""
import json, re, sys

NUM = re.compile(r"[-+]?\d[\d   ]*,\d+|[-+]?\d+(?:[   ]?\d{3})*(?= ?(?:%|€|Md€|M€))")


def lignes(p):
    out, sec, dedans = [], None, False
    for l in open(p, encoding="utf-8").read().split("\n"):
        if l.startswith("## "):
            dedans = l.startswith("## Annexe F") or l.startswith("## Annonces modifiées") or l.startswith("## Corrections")
            sec = l
            continue
        if l.startswith("### "):
            sec = l if dedans else sec
            continue
        if dedans and len(l.strip()) > 40:
            out.append({"section": sec, "debut": l[:80], "nombres": [re.sub(r"[   ]", "", x) for x in NUM.findall(l)]})
    return out


def sous_suite(a, b):
    it = iter(b)
    return all(x in it for x in a)


rap, ref = sys.argv[1], sys.argv[2]
L = lignes(rap)
if "--ecrire" in sys.argv:
    json.dump(L, open(ref, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"contrôle de l'historique : référence écrite, {len(L)} lignes")
    sys.exit(0)
R = json.load(open(ref, encoding="utf-8"))
dispo = {}
for x in L:
    dispo.setdefault((x["section"], x["debut"]), []).append(x["nombres"])
ecarts = []
for x in R:
    k = (x["section"], x["debut"])
    if not dispo.get(k):
        ecarts.append(f"ligne absente : {x['section']} | {x['debut']}")
        continue
    # deux lignes datées du même jour peuvent commencer pareil (22/12/2026) : on prend celle qui porte les nombres de la référence
    nb = dispo[k].pop(next((i for i, n in enumerate(dispo[k]) if sous_suite(x["nombres"], n)), 0))
    if not sous_suite(x["nombres"], nb):
        perdus = [v for v in x["nombres"] if v not in nb]
        ecarts.append(f"nombres changés : {x['section']} | {x['debut'][:60]} | {perdus[:6]} -> {[v for v in nb if v not in x['nombres']][:6]}")
print(f"contrôle de l'historique : {len(R)} lignes de référence, {len(L) - len(R)} nouvelles, {len(ecarts)} écart(s)")
for e in ecarts:
    print("  ÉCART", e)
sys.exit(1 if ecarts else 0)
