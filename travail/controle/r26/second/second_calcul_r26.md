# Second calcul de contrôle R26 (mise à jour du 27/11/2026)

Calcul écrit le 27/11/2026 sans voir le premier. Lectures : `controle/r26/entree/` (grille publiée du 26/11/2026, consignes), `methode.md`, `controle/r23/second_calcul_annonce.md` (définitions), copies de `sources/archives/` (2026-11-23, 2026-11-24, 2026-11-27). Aucun autre fichier du dépôt ouvert, listé ni cherché ; aucune recherche en ligne. Script : `second_calcul_r26.py` (lancer `python3 -I second_calcul_r26.py`) ; sorties : `second_calcul_r26.json`, `detail_r26.json` (avant et après de chaque ligne, variantes, paramètres), `verification_avant_r26.txt`.

Montants en Md€ de 2032, à trois décimales ; + améliore le solde.

## 1. Point de départ : la grille publiée est retrouvée

Pour les onze programmes de la grille, la somme ligne à ligne des montants retenus redonne le solde 2032, le solde avec fragiles et le solde strict publiés à l'arrondi près (au plus 0,005), les deux lettres « Ça tient », les sommes et la lettre « Il dit vrai » et le solde annoncé (Zemmour : 139,996, publié 140,0, en ajoutant le poste `annonce_globale` de -128). Détail dans `verification_avant_r26.txt`.

Les lignes dépendantes, recalculées avec les anciennes valeurs (50 600 €, 105 €, 1 502 €), retrouvent les montants publiés, sauf quatre lectures, qui ne changent aucun solde publié puisque les montants publiés sont pris comme entrées :

