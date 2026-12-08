# Rapprochement R30 : premier calcul et second calcul (28/11/2026)

Premier calcul : `synthese/sources_r30.py`, `synthese/calcul_r30_csg_glucksmann.py`, `simulateur/moteur.py` et `moteur.js`.
Second calcul : `controle/r30/second/` (écrit sans voir le premier, consignes dans `controle/r30/entree/`) et `simulateur/calc2/calc2.py`.
Le second calcul retrouve d'abord exactement R29 pour les quatre candidats touchés (soldes, variantes, solde annoncé et ses postes).

Le second calcul signale avoir lu `methode.md` et `annonce_r23.py` au début, dans leur état du commit 949a7bb, avant leur modification par la production, et n'avoir ouvert ni leur nouvelle version ni leurs différences.

## Lignes

| Ligne | Premier calcul | Second calcul | Rapprochement |
|---|---|---|---|
| Philippe A5 | montant du candidat null ; chiffrage de l'auteur ; -5,1 / -7,3 ; annonce 0 | idem | conforme |
| Attal A-profs (A-ens au second) | coût du candidat ; -3,0 ; annonce -2,75 ; non confrontée | idem ; borne basse de la fourchette (-2,5) notée à part | conforme ; la borne basse est reportée dans le champ « favorable » du premier calcul (sans effet sur aucun solde ni aucune variante) |
| Attal A-eau | neutre, 0 | neutre, 0 | conforme |
| Attal géoénergie | non comptée (en attente de Nicolas) ; (a) -0,08 ; (b) 0 | (a) -0,08 ; (b) 0 | conforme sur les deux lectures |
| Glucksmann G-SMIC | -10,08 / -12,41 | -10,08 / -12,41 | conforme |
| Glucksmann G-CSG | -21,99 / -22,76 | -21,99 / -23,75 | solde conforme. Autre bout : le second calcul prend, à l'autre bout, la base de 95 Md€ de l'autre bout de la ligne d'Attal (même assiette, même repère) ; avec la prolongation seule, il trouve 22,77. Premier calcul aligné : 23,76 (22,76 x 95 / 91,0), l'écart de 0,01 venant de l'arrondi |
| Glucksmann G-succ | floue, non créditée ; 15 au bout favorable | floue, non créditée ; 12,9 au bout favorable | le second retire de 15 les plus-values latentes créditées à part (2,1) ; le premier garde le montant du candidat (15 Md€, août 2026, annoncé avant le simulateur). Sans effet sur les lettres (variante des floues créditées seulement) : point listé pour Nicolas |
| Glucksmann plus-values latentes | +2,0 / +2,0 | +2,1 / 0 | le premier prend le chiffre écrit par la source (« autour de 2 milliards ») ; le second le recalcule à partir des paramètres de la note (2,1). Autre bout 0 ou 2,0 : cas sans règle, listé pour Nicolas |
| Tondelier T-Cope | 7,1 / 5,7 | 7,1 / 5,7 | conforme (pages du rapport de la Cour : 7,1 aux p. 8, 27, 30, 31 et 43 ; 5,7 aux p. 8 et 11) |

## Soldes et lettres

| Candidat | Premier calcul | Second calcul | Écart expliqué |
|---|---|---|---|
| Philippe | -24,16 ; D ; rien à vérifier ; annoncé 147,00 | idem | aucun |
| Attal (géoénergie non comptée, lecture (b)) | -86,77 ; D ; D (67,79 %) ; annoncé 86,59 | -86,77 ; idem | aucun ; lecture (a) : -86,85 aux deux calculs |
| Glucksmann | -87,77 ; D ; rien à vérifier ; annoncé -46,0 | -87,66 | 0,1 : plus-values latentes (2,0 contre 2,1) ; arrondi de la CSG |
| Tondelier | -38,68 ; D | -38,68 ; D | aucun |

Variantes qui changent la lettre : identiques (Philippe, totaux crédités : A ; Attal, totaux crédités : C, 150 Md€ crédités : B ; Glucksmann : aucune ; Tondelier : comme en R29).

## Ménages

`calc2.py` (second calculateur, modifié par le second calcul à partir du barème lu dans le code de la page) et `moteur.py` : 0 écart au-delà de 1 € sur la grille de validation, bornes 3 999, 4 000 et 4 001 € comprises ; `moteur.py` et `moteur.js` : 0 écart. Situation de contrôle commune : SMIC (1 501,94 € net), +1 714,23 € par an aux deux calculs.

## Cas sans règle relevés par le second calcul (non tranchés, remontés à Nicolas)

1. A-profs : 3 Md€ n'est rapporté que par L'Essentiel de l'Éco, 2,5 Md€ par trois sources ; si la règle des deux sources s'applique à chaque borne, seul 2,5 vaut (+0,5 sur le solde d'Attal, aucune lettre ne change).
2. Géoénergie : lecture (a) ou (b) ; le niveau actuel des subventions n'est pas trouvé (80 M€ déduits du doublement).
3. G-CSG : sensibilités du modèle (distributions revalorisées au SMIC de décembre 2026 : 21,67 ; seuils réindexés : 22,33 à 23,79 ; net Insee relu au sens du simulateur : 22,75) ; temps partiels en équivalent temps plein ; public calculé avec les cotisations du privé ; apprentis non isolés. Le premier calcul retient la lecture sans revalorisation, comme la base de CSG de 2024 qu'il applique.
4. Plus-values latentes : chiffrage d'un promoteur à ses propres paramètres (taux de 20 %) ; autre bout 0 ou 2,0.
5. G-succ : floue (règle 3) ou total non détaillé (règle 4), sans effet sur les lettres ; annonce comptée 0 (neutre selon le candidat).
6. Prime d'activité : le code du simulateur ajoute 45 € au montant forfaitaire de la prime d'activité (personne seule, fonction de calcul de la prime) ; ce paramètre n'est pas dans le texte de la page ; il n'est ni chiffré au solde (« coût global constant ») ni appliqué dans « Et pour moi ? ».
7. Variante « SMIC à 1 600 € en deux ans (8,6) » : gardée, mais son sens a changé (la hausse publiée est en brut, la CSG à part).
