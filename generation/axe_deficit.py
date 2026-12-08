# -*- coding: utf-8 -*-
"""Axe « Et le déficit ? » : l'axe « Ça tient ? » écrit en mots et en montant (choix de l'auteur du 08/12/2026, décidé en connaissant
les résultats publiés ; règles d'affichage au registre du même jour). Aucun calcul : ce script lit la grille calculée
(sorties/grille.json) et écrit, pour chaque programme qui a un solde, le libellé à afficher et ses éventuelles phrases de réserve
dans sorties/axe_deficit.json. Une interface lit ces textes tels quels, sans en recomposer.

Règles (les frontières sont celles des lettres, gardées dans les données comme noms de calcul) :
 - montant X : valeur absolue du solde retenu, arrondie à une décimale ; nul à cet arrondi : « Laisse le déficit inchangé » ;
 - solde négatif : « Creuse le déficit de X Md€ » ;
 - solde positif sous le chemin vers 3 % : « Réduit le déficit de X Md€, soit N % du chemin vers 3 % », N sans décimale,
   « moins de 1 % » si N s'arrondit à 0, 99 si N s'arrondit à 100 ;
 - solde au moins égal au chemin : « Ramène le déficit sous 3 % : le réduit de X Md€ » ;
 - « Résultat serré » : si le solde de l'une des deux variantes défavorables publiées est de sens contraire au solde retenu,
   la phrase donne le plus défavorable des deux ;
 - mesures juridiquement fragiles : si le solde avec elles est de sens contraire, une phrase le dit ;
 - la même règle de libellé s'applique, sans exception, au solde avec les mesures fragiles (« avec_fragiles ») et au solde de
   chaque choix de calcul qui fait franchir un seuil de la méthode, avec ou sans les mesures fragiles (« choix », liste de la
   grille, sans tri ni filtre nouveau ; chacun porte aussi son libellé avec les mesures fragiles) ;
 - « libelle_court » dit le sens et le montant en trois mots (« creuse de X Md€ », « réduit de X Md€ », « inchangé »), pour une
   case de tableau où le niveau est déjà écrit en tête de ligne ;
 - « libelle_en_phrase » est le même texte, première lettre en minuscule, pour le milieu d'une phrase.
Les textes sont écrits avec des espaces simples ; les espaces insécables de la typographie française sont posées à l'affichage.
Usage : python3 generation/axe_deficit.py [<sortie.json>]"""
import json, math, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOM_AXE = "Et le déficit ?"
PHRASE_DE_SENS = ("On additionne ce que les mesures du programme coûtent et rapportent en 2032. "
                  "Ce n'est pas une prévision du déficit de 2032.")
VARIANTES_DEFAVORABLES = ("écarts confrontés au maximum", "chiffrages de l'auteur à l'autre bout")


def une_decimale(v):
    """Valeur absolue arrondie à une décimale, demi vers le haut (comme le rapport)."""
    return math.floor(abs(v) * 10 + 0.5) / 10


def texte_montant(x):
    entier, _, dec = f"{x:.1f}".partition(".")
    groupes = []
    while len(entier) > 3:
        groupes.insert(0, entier[-3:])
        entier = entier[:-3]
    return " ".join([entier] + groupes) + "," + dec + " Md€"


def sens(v):
    """-1, 0 ou 1 : le sens du solde tel qu'il s'affiche, à une décimale."""
    return 0 if une_decimale(v) == 0 else (-1 if v < 0 else 1)


def verbe(v):
    return "creuse" if v < 0 else "réduit"


def libelle(solde, chemin):
    """Le libellé du solde retenu : (niveau, mot, montant, part du chemin en %, texte de la part, phrase entière)."""
    x = une_decimale(solde)
    if x == 0:
        return dict(niveau="inchangé", mot="Laisse le déficit inchangé", montant_md=0.0, montant_texte=None,
                    part_du_chemin_pct=None, part_du_chemin_texte=None, libelle="Laisse le déficit inchangé", libelle_court="inchangé")
    m = texte_montant(x)
    if solde < 0:
        return dict(niveau="creuse", mot="Creuse le déficit", montant_md=x, montant_texte=m,
                    part_du_chemin_pct=None, part_du_chemin_texte=None, libelle=f"Creuse le déficit de {m}", libelle_court=f"creuse de {m}")
    if solde >= chemin:
        return dict(niveau="sous 3 %", mot="Ramène le déficit sous 3 %", montant_md=x, montant_texte=m,
                    part_du_chemin_pct=None, part_du_chemin_texte=None, libelle=f"Ramène le déficit sous 3 % : le réduit de {m}", libelle_court=f"réduit de {m}")
    n = math.floor(100 * solde / chemin + 0.5)
    part = "moins de 1 % du chemin vers 3 %" if n == 0 else f"{min(n, 99)} % du chemin vers 3 %"
    return dict(niveau="réduit", mot="Réduit le déficit", montant_md=x, montant_texte=m,
                part_du_chemin_pct=(None if n == 0 else min(n, 99)), part_du_chemin_texte=part,
                libelle=f"Réduit le déficit de {m}, soit {part}", libelle_court=f"réduit de {m}")


