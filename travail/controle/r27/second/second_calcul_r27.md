# Second calcul de contrôle R27 (arbitrages de Nicolas du 27/11/2026, 22 h 04)

Calcul écrit le 27/11/2026 sans voir le premier. Lectures : `controle/r27/entree/` (grille R26, consignes), `methode.md`, `controle/r23/second_calcul_annonce.md`, mon script de `controle/r26/second/`, copies de `sources/archives/2026-11-27/`. Aucun autre fichier du dépôt ouvert, listé ni cherché ; aucune recherche en ligne. `sources/tondelier/notes_lecture.md` n'a pas été ouvert (il n'est pas dans la liste des lectures permises) : « primaire » est pris comme écrit dans les consignes.

Script : `second_calcul_r27.py` (`python3 -I second_calcul_r27.py`). Sorties : `second_calcul_r27.json` (structure de R26), `detail_r27.json` (paramètres, avant et après de chaque ligne, dont le champ `strict_sortie`, variantes), `verification_avant_r27.txt`.

Montants en Md€ de 2032, à trois décimales ; + améliore le solde.

## 1. Point de départ : la grille R26 est retrouvée

Pour les onze programmes, la somme ligne à ligne redonne le solde 2032, le solde avec fragiles, le solde strict, les deux lettres « Ça tient », les écarts et la lettre « Il dit vrai » et le solde annoncé de la grille R26, à 0,005 près (la grille arrondit au centième). Les lignes R26 qui dépendent du coût par poste (58 700 €) ou de la journée (129,33 €), recalculées, retrouvent la grille à 0,0005 près. Une seule variante n'était pas à jour dans la grille R26 : Le Pen, « 200 000 postes ajoutés » (10,12, soit 200 000 x 50 600 €) ; elle est recalculée ici à 59 700 €.

## 2. Valeurs et données refaites

**Arbitrage 1, division de l'Insee refaite** (comptes nationaux annuels, base 2020 ; `T_7301_fr.xlsx`, ligne D1 ; `T_1109_fr.xlsx`, ligne S13) : 2025, 370,012 Md€ / 6 201,1 milliers d'EQTP = 59 669 €, soit **59 700 €** à la centaine. Contrôle : 2024, 363,038 / 6 189,8 = 58 651 €, soit 58 700 € (valeur R26).

**Arbitrage 2** : 129,33 € par journée, sans autre bout ; les trois lignes de prison de R26 sont retrouvées (1,416 ; 0,944 ; 4,721).

**Arbitrage 4, premier degré public à la rentrée 2032** (scénario intermédiaire). Le tableau 1 du document de travail DEPP n° 2026-E08 donne 2025 et 2035, pas 2032 ; 2032 est reconstitué avec les variations annuelles des pages 13 à 15 (public et privé sous contrat : préélémentaire -278 500 de 2025 à 2032, dont -80 900 en 2027 par différence ; élémentaire -515 900), puis le public est interpolé entre son constat 2025 et sa projection 2035 au prorata de la baisse atteinte en 2032. Résultat : 1 700 252 élèves en préélémentaire et 2 872 981 en élémentaire, **4 573 233 élèves hors ULIS** (5 260 602 en 2025). Avec les 252 144 classes de 2025 (RERS 2026, fiche 2.02) : **18,14 élèves par classe** (20,86 en 2025), 18,36 en ajoutant les élèves d'ULIS gardés à leur niveau de 2025 (55 025). Aucune classe nouvelle n'est nécessaire, ni pour 19 élèves, ni pour moins de 20. Contrôles : la même fonction retrouve sur les effectifs de 2025 les 24 730, 27 626 et 10 887 classes de R26 ; une simple proportion au lieu de l'interpolation donne 4 574 642 élèves et le même résultat.