- Retailleau F3-1 : 400 000 x 50 600 € = 20,24 ; la grille retient 20,2 (écart de 4,8 au lieu de 4,76, arrondi au dixième).
- Zemmour L1 : 800 000 x 50 600 € = 40,48, au-dessus des 40 annoncés ; la règle écrite (un montant d'économie annoncé inférieur au repère cède la place au repère, écart nul ; précision v6.8, appliquée chez Roussel R10) aurait donné 40,48 ; la grille garde 40.
- Roussel R2 (dans R1) : 500 000 x 50 600 € = 25,3, sous les 27 annoncés ; la même règle aurait compté R2 au repère (R1 = -298,3) ; la grille garde -300 (« cohérent »).
- Zemmour Z-prisons : 100 000 x 365 x 105 € = 3,8325, publié 3,8 (arrondi au dixième, quand les autres lignes de prison sont au centième). Arrondis mineurs ailleurs : A-magistrats 0,1518 publié 0,15 ; T-SMIC de Mélenchon 15,014 publié 15,02 (somme des deux parts arrondies, 14,20 + 0,82).

## 2. Valeurs de référence vérifiées sur les copies

**D1, division de l'Insee refaite** (comptes nationaux annuels, base 2020) : rémunération des salariés des administrations publiques en 2024, cotisations employeur comprises (tableau 7.301, ligne D1, `T_7301_fr.xlsx`) = 363,038 Md€ ; emploi intérieur des administrations publiques en équivalent temps plein en 2024 (tableau 1.109, ligne S13, `T_1109_fr.xlsx`) = 6 189,8 milliers. 363,038 Md€ / 6 189,8 milliers = **58 651 € par équivalent temps plein, soit 58 700 € à la centaine** : D1 est retrouvée. Les mêmes tableaux portent aussi 2025 : 370,012 Md€ / 6 201,1 milliers = 59 669 €, soit 59 700 € (voir le cas sans règle n° 1). Contrôle de l'ancienne valeur : 18,2 Md€ / 360 000 = 50 556 €, soit 50 600 €, comme le dit la méthode.

**D2** : la réponse à la question écrite n° 13927 (copie `an_qe13927_reponse.pdf`) donne pour 2024 un coût moyen de 129,33 € par journée de détention, dont 95,48 € de personnel et 33,86 € d'exploitation. Fonctionnement = places x 365 x 129,33 €, sans autre bout.

**SMIC** (copie `service-public_A17008_smic.html`, décret n° 2026-1082 du 25/11/2026) : au 1er décembre 2026, 1 501,94 € net (contre 1 477,93 €) et 1 897,35 € brut (contre 1 867,02 €).

## 3. Lignes touchées : une phrase de jugement par ligne

### Tondelier
- T-postes : 350 000 x 58 700 € = 20,545, bout le moins favorable de la fourchette de la candidate (règle 7), 250 000 x 58 700 € = 14,675 à l'autre bout (règle 9, D1).
- T-classes : comptée 0 comme dans la grille publiée, l'autre bout passe à 27 626 x 58 700 € = 1,622 (règle 9).

### Philippe
- P-postes : 250 000 x 58 700 € = 14,675 (règle 9) ; l'autre bout de 12,1 (« fiche, échelle v5 »), qui ne vient pas des 50 600 €, est gardé tel quel faute de règle (cas n° 2).
- P-total : non crédité (règle 4) ; son bout favorable devient 150 - 37,5 - 13,7 - 14,675 = 84,125, les postes étant comptés à part.

### Retailleau
- F3-1 : 400 000 x 58 700 € = 23,48, sous les 25 annoncés : économie confrontée retenue au repère, écart 1,52 pour « Il dit vrai » (§ 2, règles 2 et 9).

### Lisnard
- L-procureurs : 2 225 x 58 700 € = 0,131 (règle 9).
- L-prisons : 20 000 x 365 x 129,33 € = 0,944, sans autre bout (règle 13, D2).
- L-succ (nouvelle) : suppression des droits de succession en ligne directe (page « Changer de logiciel fiscal », copie du 27/11/2026), mesure aux paramètres précis chiffrée par l'auteur (règle 5) au même repère que chez Zemmour (règle de fond 4) : 15,7 x 7,1 / 13,4 = 8,319.
- L-transm : le candidat écrit que la suppression des droits en ligne directe « règle » la transmission des entreprises familiales ; la ligne est lue comme comprise dans L-succ et comptée 0, notre incertitude profitant au candidat (règle 6), et gardée à l'autre bout à 7,9 (cas n° 11).
- L-CSGded (nouvelle) : CSG et CRDS entièrement déductibles de l'impôt sur le revenu, mesure précise sans chiffrage trouvé dans les copies archivées (le comparateur de la Fondation iFRAP du 24/11/2026 la cite sans montant) : « non trouvé », montant null, aucune estimation (règle de fond 2).

### Mélenchon
- D-ens : 10 000 x 58 700 € = 0,587, au-dessus des 0,5 annoncés : coût confronté, écart 0,087 (règles 2, 5 et 9).
- D-classes : (24 730 - 10 000) x 58 700 € = 0,865, et (27 626 - 10 000) x 58 700 € = 1,035 à l'autre bout (règle 9).
- D-cantine : les 3,6 du candidat portent sur la cantine ; confrontés au poste cantine de l'Institut Montaigne (2022, tableau de la page archivée : 3,86 pour le public, 4,65 avec le privé sous contrat), coût annoncé sous le repère : -3,86 retenu, écart 0,26 (0,26 à 1,05) ajouté à « Il dit vrai » (§ 3 ; cas n° 9).
- D-gratuite (nouvelle) : le programme vise la « gratuité réelle de l'éducation publique » (cantine, transport, périscolaire, manuels, fournitures), paramètres précis non chiffrés par le candidat hors cantine : chiffrés avec les postes de la même étude (fournitures 0,67, manuels 0,07, transport 0,33, périscolaire 2,24) = 3,31, et 4,02 avec le privé sous contrat à l'autre bout (règle 5 ; total avec la cantine 7,17, le chiffre de 7,2 publié par l'Institut).
- T-SMIC à 1 700 : même formule que la grille, hausse arrondie au centième, +13,19 % depuis 1 501,94 € au lieu de +13,18 % depuis 1 502 € : 15,5 x 13,19 / 14,39 + 3,7 x 3,19 / 14,39 = 15,028 (15,03 au centième, publié 15,02) ; autre bout inchangé (20,05, depuis 1 477,93 €) (cas n° 12).

### Attal
- A-postes : 100 000 x 58 700 € = 5,87, sous les 7 annoncés : économie confrontée retenue au repère, écart 1,13 (règles 2 et 9).
- A-magistrats : 3 000 x 58 700 € = 0,176 (règle 9).
- A-classes (nouvelle) : « moins de 20 élèves par classe en moyenne en primaire » (copie archivée), mêmes données de la DEPP et même méthode que pour les classes de 19 (règle de fond 4), un poste par classe nouvelle : 5 260 602 élèves demandent 263 031 classes pour une moyenne strictement inférieure à 20, soit 10 887 classes nouvelles x 58 700 € = 0,639, et 13 638 avec les élèves d'ULIS et d'UEEA (265 782 - 252 144), soit 0,801 à l'autre bout (règles 5, 9 et 10 ; cas n° 10).

### Glucksmann
- G-SMIC : même formule que la grille, 19,2 x 13,19 / 14,39 = 17,599 (17,60 au centième, publié 17,59) ; autre bout inchangé (cas n° 12).

### Roussel
- R1 : le total de 300 comprend R2 (500 000 postes, 27 annoncés) ; au repère, 500 000 x 58 700 € = 29,35, coût sous-estimé de 2,35 : R1 = -(300 + 2,35) = -302,35 (règles 5 et 9) ; R2 garde sa place dans « Il dit vrai » avec un écart de 2,35, mais le programme n'a toujours que deux lignes confrontées (« rien à vérifier »).

### Le Pen
- RN25-20 : 30 000 x 365 x 129,33 € = 1,416, sans autre bout ; le 1,0 annuel du RN reste la construction, autre objet, non confronté (règle 13).
- RN24-04 : la suppression des EPCI et des métropoles (1,25) est remplacée le 24/11/2026 (message sur X, dépêche AFP) par la liberté des maires d'adhérer ou de sortir, sans levier chiffré : ligne retirée du solde, du solde strict et du solde annoncé (une ligne remplacée par une annonce plus récente n'entre plus).
- LP-IS (nouvelle) : barème à cinq tranches, baisse de 3,2 pour les TPE et de 3,0 pour les PME (débat de l'U2P, deux sources : AFP reprise par BFM Business, Les Echos reprises par Quartz ; Upside reprend BFM) : coût du candidat compté en entier, -6,2 ; la tranche supérieure plus haute, sans taux ni seuil, est floue et non créditée, et « à enveloppe constante » n'a qu'une source (règles 2, 3 et 5, règle des deux sources ; cas n° 7).

### Zemmour
- L1 : 800 000 x 58 700 € = 46,96, au-dessus des 40 annoncés (« plus de 40 milliards », JDD du 15/11/2026) : économie annoncée inférieure au repère, le repère est retenu, écart nul, le chiffre du candidat à l'autre bout, comme Roussel R10 (§ 2, règle 6, précision v6.8 ; cas n° 3).
- Z-prisons : 100 000 x 365 x 129,33 € = 4,721, sans autre bout (règle 13) ; les 40 000 surveillants restent compris dans ce coût, qui inclut 95,48 € de personnel par jour.
- Z-chomage (nouvelle) : réforme aux leviers nommés (douze mois au plus, 75 % puis 50 %, trois mois de travail pour un mois, fin de l'indemnisation des ruptures conventionnelles), annoncée oralement le 26/11/2026 et rapportée par deux sources, 30 Md€ « selon les calculs de son équipe », aucun repère de tiers de ces paramètres : ligne précise créditée au chiffre du candidat (règle 2), non vérifiable, sortie du solde strict ; aucun obstacle juridique documenté (la copie du cabinet Kohen conclut qu'on ne peut affirmer ni la censure ni la validation), donc non fragile (cas n° 6).
- Z-total : le chiffre de 30 « s'inscrit dans l'objectif de baisse des dépenses » (Économie Matin) : le reste non rattaché des 280 Md€ devient 280 - 141,87 - 30 = 108,13, toujours non crédité (règle 4), et son annonce baisse d'autant.
- Z-succ : le candidat vise les droits « en ligne directe » (JDD, 15/11/2026, et « transmissions par voie directe », 26/11/2026) : 15,7 x 7,1 / 13,4 = 8,319 (DG Trésor, DT n° 2021/5, tableau 1 : 7,1 Md€ payés par les enfants sur 13,4) ; autre bout 13,419 en ajoutant toutes les donations (20,8 - 15,7 = 5,1), leur part en ligne directe n'étant pas trouvée ; les 8 Md€ du candidat n'ont qu'une source et n'entrent pas (règle des deux sources), la ligne reste un calcul de l'auteur non confronté (cas n° 4 et 5).
- Z-prod : inchangée, floue, 0 (règle 3) ; les 16 Md€ annoncés le 26/11/2026 n'ont qu'une source et n'entrent pas (cas n° 5).
- Retraites (fait 3) : 64 puis 65 ans à partir de 2032 et capitalisation progressive pour les personnes nées après 1980, une seule source, ni calendrier, ni paramètre, ni montant : aucune ligne (règles 3 et 5, règle des deux sources, règle 12 sans paramètre à appliquer).

## 4. Soldes et lettres, avant et après

| Programme | Solde 2032 avant | Solde 2032 après | Avec fragiles avant | Avec fragiles après | Strict avant | Strict après | « Ça tient » avant (sans / avec fragiles) | Après | « Il dit vrai » avant | « Il dit vrai » après (écarts / montants, taux) | Solde annoncé avant (n) | Après (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attal | -84,650 | -84,505 | -84,650 | -84,505 | -84,650 | -84,505 | D / D | D / D | D | D (42,130 / 62,000 ; 67,95 %) | 89,340 (8) | 89,340 (8) |
| Glucksmann | -75,290 | -75,299 | -55,290 | -55,299 | -75,290 | -75,299 | D / D | D / D | rien à vérifier | rien à vérifier (0,000 / 65,000 ; 2 lignes) | -46,000 (4) | -46,000 (4) |
| Le Pen | -68,790 | -76,506 | -49,970 | -57,686 | -101,090 | -107,556 | D / D | D / D | B | B (10,145 / 72,430 ; 14,01 %) | 112,720 (123) | 105,270 (123) |
| Lisnard | -210,083 | -215,994 | -207,383 | -213,294 | -210,083 | -215,994 | D / D | D / D | C | C (5,300 / 20,200 ; 26,24 %) | 40,000 (5) | 40,000 (5) |
| Mélenchon | -167,980 | -171,759 | -152,980 | -156,759 | -167,980 | -171,759 | D / D | D / D | C | C (44,977 / 117,000 ; 38,44 %) | 49,700 (29) | 49,700 (29) |
| Philippe | -30,492 | -28,467 | -30,492 | -28,467 | -30,492 | -28,467 | D / D | D / D | rien à vérifier | rien à vérifier (aucune ligne) | 144,250 (7) | 144,250 (7) |
| Retailleau | 47,656 | 50,936 | 51,256 | 54,536 | -19,644 | -16,364 | B / B | B / B | B | B (11,514 / 64,200 ; 17,93 %) | 141,440 (40) | 141,440 (40) |
| Roussel | -271,990 | -274,340 | -277,590 | -279,940 | -271,990 | -274,340 | D / D | D / D | rien à vérifier | rien à vérifier (2,350 / 29,000 ; 2 lignes) | -68,000 (3) | -68,000 (3) |
| Tondelier | -35,494 | -38,329 | -15,494 | -18,329 | -35,494 | -38,329 | D / D | D / D | rien à vérifier | rien à vérifier (aucune ligne) | trop peu (2) | trop peu (2) |
| Villepin | -7,900 | -7,900 | -7,900 | -7,900 | -7,900 | -7,900 | D / D | D / D | rien à vérifier | rien à vérifier (aucune ligne) | 9,330 (8) | 9,330 (8) |
| Zemmour | -61,567 | -18,147 | -41,067 | 2,353 | -71,167 | -57,747 | D / D | D / C | C | C (20,333 / 77,700 ; 26,17 %) | 139,996 (27) | 139,996 (28) |

Hors grille : Ruffin (candidature retirée), Cazeneuve (liste à part), Polony et Riner (aucun programme chiffré).

Ce qui bouge, par cause :
- Zemmour (+43,420) : chômage +30,000 ; L1 au repère +6,960 ; successions en ligne directe +7,381 ; prisons -0,921. La lettre avec fragiles passe de D à C ; la lettre sans fragiles reste D.
- Le Pen (-7,716) : impôt sur les sociétés -6,200 ; EPCI retirés -1,250 ; prisons -0,266. Solde annoncé : -1,250 (RN24-04 sort, n - 1) et -6,200 (LP-IS entre, n + 1).
- Lisnard (-5,911) : successions -8,319 ; transmission comprise +2,600 ; prisons -0,174 ; procureurs -0,018.
- Mélenchon (-3,779) : gratuité hors cantine -3,310 ; cantine au repère -0,260 ; classes -0,120 ; enseignants -0,081 ; SMIC -0,008. « Il dit vrai » : une ligne confrontée de plus (D-cantine).
- Retailleau (+3,280), Philippe (+2,025), Attal (+0,145) : postes en moins valorisés à 58 700 € ; chez Attal, moins les classes (-0,639) et les magistrats (-0,026). « Il dit vrai » : écart de F3-1 ramené de 4,8 à 1,52, d'A-postes de 1,94 à 1,13.
- Tondelier (-2,835), Roussel (-2,350) : postes créés valorisés à 58 700 €.
- Glucksmann (-0,009) : SMIC.

## 5. Variantes publiées qui dépendent du coût par poste, recalculées

| Programme | Variante | Solde | Avec fragiles |
|---|---|---|---|
| Tondelier | Postes au programme de juillet seulement (30 200 x 58 700 € = 1,773) | -19,557 (D) | 0,443 (C) |
| Tondelier | Classes de 19 et de 12 comptées en plus (1,622) | -39,951 (D) | -19,951 (D) |
| Philippe | Postes à l'échelle de la fiche (12,1) | -31,042 (D) | -31,042 (D) |
| Philippe | Totaux non détaillés crédités (A3 50, P-total 84,125) | 105,658 (A) | 105,658 (A) |
| Le Pen | 200 000 postes ajoutés (200 000 x 58 700 € = 11,74) | -64,766 (D) | -45,946 (D) |
| Zemmour | Total de 280 Md€ crédité en entier (Z-total 108,13) | 89,983 (A) | 110,483 (A) |

Autres lignes ou textes qui citent un coût par poste ou une détention, signalés sans calcul : Tondelier T-AESH (sa justification renvoie au « coût par poste de la grille (Cour des comptes) », mais le montant de 4,0 n'est pas un produit par 50 600 € : inchangé) ; Mélenchon D-hopital (« au moins 10 000 soignants » dans une enveloppe du candidat de 3 Md€ : inchangée) ; Villepin, remarque R13 (1 000 fonctionnaires pour 75 brigades, « 0,05 s'ils s'ajoutent » : 0,059 à 58 700 €, non compté) ; Villepin, remarque R13 (15 000 places pour primo-délinquants, nature non dite : non comptées ; 0,708 si c'étaient des places de prison) ; Le Pen RN24-03 et RN25-49 (baisses d'effectifs chiffrées par le RN sans nombre de postes : inchangées).

## 6. Cas où aucune règle écrite ne tranche (options, sans trancher)

1. **Année du coût par poste.** La règle 9 fixe 2024 (58 700 €). Les deux tableaux archivés portent aussi 2025 (59 669 €, soit 59 700 €), et la règle 14 retient, entre deux valeurs officielles d'un même indicateur à niveau de source égal, la plus récente ; mais 7.301 a été mis à jour le 28/08/2026 (compte semi-définitif avancé des administrations publiques) et 1.109 date du 01/07/2026, donc les deux millésimes 2025 n'ont peut-être pas le même statut. Options : 58 700 € (2024, appliqué, conforme à D1) ; 59 700 € (2025), soit +1,7 % sur chaque montant par poste.
2. **Autre bout de Philippe P-postes.** 12,1 (« fiche, échelle v5 », environ 48 400 € par poste) ne vient pas des 50 600 € que D1 remplace. Options : garder 12,1 (appliqué) ; pas d'autre bout (14,675), puisque le coût par poste est le même pour tous et que D1 n'en donne pas ; autre bout recalculé autrement.
3. **Zemmour L1 au repère.** La règle écrite (le montant annoncé plus prudent que le repère cède la place au repère) donne 46,96 ; la grille publiée avait gardé les 40 du candidat quand le repère valait 40,48. Options : 46,96, chiffre du candidat à l'autre bout (appliqué) ; 40, la pratique de la grille publiée pour cette ligne.
4. **Périmètre des successions de Zemmour.** Options : successions en ligne directe seules, 8,319 (appliqué, JDD du 15/11/2026, même mesure que Lisnard) ; transmissions en ligne directe donations comprises, de 8,319 plus une part de 5,1 non trouvée, 13,419 au plus (appliqué à l'autre bout) ; tous les droits de succession, 15,7 (« nous supprimerons les droits de succession », Toulon, 21/11/2026), par analogie avec la règle 7 (deux lectures, la moins favorable) ; 20,8 avec toutes les donations.
5. **Chiffres à une seule source.** La règle des deux sources pour les annonces orales (C13, appliquée dans la grille publiée chez Lisnard A3, Mélenchon R-gafam, Glucksmann G-62) n'est pas écrite dans `methode.md`. Options pour chaque chiffre : ne pas l'entrer (appliqué) ; l'entrer. En l'entrant : Zemmour successions, 8 confrontés à 8,319 (écart 0,319, autre bout 5,419), ligne ajoutée à « Il dit vrai » et au solde annoncé (avec l'annonce globale de -128 ramenée à -120 pour ne pas compter deux fois) ; Zemmour impôts de production, coût du candidat compté en entier (règle 5), Z-prod à -16 au solde et à l'annonce (annonce globale ramenée à -112) ; Le Pen « à enveloppe constante » : voir le cas n° 7 ; Zemmour retraites : rien à entrer, faute de montant.
6. **Zemmour, chômage.** Options : créditer 30 au chiffre du candidat, ligne précise non vérifiable, sortie du solde strict (appliqué, règle 2) ; ne pas créditer, comme une ligne au mécanisme douteux (limite 6), puisqu'un des paramètres va dans l'autre sens (allocation de départ à 75 % du salaire, quand le minimum est aujourd'hui de 57 % du salaire de référence selon la copie Kohen) et que les hypothèses ne sont pas publiées. Second point : 30 compris dans les 280 Md€ (appliqué, Z-total à 108,13, solde annoncé inchangé) ou en plus (Z-total à 138,13, solde annoncé +30).
7. **Le Pen, impôt sur les sociétés.** Options : coût de 6,2 compté en entier, financement non crédité (appliqué, règles 2, 3 et 5) ; « à enveloppe constante » retenu malgré sa source unique, comme l'autofinancement de Retailleau R-seuil0 : 0 au bout favorable et 0 au solde annoncé. Lié : la suppression de la surtaxe d'impôt sur les sociétés des grands groupes, annoncée le même jour « en échange » (BFM, Upside), n'est pas dans la liste des faits ; elle vaudrait 0 en 2032 en droit actuel (contribution temporaire, même lecture que la CVAE chez Retailleau et Le Pen), 5 Md€ à l'autre bout (rendement 2027 selon la commission des finances du Sénat, cité par Upside) ; non ajoutée.
8. **Le Pen RN24-03** (ajustement des effectifs « à la suite de la rationalisation des compétences des collectivités », 3,75) : options : garder la ligne (appliqué, ligne distincte du dossier) ; la réduire si elle dépendait de la suppression des EPCI (aucun montant pour le faire).
9. **Mélenchon, gratuité.** Options : (a) les 3,6 du candidat portent sur la cantine, confrontés au poste cantine (écart 0,26), les autres postes chiffrés à part, 3,31 (appliqué) ; (b) les 3,6 confrontés à toute la mesure, 7,17 (écart 3,57) : même solde, autre « Il dit vrai ». Autre bout : 8,67 avec le privé sous contrat (appliqué, Institut Montaigne 2022) ou 11,8 pour le seul public (Institut Montaigne 2024, sur le programme du Nouveau Front populaire, copie archivée, méthode des dépenses par élève). À noter : la page de 2022 dit 6,9 dans son texte et 7,17 dans son tableau ; le candidat de 2022 chiffrait la mesure à 7,9.
10. **Attal, classes.** Options : coût statique sur les élèves de la rentrée 2025, un poste par classe nouvelle, 0,639 (appliqué, règle 10 et consignes) ; 0, si l'on retient que la baisse du nombre d'élèves, que le candidat donne comme financement (« les moyens libérés par la baisse démographique »), suffit sans poste nouveau ; 0 encore, si les 100 000 postes en moins (A-postes) sont un solde net qui comprend ces enseignants (lecture de Tondelier T-classes, comptée 0) plutôt qu'un chiffre hors école (lecture de Mélenchon D-classes, comptée en plus).
11. **Lisnard, transmission d'entreprise.** Options : L-transm comprise dans L-succ, comptée 0, gardée à l'autre bout (appliqué, règle 6) ; les deux lignes comptées (-2,6 de plus), la transmission d'entreprise couvrant aussi les donations et les héritiers hors ligne directe. Sur la même page, « donations massivement libéralisées » et « impôt proportionnel à taux bas » en ligne indirecte, sans paramètre : non chiffrés.
12. **Arrondi du SMIC.** La formule de la grille arrondit la hausse au centième : 13,18 % devient 13,19 %, et les montants passent de 15,02 à 15,03 (Mélenchon) et de 17,59 à 17,60 (Glucksmann). Sans arrondir la hausse, ils restent à 15,02 et 17,59 (15,024 et 17,595) : l'arrondi change donc les deux montants d'un centième. Options : 15,028 et 17,599 (appliqué, formule de la grille) ; 15,024 et 17,595. L'autre bout part toujours de 1 477,93 € (juin 2026) : gardé (règle 14 pourrait le faire partir de 1 501,94 €). Tondelier T-SMIC part de 1 897 € brut : avec 1 897,35 €, la hausse reste +5,4 % au dixième, montant inchangé (5,82).

## 7. Points relevés hors des faits listés (non appliqués)

- Retailleau F8-3 (frontaliers, 0,6) : la copie du cabinet Kohen (27/11/2026) documente un obstacle européen (règlement (CE) n° 883/2004, article 62, paragraphe 3 : le salaire de l'État de la dernière activité est pris en compte) au calcul de l'allocation des frontaliers sur un salaire de référence français ; par le § 1 et le § 3, la ligne serait classée « à risque », donc fragile. Non appliqué.
- Lisnard, même page : quotient familial « intégralement déplafonné », IFI et droits de mutation remplacés par une fiscalité foncière : non traités ici.

## 8. Limites

- Les montants des candidats, les repères et les autres bouts des lignes non touchées sont ceux de la grille publiée ; ils n'ont pas été recontrôlés.
- Le nombre d'annonces chiffrées est celui de la grille publiée, corrigé des seules lignes qui entrent ou sortent ici : la règle ligne à ligne de la conversation de production n'a pas été lue.
- Deux sources ont été lues sans copie par la veille (Europe 1, Les Echos) : je n'ai lu que leur description dans `INDEX.md` et les copies qui les reprennent.
- Lignes dont le montant est null (« non trouvé », dont L-CSGded) : comptées zéro dans les sommes, comme dans la grille publiée.
