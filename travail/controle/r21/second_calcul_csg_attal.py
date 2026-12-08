# -*- coding: utf-8 -*-
"""Second calcul de controle (ecrit sans voir le premier).
Cout annuel de la suppression de la CSG sur les salaires, gain plafonne a 270 EUR nets par mois.
Champ : salaries du prive et agents publics. Donnees : uniquement celles de la demande.

Methode : cout plafonne = CSG non plafonnee du secteur x R,
R = E[min(CSG, 270)] / E[CSG]. Rapport brut/net constant par secteur, donc CSG proportionnelle
au net et R = E[min(net, s)] / net moyen, s = seuil en net. La moyenne etant connue, seule la
fonction quantile sous s est necessaire :
E[min(X, s)] = integrale de Q(p) dp de 0 a F(s)  +  s x (1 - F(s)).
"""
import math

CSG_ACTIVITE = 107.1            # Md EUR, 2024 (DREES)
PART_PRIVE = 2.0 / 3.0          # CCSS juin 2025
PART_PUBLIC = 0.183
TAUX = 0.092 * 0.9825           # CSG en part du brut
PLAFOND = 270.0                 # EUR par mois

PRIVE = dict(nom="prive", brut_sur_net=3602.0 / 2733.0, net_moyen=2733.0,
             q=[(0.10, 1492), (0.20, 1669), (0.30, 1823), (0.40, 1992), (0.50, 2190),
                (0.60, 2442), (0.70, 2785), (0.80, 3305), (0.90, 4334), (0.95, 5593), (0.99, 10261)])
PUBLIC = dict(nom="public", brut_sur_net=3274.0 / 2652.0, net_moyen=2740.0,
              q=[(0.10, 1730), (0.25, 2000), (0.50, 2450), (0.75, 3120), (0.90, 3950)])


def pchip_pentes(xs, ys):
    """Pentes de l'interpolation cubique monotone (Fritsch-Carlson)."""
    n = len(xs)
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]
    d = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [0.0] * n
    m[0], m[-1] = d[0], d[-1]
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    return m


def fabrique_Q(sect, interp, queue_basse):
    """Renvoie la fonction quantile Q(p) sur [0, dernier quantile connu].
    queue_basse : rapport Q(0)/D1 (1.0 = tout le premier decile au niveau de D1)."""
    pts = [(0.0, sect["q"][0][1] * queue_basse)] + list(sect["q"])
    xs = [p for p, _ in pts]
    ys = [float(v) for _, v in pts]
    if interp == "pchip":
        m = pchip_pentes(xs, ys)

    def Q(p):
        for i in range(len(xs) - 1):
            if xs[i] <= p <= xs[i + 1]:
                t = (p - xs[i]) / (xs[i + 1] - xs[i])
                if interp == "lineaire":
                    return ys[i] + t * (ys[i + 1] - ys[i])
                if interp == "log":
                    return math.exp(math.log(ys[i]) + t * (math.log(ys[i + 1]) - math.log(ys[i])))
                if interp == "pchip":
                    h = xs[i + 1] - xs[i]
                    return ((2 * t**3 - 3 * t**2 + 1) * ys[i] + (t**3 - 2 * t**2 + t) * h * m[i]
                            + (-2 * t**3 + 3 * t**2) * ys[i + 1] + (t**3 - t**2) * h * m[i + 1])
        raise ValueError(p)
    return Q, xs[-1]


def ratio(sect, interp="lineaire", queue_basse=0.90, plafond=PLAFOND):
    s_brut = plafond / TAUX
    s_net = s_brut / sect["brut_sur_net"]
    Q, pmax = fabrique_Q(sect, interp, queue_basse)
    assert Q(pmax) > s_net, "seuil hors de la plage des quantiles"
    # F(s) par dichotomie
    lo, hi = 0.0, pmax
    for _ in range(80):
        mid = (lo + hi) / 2
        if Q(mid) < s_net:
            lo = mid
        else:
            hi = mid
    F = (lo + hi) / 2
    # integrale de Q de 0 a F (points milieux, pas fin)
    n = 200000
    pas = F / n
    integ = sum(Q((k + 0.5) * pas) for k in range(n)) * pas
    e_min = integ + s_net * (1 - F)
    return dict(s_brut=s_brut, s_net=s_net, F=F, R=e_min / sect["net_moyen"])


def total(interp="lineaire", queue_basse=0.90):
    rp, ru = ratio(PRIVE, interp, queue_basse), ratio(PUBLIC, interp, queue_basse)
    cp, cu = CSG_ACTIVITE * PART_PRIVE, CSG_ACTIVITE * PART_PUBLIC
    return rp, ru, cp, cu, cp * rp["R"], cu * ru["R"]


if __name__ == "__main__":
    rp, ru, cp, cu, kp, ku = total()
    print("CSG mensuelle = %.4f %% du brut" % (100 * TAUX))
    print("Seuil brut (les deux secteurs) : %.0f EUR/mois" % rp["s_brut"])
    for nom, r in (("prive", rp), ("public", ru)):
        print("%s : seuil net %.0f EUR ; part des ETP sous le seuil %.1f %% ; R = %.4f"
              % (nom, r["s_net"], 100 * r["F"], r["R"]))
    print("Non plafonne : prive %.2f ; public %.2f ; total %.2f Md EUR" % (cp, cu, cp + cu))
    print("Plafonne (central) : prive %.2f ; public %.2f ; total %.2f Md EUR" % (kp, ku, kp + ku))
    print("\nSensibilite (total plafonne, Md EUR ; R prive ; R public)")
    for interp in ("lineaire", "log", "pchip"):
        for qb in (1.00, 0.90, 0.80, 0.70):
            a, b, _, _, x, y = total(interp, qb)
            print("  interp %-8s Q(0)/D1 = %.2f : total %.2f (prive %.2f, public %.2f) ; R %.4f ; %.4f"
                  % (interp, qb, x + y, x, y, a["R"], b["R"]))
    print("\nBorne haute absolue (personne sous le seuil ne gagne moins que D1, palier) :")
    a, b, _, _, x, y = total("lineaire", 1.0)
    print("  voir ligne lineaire 1.00 : %.2f" % (x + y))
