# -*- coding: utf-8 -*-
"""Pages de la refonte éditoriale (16/11/2026). Les gabarits sont les deux pages publiées par la conversation
éditoriale (pages_v2/gabarits/, copies exactes des artefacts 2hvLvtkt9uj8jBTKLKVxTj et CxCLRfb3udQBoQRo8KyS8m).
Le code n'est pas modifié : seuls les blocs de données sont remplacés (donnees ; mesures, tsrc et bsrc pour « Et pour moi ? »),
plus les retouches de texte arbitrées par Nicolas le 16/11/2026 (liste RETOUCHES, chaque remplacement exact et unique).
Les blocs viennent des pages construites par build_budget.py et build_pour_moi.py (même sérialisation qu'avant).
Usage : python3 -I build_pages_v2.py <ancienne le-budget.html> <ancienne et-pour-moi.html> <dossier de sortie>"""
import re, sys, hashlib

import os
DEPOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # racine du dépôt (fin des chemins en dur, 06/12/2026)
BLOC = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
RETOUCHES = {
    "le-budget": [
        # arbitrage 3 (section i du doc de travail) : intitulé de la case, identique pour toutes et tous
        ('<h4>Ce que dit le candidat <span class="tag">le candidat</span></h4>', '<h4>Ce que dit le programme <span class="tag">le candidat</span></h4>'),
    ],
    "et-pour-moi": [
        # arbitrage 6 : le décompte porte sur les candidats, sans la personnalité non candidate (comme « Le budget »)
        ("const nChiff = Object.keys(MES).length, nTot = D.candidats.length;",
         "const nChiff = Object.keys(MES).length, nTot = D.candidats.filter(c => !c.grille || c.grille.liste_a_part !== null).length;"),
    ],
}
BLOCS = {"le-budget": ["donnees"], "et-pour-moi": ["donnees", "mesures", "tsrc", "bsrc"]}


def bloc(html, nom):
    m = re.search(BLOC % nom, html, re.S)
    assert m and len(re.findall(BLOC % nom, html, re.S)) == 1, nom
    return m


def construire(nom, ancienne, sortie):
    gab = open(os.path.join(DEPOT, "gabarits", "pages", f"{nom}.html"), encoding="utf-8").read()
    if nom == "et-pour-moi":   # contrôle du 10/12/2026 : le moteur copié dans le gabarit doit être simulateur/moteur.js, à l'octet près
        i = gab.index("<script>/* Moteur du simulateur") + len("<script>")
        assert gab[i:gab.index("</script>", i)].strip() == open(os.path.join(DEPOT, "simulateur", "moteur.js"), encoding="utf-8").read().strip(), \
            "le moteur du gabarit et-pour-moi.html diffère de simulateur/moteur.js : recopier moteur.js dans le gabarit"
    src = open(ancienne, encoding="utf-8").read()
    out = gab
    for b in BLOCS[nom]:
        m, n = bloc(out, b), bloc(src, b)
        out = out[:m.start(2)] + n.group(2) + out[m.end(2):]
    for a, c in RETOUCHES[nom]:
        assert out.count(a) == 1, (nom, a)
        out = out.replace(a, c)
    # contrôle : hors blocs de données et retouches, la page est le gabarit à l'octet près
    def squelette(h, retouches=()):
        for b in BLOCS[nom]:
            m = bloc(h, b)
            h = h[:m.start(2)] + h[m.end(2):]
        for a, c in retouches:
            h = h.replace(c, a)
        return h
    assert squelette(out, RETOUCHES[nom]) == squelette(gab), nom
    assert "—" not in out and "–" not in out
    open(f"{sortie}/{nom}.html", "w", encoding="utf-8").write(out)
    print(f"{nom} : {len(out)} caractères, sha1 {hashlib.sha1(out.encode()).hexdigest()[:10]} ; blocs remplacés : {', '.join(BLOCS[nom])} ; retouches : {len(RETOUCHES[nom])}")


if __name__ == "__main__":
    construire("le-budget", sys.argv[1], sys.argv[3])
    construire("et-pour-moi", sys.argv[2], sys.argv[3])
