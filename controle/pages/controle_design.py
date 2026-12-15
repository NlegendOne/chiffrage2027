# -*- coding: utf-8 -*-
"""Contrôles de la passe de design (16/11/2026). Compare les pages avant (out/pages_v2) et après (out/pages_v3) :
 1. texte : tous les nœuds de texte du document, dans plusieurs états, mot à mot ;
 2. contrastes : chaque texte rendu contre son fond réel, clair et sombre, 390 et 1280 px ;
 3. clavier : parcours à la tabulation, contour de focus visible, feuille de source ouverte et refermée au clavier ;
 4. cibles tactiles : éléments interactifs de moins de 44 px, avant et après.
Usage : python3 controle_design.py <rapport.txt>"""
import sys, os, re, difflib, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from captures import ALIAS, SEED

import os as _os
_SORTIES = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), "sorties")
V2, V3 = _os.path.join(_SORTIES, "pages_gabarit"), _os.path.join(_SORTIES, "pages")
TEXTE = """() => { const out = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) { const p = n.parentElement; if (!p || p.closest('script,style,template')) continue;
    const t = n.nodeValue.replace(/\\s+/g, ' ').trim(); if (t) out.push(t); } return out.join(' '); }"""
DEPLIER = "() => { document.querySelectorAll('details').forEach(d => d.open = true); }"
CONTRASTE = """() => {
  const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); };
  const rgb = s => { const m = s.match(/[\\d.]+/g).map(Number); return [m[0], m[1], m[2], m.length > 3 ? m[3] : 1]; };
  const fond = el => { let c = [255, 255, 255, 0]; const pile = []; for (let e = el; e; e = e.parentElement) { const b = rgb(getComputedStyle(e).backgroundColor); if (b[3] > 0) { pile.push(b); if (b[3] === 1) break; } }
    let base = pile.length && pile[pile.length - 1][3] === 1 ? pile.pop() : [255, 255, 255, 1];
    while (pile.length) { const t = pile.pop(); base = [0, 1, 2].map(i => t[i] * t[3] + base[i] * (1 - t[3])).concat(1); } return base; };
  const bad = [], vu = new Set(); let n = 0, min = 99;
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let t;
  while ((t = w.nextNode())) { const el = t.parentElement; if (!el || !t.nodeValue.trim() || el.closest('script,style,template,.sr,.skip')) continue;
    const r = el.getClientRects(); if (!r.length) continue; const cs = getComputedStyle(el); if (cs.visibility === 'hidden') continue;
    const fg = rgb(cs.color), bg = fond(el); const f = [0, 1, 2].map(i => fg[i] * fg[3] + bg[i] * (1 - fg[3]));
    const a = lum(f), b = lum(bg), ratio = (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
    const px = parseFloat(cs.fontSize), gros = px >= 24 || (px >= 18.66 && parseInt(cs.fontWeight) >= 700), seuil = gros ? 3 : 4.5; n++; min = Math.min(min, ratio);
    if (ratio < seuil) { const k = el.tagName + '.' + el.className + '|' + cs.color + '|' + bg.slice(0, 3).map(Math.round); if (!vu.has(k)) { vu.add(k); bad.push(k + ' = ' + ratio.toFixed(2) + ' « ' + t.nodeValue.trim().slice(0, 40) + ' »'); } } }
  return { n, min: +min.toFixed(2), bad }; }"""
CIBLES = """() => { const out = {}; document.querySelectorAll('a,button,select,input,summary').forEach(e => { const r = e.getBoundingClientRect(); if (!r.width || !r.height) return;
    if (e.tagName === 'A' && getComputedStyle(e).display === 'inline') return;
    if (Math.min(r.width, r.height) < 43.5 && r.height < 43.5) { const k = e.tagName.toLowerCase() + '.' + (e.className || e.id || '').toString().split(' ').slice(0, 2).join('.') ; const h = Math.round(r.height); out[k] = out[k] ? [out[k][0] + 1, Math.min(out[k][1], h)] : [1, h]; } }); return out; }"""


def page(br, f, largeur=390, theme="light"):
    ctx = br.new_context(viewport={"width": largeur, "height": 900}, color_scheme=theme, reduced_motion="reduce")
    ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(("file:", "data:", "blob:")) else r.abort())
    pg = ctx.new_page(); pg.add_init_script(SEED); pg.goto("file://" + f); pg.add_style_tag(content=ALIAS); pg.wait_for_timeout(300)
    return pg


def etats(pg, nom, visiter):
    """Parcourt les états de la page ; appelle visiter(étiquette) à chacun."""
    if nom == "le-budget":
        visiter("accueil")
        pg.evaluate(DEPLIER)
        for _ in range(40):
            if pg.evaluate("document.getElementById('cardMore').hidden"): break
            pg.evaluate("document.getElementById('cardMore').click()")
        pg.select_option("#cmp1", index=1); pg.select_option("#cmp2", index=2)
        visiter("tout déplié, toutes les cartes, comparaison")
    else:
        for cas in ("C1", "C2", "C3", "C4", "C5", "C6"):
            if not pg.locator(f"#synTabs [data-syn='{cas}']").count(): continue  # le profil de transmission n'est plus un profil type (14/12/2026)
            pg.click(f"#synTabs [data-syn='{cas}']"); pg.evaluate(DEPLIER); visiter("profil " + cas)
        pg.click("#entree [data-mode='situation']")
        for cas in ("C1", "C2", "C3", "C4", "C5", "C6"):
            if not pg.locator(f"#cases [data-cas='{cas}']").count(): continue
            pg.evaluate(DEPLIER); pg.click(f"#cases [data-cas='{cas}']")
            pg.evaluate("() => document.querySelectorAll('[data-row][aria-expanded=false]').forEach(b => b.click())")
            pg.evaluate("() => document.querySelectorAll('[data-casc][aria-expanded=false]').forEach(b => b.click())")
            pg.evaluate(DEPLIER); visiter("situation " + cas)


