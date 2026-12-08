# Rapprochement du second calcul R27 (27/11/2026, soir)

Second calcul écrit sans voir le premier, à partir de `controle/r27/entree/` (grille R26 et consignes des réponses de Nicolas du 27/11/2026, 22 h 04) ; sorties dans `controle/r27/second/`. Le second calcul a d'abord retrouvé la grille R26 ligne à ligne pour les onze programmes, à 0,005 Md€ près (`second/verification_avant_r27.txt`). Premier calcul : `synthese/maj_r27.py`, grille `synthese/grille_finale.json`, jeu `out_maj_2026-11-27/presidentielle2027_simulateur.json`.

## 1. Ce qui concorde

Soldes, soldes avec les mesures fragiles, soldes stricts, lettres et taux de « Chiffres fiables ? » identiques (écart de 0,006 Md€ au plus) pour Attal, Glucksmann, Le Pen, Lisnard, Philippe, Retailleau, Roussel, Tondelier et Villepin. Solde de Zemmour identique (-17,54) ; soldes annoncés et nombre d'annonces chiffrées identiques pour tous. Aucune lettre ne change, dans un calcul comme dans l'autre.

Divisions refaites par les deux calculs : 370,012 Md€ / 6 201,1 milliers = 59 669 €, soit 59 700 € ; 4 000 x 365 x 129,33 € = 0,189 Md€ ; 30 000 places x 365 x 129,33 € = 1,416 Md€ ; gratuité de l'école 11,8 - 3,86 = 7,94 (14,3 - 4,65 = 9,65) ; premier degré public en 2032 : aucune classe à créer, ni à 19 ni sous 20 (18,1 élèves par classe environ, classes de 2025 maintenues).

## 2. Écarts et suite donnée

| Point | Premier calcul | Second calcul | Suite |
|---|---|---|---|
| Variante « 200 000 postes » de Le Pen | 10,12 (coût de 50 600 €, oubli de R26) | 11,94 | **Premier calcul corrigé** (`maj_r27.py`) : 200 000 x 59 700 € = 11,94 ; solde de la variante -64,57 (D). Variante absente du rapport et du jeu de données. |
| Classes de 19 au second degré (Mélenchon) | 40 441 classes, 78 627 postes, 4,097 Md€ | 40 198 classes, 78 155 postes, 4,069 Md€ (3,633 à 4,350) | **Premier calcul gardé**, écart signalé. Même texte de la DEPP (baisses de 340 600 collégiens et de 107 500 lycéens de la voie générale et technologique de 2025 à 2032, dont des baisses « de l'ordre de » 50 000 et 30 000) ; l'écart vient du passage au seul secteur public : taux national appliqué au public (premier calcul) ou trajectoire propre au public interpolée entre 2025 et 2035 (second). 0,03 Md€, sous l'arrondi des chiffres de la DEPP. |
| Crèches (Mélenchon) | 4,2 retenu (bas de l'Institut Montaigne 2022, en niveau 2032) ; 13,2 à l'autre bout (places gratuites au coût CNAF 2024) | 5,396 retenu (méthode de l'Institut Montaigne avec le coût CNAF 2024 par place) ; 12,275 à l'autre bout | **Premier calcul gardé ; question à Nicolas** (relevé R27, § 4, question 1). La réponse « a) et b) » ne dit pas laquelle des deux est retenue et laquelle va à l'autre bout ; le second calcul applique la règle 14 au coût par place à l'intérieur du chiffrage de l'Institut Montaigne. Écart de 1,2 Md€ sur le solde. |
| Solde strict de Zemmour | 30 retirés (ligne créditée au seul chiffre du candidat) : -57,14 | 16,16 retirés (30 moins le chiffrage partiel 13,84) : -43,30 | **Premier calcul gardé ; question à Nicolas** (question 2). Les deux paramètres chiffrables ne bornent pas la mesure : les deux autres ont un effet de sens inconnu. |
| Autre bout du chômage de Zemmour | 30 (aucun autre bout) | 13,84 (chiffrage partiel) | Rattaché à la question 2. |
| Autre bout des droits de mutation (Lisnard) | aucun (15,7, 2023) | 20,2 | **Premier calcul gardé** : la règle 14 retient la valeur officielle la plus récente (2023) ; signalé (question 6). |

Écart total sur le solde de Mélenchon : -183,83 (premier) contre -185,00 (second), soit 1,17 Md€ : crèches +1,196, second degré -0,028.

## 3. Points relevés par le second calcul hors des arbitrages

Repris dans le relevé R27 (§ 4) : chômage de Philippe limité à douze mois avant 50 ans (non chiffré, alors que le scénario de l'Unédic de mai 2024 porte sur une durée de douze mois pour les moins de 53 ans) ; suppression des aides publiques aux crèches privées lucratives (Mélenchon), non traitée ; peines planchers de Philippe ciblées par la foire aux questions de sa page ; double compte possible entre peines planchers et places de prison ; classes de 12 en éducation prioritaire (Tondelier), jamais modélisées ; autre bout de P-postes (12,1), ouvert depuis R26 ; règle des deux sources (C13), écrite au journal et non dans la méthode.

## 4. Après rapprochement

Chaîne rejouée : 948 contrôles conformes, 0 erreur ; calculateurs : 83 montants contrôlés, 0 écart ; moteur.py et second calculateur, 0 écart ; moteur.py et moteur.js, 0 écart. Rapport : 189 comparaisons conformes, 0 écart (`controle_rapport_v2.py`).
