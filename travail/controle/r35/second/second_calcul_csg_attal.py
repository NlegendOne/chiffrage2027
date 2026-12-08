"""Second calcul de contrôle (05/12/2026), écrit sans voir le premier.

Mesure : suppression de la CSG sur les revenus d'activité des salariés
(9,2 % sur 98,25 % du brut ; la CRDS de 0,5 % reste), brochure du 02/12/2026.
  Lecture B (plafond) : CSG supprimée pour tous sur la part du brut mensuel
                        qui ne dépasse pas 3 000 €.
  Lecture A (seuil)   : CSG supprimée seulement si le brut mensuel est
                        inférieur à 3 000 € ; rien pour les autres.

Méthode imposée : par secteur, coût = base de CSG du secteur
x (CSG supprimée en moyenne par salarié / CSG payée en moyenne par salarié).
Calcul statique, salaires non revalorisés.

Lancement : python3 -I second_calcul_csg_attal.py
Bibliothèque standard seulement ; aucun fichier lu ni écrit ; aucun réseau.
"""
import math
import sys

sys.dont_write_bytecode = True

# ---------------------------------------------------------------------------
# 1. Données (toutes reprises telles quelles de la consigne ou de
#    controle/r30/second/second_calcul_r30.py, qui les a transcrites)
# ---------------------------------------------------------------------------
CSG_ACTIVITE = 107.1                    # Md€, DREES, 2024 (consigne)
BASE = {"privé": CSG_ACTIVITE * 2.0 / 3.0,     # deux tiers : 71,40
        "public": CSG_ACTIVITE * 0.183}        # 18,3 % : 19,60
BASE_AUTRE = 95.0                       # base de rechange (consigne)
BASE_REF = 91.0                         # base arrondie de la consigne

TAUX_CSG = 0.092
ABATTEMENT = 0.9825                     # assiette : 98,25 % du brut
PLAFOND = 3000.0                        # € bruts par mois

# Insee Première n° 2132 (octobre 2026), figure 4 : salaires nets mensuels en
# EQTP, privé, 2025 (transcription de second_calcul_r30.py, PRIVE_Q)
PRIVE_Q = [(0.1, 1519), (0.2, 1702), (0.3, 1861), (0.4, 2034), (0.5, 2238), (0.6, 2497),
           (0.7, 2850), (0.8, 3386), (0.9, 4441), (0.95, 5730), (0.99, 10552)]
PRIVE_BRUT_MOYEN = 3693.0               # même source, figure 1, brut moyen en EQTP
PRIVE_NET_MOYEN = 2797.0                # même source, net moyen en EQTP
SMIC_NET_2025 = 1426.0                  # même source, p. 2
# Insee Références 2026, fiche « Salaires dans la fonction publique », 2024,
# figures 1 et 2 (transcription de second_calcul_r30.py, PUBLIC_Q)
PUBLIC_Q = [(0.1, 1730), (0.25, 2000), (0.5, 2450), (0.75, 3120), (0.9, 3950)]
PUBLIC_NET_MOYEN = 2740.0

# Cotisations salariales, non-cadre du privé, 2026 (mêmes taux que
# second_calcul_r30.py ; fonction réécrite, inverse exacte sans borne à 8 PSS)
PSS = 48060.0 / 12.0                    # plafond mensuel de la sécurité sociale


def cotisations(B):
    t1 = min(B, PSS)
    t2 = max(0.0, min(B, 8 * PSS) - PSS)
    cet = 0.0014 * min(B, 8 * PSS) if B > PSS else 0.0
    return 0.004 * B + (0.069 + 0.0315 + 0.0086) * t1 + (0.0864 + 0.0108) * t2 + cet


def assiette(B):
    """Assiette de CSG et de CRDS : 98,25 % jusqu'à 4 PSS, 100 % au-delà."""
    return ABATTEMENT * min(B, 4 * PSS) + max(0.0, B - 4 * PSS)


