# Second calcul de contrôle R28 (27/11/2026, nuit)

Écrit sans voir le premier calcul : ni `synthese/maj_r28.py`, ni `synthese/grille_finale.json`, ni `out_maj_2026-11-27/`, ni `rapport_maj/`, ni le relevé R28, ni les fichiers de rapprochement n'ont été ouverts ; ni `git status` ni `git diff` n'ont été lancés.

- Point de départ : `controle/r28/entree/grille_r27.json`.
- Consignes : `controle/r28/entree/consignes_second_calcul.md` (réponses de Nicolas, 23 h 04).
- Sources : copies de `sources/archives/2026-11-27/` seulement ; `methode.md` (§ 1, § 2, § 4).
- Script : `second_calcul_r28.py` (lancer depuis `travail/` : `python3 -I controle/r28/second/second_calcul_r28.py`). Il vérifie que chaque nombre tiré d'une source figure dans la copie archivée, sauf les valeurs du graphique 1 de l'Unédic, lues à l'image (page 3 rendue par `pdftoppm`) et écrites en dur.
- Résultats détaillés : `second_calcul_r28.json`.

## 0. Moteur de calcul

Solde 2032 = somme des « retenu » des composantes non fragiles ; avec fragiles = somme de toutes ; solde strict = solde moins les montants `strict_sortie` (économies et recettes créditées au seul chiffre du candidat). Lettres : A au moins 72,48 ; B au moins 36,24 ; C au moins 0 ; D en dessous.

Variantes recalculées par règle : floues créditées (catégorie « non vérifiable floue » au bout favorable, `si_floues_creditees` quand il existe) ; totaux non détaillés (catégorie « non rattaché » au bout favorable) ; écarts au milieu et au maximum (catégorie « confrontée ») ; chiffrages de l'auteur à l'autre bout (catégorie « chiffrage de l'auteur » au bout défavorable) ; variantes propres à chaque candidat.

Contrôle préalable : sur la grille R27, le moteur retrouve à 0,01 près le solde des onze candidats sur la grille, et toutes les variantes de Philippe et de Mélenchon.

## 1. Philippe, assurance chômage (ligne nouvelle P-chomage)

Mesure (consigne) : douze mois d'indemnisation au plus avant 50 ans, non chiffrée par le candidat.

Ce que disent les tiers :
- Public Sénat, 21/05/2024, rapportant un document interne de l'Unédic : une réduction à 12 mois de la durée d'indemnisation, « aujourd'hui de 18 mois pour les moins de 53 ans », réduirait les dépenses de « près de 6 milliards » (scénario de mai 2024).
- Unédic, « Le point sur les durées d'indemnisation et la consommation des droits », juin 2025, graphique 1 (droits interrompus en 2023, lus à l'image) :

| Âge à la fin du dernier contrat | Part des sortants | Mois indemnisés | Droit potentiel (mois) |
|---|---|---|---|
| moins de 20 ans | 4 % | 6 | 15 |
| 20 à 29 ans | 37 % | 9 | 17 |
| 30 à 39 ans | 25 % | 11 | 18 |
| 40 à 49 ans | 18 % | 11 | 18 |
| 50 à 52 ans | 5 % | 12 | 19 |
| 53 à 56 ans | 5 % | 15 | 24 |
| 57 à 59 ans | 4 % | 17 | 28 |
| 60 ans et plus | 2 % | 15 | 29 |