def en_phrase(texte):
    """Le même libellé, pour le milieu d'une phrase : première lettre en minuscule, rien d'autre ne change."""
    return texte[0].lower() + texte[1:]


def court(solde, chemin):
    """Le libellé d'un autre solde déjà publié (avec les mesures fragiles, ou selon un choix de calcul) : même règle, sans exception."""
    if solde is None:
        return None
    e = libelle(solde, chemin)
    return dict(niveau=e["niveau"], libelle=e["libelle"], libelle_en_phrase=en_phrase(e["libelle"]), solde_md=solde)


def reserves(c):
    """Phrases de réserve, seulement quand le sens s'inverse : résultat serré, puis mesures juridiquement fragiles."""
    s0 = sens(c["solde_2032"])
    out = []
    contraires = [(v["solde"], v["variante"]) for v in c.get("variantes", [])
                  if v["variante"] in VARIANTES_DEFAVORABLES and v["solde"] is not None and sens(v["solde"]) * s0 < 0]
    if contraires:
        y, nom = min(contraires)
        out.append(dict(type="résultat serré", solde_md=y, variante=nom,
                        texte=f"Résultat serré : avec nos hypothèses les moins favorables, {verbe(y)} de {texte_montant(une_decimale(y))}."))
    sf = c.get("solde_avec_fragiles")
    if sf is not None and sens(sf) * s0 < 0:
        out.append(dict(type="mesures juridiquement fragiles", solde_md=sf, variante=None,
                        texte=f"Avec les mesures juridiquement fragiles : {verbe(sf)} de {texte_montant(une_decimale(sf))}."))
    return out


def generer(grille):
    chemin = grille["meta"]["reference_md"]
    candidats = {}
    for cid, c in grille["candidats"].items():
        if c.get("solde_2032") is None:
            continue                      # liste à part : le signe du solde n'est pas établi, aucun libellé
        for nom in VARIANTES_DEFAVORABLES:
            if c.get("variantes") and nom not in {v["variante"] for v in c["variantes"]}:
                raise ValueError(f"{cid} : variante « {nom} » absente de la grille")
        e = libelle(c["solde_2032"], chemin)
        e.update(libelle_en_phrase=en_phrase(e["libelle"]), solde_md=c["solde_2032"], lettre_de_calcul=c["ca_tient"], reserves=reserves(c),
                 avec_fragiles=court(c["solde_avec_fragiles"], chemin),
                 choix=[dict(variante=v["variante"], avec_fragiles=court(v["solde_avec_fragiles"], chemin), **court(v["solde"], chemin))
                        for v in c.get("variantes", []) if v.get("change_la_lettre") or v.get("change_la_lettre_avec_fragiles")])
        candidats[cid] = e
    return dict(meta=dict(axe=NOM_AXE, date=grille["meta"]["date"], chemin_vers_3_pct_md=chemin, phrase_de_sens=PHRASE_DE_SENS,
                          note="Libellés générés depuis la grille calculée ; aucun solde ne change. Les lettres restent des noms de calcul."),
                candidats=candidats)


if __name__ == "__main__":
    grille = json.load(open(os.path.join(RACINE, "sorties", "grille.json"), encoding="utf-8"))
    sortie = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RACINE, "sorties", "axe_deficit.json")
    out = generer(grille)
    json.dump(out, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(sortie, "a", encoding="utf-8").write("\n")
    n = sum(len(e["reserves"]) for e in out["candidats"].values())
    print(f"axe « {NOM_AXE} » : {len(out['candidats'])} libellé(s), {n} phrase(s) de réserve ({os.path.relpath(sortie, RACINE)})")
