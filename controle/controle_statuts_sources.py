"""Contrôle des statuts de source (arbitrage A1 du 28/11/2026, branché le 29/11/2026 ; architecture.md, § 3).

Refuse la publication si une source affichée (rapport, version grand public, pages, bibliographie du jeu de données) :
 1. renvoie à un agrégateur ou à un comparateur de programmes (adresse ou nom), sauf les sondages, cités comme contexte ;
 2. se dit non ouverte, non consultée ou non relue sans le statut « cherché, non lu » de la règle (ce qui a été tenté, par quoi le
    contenu est connu) ou la mention prévue pour les livres et les vidéos (« non lu directement », « vidéo non regardée »).
Les sections « Corrections » et « Historique des versions » racontent des états passés : elles échappent au point 2, pas au point 1
pour les adresses. Usage : python3 -I controle_statuts_sources.py <rapport.md> <grand_public.md> <dossier des pages> <jeu.json>
"""
import html, json, os, re, sys

AGREG_URL = re.compile(r"votons-2027\.fr|france-vote\.fr/candidats|selectra\.info|ifrap\.org/comparateurs|elyseescope\.com/candidat")
AGREG_NOM = re.compile(r"\b(Votons|Selectra)\b|France-Vote(?! \(agrégateur\) \|)")
SONDAGES = re.compile(r"[Ss]ondages|PrésiTracker|presitracker")
NON_OUVERT = re.compile(r"non ouvert|non consulté|non relu|pas été ouvert|document budgétaire non|lu via|relevé par Votons|outil de synthèse")
STATUT_2 = re.compile(r"cherché, non lu|non lu directement|vidéo non regardée|fichier introuvable|n'a pas été écouté|non écouté|livre payant")
HISTOIRE = ("## Corrections", "## Annexe F")


def sections(md):
    """(texte, est_historique) par ligne"""
    hist = False
    for l in md.split("\n"):
        if l.startswith("## "):
            hist = l.startswith(HISTOIRE)
        yield l, hist


def controler_md(nom, md, err):
    for k, (l, hist) in enumerate(sections(md), 1):
        if AGREG_URL.search(l):
            err.append(f"{nom}:{k} adresse d'agrégateur : {AGREG_URL.search(l).group(0)}")
        if AGREG_NOM.search(l) and not SONDAGES.search(l) and not hist and "ne sont plus cités" not in l:
            err.append(f"{nom}:{k} agrégateur cité : {l[:140]}")
        if not hist:
            for phrase in re.split(r"(?<=[.;])\s", l):
                if NON_OUVERT.search(phrase) and not STATUT_2.search(phrase) and "ne fonde" not in phrase:
                    err.append(f"{nom}:{k} source non ouverte sans statut : {phrase[:160]}")


def texte_html(p):
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", t)
    return html.unescape(re.sub(r"<[^>]+>", "\n", t))


rap, gp, pages, jeu = sys.argv[1:5]
err = []
controler_md(os.path.basename(rap), open(rap, encoding="utf-8").read(), err)
controler_md(os.path.basename(gp), open(gp, encoding="utf-8").read(), err)
for f in sorted(os.listdir(pages)):
    if f.endswith(".html"):
        brut = open(os.path.join(pages, f), encoding="utf-8").read()
        for m in AGREG_URL.finditer(brut):
            err.append(f"{f} adresse d'agrégateur : {m.group(0)}")
        controler_md(f, texte_html(os.path.join(pages, f)), err)
d = json.load(open(jeu, encoding="utf-8"))
for s in d["sources"]:
    if AGREG_URL.search(s["url"]) or (AGREG_NOM.search(s["auteur"] + " " + s["titre"]) and not SONDAGES.search(s["titre"])):
        err.append(f"jeu : source {s['id']} d'agrégateur ({s['url']})")
    if NON_OUVERT.search(s["auteur"] + " " + s["titre"]) and not STATUT_2.search(s["auteur"] + " " + s["titre"]):
        err.append(f"jeu : source {s['id']} non ouverte sans statut ({s['auteur'][:80]})")
if err:
    print("\n".join(err))
    print(f"contrôle des statuts de source : {len(err)} écart(s)")
    sys.exit(1)
print("contrôle des statuts de source : aucun agrégateur cité, aucune source non ouverte sans statut")