Façon de ramener aux moins de 50 ans (calcul de l'auteur). Le scénario de l'Unédic porte sur les moins de 53 ans ; la mesure de Philippe sur les moins de 50 ans. Il faut retirer la part des 50 à 52 ans dans l'économie. Trois pondérations possibles avec le graphique 1 :

| Pondération | Part des moins de 50 ans parmi les moins de 53 ans | Économie (Md€) |
|---|---|---|
| Effectifs (part des sortants) : 84 / 89 | 94,38 % | 5,663 |
| Mois indemnisés (part x mois) : 830 / 890 | 93,26 % | 5,596 |
| Mois de droit au-delà du douzième (part x (droit potentiel - 12)) : 455 / 490 | 92,86 % | 5,571 |

Choix : retenu **5,663** (pondération par les effectifs, la répartition par âge que vise la consigne ; c'est aussi la valeur la plus favorable, § 2, règle 6) ; autre bout **5,571** (pondération par les mois de droit au-delà du douzième, la plus proche de ce que coupe la mesure). Justification de l'écart : les 50 à 52 ans consomment plus longtemps (12 mois contre 6 à 11) et ont des droits plus longs (19 mois contre 15 à 18) ; ils pèsent donc plus dans l'économie que dans les effectifs, et la pondération par les effectifs flatte un peu l'économie des moins de 50 ans. Niveau 2032 : montant annuel sans année, supposé en vigueur en 2032 (§ 2, règle 1). Catégorie : chiffrage de l'auteur (reste dans le solde strict).

## 2. Philippe, total « près de 150 milliards » (P-total, variante seulement)

Oui, il faut retirer l'économie de chômage du bout favorable de P-total : la règle de lecture du 23/11/2026 retire déjà de ce total les mesures comptées à part (retraites 13,7 et postes 14,925), et le chômage relève de la « moitié dépenses sociales » du total. Retrait : **5,663** (la valeur retenue, comme pour les retraites et les postes).

P-total, bout favorable : 150 - 37,5 (croissance) - 13,7 (retraites) - 14,925 (postes) - 5,663 (chômage) = **78,212** (83,875 en R27).

Conséquence : dans les variantes qui créditent les totaux, le chômage s'ajoute au solde et se retire de P-total ; ces variantes ne bougent pas (104,05).

## 3. Philippe, 250 000 postes (P-postes)

250 000 x 59 700 € = 14,925 ; autre bout 12,1 retiré : favorable = défavorable = **14,925**. Variante « Postes à l'échelle de la fiche (12,1) » retirée.

## 4. Mélenchon, classes de 19 au second degré public (D-classes)

Sources : DEPP, document de travail n° 2026-E08 (avril 2026), tableau 1 et § 2.2 ; RERS 2026, tableaux 2.05 (classes), 4 (élèves) et 9.01 (ETP).

1. Part du public dans la baisse 2025-2035 (tableau 1) : collège 408 421 / 513 813 = 79,488 % ; formations générales et technologiques (GT) 138 280 / 173 467 = 79,715 %.
2. Baisses annuelles nationales 2026 à 2032 du texte (public et privé sous contrat) : collège 37 400 + 52 200 + 56 800 + 64 200 + 50 000 + 50 000 + 30 000 = 340 600 ; GT 4 700 + 2 300 + 13 300 + 10 800 + 20 800 + 24 700 + 30 900 = 107 500.
3. Baisse publique : collège 270 737 ; GT 85 694. Taux public (rapporté aux effectifs publics de 2025 du tableau 1) : collège 270 737 / 2 636 789 = 10,268 % ; GT 85 694 / 1 254 794 = 6,829 %.
4. Collège public hors Segpa, ULIS comprises (RERS, 2 557 116 en 2025) : 2 294 560 élèves en 2032, soit 120 767 classes de 19 (arrondi au supérieur) pour 100 994 : 19 773 à créer. GT public : 1 169 100 élèves, 61 532 classes pour 41 102 : 20 430 à créer. Formations professionnelles et Segpa déjà sous 19 (18,7 et 13,4 élèves par classe en 2025).
5. 40 203 classes x 1,94425 poste par classe (343 496 ETP d'enseignement sur classes attitrées / 176 673 classes du second degré public) = 78 165 postes ; moins les 10 000 déjà comptés (D-ens) : 68 165 x 59 700 € = **4,069 Md€** (R27 : 4,097). Autre bout : 4,069 (aucun autre bout sourcé retenu, comme en R27).
6. Premier degré public, vérifié avec un taux public (part 86,47 % de la baisse 2025-2035 appliquée aux baisses annuelles du texte) : au plus 243 699 classes de 19, ULIS et UEEA comprises, pour 252 144 : aucune classe à créer.

Pour mémoire, la même chaîne avec le taux national (lecture R27) donne 40 446 classes et 4,098 Md€, à 5 classes près de la ligne R27 (40 441, 4,097) : l'écart vient sans doute des baisses arrondies « de l'ordre de » du texte ou d'un arrondi, non recherché.

## 5. Lisnard, peines planchers (L-planchers)

Source primaire : Nouvelle Énergie, page « Sécurité », section 4, « rétablir les peines planchers pour les récidivistes » (copie du 27/11/2026, aucune date de mise à jour affichée). Montant inchangé : 0,189. Solde de Lisnard inchangé : -234,19 (D), -231,49 avec fragiles (D), strict -234,19.

## 6. Résultats

| | Philippe | Mélenchon |
|---|---|---|
| Solde 2032 (Md€) | **-24,16** (R27 : -29,82) | **-183,81** (R27 : -183,83) |
| En points de PIB | -0,80 | -6,09 |
| Lettre « Ça tient » | **D** (inchangée) | **D** (inchangée) |
| Solde avec fragiles | -24,16 (D) | -168,81 (D) |
| Solde strict | -24,16 | -183,81 |
| « Il dit vrai » | rien à vérifier (0 montant confronté), inchangé | C (taux 38,45 %), inchangé |

Les lignes changées sont des chiffrages de l'auteur ou des variantes : aucun montant du candidat confronté ne bouge, l'axe « Il dit vrai » ne change pas.

Variantes de Philippe :

| Variante | Solde | Lettre |
|---|---|---|
| floues créditées | -24,16 | D |
| totaux non détaillés crédités (A3 50 + P-total 78,212) | **104,05** | **A** (change la lettre) |
| solde strict | -24,16 | D |
| floues et totaux crédités | **104,05** | **A** (change la lettre) |
| écarts au milieu ; au maximum | -24,16 | D |
| chiffrages de l'auteur à l'autre bout | -26,41 | D |
| retraites à 30 Md€ | -7,86 | D |
| 150 Md€ lus comme un cumul (P-total à 0) | -24,16 | D |

Pour information, hors liste des variantes : P-total crédité seul donnerait 54,06 (B), A3 crédité seul 25,84 (C).

Variantes de Mélenchon (aucune ne change la lettre) : floues créditées -148,31 ; totaux -158,81 ; strict -183,81 ; floues et totaux -123,31 ; écarts au milieu -198,34 ; au maximum -212,88 ; chiffrages de l'auteur à l'autre bout -255,28 ; Zucman non fragile -168,81 ; rénovations hors budget -162,78 ; point d'indice gelé -211,00. Toutes en D, avec et sans fragiles.

## 7. Choix faits et cas sans règle (options listées, non tranchées)

Choix faits par ce second calcul :
- P-chomage : pondération par les effectifs retenue (règle 6), autre bout par les mois de droit au-delà du douzième ; « près de 6 milliards » lu 6.
- P-total : retrait de la valeur retenue du chômage (5,663), comme pour les retraites et les postes.
- D-classes : taux public appliqué aux élèves hors Segpa (comme la ligne R27 appliquait un taux national) ; classes arrondies à l'unité supérieure, postes à l'unité.

Cas sans règle écrite :
1. **Report de l'économie de chômage sur d'autres dépenses** (allocation de solidarité spécifique, RSA, prime d'activité, pour les allocataires qui perdent leurs droits au douzième mois). La règle 11 traite des prélèvements, pas des reports entre prestations. Options : (a) ne rien déduire, calcul brut et statique, comme aujourd'hui ; (b) déduire un report, chiffre non trouvé dans les copies archivées.
2. **Recouvrement avec la réforme des ruptures conventionnelles en vigueur depuis le 1er septembre 2026** (456 jours au plus avant 55 ans, d'après la copie du cabinet Kohen, source secondaire). Le scénario de l'Unédic de mai 2024 la précède : pour ces allocataires, la mesure ne coupe plus que de 15 à 12 mois. Options : (a) garder le repère de 2024 tel quel, daté ; (b) le réduire de la part des ruptures conventionnelles, part non trouvée pour les moins de 50 ans.
3. **Nature du chiffre de l'Unédic** : scénario interne rapporté par la presse (Public Sénat, citant Le Monde et l'AFP), sans document de l'Unédic archivé ; on ne sait pas s'il inclut des effets de comportement (règle 10), ni s'il est en régime de croisière. Options : (a) le reprendre tel quel, comme chiffrage d'un tiers ; (b) le signaler comme repère de presse et chercher le document de l'Unédic.
4. **Pondération pour ramener aux moins de 50 ans** : les trois lectures du § 1 (5,663 ; 5,596 ; 5,571). Les parts du graphique sont arrondies au point (5 % pour les 50 à 52 ans peut valoir de 4,5 à 5,5 %).
5. **P-total et les autres économies comptées à part** : la ligne P-carence (0,289, économie de fonction publique) n'est pas retirée de P-total en R27, alors que les retraites, les postes et maintenant le chômage le sont. Options : (a) laisser ; (b) la retirer aussi, P-total à 77,923. De même, A3 (50 Md€ d'aides aux entreprises, non rattaché) et P-total sont crédités ensemble dans la variante des totaux, alors que A3 peut relever du « quart État et collectivités » du total de 150 ; aucune règle ne dit s'il faut retirer l'un de l'autre.
6. **D-classes, façon d'appliquer la part publique** : (a) en taux rapporté aux effectifs publics, Segpa comprise, puis appliqué aux élèves hors Segpa (retenu : 4,069) ; (b) en effectif, la baisse publique entière retranchée aux élèves hors Segpa (39 772 classes, 4,019).
7. **D-classes, part publique de la baisse** : la consigne prend la part sur 2025-2035 (79,5 %) ; le tableau 4 du même document donne une part plus forte pour la seule rentrée 2026 au collège (30 709 sur 37 354, 82,2 %). Options : (a) part décennale, appliquée à toutes les années (retenu) ; (b) part de 2026 pour 2026, part décennale ensuite.
8. **D-classes, baisses « de l'ordre de »** : pour le collège, le texte arrondit 2030, 2031 (environ 50 000) et 2032 (environ 30 000) ; les figures 4.1 et 4.2 du site de la DEPP, plus précises, ne sont pas archivées.
9. **D-classes, élèves d'ULIS en collège** (49 643, scolarisés en partie en classe ordinaire) : comptés dans les classes (retenu, comme en R27) ; sans eux, 37 858 classes et 3,797 Md€.
