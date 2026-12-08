"""Contrôle bloquant : la grille statique de « Le budget » (lisible sans JavaScript) dit ce que dit le jeu.

Usage : python3 controle_statique.py <jeu.json> <page.html> [<page.html> ...]
Retire les scripts, relit le tableau et la liste à part, et les compare aux valeurs recalculées depuis le jeu.
Vérifie aussi que « État au » porte la date du jeu dans le HTML servi et que l'ordre est alphabétique.
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "generation", "pages"))
import statique_budget as sb

jeu = json.load(open(sys.argv[1], encoding="utf-8"))
attendu, apart = sb.lignes(jeu)
d = sb.date_longue(jeu["meta"]["date_recherche"])
err = []
# Axe « Et le déficit ? » : la quatrième colonne est le libellé du fichier des libellés, relu ici sans passer par le générateur.
_axe = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sorties", "axe_deficit.json"), encoding="utf-8"))["candidats"]
_noms = {c["nom"]: c["id"] for c in jeu["candidats"]}
for l in attendu:
    if l[3] != _axe[_noms[l[0]]]["libelle"]:
        err.append(f"{l[0]} : libellé de l'axe différent du fichier des libellés")
for chemin in sys.argv[2:]:
    t = re.sub(r"<script\b.*?</script>", "", open(chemin, encoding="utf-8").read(), flags=re.S)
    lu = [[html.unescape(re.sub(r"<[^>]+>", "", c)) for c in re.findall(r"<td>(.*?)</td>", l, flags=re.S)]
          for l in re.findall(r'<tr data-statique="grille">(.*?)</tr>', t, flags=re.S)]
    if re.search(r"Ça tient|<td>[A-D]</td>", t[t.find(sb.DEBUT):t.find(sb.FIN)]):
        err.append(f"{chemin} : une lettre ou l'ancien nom de l'axe dans le tableau statique")
    if lu != attendu:
        err.append(f"{chemin} : tableau statique différent du jeu ({len(lu)} ligne(s) lues, {len(attendu)} attendues)")
        for a, b in zip(lu, attendu):
            if a != b:
                err.append(f"  lu {a} ; attendu {b}")
    if [l[0] for l in lu] != [l[0] for l in sorted(lu, key=lambda l: sb.cle_nom({"id": "", "nom": l[0]}) if l[0] not in ("Marine Le Pen", "Dominique de Villepin") else {"Marine Le Pen": "Le Pen", "Dominique de Villepin": "Villepin"}[l[0]])]:
        err.append(f"{chemin} : ordre non alphabétique")
    m = re.findall(r'<p data-statique="apart">(.*?)</p>', t, flags=re.S)
    if len(m) != 1 or not all(n in html.unescape(m[0]) for n in apart) or html.unescape(m[0]).count(",") != max(len(apart) - 1, 0):
        err.append(f"{chemin} : liste à part absente ou différente du jeu")
    vides = len(re.findall(r'class="js-etat">\s*<', t))
    if vides or t.count('class="js-etat">' + d + "<") < 1:
        err.append(f"{chemin} : « État au » sans date dans le HTML servi ({vides} emplacement(s) vide(s))")
    if re.search(r"[ÉéEe]tat au\s*[.<]", re.sub(r"<[^>]+>", "", t)):
        err.append(f"{chemin} : « état au » suivi d'aucune date")
print(f"grille statique : {len(attendu)} candidat(s), {len(apart)} sur la liste à part, {len(sys.argv) - 2} page(s) ; {len(err)} erreur(s)")
if err:
    print("\n".join(err)); sys.exit(1)
