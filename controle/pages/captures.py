# -*- coding: utf-8 -*-
"""Captures des pages (polices de substitution locales : Google Fonts est inaccessible depuis cet environnement).
Usage : python3 captures.py <page.html> <dossier> <préfixe> <largeur> <clair|sombre> [sélecteur ou y0:y1 ...]"""
import sys, os
from playwright.sync_api import sync_playwright

# Depuis le 16/11/2026 (soir) : polices réelles fournies en fichiers par Nicolas (Archivo variable, Libre Franklin ; licence OFL),
# chargées depuis travail/polices2 ; à défaut, polices de substitution locales.
import os as _os
POLICES = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), "travail", "polices2")
_F = {("Archivo", "normal"): "Archivo/Archivo-VariableFont_wdth,wght.ttf", ("Archivo", "italic"): "Archivo/Archivo-Italic-VariableFont_wdth,wght.ttf",
      ("Libre Franklin", "normal"): "Libre_Franklin/LibreFranklin-VariableFont_wght.ttf", ("Libre Franklin", "italic"): "Libre_Franklin/LibreFranklin-Italic-VariableFont_wght.ttf"}
REELLES = all(os.path.exists(f"{POLICES}/{f}") for f in _F.values())
if REELLES:
    ALIAS = "".join(f'@font-face{{font-family:"{fam}";font-style:{st};src:url("file://{POLICES}/{f}") format("truetype");font-weight:100 900;' +
                    ("font-stretch:62% 125%" if fam == "Archivo" else "") + "}" for (fam, st), f in _F.items())
else:
    ALIAS = "".join(f'@font-face{{font-family:"{a}";src:local("{b}");font-weight:{w};font-stretch:50% 200%}}' for a, b, w in (
        ("Archivo", "TeX Gyre Heros Cn Bold", "600 900"), ("Archivo", "TeX Gyre Heros Cn", "100 500"),
        ("Libre Franklin", "Liberation Sans Bold", "600 900"), ("Libre Franklin", "Liberation Sans", "100 500")))
SEED = "(() => { let s = 42; Math.random = () => (s = (s * 16807) % 2147483647) / 2147483647; })()"


def ouvrir(br, page, largeur, theme, hauteur=900, prep=None):
    ctx = br.new_context(viewport={"width": largeur, "height": hauteur}, color_scheme="dark" if theme == "sombre" else "light", device_scale_factor=float(os.environ.get("DPR", "1")))
    ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(("file:", "data:", "blob:")) else r.abort())
    pg = ctx.new_page(); pg.add_init_script(SEED)
    pg.goto("file://" + os.path.abspath(page)); pg.add_style_tag(content=ALIAS); pg.wait_for_timeout(350)
    if prep: pg.evaluate(prep); pg.wait_for_timeout(200)
    return pg


if __name__ == "__main__":
    page, dossier, pref, largeur, theme = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
    os.makedirs(dossier, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        prep = os.environ.get("PREP")
        pg = ouvrir(br, page, largeur, theme, prep=prep)
        H = pg.evaluate("document.documentElement.scrollHeight")
        print("hauteur", H, "débordement horizontal", pg.evaluate("document.documentElement.scrollWidth > innerWidth"))
        for i, cible in enumerate(sys.argv[6:]):
            f = f"{dossier}/{pref}-{largeur}-{theme}-{i}.png"
            if ":" in cible and cible.replace(":", "").isdigit():
                y0, y1 = map(int, cible.split(":"))
                pg.screenshot(path=f, full_page=True, clip={"x": 0, "y": y0, "width": largeur, "height": min(y1, H) - y0})
            else:
                pg.locator(cible).first.screenshot(path=f)
            print(f)
        br.close()