def texte(br, dossier, nom):
    pg = page(br, f"{dossier}/{nom}.html"); out = []
    etats(pg, nom, lambda e: out.append((e, pg.evaluate(TEXTE))))
    pg.context.close(); return out


def clavier(br, nom, L):
    pg = page(br, f"{V3}/{nom}.html", 1280); pg.wait_for_timeout(100)
    arrets, sans, premier = 0, [], None
    for i in range(700):
        pg.keyboard.press("Tab")
        info = pg.evaluate("""() => { const e = document.activeElement; if (!e || e === document.body) return null; const cs = getComputedStyle(e), r = e.getBoundingClientRect();
          return { k: e.tagName.toLowerCase() + '.' + (e.className || e.id || '').toString().split(' ')[0], txt: (e.textContent || e.value || '').trim().slice(0, 30), ow: parseFloat(cs.outlineWidth), os: cs.outlineStyle,
                   vis: r.bottom > 0 && r.top < innerHeight && r.width > 0, pied: !!e.closest('footer') }; }""")
        if info is None: break
        arrets += 1
        if premier is None: premier = info
        if info["os"] == "none" or info["ow"] < 2 or not info["vis"]: sans.append(info)
    L.append(f"  {nom} : {arrets} arrêts de tabulation ; premier arrêt : {premier['k']} « {premier['txt']} » ; sans contour visible ou hors écran : {len(sans)} {sans[:5]}")
    # feuille de source : ouverture à Entrée, focus dedans, fermeture à Échap, retour du focus
    b = pg.locator("button.src:visible, button.num:visible").first; b.focus(); avant = pg.evaluate("document.activeElement.outerHTML.slice(0, 80)")
    pg.keyboard.press("Enter"); pg.wait_for_timeout(150)
    ouvert = pg.evaluate("!document.getElementById('sheetBack').hidden"); dedans = pg.evaluate("!!document.activeElement.closest('#sheetBack')")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(150)
    ferme = pg.evaluate("document.getElementById('sheetBack').hidden"); retour = pg.evaluate("document.activeElement.outerHTML.slice(0, 80)") == avant
    L.append(f"  {nom} : feuille de source au clavier : ouverte {ouvert}, focus dans la feuille {dedans}, fermée à Échap {ferme}, focus rendu {retour}")
    pg.context.close()
    return not sans and ouvert and dedans and ferme and retour


if __name__ == "__main__":
    L, ok = [], True
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        L.append("1. TEXTE AVANT / APRÈS (mot à mot, tous les nœuds de texte, visibles ou repliés)")
        for nom in ("le-budget", "et-pour-moi"):
            a, b = texte(br, V2, nom), texte(br, V3, nom); vus = set()
            for (e, ta), (_, tb) in zip(a, b):
                wa, wb = ta.split(" "), tb.split(" ")
                sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False); n = 0
                for op, i1, i2, j1, j2 in sm.get_opcodes():
                    if op == "equal": continue
                    n += 1; k = (" ".join(wa[i1:i2]), " ".join(wb[j1:j2]))
                    if k in vus: continue
                    vus.add(k); L.append(f"  {nom} [{e}] {op} : « {k[0][:230]} » -> « {k[1][:230]} »")
                L.append(f"  {nom} [{e}] : {len(wa)} mots avant, {len(wb)} après, {n} écarts")
        L.append("\n2. CONTRASTES (texte rendu contre son fond réel ; seuil 4,5, ou 3 pour le grand texte)")
        for nom in ("le-budget", "et-pour-moi"):
            for theme in ("light", "dark"):
                for larg in (390, 1280):
                    pg = page(br, f"{V3}/{nom}.html", larg, theme); res = []
                    etats(pg, nom, lambda e: res.append(pg.evaluate(CONTRASTE)))
                    if nom == "le-budget": pg.click("#fVerd [data-v='à risque']"); res.append(pg.evaluate(CONTRASTE))
                    bad = sorted({x for r in res for x in r["bad"]}); ok &= not bad
                    L.append(f"  {nom} {theme} {larg} px : {sum(r['n'] for r in res)} textes, contraste minimal {min(r['min'] for r in res)}, sous le seuil : {len(bad)}")
                    L += ["     " + x for x in bad[:12]]
                    pg.context.close()
        L.append("\n3. CLAVIER (1280 px)")
        for nom in ("le-budget", "et-pour-moi"): ok &= clavier(br, nom, L)
        L.append("\n4. CIBLES TACTILES DE MOINS DE 44 PX (390 px ; liens dans le fil du texte exclus) : type, nombre, hauteur minimale")
        for nom in ("le-budget", "et-pour-moi"):
            for lab, d in (("avant", V2), ("après", V3)):
                pg = page(br, f"{d}/{nom}.html"); pg.evaluate(DEPLIER); pg.wait_for_timeout(100)
                L.append(f"  {nom} {lab} : " + json.dumps(pg.evaluate(CIBLES), ensure_ascii=False)); pg.context.close()
        br.close()
    L.append("\nRÉSULTAT : " + ("contrastes et clavier conformes" if ok else "À CORRIGER"))
    open(sys.argv[1], "w", encoding="utf-8").write("\n".join(L) + "\n"); print("\n".join(L))
