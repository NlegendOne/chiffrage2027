"""Image de partage des réseaux sociaux (balise og:image), 2400 x 1260 pixels (1200 x 630 en double densité, nette sur un écran haute définition) : gabarits/site/partage.png.

Elle ne porte aucun chiffre ni résultat : les réseaux gardent un aperçu en cache plusieurs jours, et un chiffre
y serait périmé dès la mise à jour suivante. Les textes sont ceux de l'accueil, mot pour mot.
Jouée à la main quand un de ces textes change (pas dans la chaîne) : python3 generation/site/image_partage.py
Demande Playwright et Chromium ; les polices sont celles du site (gabarits/site/polices).
"""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

RACINE = Path(__file__).resolve().parents[2]
POLICES = RACINE / "gabarits" / "site" / "polices"
SORTIE = RACINE / "gabarits" / "site" / "partage.png"

SURTITRE = "Présidentielle 2027"
TITRE = "Les programmes des candidats, chiffrés et vérifiés"
CHAPO = "Ce que chaque programme annonce, ce que nous avons pu vérifier mesure par mesure. Mêmes règles pour tous les candidats."
PIED = "Projet personnel et citoyen, sans financement ni commanditaire."

ENCRE = "#24365a"   # --color-encre-800 du site (couleur principale)

HTML = """<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face{font-family:"Archivo";src:url("%(polices)s/archivo.woff2") format("woff2");font-weight:100 900;font-stretch:62%% 125%%}
@font-face{font-family:"Libre Franklin";src:url("%(polices)s/libre-franklin.woff2") format("woff2");font-weight:100 900}
html,body{margin:0;width:1200px;height:630px;background:#fff;color:#0f1930}
.cadre{box-sizing:border-box;width:1200px;height:630px;padding:64px 80px 0;display:flex;flex-direction:column;border-top:14px solid %(encre)s}
.marque{display:flex;align-items:center;gap:18px;font-family:"Archivo";font-weight:800;font-size:34px}
.pastille{display:grid;place-items:center;width:58px;height:58px;border-radius:10px;background:%(encre)s;color:#fff;font-size:28px}
.marque .fr{color:#5b6475}
.surtitre{margin-top:44px;font-family:"Archivo";font-weight:700;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:%(encre)s}
h1{margin:14px 0 0;font-family:"Archivo";font-weight:800;font-size:66px;line-height:1.04;letter-spacing:-.01em;max-width:980px}
.chapo{margin-top:22px;font-family:"Libre Franklin";font-size:28px;line-height:1.35;color:#394e78;max-width:980px}
.pied{margin-top:auto;padding:20px 0 28px;border-top:1px solid #cdd8ea;font-family:"Libre Franklin";font-size:21px;color:#5b6475}
</style></head><body><div class="cadre">
<div class="marque"><span class="pastille">27</span><span>chiffrage2027<span class="fr">.fr</span></span></div>
<div class="surtitre">%(surtitre)s</div>
<h1>%(titre)s</h1>
<div class="chapo">%(chapo)s</div>
<div class="pied">%(pied)s</div>
</div></body></html>"""


def main():
    page_html = HTML % {"polices": POLICES.as_uri(), "encre": ENCRE, "surtitre": SURTITRE,
                        "titre": TITRE, "chapo": CHAPO, "pied": PIED}
    fichier = RACINE / "web" / ".image_partage.html"
    fichier.write_text(page_html, encoding="utf-8")
    try:
        with sync_playwright() as p:
            nav = p.chromium.launch()
            page = nav.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=2)
            page.goto(fichier.as_uri())
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(300)
            hauteur = page.evaluate("document.querySelector('.cadre').scrollHeight")
            assert hauteur <= 630, "le texte déborde de l'image (%d px)" % hauteur
            page.screenshot(path=str(SORTIE), clip={"x": 0, "y": 0, "width": 1200, "height": 630}, scale="device")
            nav.close()
    finally:
        os.remove(fichier)
    print("image de partage écrite :", SORTIE.relative_to(RACINE))


if __name__ == "__main__":
    main()
