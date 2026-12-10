"""Grille de >= 5 000 situations couvrant tout le périmètre ; compare moteur.py, calc2.py (second calculateur) et moteur.js."""
import json, random, subprocess, sys, importlib.util
import os; _SIM = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, _SIM)
import moteur as M
spec = importlib.util.spec_from_file_location("calc2", os.path.join(_SIM, "calc2", "calc2.py"))
C2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(C2)

RNG = random.Random(20261114)
SITS = {"salarie_non_cadre": (1501.94, 6000), "salarie_cadre": (1501.94, 6000), "retraite": (800, 4000), "independant": (15000, 150000)}
def situations(n=6000):
    out = []
    edges = {"salarie_non_cadre": [1501.94, 1600, 1615.0, 1700, 1726.38, 3164.0, 3166.0, 3168.0, 3170.0, 3172.0, 3999.0, 4000.0, 4001.0, 6000],
             "salarie_cadre": [1501.94, 1700, 3160.0, 3165.0, 3170.0, 3999.0, 4000.0, 4001.0, 6000],   # R30 : seuils de Glucksmann
             "retraite": [800, 1100, 1300, 1600, 2400, 4000],
             "independant": [15000, 26000, 40000, 65000, 75000, 85000, 90000, 100000, 110000, 120000, 150000]}
    for sit, (lo, hi) in SITS.items():
        for r1 in edges[sit]:
            for couple, enf in [(False, 0)] + [(True, k) for k in range(4)]:
                for m3 in ([False, True] if enf else [False]):
                    for y1, y2 in ([(False, False)] if sit == "retraite" else [(False, False), (True, False), (True, True)] if couple else [(False, False), (True, False)]):
                        out.append(dict(situation=sit, couple=couple, enfants=enf, moins3=m3, revenu1=r1, moins30_1=y1, moins30_2=y2,
                                        revenu2=(r1 if couple else 0), age65=(sit == "retraite"), carburant="gazole", litres=1004, facture=1880))
    while len(out) < n:
        sit = RNG.choice(list(SITS)); lo, hi = SITS[sit]
        couple = RNG.random() < 0.6
        enf = RNG.randint(0, 3) if couple else 0
        r2 = 0.0 if (not couple or RNG.random() < 0.25) else round(RNG.uniform(lo, hi), 2)
        out.append(dict(situation=sit, couple=couple, enfants=enf, moins3=(enf > 0 and RNG.random() < 0.4),
                        revenu1=round(RNG.uniform(lo, hi), 2), revenu2=r2, age65=RNG.random() < 0.5,
                        moins30_1=RNG.random() < 0.35, moins30_2=couple and RNG.random() < 0.35,
                        carburant=RNG.choice(["gazole", "sp95e10"]), litres=round(RNG.uniform(0, 3000)), facture=round(RNG.uniform(0, 4000))))
    return out

def flat(res):
    d = {"base." + k: v for k, v in res["base"].items() if k in ("net", "pa", "af", "ir", "dispo")}
    for cid, ms in res["mesures"].items():
        for k, v in ms.items():
            d[f"m.{cid}.{k}.min"] = v["min"]; d[f"m.{cid}.{k}.max"] = v["max"]
    for cid, v in res["candidats"].items():
        d[f"c.{cid}.min"] = v["min"]; d[f"c.{cid}.max"] = v["max"]
    return d

if __name__ == "__main__":
    S = situations()
    json.dump(S, open("/tmp/grille.json", "w"))
    js = subprocess.run(["node", "-e", "const M=require(" + json.dumps(os.path.join(_SIM, "moteur.js")) + ");const S=JSON.parse(require('fs').readFileSync('/tmp/grille.json'));process.stdout.write(JSON.stringify(S.map(s=>M.simulate(s))))"], capture_output=True, text=True, check=True)
    J = json.loads(js.stdout)
    ecarts_c2, ecarts_js, n_val = [], [], 0
    for i, s in enumerate(S):
        a = flat(M.simulate(s)); b = flat(C2.simulate(dict(s))); c = flat(J[i])
        for k in a:
            n_val += 1
            if abs(a[k] - b.get(k, float("nan"))) > 1 or b.get(k) is None:
                ecarts_c2.append((i, k, round(a[k], 2), b.get(k) if b.get(k) is None else round(b[k], 2)))
            if abs(a[k] - c[k]) > 1e-6:
                ecarts_js.append((i, k, a[k], c[k]))
    # transmission
    nt = 0
    for P_ in [100000 + 49000 * i for i in range(101)]:
        for n in range(1, 5):
            a, b = M.transmission(P_, n), C2.transmission(P_, n)
            for k in a:
                nt += 1
                if (a[k] is None) != (b.get(k) is None) or (a[k] is not None and abs(a[k] - b[k]) > 1): ecarts_c2.append(("T", P_, n, k, a[k], b.get(k)))
    print(f"situations : {len(S)} ; valeurs comparées : {n_val} ; transmission : {nt} valeurs")
    print(f"écarts > 1 € moteur.py / second calculateur : {len(ecarts_c2)}")
    print(f"écarts moteur.py / moteur.js (> 1e-6 €) : {len(ecarts_js)}")
    import collections
    print(collections.Counter(e[1] if e[0] != "T" else "transmission." + e[3] for e in ecarts_c2).most_common(12))
    json.dump({"c2": ecarts_c2[:300], "js": ecarts_js[:50]}, open("/tmp/ecarts.json", "w"), default=str)
    for e in ecarts_c2[:8]: print("  ", e, S[e[0]] if e[0] != "T" else "")
    sys.exit(1 if ecarts_c2 or ecarts_js else 0)   # bloquant depuis le 10/12/2026 : un écart entre calculateurs arrêtait la chaîne sans le dire