def net_de_brut(B):
    return B - cotisations(B) - (TAUX_CSG + 0.005) * assiette(B)


_BORNES = [0.0, PSS, 4 * PSS, 8 * PSS, float("inf")]


def brut_de_net(N):
    """Inverse exacte : le net est affine en brut sur chaque tranche."""
    if N <= net_de_brut(PSS):
        return N / net_de_brut(1.0)
    for a, b in zip(_BORNES[1:], _BORNES[2:]):
        x0, x1 = a + 1.0, a + 1001.0
        pente = (net_de_brut(x1) - net_de_brut(x0)) / (x1 - x0)
        B = x0 + (N - net_de_brut(x0)) / pente
        if B <= b:
            return max(B, a)
    raise ValueError(N)


for _n in (1426.0, 2238.0, 3200.0, 10552.0, 14000.0, 40000.0):      # une valeur par tranche
    assert abs(net_de_brut(brut_de_net(_n)) - _n) < 1e-7, _n

NET_AU_PLAFOND = net_de_brut(PLAFOND)   # net qui correspond à 3 000 € bruts


# ---------------------------------------------------------------------------
# 2. Distribution : fonction quantile du salaire net
#    - entre deux quantiles publiés : interpolation linéaire (mode « lineaire »)
#      ou de Pareto par morceaux, log q linéaire en log(1-p) (mode « pareto ») ;
#    - en bas (p de 0 au premier quantile publié) : même interpolation, depuis
#      le SMIC net de 2025 (1 426 €) placé en p = 0 (hypothèse) ;
#    - en haut (au-delà du dernier quantile publié) : queue de Pareto dont
#      l'exposant est calé pour retrouver le salaire net moyen publié.
# ---------------------------------------------------------------------------
class Distribution:
    def __init__(self, quantiles, net_moyen, mode="lineaire"):
        self.pts = [(0.0, SMIC_NET_2025)] + [(p, float(x)) for p, x in quantiles]
        self.mode = mode
        self.p_haut, self.x_haut = self.pts[-1]
        partiel = sum(self._segment(lambda n: n, i) for i in range(len(self.pts) - 1))
        self.moyenne_queue = (net_moyen - partiel) / (1.0 - self.p_haut)
        if self.moyenne_queue <= self.x_haut:
            raise ValueError("moyenne publiée incompatible avec l'interpolation")
        self.alpha = self.moyenne_queue / (self.moyenne_queue - self.x_haut)

    def q(self, p, i):
        (p0, x0), (p1, x1) = self.pts[i], self.pts[i + 1]
        if self.mode == "lineaire":
            return x0 + (x1 - x0) * (p - p0) / (p1 - p0)
        t = math.log((1 - p0) / (1 - p)) / math.log((1 - p0) / (1 - p1))
        return x0 * (x1 / x0) ** t

    def _p_de_x(self, x, i):
        """Antécédent de x dans le segment i (q croissante), par dichotomie."""
        lo, hi = self.pts[i][0], self.pts[i + 1][0]
        for _ in range(100):
            m = 0.5 * (lo + hi)
            if self.q(m, i) < x:
                lo = m
            else:
                hi = m
        return 0.5 * (lo + hi)

    def _segment(self, f, i, coupures=(), n=4000):
        """Intégrale de f(q(p)) dp sur le segment i, coupée aux points de rupture."""
        (p0, x0), (p1, x1) = self.pts[i], self.pts[i + 1]
        bornes = [p0] + sorted(self._p_de_x(c, i) for c in coupures if x0 < c < x1) + [p1]
        s = 0.0
        for a, b in zip(bornes, bornes[1:]):
            h = (b - a) / n
            s += sum(f(self.q(a + (k + 0.5) * h, i)) for k in range(n)) * h
        return s

    def _queue(self, f, n=60000, s_max=60.0):
        """Intégrale de f(q(p)) dp au-delà du dernier quantile publié.
        Changement de variable 1-p = (1-p_haut) e^(-s), q = x_haut e^(s/alpha)."""
        u0, h = 1.0 - self.p_haut, s_max / n
        return sum(f(self.x_haut * math.exp((k + 0.5) * h / self.alpha)) * math.exp(-(k + 0.5) * h)
                   for k in range(n)) * h * u0

    def moyenne(self, f, coupures=()):
        return sum(self._segment(f, i, coupures) for i in range(len(self.pts) - 1)) + self._queue(f)

    def part_sous(self, x):
        """Part des salariés (EQTP) dont le net est inférieur à x."""
        for i in range(len(self.pts) - 1):
            if x <= self.pts[i + 1][1]:
                return self._p_de_x(x, i)
        return 1.0 - (1.0 - self.p_haut) * (self.x_haut / x) ** self.alpha


