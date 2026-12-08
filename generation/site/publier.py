# -*- coding: utf-8 -*-
"""Écrit le site dans site/ à partir des sorties : pages courantes à leurs adresses fixes, et copie de la version du jour à son
adresse datée /versions/AAAA-MM-JJ/ (une par publication de données ; forme confirmée le 06/12/2026, architecture.md, § 11).

Les versions datées déjà publiées ne sont jamais réécrites ni supprimées, sauf celle du jour. Dans une copie datée : les liens
internes mènent aux pages de la même version, un bandeau renvoie à la version à jour, l'adresse canonique reste celle de la page
courante et la page n'est pas proposée aux moteurs de recherche (noindex).
Contrôle 8 (architecture.md, § 3) : aucune adresse publiée auparavant ne disparaît.
Avec --datee-seule, seule l'adresse datée est écrite : les pages courantes sont celles de web/ (présentation Nuxt), qui fait son
propre contrôle 8 (web/scripts/publier.mjs).
Usage : python3 generation/site/publier.py [<dossier du site>] [--datee-seule]"""
import json, os, re, shutil, subprocess, sys, tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
HORS_COPIE = ("robots.txt", "sitemap.xml", "_headers", "404.html")


def fichiers(d):
    out = []
    for base, _, fs in os.walk(d):
        for f in fs:
            out.append(os.path.relpath(os.path.join(base, f), d))
    return sorted(out)


def date_longue(v):
    mois = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    a, m, j = (int(x) for x in v.split("-"))
    return "%s %s %d" % ("1er" if j == 1 else str(j), mois[m - 1], a)


def dater(html, version):
    pre = "/versions/%s" % version
    html = re.sub(r'\b(href|src)="/(?!/)', lambda m: '%s="%s/' % (m.group(1), pre), html)

    def cfg(m):
        def pref(o):
            if isinstance(o, dict):
                return {k: pref(v) for k, v in o.items()}
            if isinstance(o, str) and o.startswith("/"):
                return pre + o
            return o
        return m.group(1) + json.dumps(pref(json.loads(m.group(2))), ensure_ascii=False) + m.group(3)
    html = re.sub(r'(<script type="application/json" id="config">)(.*?)(</script>)', cfg, html, flags=re.S)
    html = html.replace('url("/polices/', 'url("%s/polices/' % pre)
    html = html.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
    bandeau = ('<p style="margin:0;padding:.6rem 1rem;font:1rem/1.4 system-ui,sans-serif;background:#fff3cd;color:#3d2f00;text-align:center">'
               'Version du %s, conservée à cette adresse. <a href="/" style="color:inherit">Voir la version à jour</a></p>' % date_longue(version))
    return html.replace("<body>", "<body>\n" + bandeau, 1)


def publier(site, datee_seule=False):
    tmp = tempfile.mkdtemp(prefix="site_")
    courant = os.path.join(tmp, "courant")
    r = subprocess.run([sys.executable, os.path.join(ICI, "construire_site.py"), courant], capture_output=True, text=True)
    if r.returncode:
        sys.stderr.write(r.stdout + r.stderr)
        raise SystemExit("construction du site en échec")
    version = json.load(open(os.path.join(RACINE, "sorties", "presidentielle2027_simulateur.json"), encoding="utf-8"))["meta"]["date_mise_a_jour"]
    avant = set(fichiers(site)) if os.path.isdir(site) else set()
    # copie datée de la version du jour
    datee = os.path.join(tmp, "datee")
    for f in fichiers(courant):
        if f in HORS_COPIE:
            continue
        src, dst = os.path.join(courant, f), os.path.join(datee, f)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if f.endswith(".html"):
            open(dst, "w", encoding="utf-8").write(dater(open(src, encoding="utf-8").read(), version))
        elif f.endswith(".css"):
            open(dst, "w", encoding="utf-8").write(open(src, encoding="utf-8").read().replace('url("/polices/', 'url("/versions/%s/polices/' % version))
        else:
            shutil.copyfile(src, dst)
    # site : pages courantes remplacées, versions datées antérieures gardées
    os.makedirs(site, exist_ok=True)
    for x in [] if datee_seule else os.listdir(site):
        if x == "versions":
            continue
        p = os.path.join(site, x)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for f in [] if datee_seule else fichiers(courant):
        dst = os.path.join(site, f)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(courant, f), dst)
    cible = os.path.join(site, "versions", version)
    if os.path.isdir(cible):
        shutil.rmtree(cible)
    shutil.copytree(datee, cible)
    apres = set(fichiers(site))
    disparues = sorted(avant - apres)
    shutil.rmtree(tmp)
    # liens internes de la copie datée
    morts = []
    for f in fichiers(cible):
        if f.endswith(".html"):
            for h in re.findall(r'href="(/versions/[^"#]*)', open(os.path.join(cible, f), encoding="utf-8").read()):
                p = os.path.join(site, h.lstrip("/"))
                if not (os.path.isfile(p) or os.path.isfile(os.path.join(p, "index.html"))):
                    morts.append((f, h))
    if disparues:
        raise SystemExit("contrôle 8 : adresses publiées qui disparaissent : %s" % disparues[:10])
    if morts:
        raise SystemExit("contrôle 8 : liens morts dans la version datée : %s" % morts[:10])
    print("site : %d fichiers, dont %d à l'adresse datée /versions/%s/ ; contrôle 8 : aucune adresse ne disparaît, liens de la version datée conformes"
          % (len(apres), len(fichiers(cible)), version))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--datee-seule"]
    publier(args[0] if args else os.path.join(RACINE, "site"), "--datee-seule" in sys.argv[1:])
