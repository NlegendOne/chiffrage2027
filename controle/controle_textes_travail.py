"""Contrôle 7 (architecture.md, § 3) : aucun texte de travail ni numéro de version à l'écran.

Module commun, renforcé le 27/11/2026 (demande de Nicolas, ouverture-depot.md, § 0) et utilisé par le générateur du site
(site_gen/construire_site.py), le contrôle du rapport (controle_rapport_v2.py) et les contrôles des pages (verif_budget_v3.py,
test_pour_moi_v3.py). Il s'applique au texte visible (balises retirées).

Bloque : « copie de travail », « État : ... non publiée », « à vérifier », « à compléter », « brouillon », « TODO », et les
numéros de version du type « v6.8 », « données 6.11 », « jeu de données 6.9 », « version 7 », « Données version ».
Depuis le 28/11/2026, bloque aussi les notes de fabrication (« à rouvrir à la main », « la fiche d'origine », « question ouverte »,
« second calcul », « avant rapprochement », « réponse de Nicolas », un motif réduit à « idem ») et les codes
internes (lignes de la grille comme « RN25-13 » ou « T-equip », arbitrages comme « N4 », passes de calcul comme « R15 »).
Laisse passer « rien à vérifier » (ancien libellé cité), les années (« données 2022 ») et les constats légitimes des fiches : « répartition non publiée », « trajectoire non publiée », « modalités non
publiées », etc. : seul « non publiée » placé après « État : » dans la même phrase est bloqué.

Usage en ligne de commande : python3 -I controle_textes_travail.py <dossier ou fichier>... (code 1 si une formule est trouvée)."""
import html
import os
import re
import sys

MOTIFS = [
    ("copie de travail", re.compile(r"copie de travail", re.I)),
    ("état non publié", re.compile(r"\bÉtat\s*:[^.\n|]{0,120}\bnon publiée?\b")),
    ("à vérifier", re.compile(r"(?<!rien )\bà vérifier\b", re.I)),     # « rien à vérifier » : ancien libellé, cité comme tel
    ("à compléter", re.compile(r"\bà compléter\b", re.I)),
    ("brouillon", re.compile(r"\bbrouillons?\b", re.I)),
    ("TODO", re.compile(r"\bTODO\b|\bFIXME\b|\bXXX\b")),
    ("numéro de version", re.compile(r"(?<![\w/.])v\d+(?:\.\d+)+\b")),
    ("numéro de version", re.compile(r"\b(?:[Dd]onnées|jeu de données|[Vv]ersion|[Mm]éthode)\s+v?\d{1,2}(?:\.\d+)*\b(?![\d,]|\s*(?:%|Md|M€|€|ans?\b|mois|millions?|milliards?))")),
    ("numéro de version", re.compile(r"Données version")),
    # Notes de fabrication (extension du 28/11/2026, lot correctif : claude/suggestion-relecture-site.md, fin du groupe 1).
    ("note de fabrication", re.compile(r"\bà rouvrir\b|\brouvrir à la main\b", re.I)),
    ("note de fabrication", re.compile(r"\bla fiche d'origine\b", re.I)),
    ("note de fabrication", re.compile(r"\bquestion ouverte\b|\bnon consignée?\b", re.I)),
    ("note de fabrication", re.compile(r"\bsecond calcul\b|\bavant rapprochement\b", re.I)),
    ("note de fabrication", re.compile(r"\b(?:réponses?|décisions?|arbitrages?|choix) de Nicolas\b")),
    ("note de fabrication", re.compile(r":\s*idem\b(?=\s*(?:\||$|[A-ZÉ]))")),               # motif réduit à « idem » dans une cellule
    ("note de fabrication", re.compile(r"\bà ce stade, non comptées\b|\bnon chiffrée dans cette version\b")),
    # Codes internes de lignes, d'arbitrages et de passes de calcul.
    ("code interne", re.compile(r"\bRN\d{2}-\d{2}\b|\bLP-[a-z0-9]+\b|(?<![\w-])[A-HJ-Z]-(?:[a-z][a-zA-Z0-9]{2,}|[A-Z]{2,}[a-zA-Z0-9]*)\b")),
    ("code interne", re.compile(r"\b(?:décision|choix|point|arbitrage) [NCVD]\d{1,2}\b|\((?:[NCV]\d{1,2})(?=[,) ])")),
    ("code interne", re.compile(r"(?<![\w/.§])R\d{1,2}(?= ?[(:,])(?!\s*,\s*R\d)|\bA_REPRENDRE\b")),
    ("code interne", re.compile(r"(?:^|[;|]\s*|\s;\s)R\d{1,3}(?:, R\d{1,3})*(?=\s*(?:[;|\"]|$))", re.M)),   # code de règle seul en fin de clause (relecture du 07/12/2026)
]


def texte_visible(contenu):
    """Texte affiché d'une page HTML : scripts, styles et modèles retirés, balises ôtées, entités décodées."""
    t = re.sub(r"<(script|style|template)\b.*?</\1>", " ", contenu, flags=re.S | re.I)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t).replace(" ", " ").replace(" ", " "))


def chercher(texte):
    """Liste des (motif, extrait) trouvés dans un texte déjà visible."""
    out = []
    for nom, rx in MOTIFS:
        for m in rx.finditer(texte):
            out.append((nom, texte[max(0, m.start() - 60):m.end() + 60]))
    return out


def chercher_html(contenu):
    return chercher(texte_visible(contenu))


def _fichiers(chemins):
    for c in chemins:
        if os.path.isdir(c):
            for r, _, fs in os.walk(c):
                for f in sorted(fs):
                    if f.endswith((".html", ".md")):
                        yield os.path.join(r, f)
        else:
            yield c


if __name__ == "__main__":
    total = 0
    for f in _fichiers(sys.argv[1:]):
        s = open(f, encoding="utf-8").read()
        res = chercher_html(s) if f.endswith(".html") else chercher(s)
        for nom, ext in res:
            total += 1
            print(f"{f} | {nom} | {ext}")
    print(f"contrôle 7 : {total} formule(s) de travail ou numéro(s) de version")
    sys.exit(1 if total else 0)
