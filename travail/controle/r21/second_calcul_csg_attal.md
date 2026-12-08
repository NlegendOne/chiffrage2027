# Second calcul de contrôle : suppression de la CSG sur les salaires, gain plafonné à 270 € nets par mois

Écrit le 24/11/2026 sans voir le premier calcul. Calcul de l'auteur, à partir des seules données fournies dans la demande (DREES 2024, CCSS juin 2025, Insee Première n° 2079, Insee Siasp). Script : `second_calcul_csg_attal.py` (même dossier).

## Méthode

- CSG mensuelle d'un salarié = 9,2 % x 98,25 % = 9,039 % du brut. Le plafond de 270 € joue au-dessus de 270 / 9,039 % = 2 987 € bruts par mois.
- Rapport brut/net constant par secteur (privé 3 602 / 2 733 ; public 3 274 / 2 652), donc la CSG est proportionnelle au net et R = E[min(net, s)] / net moyen, s étant le seuil exprimé en net.
- La moyenne étant connue, seule la partie sous le seuil est reconstruite : E[min(X, s)] = intégrale de la fonction quantile de 0 à F(s), plus s x (1 - F(s)).
- Interpolation centrale : fonction quantile linéaire entre les quantiles publiés (densité uniforme par tranche).
- Hypothèse sous le premier décile : fonction quantile linéaire de 0,90 x D1 (au rang 0) à D1 (au rang 10 %), soit un salaire moyen du premier décile égal à 95 % de D1.
- Coût non plafonné par secteur : 107,1 Md€ x 2/3 (privé) et x 18,3 % (public).

## Résultats (cas central)

| | Privé | Public | Total |
|---|---|---|---|
| Seuil brut mensuel | 2 987 € | 2 987 € | |
| Seuil net mensuel | 2 266 € | 2 420 € | |
| Part des équivalents temps plein sous le seuil | 53,0 % | 48,3 % | |
| R | 0,734 | 0,807 | |
| Coût non plafonné (Md€ par an) | 71,4 | 19,6 | 91,0 |
| Coût plafonné (Md€ par an) | 52,4 | 15,8 | 68,2 |

## Sensibilité du total plafonné (Md€)

| Q(0) / D1 | Linéaire | Log-linéaire | Cubique monotone (PCHIP) |
|---|---|---|---|
| 1,00 (tout le premier décile à D1, borne haute) | 68,48 | 68,45 | 68,39 |
| 0,90 (central) | 68,22 | 68,18 | 68,19 |
| 0,80 | 67,97 | 67,91 | 67,98 |
| 0,70 | 67,71 | 67,63 | 67,77 |

- Hypothèse sous le premier décile : environ 0,26 Md€ par tranche de 10 points sur Q(0)/D1 ; plage 67,6 à 68,5 Md€.
- Méthode d'interpolation : écart inférieur à 0,1 Md€ à hypothèse de queue donnée.

## Limites

- Équivalent temps plein : le plafond s'applique au salaire réellement versé, or un salarié à temps partiel ou présent une partie du mois touche moins que son salaire en équivalent temps plein et reste plus souvent sous le plafond ; le calcul en équivalent temps plein surestime donc l'effet du plafond et sous-estime le coût (le vrai coût se situe entre 68,2 et 91,0 Md€, plus près du bas).
- Les distributions en équivalent temps plein pondèrent par le volume de travail, ce qui est cohérent avec une moyenne de CSG par équivalent temps plein, mais pas avec un plafond par personne et par mois (même sens que ci-dessus).
- Parts sectorielles : « plus des deux tiers » pris à 2/3 pour le privé, donc léger minorant ; la CSG du secteur est supposée assise sur les seuls salaires décrits par la distribution (primes, épargne salariale au taux sans abattement et multi-employeurs ignorés).
- Fonction publique : quantiles et moyenne de 2024, rapport brut/net de 2023.
- Pas de bouclage (comportements, impôt sur le revenu : la CSG déductible disparaît, ce qui relève l'impôt sur le revenu et réduit le coût net ; non chiffré ici).