# ---------------------------------------------------------------------------
# 3. CSG payée et CSG supprimée, par mois, pour un net N (k : recalage du brut)
# ---------------------------------------------------------------------------
def csg_payee(N, k=1.0):
    return TAUX_CSG * assiette(k * brut_de_net(N))


def supprimee_B(N, k=1.0):
    return TAUX_CSG * ABATTEMENT * min(k * brut_de_net(N), PLAFOND)


def supprimee_A(N, k=1.0):
    B = k * brut_de_net(N)
    return TAUX_CSG * ABATTEMENT * B if B < PLAFOND else 0.0


def secteur(nom, mode="lineaire", denominateur="defaut"):
    """Renvoie les moyennes mensuelles par EQTP et les parts de CSG supprimée.

    Dénominateur (CSG payée en moyenne) :
      privé, « defaut »  : 9,2 % x 98,25 % x brut moyen publié (3 693 €) ;
      privé, « modele »  : moyenne sur la distribution, bruts du modèle de cotisations ;
      privé, « recale »  : bruts du modèle multipliés par k pour retrouver 3 693 € en moyenne ;
      public             : toujours « modele » (brut moyen du public absent des données).
    """
    if nom == "privé":
        d = Distribution(PRIVE_Q, PRIVE_NET_MOYEN, mode)
    else:
        d = Distribution(PUBLIC_Q, PUBLIC_NET_MOYEN, mode)
        denominateur = "modele"
    k = 1.0
    brut_moyen_modele = d.moyenne(brut_de_net)
    if denominateur == "recale":
        k = PRIVE_BRUT_MOYEN / brut_moyen_modele
    seuil_net = net_de_brut(PLAFOND / k)
    sup_b = d.moyenne(lambda n: supprimee_B(n, k), (seuil_net,))
    sup_a = d.moyenne(lambda n: supprimee_A(n, k), (seuil_net,))
    if denominateur == "modele":
        payee = d.moyenne(csg_payee)
        brut_moyen = brut_moyen_modele
    else:
        payee = TAUX_CSG * ABATTEMENT * PRIVE_BRUT_MOYEN
        brut_moyen = PRIVE_BRUT_MOYEN
    return dict(nom=nom, alpha=d.alpha, moyenne_queue=d.moyenne_queue, k=k,
                brut_moyen=brut_moyen, brut_moyen_modele=brut_moyen_modele,
                part_sous_plafond=d.part_sous(seuil_net), seuil_net=seuil_net,
                payee=payee, sup_B=sup_b, sup_A=sup_a,
                part_B=sup_b / payee, part_A=sup_a / payee,
                cout_B=BASE[nom] * sup_b / payee, cout_A=BASE[nom] * sup_a / payee,
                eqtp_millions=BASE[nom] * 1e3 / (12 * payee))


def totaux(mode="lineaire", denominateur="defaut"):
    r = [secteur("privé", mode, denominateur), secteur("public", mode)]
    return r, sum(x["cout_B"] for x in r), sum(x["cout_A"] for x in r)


