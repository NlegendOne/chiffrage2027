# Second calcul de contrôle : suppression de la CSG des salariés (brochure du 02/12/2026)
Écrit le 05/12/2026 sans voir le premier calcul. Script : `second_calcul_csg_attal.py` (`python3 -I`, bibliothèque standard, environ 12 secondes).
## Données et origine
- Base : CSG sur les revenus d'activité 107,1 Md€ (DREES, 2024), deux tiers au privé (71,40) et 18,3 % au public (19,60), total 91,00 : chiffres de la consigne.
- Privé : quantiles de salaire net en EQTP (D1 à D9, P95, P99), net moyen 2 797 €, brut moyen 3 693 €, SMIC net 1 426 € : Insee Première n° 2132 (2025), repris tels que transcrits dans `controle/r30/second/second_calcul_r30.py`.
- Public : D1, Q1, médiane, Q3, D9 et net moyen 2 740 € (Insee Références 2026, fiche fonction publique, 2024), même transcription. Les quantiles du public y sont bien.
- Net vers brut : taux du non-cadre du privé de ce même fichier (PSS 4 005 €), fonction réécrite avec une inverse exacte (la sienne s'arrête à 8 PSS).

## Hypothèses prises
- Interpolation linéaire entre les quantiles publiés ; en bas, SMIC net (1 426 €) placé en p = 0, dans les deux secteurs.
- Haut de la distribution : queue de Pareto au-delà du dernier quantile publié (P99 au privé, D9 au public), exposant calé sur le net moyen publié. Elle ne joue que sur un dénominateur calculé par le modèle : tous ces salaires dépassent 3 000 € bruts.
- Dénominateur du privé : 9,2 % x 98,25 % x brut moyen publié (3 693 €), soit 333,81 € par mois. Dénominateur du public : moyenne de la CSG sur la distribution, bruts du modèle (brut moyen 3 458,74 €, non publié dans mes données), soit 312,64 €.
- 3 000 € bruts = 2 374,79 € nets dans le modèle ; 55,3 % des EQTP du privé et 45,8 % de ceux du public sont dessous.

## Résultats (Md€, calcul statique)
| Lecture | Privé (part, coût) | Public (part, coût) | Total |
|---|---|---|---|
| B, plafond | 0,7110 ; 50,77 | 0,7961 ; 15,60 | 66,37 |
| A, seuil | 0,3478 ; 24,83 | 0,3262 ; 6,39 | 31,22 |

Lecture B sur une base de 95,0 : 66,37 x 95,0 / 91,0 = 69,29. Gain mensuel maximal en lecture B : 9,2 % x 98,25 % x 3 000 = 271,17 € (3 254,04 € par an).

## Limites et points fragiles
- Le rapport net sur brut de l'Insee au privé (2 797 / 3 693 = 0,757) est plus bas que celui du modèle (0,792). Mon calcul mêle donc bruts du modèle au numérateur et brut publié au dénominateur. Tout par le modèle : B 68,75, A 32,39. Bruts recalés sur 3 693 € (k = 1,047) : B 67,48, A 29,95. La fourchette est d'environ 2,4 Md€ dans chaque lecture.
- Interpolation de Pareto par morceaux à la place du linéaire : B 66,27, A 31,53. L'interpolation linéaire gonfle le haut de la distribution : l'exposant calé du privé (12,1) n'est pas réaliste (2,7 en Pareto par morceaux), sans effet sur le résultat retenu.
- Public : cotisations du privé appliquées à des agents dont le rapport net sur brut diffère (non trouvé dans mes données), cinq quantiles seulement, données de 2024 contre 2025 au privé. Avec les parts du privé partout : B 64,70, A 31,65.
- La lecture A dépend de la densité autour de 2 375 € nets : au privé, 10 € nets de décalage du seuil déplacent le coût d'environ 0,2 Md€ (densité entre D5 et D6).
- Salaires en EQTP : un temps partiel est traité comme si le plafond était proratisé. Si le plafond s'applique au salaire versé, le coût est plus élevé dans les deux lectures (non chiffré).
- Plafond de 3 000 € de 2027 appliqué à des salaires de 2024 et 2025 non revalorisés (consigne) : la part sous le plafond est surestimée par rapport à 2027.
- Non comptés : hausse de l'impôt sur le revenu (la CSG déductible de 6,8 points disparaît du revenu imposable), prime d'activité, comportements, CSG des éléments hors salaire (épargne salariale, part patronale de prévoyance), abattement limité à 4 PSS au dénominateur du privé.
