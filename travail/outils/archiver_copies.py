"""Verse des copies de sources dans le dépôt privé et leur index dans les deux dépôts (CLAUDE.md, règle 8).

Usage : python3 -I archiver_copies.py <manifeste.json> <jour AAAA-MM-JJ>
Manifeste : liste d'objets {"chemin": copie locale, "nom": nom dans l'archive, "adresse": URL, "recu": texte, "nature": texte}.
Pour chaque copie : copie dans presidentielle-2027-sources/travail/sources/archives/<jour>/<nom>, ligne ajoutée aux deux
INDEX.md (public et privé, identiques) et aux deux empreintes.csv. Refuse un nom déjà indexé. Ne commite rien.
"""
import csv, hashlib, json, os, shutil, sys

# Aucun chemin en dur (08/12/2026) : le dépôt public est celui de ce script ; le dépôt privé des copies est cherché à côté de lui,
# dans un dossier « presidentielle-2027-sources », ou à l'endroit donné par la variable d'environnement DEPOT_SOURCES.
_DEPOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_SOURCES = os.environ.get("DEPOT_SOURCES") or os.path.join(os.path.dirname(_DEPOT), "presidentielle-2027-sources")
if not os.path.isdir(os.path.join(_SOURCES, ".git")):
    sys.exit(f"dépôt privé des copies introuvable : {_SOURCES} (le cloner à côté de ce dépôt, ou donner son chemin dans DEPOT_SOURCES)")
PUB = os.path.join(_DEPOT, "travail", "sources", "archives")
PRIV = os.path.join(_SOURCES, "travail", "sources", "archives")
man, jour = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]
j, m, a = jour[8:10], jour[5:7], jour[:4]
for racine in (PUB, PRIV):
    os.makedirs(os.path.join(racine, jour), exist_ok=True)
deja = {l["fichier"] for l in csv.DictReader(open(os.path.join(PUB, "empreintes.csv"), encoding="utf-8"))}
lignes_index, lignes_csv = [], []
for x in man:
    rel = f"sources/archives/{jour}/{x['nom']}"
    assert rel not in deja, f"déjà indexé : {rel}"
    b = open(x["chemin"], "rb").read()
    h = hashlib.sha256(b).hexdigest()
    shutil.copyfile(x["chemin"], os.path.join(PRIV, jour, x["nom"]))
    nat = x["nature"].replace("|", "/").replace("\n", " ")
    lignes_index.append(f"| {x['nom']} | {len(b)} | {h[:16]} | {x['recu']} | {x['adresse']} | {nat} |")
    lignes_csv.append(f"{rel},{len(b)},{h},oui")
    deja.add(rel)
for racine in (PUB, PRIV):
    p = os.path.join(racine, jour, "INDEX.md")
    if not os.path.exists(p):
        open(p, "w", encoding="utf-8").write(
            f"# Copies archivées le {j}/{m}/{a}\n\nLes copies sont dans le dépôt privé `NlegendOne/presidentielle-2027-sources`, au même chemin "
            "(CLAUDE.md, règle 8). Empreinte : 16 premiers caractères du SHA-256 ; empreinte complète dans `../empreintes.csv`.\n\n"
            "| Fichier | Octets | Empreinte | Reçu | Adresse | Nature |\n|---|---|---|---|---|---|\n")
    t = open(p, encoding="utf-8").read().rstrip("\n") + "\n" + "\n".join(lignes_index) + "\n"
    open(p, "w", encoding="utf-8").write(t)
    c = os.path.join(racine, "empreintes.csv")
    t = open(c, encoding="utf-8").read().rstrip("\n") + "\n" + "\n".join(lignes_csv) + "\n"
    open(c, "w", encoding="utf-8").write(t)
print(f"{len(man)} copie(s) versée(s) pour le {jour}")