def fr(x, n=2):
    return ("%.*f" % (n, x)).replace(".", ",")


# ---------------------------------------------------------------------------
# 4. Résultats
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    base_totale = BASE["privé"] + BASE["public"]
    res, tot_B, tot_A = totaux()
    print("Second calcul de contrôle : suppression de la CSG des salariés (9,2 % sur 98,25 % du brut)")
    print("Bases (Md€) : privé %s ; public %s ; total %s" % (fr(BASE["privé"]), fr(BASE["public"]), fr(base_totale)))
    print("Net qui correspond à 3 000 € bruts (non-cadre du privé) : %s €" % fr(NET_AU_PLAFOND))
    print("Gain mensuel maximal en lecture B : 9,2 %% x 98,25 %% x 3 000 = %s € (%s € par an)"
          % (fr(TAUX_CSG * ABATTEMENT * PLAFOND), fr(12 * TAUX_CSG * ABATTEMENT * PLAFOND)))
    print()
    for x in res:
        print("%s : part des EQTP sous 3 000 € bruts %s %% ; brut moyen au dénominateur %s € ; "
              "CSG payée en moyenne %s € par mois ; exposant de la queue %s (net moyen au-delà du dernier quantile %s €) ; "
              "EQTP implicites %s millions"
              % (x["nom"], fr(100 * x["part_sous_plafond"], 1), fr(x["brut_moyen"]), fr(x["payee"]),
                 fr(x["alpha"]), fr(x["moyenne_queue"], 0), fr(x["eqtp_millions"])))
    print()
    for lecture, cle, tot in (("B (plafond)", "B", tot_B), ("A (seuil)", "A", tot_A)):
        print("Lecture %s" % lecture)
        for x in res:
            print("  %-6s : CSG supprimée en moyenne %s € par mois ; part supprimée %s ; coût %s Md€"
                  % (x["nom"], fr(x["sup_" + cle]), fr(x["part_" + cle], 4), fr(x["cout_" + cle])))
        print("  total  : %s Md€" % fr(tot))
    print()
    print("Lecture B rapportée à une base de 95,0 Md€ : %s x 95,0 / %s = %s Md€ (avec 91,0 au diviseur : %s)"
          % (fr(tot_B), fr(base_totale, 4), fr(tot_B * BASE_AUTRE / base_totale), fr(tot_B * BASE_AUTRE / BASE_REF)))
    print("Lecture A rapportée à une base de 95,0 Md€ (pour mémoire) : %s Md€" % fr(tot_A * BASE_AUTRE / base_totale))
    print()
    print("Sensibilités (total B ; total A, en Md€)")
    variantes = [
        ("privé : CSG moyenne calculée par le modèle (net moyen 2 797 € calé)", "lineaire", "modele"),
        ("privé : bruts du modèle recalés sur le brut moyen publié (3 693 €)", "lineaire", "recale"),
        ("interpolation de Pareto par morceaux, dénominateur publié", "pareto", "defaut"),
        ("interpolation de Pareto par morceaux, privé par le modèle", "pareto", "modele"),
        ("interpolation de Pareto par morceaux, privé recalé", "pareto", "recale"),
    ]
    for nom, mode, den in variantes:
        r, b, a = totaux(mode, den)
        print("  %-70s : B %s ; A %s (privé : k %s, brut moyen du modèle %s €, exposant %s)"
              % (nom, fr(b), fr(a), fr(r[0]["k"], 4), fr(r[0]["brut_moyen_modele"]), fr(r[0]["alpha"])))
    # public traité avec la distribution du privé (pour mesurer le poids de la distribution publique)
    rp = secteur("privé")
    print("  %-70s : B %s ; A %s"
          % ("public : parts du privé appliquées aux deux secteurs",
             fr(rp["part_B"] * base_totale), fr(rp["part_A"] * base_totale)))