**Arbitrage 5, second degré public.** Divisions du public à la rentrée 2025 (RERS 2026, fiche 2.05) : collège hors Segpa 100 994 (25,3 élèves par division), Segpa 5 953 (13,4), formations professionnelles 28 624 (18,7), formations générales et technologiques 41 102 (30,5) ; total 176 673. Élèves du public en 2032, même méthode qu'au premier degré (tableau 1 et pages 14 et 15) : collège Segpa comprise 2 366 052, général et technologique 1 169 100, professionnel 514 126 ; les élèves de Segpa sont séparés au prorata de 2025 (79 770). Divisions nouvelles pour 19 élèves au plus : collège +19 768, général et technologique +20 430, professionnel et Segpa 0 (déjà sous 19) ; **40 198 divisions** par type, 36 447 sur la moyenne de l'ensemble. Enseignants : 343 496 ETP d'enseignement sur classes attitrées dans le second degré public (RERS 2026, fiche 9.01) / 176 673 divisions = **1,944 ETP par division** ; 2,061 en ajoutant les 20 708 ETP de remplacement.

## 3. Traitement retenu pour chaque arbitrage

1. **59 700 € par poste** : toutes les lignes et variantes R26 qui en dépendent sont recalculées (§ 4 et § 6).
2. **129,33 €** : inchangé, aucun autre bout.
3. **Zemmour, chômage.** Chiffrables avec les copies : (a) fin de l'indemnisation après une rupture conventionnelle, 9,4 Md€ de dépenses d'allocation en 2024, 26 % du total (Unédic, panorama du 26/02/2026 ; au premier trimestre 2026, 24 % de 9,6 Md€), l'économie statique étant la dépense (règle 10) ; ce chiffre précède la durée de 15 mois appliquée depuis le 1er septembre 2026 aux ruptures conventionnelles et reste la valeur sourcée la plus favorable (limite 11) ; (b) douze mois au plus, scénario interne de l'Unédic de mai 2024, « près de 6 milliards » d'économies (Le Monde et AFP, repris par Public Sénat), chiffrage d'un tiers. Non chiffrables : (c) 75 % puis 50 % du salaire, faute du moment de bascule et de l'assiette, avec un effet de sens inconnu (75 % au départ dépasse le minimum actuel de 57 % du salaire journalier de référence, 50 % ensuite est en dessous) ; (d) trois mois de travail pour un mois indemnisé, faute de la répartition des sorties d'indemnisation par durée (les copies ne donnent que des moyennes : 327 jours versés pour 564 jours de droit, consommation de 60 % en 2023) ; ce ratio, avec la période de référence actuelle de 24 mois, plafonnerait déjà la durée à 8 mois avant 55 ans. Chiffrage partiel : 9,4 + 6 x (1 - 0,26) = **13,84** (15,4 sans retirer le recouvrement des deux paramètres sur les ruptures conventionnelles). Conséquence : aucun repère ne couvre la mesure entière (§ 3), donc ligne **non vérifiable avec chiffrage partiel** ; la confronter à 13,84 imputerait au candidat un écart que les paramètres non chiffrés peuvent expliquer, contraire à la règle 6. Ligne créditée à 30 (règle 2), hors « Il dit vrai », 13,84 à l'autre bout, non fragile ; le solde strict ne retire que la part non couverte par le chiffrage partiel, 16,16 (cas n° 1 et 2).
4. **Démographie** : effectifs de la rentrée 2032, classes de 2025 ; coût nul pour les classes du premier degré de Tondelier, Mélenchon et Attal, aux deux bouts (§ 2).
5. **Second degré (Mélenchon)** : ligne nouvelle D-classes2. Méthode des divisions aux postes : ETP d'enseignement sur classes attitrées par division, en moyenne nationale (1,944), autre bout avec le remplacement (2,061) ; 40 198 x 1,944 = 78 155 postes, moins les 10 000 de D-ens (« première étape » du programme, décision du 23/11/2026, qui ne trouvent plus de besoin au premier degré) = 68 155 postes x 59 700 € = **4,069** ; bout favorable (moyenne de l'ensemble) 3,633 ; autre bout 4,350. Biais : ratio moyen et non marginal (limite 10) ; il compte les heures de groupes, d'options et d'enseignements de spécialité qui ne se multiplient pas avec les divisions (surtout au lycée général), ce qui tend à surestimer ; il ignore les heures supplémentaires, payées en plus des ETP, ce qui tend à sous-estimer ; le sens net n'est pas établi par les copies. Les variations du collège sont données « de l'ordre de » pour 2030 à 2032 : environ 2 300 élèves d'incertitude, 120 divisions, 0,014 Md€. Tondelier : programme lu comme visant le primaire (consignes), pas de ligne de second degré.
6. **Crèches (Mélenchon)** : ligne nouvelle D-creches. Repère de tiers, Institut Montaigne 2022, en niveau 2032 (cinquième année, 500 000 places ouvertes) : investissement de 11 à 24 Md€ sur cinq ans, soit 2,2 à 4,8 par an (règle 1 ; cinq ans, durée de l'étude et du quinquennat, le programme de 2027 ne donnant pas de durée) ; fonctionnement 500 000 x 15 381 € = 7,69, dont 56 % public moins 2,25 d'économie de complément de libre choix du mode de garde (CMG) = 2,06, ou 7,69 - 2,25 = 5,44 si toutes les places nouvelles sont gratuites : **4,257 à 10,241**. Chiffrage de l'auteur : même méthode avec le coût de revient de 2024 de la CNAF, 19 450 € par place (ONAPE 2025, fiche 15), qui remplace les 15 381 € cités par l'Institut, deux valeurs officielles du même indicateur (règle 14) : fonctionnement 9,725 ; bas 2,2 + 0,56 x 9,725 - 2,25 = **5,396** ; haut 4,8 + 9,725 - 2,25 = **12,275**. Combinaison : la règle 14 écarte le coût par place de l'Institut, la règle 6 retient le bas de la fourchette mise à jour, 5,396, avec 12,275 à l'autre bout ; l'Institut tel quel (4,257) est publié à côté (cas n° 7). Ligne non confrontée : le programme de 2027 ne chiffre pas la mesure. **Gratuité des places existantes : non chiffrable** avec ces copies : l'ONAPE donne les places et leur coût de revient, pas la participation des familles par place ni son total ; ligne D-creches-gratuite « non trouvé », montant null (règle de fond 2 ; cas n° 8).
7. **CSG et CRDS déductibles (Lisnard)** : la réponse à la question écrite n° 19719 (JO du 31/12/2019) parle d'« un coût budgétaire très important » pour le reliquat de 2,4 points, sans montant : « non trouvé », L-CSGded reste à null.
8. **IFI et droits de mutation (Lisnard)** : deux lignes nouvelles, coûts comptés en entier (règle 5). L-IFI : 2,3, le repère de Z-IFI (règle de fond 4). L-DMTO : 13,0 Md€ perçus par les départements et 2,7 par les communes en 2023 (réponse à la question n° 4482, JO du 03/06/2025) = **15,7**, valeur la plus récente et la plus favorable (règles 14 et 6), 20,2 au niveau de 2022 à l'autre bout (16,7 + 3,5). La « fiscalité foncière assise sur des valeurs vénales actualisées » n'a ni taux ni rendement : recette floue, non créditée (règle 3), même traitement que la compensation de l'impôt sur les sociétés de Marine Le Pen, sans qu'ici le candidat la dise à produit constant (cas n° 9). Les droits de succession en ligne directe sont déjà dans L-succ : la ligne nouvelle ne porte que sur les droits à titre onéreux.
9. **Peines minimales** : 4 000 x 365 x 129,33 € = **0,189** par an, sans autre bout (Infostat Justice n° 118 : 11 701 années d'emprisonnement ferme prononcées en plus sur 2008 à 2010, « environ 4000 années supplémentaires par an », loi du 10 août 2007 sur la récidive légale). Entrent : **Philippe** (« Le rétablissement des peines planchers », page Justice du 18/11/2026, copie archivée ; rétablir le régime de 2007 est une peine minimale générale ; voir le cas n° 10 sur le détail de la même page) ; **Zemmour** (« peines plancher » sans restriction, site de campagne selon les notes de lecture citées par les consignes ; pas de copie archivée, non vérifié) ; **Lisnard** (« Rétablir les peines planchers pour les récidivistes », exactement le champ mesuré par l'Infostat ; deux comparateurs concordants, page d'origine non ouverte ; cas n° 11). N'entrent pas : **Retailleau** (peines ciblées sur les violences envers les dépositaires de l'autorité publique, pas une peine minimale générale, champ que l'Infostat ne mesure pas) ; **Le Pen** (un seul comparateur, et la mesure est absente du dossier chiffré du RN du 06/10/2026, document primaire sur lequel sa fiche est construite).
10. **Philippe, 30 000 places** : 30 000 x 365 x 129,33 € = **1,416**, fonctionnement seul, sans autre bout, comme RN25-20, L-prisons et Z-prisons (la construction n'est comptée chez aucun des trois) ; les places « pour les peines courtes » prennent le même coût moyen par journée (règle 13, limite 10).
11. **Gratuité de l'école (Mélenchon)** : mesure entière à **11,8** pour le public, le programme visant l'« éducation publique » (règle 6), 14,3 avec le privé sous contrat à l'autre bout (Institut Montaigne, 2024). Répartition : la cantine reste confrontée sur la même assiette, cantine seule et public ; le poste de l'étude de 2024 regroupe « cantine, internat, garderie », assiette plus large que les 3,6 du candidat ; le seul chiffre de cantine seule des copies reste celui de l'Institut en 2022 (3,86 ; 4,65 avec le privé) : D-cantine inchangée. Le reste va à D-gratuite : 11,8 - 3,86 = **7,94** (14,3 - 4,65 = 9,65 à l'autre bout), de sorte que les deux lignes font 11,8 et 14,3 (cas n° 12).
12. **Le Pen, impôt sur les sociétés** : LP-IS inchangée (-6,2 au solde, 0 au bout favorable, compensation non créditée, -6,2 au solde annoncé).
13. **Zemmour, provinces et loi SRU** : aucune ligne. Une seule source (compte rendu d'Europe 1, sans copie), aucun paramètre ni montant ; la pratique des deux sources pour les annonces orales n'est pas écrite dans `methode.md` (cas n° 13) ; même confirmée par une seconde source, une réorganisation sans paramètre serait une ligne floue (règles 3 et 5).

Solde annoncé : aucune ligne nouvelle ne porte de montant du candidat ; les nombres d'annonces et les soldes annoncés sont inchangés.

## 4. Lignes touchées : une phrase par ligne

### Tondelier
- T-postes : 350 000 x 59 700 € = 20,895, bout le moins favorable de la fourchette de la candidate (règle 7), 250 000 x 59 700 € = 14,925 à l'autre bout (règle 9).
- T-classes : comptée 0 comme en R26 ; l'autre bout passe de 1,622 à 0, aucune classe nouvelle n'étant nécessaire en 2032 (arbitrage 4).

### Philippe
- P-postes : 250 000 x 59 700 € = 14,925 (règle 9) ; autre bout de 12,1 gardé tel quel, comme en R26 (« fiche, échelle v5 », sans lien avec le coût par poste).
- P-total : non crédité (règle 4) ; bout favorable 150 - 37,5 - 13,7 - 14,925 = 83,875.
- P-prisons (nouvelle) : 30 000 places x 365 x 129,33 € = 1,416, fonctionnement, même traitement que les autres places de prison (règle 13).
- P-planchers (nouvelle) : « Le rétablissement des peines planchers » : 0,189, calcul commun de l'arbitrage 9 (règle 5).

### Retailleau
- F3-1 : 400 000 x 59 700 € = 23,88, sous les 25 annoncés : économie retenue au repère, écart 1,12 pour « Il dit vrai » (règles 2 et 9).
- Peines planchers ciblées : aucune ligne (arbitrage 9).

### Lisnard
- L-procureurs : 2 225 x 59 700 € = 0,133 (règle 9).
- L-prisons : 0,944, inchangée (règle 13).
- L-CSGded : « non trouvé », null (arbitrage 7).
- L-IFI (nouvelle) : 2,3, repère de Z-IFI (règle 5, règle de fond 4).
- L-DMTO (nouvelle) : 15,7 (2023), 20,2 à l'autre bout ; remplacement par une fiscalité foncière sans paramètre non crédité (règles 3, 5, 6 et 14).
- L-planchers (nouvelle) : 0,189 (règle 5, arbitrage 9).

### Mélenchon
- D-ens : 10 000 x 59 700 € = 0,597, au-dessus des 0,5 annoncés : écart 0,097 (règles 2, 5 et 9).
- D-classes : 0 aux deux bouts, la moyenne de 2032 à classes constantes étant de 18,14 ; les 10 000 postes de D-ens sont reportés sur le second degré (arbitrage 4).
- D-classes2 (nouvelle) : 68 155 postes x 59 700 € = 4,069 ; 3,633 au bout favorable, 4,350 à l'autre bout (règles 5, 9 et 10).
- D-creches (nouvelle) : 5,396, 12,275 à l'autre bout, méthode de l'Institut Montaigne mise à jour du coût de revient de 2024 (règles 1, 5, 6 et 14).
- D-creches-gratuite (nouvelle) : gratuité des crèches publiques existantes, « non trouvé », null (règle de fond 2).
- D-gratuite : 11,8 - 3,86 = 7,94, 9,65 à l'autre bout (Institut Montaigne 2024, arbitrage 11 ; règle 6).
- D-cantine : inchangée, 3,86 (4,65), confrontée aux 3,6 du candidat, écart 0,26 (1,05).

### Attal
- A-postes : 100 000 x 59 700 € = 5,97, sous les 7 annoncés : économie retenue au repère, écart 1,03 (règles 2 et 9).
- A-magistrats : 3 000 x 59 700 € = 0,179 (règle 9).
- A-classes : 0 aux deux bouts (arbitrage 4).

### Roussel
- R1 : R2 compté au repère, 500 000 x 59 700 € = 29,85, coût sous-estimé de 2,85 : R1 = -(300 + 2,85) = -302,85 (règles 5 et 9) ; R2 garde un écart de 2,85, toujours deux lignes confrontées (« rien à vérifier »).

### Le Pen
- RN25-20 : 1,416, inchangée (règle 13).
- LP-IS : inchangée (arbitrage 12).
- Peines planchers : aucune ligne (arbitrage 9).

### Zemmour
- L1 : 800 000 x 59 700 € = 47,76, au-dessus des 40 annoncés : repère retenu, écart nul, 40 à l'autre bout (règle 6, comme en R26).
- Z-prisons : 4,721, inchangée (règle 13).
- Z-chomage : 30 retenu, non vérifiable avec chiffrage partiel, 13,84 à l'autre bout, 16,16 retirés du solde strict au lieu de 30 (règles 2 et 6, arbitrage 3).
- Z-planchers (nouvelle) : 0,189 (règle 5, arbitrage 9).
- Provinces et loi SRU : aucune ligne (arbitrage 13).

## 5. Soldes et lettres, avant (grille R26) et après (R27)

| Programme | Solde 2032 avant | après | Avec fragiles avant | après | Strict avant | après | « Ça tient » avant (sans / avec fragiles) | après | « Il dit vrai » avant | après (écarts / montants ; taux) | Solde annoncé (n), avant et après |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Attal | -84,505 | -83,769 | -84,505 | -83,769 | -84,505 | -83,769 | D / D | D / D | D | D (42,030 / 62,000 ; 67,79 %) | 89,340 (8) |
| Glucksmann | -75,300 | -75,300 | -55,300 | -55,300 | -75,300 | -75,300 | D / D | D / D | rien à vérifier | rien à vérifier (2 lignes) | -46,000 (4) |
| Le Pen | -76,506 | -76,506 | -57,686 | -57,686 | -107,556 | -107,556 | D / D | D / D | B | B (10,145 / 72,430 ; 14,01 %) | 105,270 (123) |
| Lisnard | -215,994 | -234,185 | -213,294 | -231,485 | -215,994 | -234,185 | D / D | D / D | C | C (5,300 / 20,200 ; 26,24 %) | 40,000 (5) |
| Mélenchon | -171,761 | -185,001 | -156,761 | -170,001 | -171,761 | -185,001 | D / D | D / D | C | C (44,987 / 117,000 ; 38,45 %) | 49,700 (29) |
| Philippe | -28,467 | -29,822 | -28,467 | -29,822 | -28,467 | -29,822 | D / D | D / D | rien à vérifier | rien à vérifier (aucune ligne) | 144,250 (7) |
| Retailleau | 50,936 | 51,336 | 54,536 | 54,936 | -16,364 | -15,964 | B / B | B / B | B | B (11,114 / 64,200 ; 17,31 %) | 141,440 (40) |
| Roussel | -274,340 | -274,840 | -279,940 | -280,440 | -274,340 | -274,840 | D / D | D / D | rien à vérifier | rien à vérifier (2,850 / 29,000 ; 2 lignes) | -68,000 (3) |
| Tondelier | -38,329 | -38,679 | -18,329 | -18,679 | -38,329 | -38,679 | D / D | D / D | rien à vérifier | rien à vérifier (aucune ligne) | trop peu (2) |
| Villepin | -7,900 | -7,900 | -7,900 | -7,900 | -7,900 | -7,900 | D / D | D / D | rien à vérifier | rien à vérifier (aucune ligne) | 9,330 (8) |
| Zemmour | -18,147 | -17,536 | 2,353 | 2,964 | -57,747 | -43,296 | D / C | D / C | C | C (20,333 / 77,700 ; 26,17 %) | 139,996 (28) |

Hors grille : Ruffin (candidature retirée), Cazeneuve (liste à part), Polony et Riner (aucun programme chiffré).

Ce qui bouge, par cause :
- Lisnard (-18,191) : droits de mutation -15,700 ; IFI -2,300 ; peines planchers -0,189 ; procureurs -0,002.
- Mélenchon (-13,240) : crèches -5,396 ; gratuité de l'école -4,630 ; second degré -4,069 ; classes du premier degré +0,865 ; enseignants -0,010. « Il dit vrai » : écart de D-ens de 0,087 à 0,097.
- Philippe (-1,355) : prisons -1,416 ; peines planchers -0,189 ; postes en moins +0,250.
- Attal (+0,736) : classes +0,639 ; postes en moins +0,100 ; magistrats -0,003. « Il dit vrai » : écart d'A-postes de 1,13 à 1,03.
- Zemmour (+0,611) : L1 +0,800 ; peines planchers -0,189. Solde strict +14,451, dont 13,84 de chômage gardés.
- Retailleau (+0,400) : F3-1 ; « Il dit vrai » : écart de 1,52 à 1,12.
- Roussel (-0,500), Tondelier (-0,350) : postes créés à 59 700 €.
- Le Pen, Glucksmann, Villepin : inchangés.

Aucune lettre ne change.

## 6. Variantes R26 qui dépendent du coût par poste, recalculées

| Programme | Variante | Solde | Avec fragiles |
|---|---|---|---|
| Tondelier | Postes au programme de juillet seulement (30 200 x 59 700 € = 1,803) | -19,587 (D) | 0,413 (C) |
| Tondelier | Classes de 19 et de 12 comptées en plus (0 en 2032) | -38,679 (D) | -18,679 (D) |
| Philippe | Postes à l'échelle de la fiche (12,1) | -32,647 (D) | -32,647 (D) |
| Philippe | Totaux non détaillés crédités (A3 50, P-total 83,875) | 104,053 (A) | 104,053 (A) |
| Le Pen | 200 000 postes ajoutés (200 000 x 59 700 € = 11,94) | -64,566 (D) | -45,746 (D) |
| Zemmour | Total de 280 Md€ crédité en entier (Z-total 108,13) | 90,594 (A) | 111,094 (A) |

Autres textes qui citent un coût par poste, signalés sans calcul : Tondelier T-AESH (4,0, pas un produit par le coût par poste : inchangée) ; Villepin, remarque R13 (1 000 fonctionnaires, 0,06 à 59 700 € s'ils s'ajoutent, non comptés).

## 7. Cas où aucune règle écrite ne tranche (options, sans trancher)

1. **Solde strict de Z-chomage.** Options : retirer 16,16, la part des 30 non couverte par le chiffrage partiel de l'auteur sur données de l'Unédic (appliqué) ; retirer 30, la ligne restant créditée au chiffre du candidat (traitement R26) ; retirer 14,6, avec le chiffrage partiel sans correction du recouvrement (15,4).
2. **Recouvrement des deux paramètres chiffrés du chômage.** Options : 13,84, l'économie des douze mois réduite de la part des ruptures conventionnelles dans les dépenses (26 %) (appliqué, autre bout) ; 15,4, somme simple ; une part plus forte que 26 %, les allocataires après rupture conventionnelle consommant plus leurs droits (copie de l'Unédic), sans chiffre publié.
3. **Lecture de « partout » au second degré.** Options : 19 élèves au plus dans chaque type de formation (collège, Segpa, professionnel, général et technologique), lecture du texte (appliqué, 40 198 divisions) ; moyenne de l'ensemble du second degré public, où les formations professionnelles et les Segpa, déjà sous 19, compensent (bout favorable, 36 447 divisions, 3,633).
4. **Les 10 000 postes de D-ens au second degré.** Options : déduits du besoin du second degré, la décision du 23/11/2026 les présentant comme la première étape de la mesure (appliqué, 4,069) ; non déduits, s'ils ne visaient que le premier degré (78 155 postes, 4,666).
5. **Des divisions aux postes.** Options : ETP d'enseignement sur classes attitrées par division, 1,944 (appliqué) ; avec le remplacement, 2,061 (autre bout) ; un ratio marginal (heures d'enseignement d'une division / service d'un enseignant), non publié dans les copies.
6. **« 12 en éducation prioritaire » (Tondelier).** La méthode de la grille (R15, R26) ne calcule que la moyenne de 19 ; en 2025, les classes publiques de REP et REP+ comptaient en moyenne 17,1 élèves (RERS, fiche 2.02). Options : garder la méthode de la grille (appliqué, T-classes à 0 aux deux bouts) ; ajouter une composante pour l'éducation prioritaire, qui demanderait les effectifs de REP projetés en 2032, absents des copies. Sans effet sur le solde (T-classes est comptée 0, comprise dans T-postes), seulement sur l'autre bout.
7. **Crèches, combinaison des deux chiffrages.** Options : méthode de l'Institut mise à jour du coût de revient de 2024 (règle 14), bas retenu, haut à l'autre bout : 5,396 et 12,275 (appliqué) ; Institut Montaigne 2022 tel quel, règle 6 entre deux estimations sourcées : 4,257 et 10,241 ; sans l'économie de CMG, effet de comportement (règle 10) : 7,646 et 14,525 ; sans investissement en 2032, comme pour les places de prison : 3,196 et 7,475 ; CMG aussi mis à jour (règle 14), son total de 2024 n'étant pas publié tel quel dans la copie de l'ONAPE (CMG assistante maternelle 5,09 et garde à domicile 0,24 Md€, le CMG des micro-crèches étant fondu dans une autre ligne).
8. **Gratuité des crèches publiques existantes.** Options : « non trouvé », null (appliqué) ; un reste calculé (coût de revient x places, moins les dépenses publiques de fonctionnement de l'ONAPE), qui mêlerait des champs différents (micro-crèches, réservations d'employeurs, crédit d'impôt) : non calculé.
9. **Lisnard, droits de mutation.** Options pour l'autre bout : niveau de 2022, 20,2 (appliqué) ; aucun autre bout. Options pour le remplacement par une fiscalité foncière : non crédité (appliqué, règle 3) ; lu comme à produit constant, bout favorable à 0 pour IFI et droits de mutation, comme LP-IS, alors que le texte ne le dit pas.
10. **Philippe, deux lectures des peines planchers.** La page dit « Le rétablissement des peines planchers » et, plus bas, des peines minimales « pour les infractions les plus graves, en particulier les atteintes aux personnes dépositaires de l'autorité publique », comme Retailleau. Options : peine minimale générale, lecture la moins favorable, par analogie avec la précision du § 1 (appliqué, 0,189) ; mesure ciblée, pas de ligne, comme Retailleau.
11. **Sources des peines planchers.** La pratique des deux sources pour les annonces (C13) n'est pas écrite dans `methode.md`. Options : Lisnard entré sur deux comparateurs, page d'origine non ouverte (appliqué) ou attente de la page ; Zemmour entré sur les notes de lecture du 14/11/2026 (appliqué) ou attente d'une copie ; Le Pen non entré, un seul comparateur et absence du dossier du RN (appliqué), ou entré.
12. **Assiette de la cantine.** Options : D-cantine confrontée au poste cantine seule de l'Institut en 2022 (3,86), reste de la mesure à 7,94 (appliqué) ; confrontée au poste « cantine, internat, garderie » de l'étude de 2024 (de 4,32 à 4,63 pour le public selon la répartition des élèves entre maternelle et élémentaire, que l'étude ne donne pas), assiette plus large ; les 3,6 confrontés à toute la mesure (11,8).
13. **Annonces à une seule source (provinces, loi SRU).** Options : aucune ligne tant qu'une seconde source manque (appliqué) ; ligne floue à 0 dès maintenant, pour la trace.
14. **Peines planchers et places de prison.** Les détenus ajoutés par les peines planchers occupent une partie des places nouvelles, dont le coût est déjà compté à pleine occupation. Options : compter les deux (appliqué, arbitrage 9) ; compter les peines planchers dans les places chez les candidats qui en construisent (Philippe, Zemmour, Lisnard), soit 0.
15. **Philippe, autre bout de P-postes** (cas n° 2 de R26, toujours ouvert) : 12,1 gardé (appliqué) ; pas d'autre bout.

## 8. Points relevés hors des arbitrages (non appliqués)

- Philippe : « Limiter à 12 mois l'indemnisation chômage » pour les moins de 50 ans (programme, rubrique travail, selon la copie du cabinet Kohen du 27/11/2026) ; absent de la grille ; c'est l'un des paramètres de Zemmour (règle de fond 4 : même mesure, même repère).
- Mélenchon, même chapitre que les crèches : gel des ouvertures de places privées lucratives et « interdiction des aides publiques aux crèches privées lucratives » : économie possible, non traitée.
- Philippe, même page que les peines planchers : peines de prison courtes dès la première infraction et suppression du juge d'application des peines : hausse de la détention sans paramètre, non chiffrée (règle 5).

## 9. Limites

- Les montants des lignes non touchées, les repères et les autres bouts sont ceux de la grille R26 ; ils n'ont pas été recontrôlés.
- Le nombre d'annonces chiffrées est celui de la grille R26 ; aucune ligne nouvelle n'y entre.
- Les effectifs de 2032 sont reconstitués à partir des variations annuelles du texte de la DEPP (dont des valeurs « de l'ordre de »), le tableau 1 ne donnant que 2025 et 2035.
- Crèches : les parts de financement (56 % public) et l'économie de CMG de l'Institut Montaigne sont reprises telles quelles ; les places nouvelles chez les assistantes maternelles prennent le coût d'une place en crèche, comme dans l'étude.
- Peines planchers : 4 000 années « prononcées » de 2008 à 2010, pas des années effectuées ; effet mesuré sur la récidive légale de la loi de 2007.
- Les lignes dont le montant est null (« non trouvé ») comptent zéro dans les sommes, comme dans la grille.
- Le champ `strict_sortie` de Z-chomage (16,16) n'est pas dans `second_calcul_r27.json`, dont la structure est celle de R26 ; il est dans `detail_r27.json`.
