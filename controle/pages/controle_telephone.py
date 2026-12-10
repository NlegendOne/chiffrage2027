# -*- coding: utf-8 -*-
"""Contrôle de l'affichage en format téléphone, sur le site généré (dossier site/), hors de la chaîne.

Règle du 10/12/2026 (registre) : à lancer avant la fusion de toute branche qui modifie la présentation
(web/app, feuilles de style, gabarits des pages). Moteur WebKit (celui de Safari), profil d'un iPhone,
mode clair et mode sombre. Pour chaque page du plan du site :
  1. aucun défilement horizontal de la page, au chargement puis avec toutes les parties repliées ouvertes ;
  2. aucune erreur dans la console ni erreur de script ;
  3. les premières infobulles de la page, ouvertes au toucher, tiennent dans la largeur de l'écran.
Ce qu'il ne vérifie pas : le rendu d'un vrai téléphone (polices du système, zoom, clavier), un lecteur d'écran,
la taille des cibles tactiles, l'aspect visuel.

Usage : python3 controle/pages/controle_telephone.py [dossier du site] [--infobulles N]
Code de sortie 1 au premier écart relevé (tous les écarts sont listés avant).
"""
import functools
import http.server
import os
import re
import sys
import threading

from playwright.sync_api import sync_playwright

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOSSIER = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(RACINE, "site")
INFOBULLES = int(sys.argv[sys.argv.index("--infobulles") + 1]) if "--infobulles" in sys.argv else 4
APPAREIL = "iPhone 13"
TOLERANCE = 1  # pixel


class Silencieux(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def servir(dossier):
    serveur = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Silencieux, directory=dossier))
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    return serveur, "http://127.0.0.1:%d" % serveur.server_address[1]


def pages_du_plan(dossier):
    plan = open(os.path.join(dossier, "sitemap.xml"), encoding="utf-8").read()
    chemins = [re.sub(r"^https://chiffrage2027\.fr", "", u) for u in re.findall(r"<loc>(.*?)</loc>", plan)]
    assert chemins, "plan du site vide"
    return chemins


DEBORDE = "() => Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - window.innerWidth"
OUVRIR_TOUT = "() => { document.querySelectorAll('details').forEach(d => d.open = true) }"


def controler(page, adresse, chemin, ecarts, theme):
    erreurs = []
    page.on("console", lambda m: erreurs.append("console : " + m.text[:160]) if m.type == "error" else None)
    page.on("pageerror", lambda e: erreurs.append("script : " + str(e)[:160]))
    page.goto(adresse + chemin, wait_until="networkidle")
    page.wait_for_timeout(250)
    ou = "%s (%s)" % (chemin, theme)
    d = page.evaluate(DEBORDE)
    if d > TOLERANCE:
        ecarts.append("%s : la page défile en largeur de %d px au chargement" % (ou, d))
    page.evaluate(OUVRIR_TOUT)
    page.wait_for_timeout(150)
    d = page.evaluate(DEBORDE)
    if d > TOLERANCE:
        ecarts.append("%s : la page défile en largeur de %d px, parties repliées ouvertes" % (ou, d))
    # Infobulles : les premières visibles, ouvertes au toucher l'une après l'autre.
    boutons = [b for b in page.query_selector_all("button[data-infobulle]") if b.is_visible()][:INFOBULLES]
    largeur = page.evaluate("window.innerWidth")
    for i, b in enumerate(boutons):
        try:
            b.scroll_into_view_if_needed()
            b.tap()
            page.wait_for_timeout(200)
            bulles = [x for x in page.query_selector_all("[role='tooltip'], [data-reka-popper-content-wrapper]") if x.is_visible()]
            if not bulles:
                ecarts.append("%s : l'infobulle n° %d ne s'ouvre pas au toucher" % (ou, i + 1))
            for x in bulles:
                r = x.bounding_box()
                if r and (r["x"] < -TOLERANCE or r["x"] + r["width"] > largeur + TOLERANCE):
                    ecarts.append("%s : l'infobulle n° %d sort de l'écran (de %d à %d px pour %d px)" % (ou, i + 1, r["x"], r["x"] + r["width"], largeur))
            b.tap()
            page.wait_for_timeout(100)
        except Exception as e:  # un bouton masqué entre-temps par une autre bulle : signalé, sans arrêter le contrôle
            ecarts.append("%s : infobulle n° %d non testée (%s)" % (ou, i + 1, str(e).splitlines()[0][:100]))
    ecarts.extend("%s : %s" % (ou, e) for e in erreurs)
    return len(boutons)


def main():
    serveur, adresse = servir(DOSSIER)
    chemins = pages_du_plan(DOSSIER)
    ecarts, vues, bulles = [], 0, 0
    with sync_playwright() as p:
        nav = p.webkit.launch()
        for theme in ("light", "dark"):
            ctx = nav.new_context(**p.devices[APPAREIL], color_scheme=theme)
            # Aucun appel hors du site servi en local.
            ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith((adresse, "data:", "blob:")) else r.abort())
            for chemin in chemins:
                page = ctx.new_page()
                try:
                    bulles += controler(page, adresse, chemin, ecarts, "clair" if theme == "light" else "sombre")
                except Exception as e:
                    ecarts.append("%s (%s) : page non contrôlée (%s)" % (chemin, theme, str(e).splitlines()[0][:120]))
                vues += 1
                page.close()
            ctx.close()
        nav.close()
    serveur.shutdown()
    print("contrôle téléphone (%s, WebKit, clair et sombre) : %d pages vues, %d infobulles ouvertes, %d écart(s)" % (APPAREIL, vues, bulles, len(ecarts)))
    for e in ecarts:
        print("  " + e)
    sys.exit(1 if ecarts else 0)


if __name__ == "__main__":
    main()
