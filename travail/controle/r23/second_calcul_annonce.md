# Second calcul de contrôle : « ce que le programme annonce » et décomposition de l'écart (R23)

Calcul écrit le 24/11/2026 sans voir le premier. Seule lecture : `controle/r23/grille_sans_annonce.json` (grille des onze programmes). Aucune recherche en ligne, aucun autre fichier du dépôt ouvert.

## Règle appliquée (décision du 23/11/2026)

- Annonce d'une ligne (a) : le chiffre que le candidat retient dans son propre total, à défaut le milieu de sa fourchette. En 2032 : montant annuel tel quel, recette ou dépense ponctuelle à zéro, enveloppe pluriannuelle divisée par sa durée (cinq ans pour le quinquennat ou à défaut de durée dite).
- Entrent : les totaux d'économies sans mesures (lus comme une économie sur une année en fin de quinquennat), les mesures fragiles. N'entrent pas : les lignes sans montant du candidat (montant_candidat null), un plan d'un tiers, une ligne remplacée par une annonce plus récente, une ligne comprise dans un total déjà compté.
- Signe : + pour une économie ou une recette, - pour un coût. Dossier du RN : montant 2031 au signe de la nature (« Positif » +, « Négatif » -), tel quel.
- Moins de trois annonces chiffrées : pas de total (« trop peu d'annonces chiffrées »).
- n compte les lignes qui entrent dans le total, y compris celles qui y comptent zéro (ponctuelles, neutres annoncées comme telles).
- Écart = annoncé - vérifié, avec v = retenu (0 si la ligne est fragile). Postes, ligne par ligne : (1) économies et recettes non détaillées ou non créditées (catégories floue, non rattaché, mécanisme non crédité, retour mécanique, croissance, autofinancement) ; (2) mesures juridiquement fragiles (a - 0) ; (3) chiffres corrigés par un repère (lignes confrontées, et lignes dont le retenu remplace le chiffre du candidat par un repère) ; (4) mesures que le candidat ne chiffre pas (a nul, donc -v) ; (5) autres lectures de l'auteur (le reste).

## Résultats (Md€ en 2032, + améliore le solde)

| Programme | Annoncé | n | Vérifié | Écart | (1) non détaillé | (2) fragiles | (3) repère | (4) non chiffré | (5) autres |
|---|---|---|---|---|---|---|---|---|---|
| Villepin | 9,33 | 10 | -7,90 | 17,23 | 0,00 | 0,00 | 0,00 | 17,23 | 0,00 |
| Glucksmann | -46,00 | 5 | -75,29 | 29,29 | 0,00 | 0,00 | 0,00 | 29,29 | 0,00 |
| Roussel | -68,00 | 3 | -271,99 | 203,99 | 230,00 | 0,00 | -4,01 | -22,00 | 0,00 |
| Philippe | 144,25 | 7 | -29,81 | 174,06 | 170,00 | 0,00 | 14,35 | -8,29 | -2,00 |
| Attal | 89,34 | 6 | -84,65 | 173,99 | 138,00 | 0,00 | 42,94 | -6,95 | 0,00 |
| Lisnard | 40,00 | 6 | -210,08 | 250,08 | 192,00 | 8,00 | 0,00 | 10,08 | 40,00 |
| Retailleau | 141,44 | 42 | 47,66 | 93,78 | 65,10 | 4,50 | 9,65 | 5,53 | 9,00 |
| Zemmour | 268,00 | 26 | -61,57 | 329,56 | 152,83 | 27,50 | 20,33 | 128,90 | 0,00 |
| Mélenchon | 49,70 | 29 | -167,98 | 217,68 | 68,50 | 15,00 | 44,64 | 89,54 | 0,00 |
| Le Pen (RN) | 112,72 | 127 | -68,79 | 181,51 | 144,90 | 24,32 | -2,39 | 0,00 | 14,68 |
| Tondelier | trop peu d'annonces chiffrées | 2 | -35,49 | non calculé | | | | | |

Contrôle : pour chaque programme chiffré, la somme des cinq postes égale l'écart (différence nulle à 10^-6 près). Le solde vérifié recalculé ligne à ligne (retenu des lignes non fragiles) retrouve `solde_2032` de la grille pour les onze programmes, aux arrondis près (au plus 0,007).

Hors périmètre : Ruffin (candidature retirée le 21/11/2026), Cazeneuve (liste à part), Polony et Riner (aucun programme chiffré) n'ont pas de composantes dans la grille.

## Jugements (une phrase chacun)

### Villepin

- V-niches : Chaîne du candidat (« paliers de l'ordre de 35 Md€ par an, par tiers ») : paliers cumulés sur cinq ans, 175 en 2032, un tiers au déficit = 58,33 ; c'est l'arithmétique des paramètres du candidat, qui ne donne pas de solde ; lecture d'un seul palier : 11,67.
- V-decarb : « 4,5 Md€ de plus chaque année » : lu cumulé (22,5 en cinquième année), même lecture que les paliers de niches, pour ne pas lire en cumul une recette et en niveau une dépense du même programme ; lecture en niveau : -4,5.
- V-bascule : Transfert de 200 Md€ de cotisations vers la CSG : le candidat annonce un transfert entre prélèvements, pas un effet sur le solde : 0 (annonce chiffrée comptée à zéro).
- V-fonds : Fonds France, 100 Md€ : regroupement d'actifs, le candidat ne l'annonce pas comme une dépense budgétaire : 0.
- V-fonc : Enveloppe de 10 Md€ sans durée : cinq ans par défaut (règle), -2 par an.
- V-IA : Dotation initiale : ponctuelle, 0 en 2032.

### Glucksmann

- G-invest : 200 Md€ « sur le quinquennat » : 200 / 5 = 40 par an.
- G-cepic : Contribution d'une seule année : ponctuelle, 0 ; ligne fragile, poste 2 à 0.
- G-succ : Recette de 15 Md€ reversée en salaire net selon le candidat : effet annoncé nul sur le solde, 0.
- G-secu : 1 Md€ d'investissement « dès juin 2027 » : ponctuel, 0.
- G-ens : 6 Md€ avancés par la journaliste et confirmés par le candidat : chiffre du candidat.

### Philippe

- A4 : Fonds d'adaptation de 2 Md€ : durée non dite, lu comme annuel (Fonds Barnier et Fonds vert sont des crédits annuels), donc -2.
- A5 : Fourchette « 2,5 à 3 » : milieu 2,75 ; le chiffre retenu (5,1) est celui de l'Institut Montaigne : écart rangé en poste 3 (corrigé par un repère) bien que la ligne ne soit pas classée « confrontée ».
- A1 : Chiffre du candidat 30 ; ligne confrontée selon son traitement (écart 0 à 9,3, puis repère Montaigne) : poste 3.
- A2 : Coût de 50 ; les 4,3 retirés (CVAE nulle en 2032 en droit actuel) vont en poste 3, comme la même correction chez Retailleau (F14-CVAE) et Le Pen (RN24-11), classées « confrontée ».
- P-total : Total « près de 150 » : la moitié « dépenses sociales » comprend les retraites (A1, 30, comptées à part ; l'autre bout du traitement les retire aussi) : 150 - 30 = 120 pour la part non rattachée, pour ne pas compter deux fois ; lu comme une économie annuelle en fin de quinquennat.

### Attal

- A-total : Total de 150 moins les postes (7) et le chômage (5) comptés à part = 138 (montant_candidat) ; avec l'autre total annoncé (120), ce serait 108.
- A-frein : « Frein d'urgence » de 20 Md€ : compris dans les 150 selon son traitement ; le compter s'ajouterait au total : exclu.
- A-orga : « Plus de 7 milliards » d'organisation de l'État : lu comme compris dans les 150 (traitement) : exclu ; s'il ne l'était pas, +7 à l'annonce et au poste 1.
- A-brut : Deux chiffres du candidat (40, puis « autour de 50 » en novembre 2026) : 50, le plus récent (montant_candidat) ; écart au repère de 91 en poste 3.
- A-ia : 100 Md€ « d'ici dix ans » : enveloppe divisée par sa durée, 10 par an.

### Lisnard

- A1 : Total de 200 moins la ligne A6 (8) comptée à part = 192 (montant_candidat).
- A7 : Économie de 0,7 « réaffectée intégralement » selon le candidat : effet annoncé nul, 0.
- A5 : 40 Md€ « au désendettement ou à la modernisation » : le candidat donne deux affectations ; retenu celle de la FAQ, qui boucle son total (200 - 120 - 40 = 40 au désendettement), donc 0 ; la grille retient la dépense (-40) : écart +40 en poste 5 ; en lecture dépense (a = -40), le total annoncé passerait de 40 à 0 et le poste 5 à 0.

### Retailleau

- F4 : Le montant_candidat (32) est le total du bloc « Périmètre de l'État » : 24,1 + 4,9 (« autres », ligne F4-autres) + 3 (volet État de l'immigration, déjà dans F9) = 32 ; pour ne pas compter deux fois, 24,1.
- F6-1 : « 12 ou 9 » : 12 est le chiffre du livret, qui porte le total du candidat ; 9 retenu dans la grille (le moins favorable) : écart 3 en poste 5 ; au milieu (10,5), l'écart serait 1,5.
- F9 : Hébergement OQTF ramené de 0,5 à 0,19 par la propre source du candidat : correction par un repère, poste 3.
- F6-4 : Cotisation de 1 % : le candidat la compte comme une économie (nature « économie ») : +6 ; neutre pour la grille (règle 12, b) : poste 5.
- R-seuil0 : Seuil « zéro cotisation » dit autofinancé : l'annonce nette du candidat est 0 ; la grille compte 4,3 de coût statique : +4,3 en poste 1 (autofinancement non crédité).
- R-CEE : Fin des CEE « dite autofinancée », « coût budgétaire nul » : annonce nette 0.
- R-hors : Coûts chiffrés par le candidat hors de ses totaux (IA 9,8 sur cinq ans ramenée à 1,96 par an, 0,2, 2,4) : ce sont des annonces chiffrées, comptées.
- F8-arr : Ajustement d'arrondi : le candidat retient 14 pour des lignes qui font 14,1 : -0,1, comme dans son total.
- F14-CVAE : Coût annoncé 4,3, nul en 2032 en droit actuel : poste 3 (ligne confrontée).

### Zemmour

- Z-carb : 12 (Sarah Knafo, rangé du côté du candidat par décision du 23/11/2026) : -12 ; ligne fragile, poste 2.
- Z-total : 280 - 141,87 de mesures détaillées = 138,13 non rattachés (montant_candidat).

### Mélenchon

- M-ajust : « Ajustement » de 25 Md€ sans mesure : total non détaillé, lu comme une économie annuelle en fin de quinquennat.

### Le Pen (RN)

- RN25-48 : Remplacée par le projet de retraite du 17/11/2026 (traitement) : exclue.
- RN26-18 : Remplacée par le projet de retraite du 17/11/2026 (traitement) : exclue.
- RN26-24 : Mesures du PLF 2027 du gouvernement « acceptées par le RN » : reprises dans le dossier du RN et dans sa somme, donc pas un plan d'un tiers hors programme ; total sans détail, poste 1.
- RN24-50 : Montant 2031 du RN : 0 (3,9 en 2027 seulement), pris tel quel ; la grille garde 3,9 en 2032 (choix C5) : +3,9 en poste 5.
- RN25-10 : Montant 2031 : 0, pris tel quel ; la grille garde -0,2 : poste 5.
- RN25-23 : Ventes de HLM classées ponctuelles par la grille, mais le RN donne une série annuelle croissante et 0,83 en 2031 : pris tel quel (règle du dossier du RN) ; la grille compte 0 (recette patrimoniale) : poste 5.
- RN25-20 : Le 1,0 annuel du RN (construction) pris tel quel ; la grille compte le fonctionnement (1,15), autre objet non confronté : poste 5.
- LP-capi : 12 Md€ par an réaffectés vers la capitalisation, nature « coût » : -12 au signe de la nature ; les économies qui « gageraient » les politiques du logement n'ont pas de montant propre et n'entrent pas ; lecture alternative (réaffectation neutre selon le candidat) : annonce 0, +12 en poste 1.

### Tondelier

- M2 : Loi intégrale, 3 Md€ sans périodicité dite : lu comme annuel, comme la grille.
- M4 : Plan climat du contre-budget des députés : document d'un tiers, pas le programme : exclu.
- M3 : Pas de montant du candidat (null) : n'entre pas.

### Jugements de portée générale

- Glucksmann : n = 5 parce que les lignes ponctuelles (G-cepic, G-secu) et la recette reversée (G-succ) comptent comme annonces chiffrées à zéro ; si l'on ne compte que les annonces non nulles, n = 2 et le programme passe sous le seuil (« trop peu d'annonces chiffrées »). Point à arbitrer.
- Tondelier : deux lignes seulement ont un montant de la candidate (M1, M2) ; M4 est un plan des députés, M3 n'a pas de montant ; les 250 000 à 350 000 postes sont donnés en nombre et non en euros : pas de total.
- Zemmour : la règle ligne à ligne donne 268,00, parce que les baisses d'impôts (CSG, successions, IFI) n'ont pas de montant du candidat et n'entrent pas, alors que les économies qui les financent entrent ; le candidat dit lui-même « 140 pour financer les baisses d'impôts, 140 pour combler le déficit ». Variante, si l'on entrait ces 140 de baisses comme un coût annoncé (moins les 12 du carburant déjà comptés, soit -128) : annoncé 140,00, écart 201,57 ; le poste 4 ne garderait que la prison (3,8), et les 128 annoncés face aux 125,1 vérifiés pour la CSG, les successions et l'IFI laisseraient -2,9 en poste 5.
- Le Pen : les lignes neutres du dossier (RN24-07, RN24-08, RN25-15, RN25-33) entrent au signe de leur nature, tel quel, comme le demande la règle du dossier du RN ; la grille les compte zéro : écarts en poste 5 (+3,2, +3,4, -1,2, +4,2). RN24-46 (0 en 2031) entre à zéro. RN25-08 (-0,87 dans une ligne « Positif ») reste négatif.
- CVAE : la même correction (CVAE nulle en 2032 en droit actuel) va en poste 3 chez Philippe (A2, -4,3), Retailleau (F14-CVAE, -4,3) et Le Pen (RN24-11, -3,7), pour qu'une même mesure tombe dans le même poste, alors que seule la ligne de Philippe n'est pas classée « confrontée ».
- Mélenchon D-prest : classée « confrontée » dans la grille, donc poste 3 (+32), alors que l'écart vient d'une lecture littérale (10 % des pensions) plus que d'un repère de la même mesure ; si on la range en poste 5, le poste 3 tombe à 12,64 et le poste 5 monte à 32.
- Retailleau R-RF (revenu familial « à budget constant ») : montant_candidat null, donc hors annonce et poste 4 (+1,6), bien qu'en substance ce soit un autofinancement annoncé (il irait en poste 1 si on l'entrait à zéro).
- Philippe P-postes et Tondelier T-postes : nombre de postes sans montant en euros du candidat, donc mesures non chiffrées (poste 4).

## Détail par programme (lignes qui entrent, et lignes non chiffrées qui pèsent sur l'écart)

### Villepin

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| V-niches | paliers de l'ordre de 35 Md€ par an, par tiers | 58,330 | 58,330 | 0,000 |  |
| V-ISF | null | non chiffrée | 4,500 | -4,500 | 4 |
| V-decarb | 4,5 | -22,500 | -22,500 | 0,000 |  |
| V-violences | 3 | -3,000 | -3,000 | 0,000 |  |
| V-capi | 15 | -15,000 | -15,000 | 0,000 |  |
| V-rech | 5 | -5,000 | -5,000 | 0,000 |  |
| V-agri | 1,5 | -1,500 | -1,500 | 0,000 |  |
| V-scol | null | non chiffrée | -3,300 | 3,300 | 4 |
| V-prod | null | non chiffrée | -9,100 | 9,100 | 4 |
| V-APD | null | non chiffrée | -5,700 | 5,700 | 4 |
| V-bascule | 200 | 0,000 | 0,000 | 0,000 |  |
| V-fonds | 100 | 0,000 | 0,000 | 0,000 |  |
| V-fonc | 10 | -2,000 | -2,000 | 0,000 |  |
| V-IA | 1 | 0,000 | 0,000 | 0,000 |  |
| V-prev | null | non chiffrée | -3,200 | 3,200 | 4 |
| V-heberg | null | non chiffrée | -0,240 | 0,240 | 4 |
| V-epide | null | non chiffrée | -0,190 | 0,190 | 4 |

### Glucksmann

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| G-invest | 200 | -40,000 | -40,000 | 0,000 |  |
| G-cepic | 50 | 0,000 | 0,000 | 0,000 |  |
| G-succ | 15 | 0,000 | 0,000 | 0,000 |  |
| G-secu | 1 | 0,000 | 0,000 | 0,000 |  |
| G-SMIC | null | non chiffrée | -17,590 | 17,590 | 4 |
| G-62 | null | non chiffrée | -8,200 | 8,200 | 4 |
| G-ens | 6 | -6,000 | -6,000 | 0,000 |  |
| G-service | null | non chiffrée | -3,500 | 3,500 | 4 |

### Roussel

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| R1 | 300 | -300,000 | -300,000 | 0,000 |  |
| R4 | 230 | 230,000 | 0,000 | 230,000 | 1 |
| R10 | 2 | 2,000 | 6,010 | -4,010 | 3 |
| R-isf | null | non chiffrée | 13,000 | -13,000 | 4 |
| R-pfu | null | non chiffrée | 9,000 | -9,000 | 4 |

### Philippe

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| A1 | 30 | 30,000 | 13,700 | 16,300 | 3 |
| P-postes | null | non chiffrée | 12,650 | -12,650 | 4 |
| A2 | 50 | -50,000 | -45,700 | -4,300 | 3 |
| A3 | 50 | 50,000 | 0,000 | 50,000 | 1 |
| A4 | 2 | -2,000 | 0,000 | -2,000 | 5 |
| A5 | 2,5 à 3 | -2,750 | -5,100 | 2,350 | 3 |
| A6 | 1 | -1,000 | -1,000 | 0,000 |  |
| P-total | 150 | 120,000 | 0,000 | 120,000 | 1 |
| P-PER | null | non chiffrée | -0,375 | 0,375 | 4 |
| P-carence | null | non chiffrée | 0,289 | -0,289 | 4 |
| P-reserve | null | non chiffrée | -0,771 | 0,771 | 4 |
| P-service | null | non chiffrée | -3,500 | 3,500 | 4 |

### Attal

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| A-postes | 7 | 7,000 | 5,060 | 1,940 | 3 |
| A-chomage | 5 | 5,000 | 5,000 | 0,000 |  |
| A-total | 138 | 138,000 | 0,000 | 138,000 | 1 |
| A-frein | 20 | exclue | 0,000 | 0,000 |  |
| A-brut | 50 | -50,000 | -91,000 | 41,000 | 3 |
| A-ia | 100 | -10,000 | -10,000 | 0,000 |  |
| A-gel | null | non chiffrée | 7,100 | -7,100 | 4 |
| A-orga | 7 | exclue | 0,000 | 0,000 |  |
| A-magistrats | null | non chiffrée | -0,150 | 0,150 | 4 |
| A-naissance | 0,66 | -0,660 | -0,660 | 0,000 |  |

### Lisnard

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| A6 | 8 | 8,000 | 0,000 | 8,000 | 2 |
| A1 | 192 | 192,000 | 0,000 | 192,000 | 1 |
| A7 | 0,7 | 0,000 | 0,000 | 0,000 |  |
| A3 | 120 | -120,000 | -120,000 | 0,000 |  |
| A4 | 40 | -40,000 | -40,000 | 0,000 |  |
| A5 | 40 | 0,000 | -40,000 | 40,000 | 5 |
| L-transm | null | non chiffrée | -2,600 | 2,600 | 4 |
| L-IS | null | non chiffrée | -6,600 | 6,600 | 4 |
| L-prisons | null | non chiffrée | -0,770 | 0,770 | 4 |
| L-procureurs | null | non chiffrée | -0,113 | 0,113 | 4 |

### Retailleau

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| F3-1 | 25 | 25,000 | 20,200 | 4,800 | 3 |
| F3-3a | 4 | 4,000 | 3,000 | 1,000 | 3 |
| F7 | 4 | 4,000 | 2,000 | 2,000 | 3 |
| F10-2 | 1,6 | 1,600 | 0,640 | 0,960 | 3 |
| F8-1 | 4,5 | 4,500 | 4,500 | 0,000 |  |
| F8-3 | 0,6 | 0,600 | 0,600 | 0,000 |  |
| F6-5 | 4,3 | 4,300 | 2,060 | 2,240 | 3 |
| F8-4 | 4 | 4,000 | 0,000 | 4,000 | 1 |
| F14-C3S | 5,3 | -5,300 | -5,300 | 0,000 |  |
| F14-CVAE | 4,3 | -4,300 | 0,000 | -4,300 | 3 |
| F3-2 | 5 | 5,000 | 0,000 | 5,000 | 1 |
| F3-3b | 3,5 | 3,500 | 3,500 | 0,000 |  |
| F3-4 | 11,5 | 11,500 | 0,000 | 11,500 | 1 |
| F3-5 | 4 | 4,000 | 4,000 | 0,000 |  |
| F3-6 | 3 | 3,000 | 0,356 | 2,644 | 3 |
| F4 | 32 | 24,100 | 24,100 | 0,000 |  |
| F4-autres | 4,9 | 4,900 | 0,000 | 4,900 | 1 |
| F5-1 | 2,7 | 2,700 | 2,700 | 0,000 |  |
| F5-2 | 1,6 | 1,600 | 0,000 | 1,600 | 1 |
| F5-3 | 0,7 | 0,700 | 0,000 | 0,700 | 1 |
| F5-4 | 3 | 3,000 | 3,000 | 0,000 |  |
| F6-1 | 12 ou 9 | 12,000 | 9,000 | 3,000 | 5 |
| F6-6 | 3 | 3,000 | 3,000 | 0,000 |  |
| F6-7 | 2 | 2,000 | 0,000 | 2,000 | 1 |
| F8-2 | 10 | 10,000 | 10,000 | 0,000 |  |
| F8-1b | 7,5 | 7,500 | 7,500 | 0,000 |  |
| F8-1c | 1,5 | 1,500 | 1,500 | 0,000 |  |
| F8-5 | 2 | 2,000 | 2,000 | 0,000 |  |
| F9 | 5,5 | 5,500 | 5,190 | 0,310 | 3 |
| F10-1 | 2,4 | 2,400 | 0,000 | 2,400 | 1 |
| F11 | 4 | 4,000 | 0,000 | 4,000 | 1 |
| F12 | 10 | 10,000 | 0,000 | 10,000 | 1 |
| F8-arr | -0,1 | -0,100 | -0,100 | 0,000 |  |
| F6-2 | 7,5 | 7,500 | 0,000 | 7,500 | 1 |
| F6-3 | 7,2 | 7,200 | 0,000 | 7,200 | 1 |
| F6-4 | 6 | 6,000 | 0,000 | 6,000 | 5 |
| F9-sejour | 3,6 | 3,600 | 0,000 | 3,600 | 2 |
| F9-asile | 0,9 | 0,900 | 0,000 | 0,900 | 2 |
| R-rendus | 41,4 | -41,400 | -41,400 | 0,000 |  |
| R-seuil0 | 10 | 0,000 | -4,300 | 4,300 | 1 |
| R-CEE | 4 | 0,000 | 0,000 | 0,000 |  |
| R-RF | null | non chiffrée | -1,600 | 1,600 | 4 |
| R-hors | 4,56 | -4,560 | -4,560 | 0,000 |  |
| R-9000 | null | non chiffrée | -2,470 | 2,470 | 4 |
| R-profs | null | non chiffrée | -1,460 | 1,460 | 4 |

### Zemmour

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| L1 | 40 | 40,000 | 40,000 | 0,000 |  |
| L7 | 8 | 8,000 | 0,650 | 7,350 | 3 |
| L8 | 6 | 6,000 | 4,400 | 1,600 | 3 |
| L9 | 3,4 | 3,400 | 3,400 | 0,000 |  |
| L14 | 14 | 14,000 | 3,170 | 10,830 | 3 |
| L16 | 4 | 4,000 | 0,000 | 4,000 | 1 |
| L17 | 1,3 | 1,300 | 1,300 | 0,000 |  |
| L21 | 4 | 4,000 | 3,820 | 0,180 | 3 |
| L3 | 17,5 | 17,500 | 0,000 | 17,500 | 2 |
| L4 | 4,8 | 4,800 | 4,800 | 0,000 |  |
| L6 | 8 | 8,000 | 0,000 | 8,000 | 2 |
| L15 | 14 | 14,000 | 0,000 | 14,000 | 2 |
| L2 | 5 | 5,000 | 0,000 | 5,000 | 1 |
| L5 | 2,5 | 2,500 | 0,000 | 2,500 | 1 |
| L10 | 4 | 4,000 | 4,000 | 0,000 |  |
| L11 | 1 | 1,000 | 0,627 | 0,373 | 3 |
| L12 | 1 | 1,000 | 0,000 | 1,000 | 1 |
| L13 | 0,066 | 0,066 | 0,066 | 0,000 |  |
| L18 | 0,7 | 0,700 | 0,000 | 0,700 | 1 |
| L19 | 0,7 | 0,700 | 0,700 | 0,000 |  |
| L20 | 0,1 | 0,100 | 0,100 | 0,000 |  |
| L22 | 1,5 | 1,500 | 0,000 | 1,500 | 1 |
| L23 | 0,2 | 0,200 | 0,200 | 0,000 |  |
| L24 | 0,1 | 0,100 | 0,100 | 0,000 |  |
| Z-CSG | null | non chiffrée | -107,100 | 107,100 | 4 |
| Z-succ | null | non chiffrée | -15,700 | 15,700 | 4 |
| Z-carb | 12 | -12,000 | 0,000 | -12,000 | 2 |
| Z-IFI | null | non chiffrée | -2,300 | 2,300 | 4 |
| Z-prisons | null | non chiffrée | -3,800 | 3,800 | 4 |
| Z-total | 138,13 | 138,130 | 0,000 | 138,130 | 1 |

### Mélenchon

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| R-isf | 10 | 10,000 | 10,000 | 0,000 |  |
| R-flat | 9 | 9,000 | 9,000 | 0,000 |  |
| R-zucman | 15 | 15,000 | 0,000 | 15,000 | 2 |
| R-succ | 20 | 20,000 | 19,000 | 1,000 | 3 |
| R-ttf | 5 | 5,000 | 3,000 | 2,000 | 3 |
| D-indice | 17 | -17,000 | -20,000 | 3,000 | 3 |
| D-autonomie | 9,5 | -9,500 | -12,300 | 2,800 | 3 |
| D-retraites | 9 | -9,000 | -9,000 | 0,000 |  |
| D-ens | 0,5 | -0,500 | -0,506 | 0,006 | 3 |
| D-univ | 3,5 | -3,500 | -3,500 | 0,000 |  |
| R-niches | 22 | 22,000 | 0,000 | 22,000 | 1 |
| R-gafam | 3,9 | 3,900 | 3,530 | 0,370 | 3 |
| R-cvae | 3 | 3,000 | 0,000 | 3,000 | 1 |
| R-is | 3 | 3,000 | 0,000 | 3,000 | 1 |
| R-multi | 5 | 5,000 | 0,000 | 5,000 | 1 |
| R-superprofits | 5 | 5,000 | 0,000 | 5,000 | 1 |
| R-rachats | 2,5 | 2,500 | 0,000 | 2,500 | 1 |
| R-crypto | 1 | 1,000 | 0,000 | 1,000 | 1 |
| R-fraude | 2 | 2,000 | 0,000 | 2,000 | 1 |
| D-prest | 8 | -8,000 | -40,000 | 32,000 | 3 |
| D-cantine | 3,6 | -3,600 | -3,600 | 0,000 |  |
| D-chomage | 3 | -3,000 | -6,460 | 3,460 | 3 |
| D-urgence | 3 | -3,000 | -3,000 | 0,000 |  |
| D-hopital | 3 | -3,000 | -3,000 | 0,000 |  |
| D-vss | 2,6 | -2,600 | -2,600 | 0,000 |  |
| D-enfants | 2 | -2,000 | -2,000 | 0,000 |  |
| D-indexation | 7 | -7,000 | -7,000 | 0,000 |  |
| D-climat | 10 | -10,000 | -10,000 | 0,000 |  |
| T-SMIC à 1 700 | null | non chiffrée | -15,020 | 15,020 | 4 |
| T-Retraite à 6 | null | non chiffrée | -40,800 | 40,800 | 4 |
| T-« 100 % Sécu | null | non chiffrée | -18,800 | 18,800 | 4 |
| M-ajust | 25 | 25,000 | 0,000 | 25,000 | 1 |
| M-renov | null | non chiffrée | -21,030 | 21,030 | 4 |
| M-exo2smic | null | non chiffrée | 8,000 | -8,000 | 4 |
| M-carence | null | non chiffrée | -1,149 | 1,149 | 4 |
| D-classes | null | non chiffrée | -0,745 | 0,745 | 4 |

### Le Pen (RN)

| Ligne | Montant du candidat | a (annonce) | v (vérifié) | Écart | Poste |
|---|---|---|---|---|---|
| RN24-01 | 1,3 | 1,300 | 1,300 | 0,000 |  |
| RN24-02 | 0,4 | 0,400 | 0,000 | 0,400 | 1 |
| RN24-03 | 3,75 | 3,750 | 3,750 | 0,000 |  |
| RN24-04 | 1,25 | 1,250 | 1,250 | 0,000 |  |
| RN24-05 | 2,1 | 2,100 | 0,000 | 2,100 | 1 |
| RN24-06 | 3 | 3,000 | 0,000 | 3,000 | 1 |
| RN24-07 | 3,2 | 3,200 | 0,000 | 3,200 | 5 |
| RN24-08 | 3,4 | 3,400 | 0,000 | 3,400 | 5 |
| RN24-09 | 1,75 | -1,750 | -1,750 | 0,000 |  |
| RN24-10 | 8,1 | -8,100 | -8,100 | 0,000 |  |
| RN24-11 | 3,7 | -3,700 | 0,000 | -3,700 | 3 |
| RN24-12 | 5,3 | -5,300 | -5,300 | 0,000 |  |
| RN24-13 | 9,34 | 9,340 | 0,000 | 9,340 | 1 |
| RN24-14 | 4,59 | 4,590 | 0,000 | 4,590 | 1 |
| RN24-15 | 3,7 | 3,700 | 0,000 | 3,700 | 1 |
| RN24-16 | 0,1 | -0,100 | -0,100 | 0,000 |  |
| RN24-17 | 5,8 | 5,800 | 0,000 | 5,800 | 1 |
| RN24-18 | 18 | 18,000 | 0,000 | 18,000 | 1 |
| RN24-19 | 1,2 | 1,200 | 0,000 | 1,200 | 1 |
| RN24-20 | 7,5 | 7,500 | 0,000 | 7,500 | 1 |
| RN24-21 | 12,2 | 12,200 | 0,000 | 12,200 | 2 |
| RN24-22 | 1,3 | 1,300 | 0,700 | 0,600 | 3 |
| RN24-23 | 1,7 | 1,700 | 0,000 | 1,700 | 1 |
| RN24-24 | 1 | 1,000 | 1,000 | 0,000 |  |
| RN24-25 | 5,9 | 5,900 | 0,000 | 5,900 | 2 |
| RN24-26 | 0,9 | 0,900 | 0,900 | 0,000 |  |
| RN24-27 | 1,1 | 1,100 | 0,000 | 1,100 | 1 |
| RN24-28 | 2 | 2,000 | 0,000 | 2,000 | 1 |
| RN24-29 | 1 | 1,000 | 1,000 | 0,000 |  |
| RN24-30 | 1,92 | 1,920 | 0,000 | 1,920 | 2 |
| RN24-31 | 1,5 | -1,500 | -1,500 | 0,000 |  |
| RN24-32 | 0,15 | 0,150 | 0,000 | 0,150 | 1 |
| RN24-33 | 3,04 | 3,040 | 0,000 | 3,040 | 1 |
| RN24-34 | 0,1 | 0,100 | 0,000 | 0,100 | 1 |
| RN24-35 | 0,3 | 0,300 | 0,000 | 0,300 | 1 |
| RN24-36 | 0,2 | 0,200 | 0,000 | 0,200 | 1 |
| RN24-37 | 0,1 | 0,100 | 0,000 | 0,100 | 1 |
| RN24-38 | 0,2 | 0,200 | 0,200 | 0,000 |  |
| RN24-39 | 0,1 | 0,100 | 0,000 | 0,100 | 1 |
| RN24-40 | 0,3 | 0,300 | 0,300 | 0,000 |  |
| RN24-41 | 0,15 | 0,150 | 0,150 | 0,000 |  |
| RN24-42 | 0,8 | 0,800 | 0,000 | 0,800 | 1 |
| RN24-43 | 5 | 5,000 | 4,500 | 0,500 | 3 |
| RN24-44 | 0,52 | 0,520 | 0,520 | 0,000 |  |
| RN24-45 | 0,34 | 0,340 | 0,000 | 0,340 | 1 |
| RN24-46 | 0 | 0,000 | 0,000 | 0,000 |  |
| RN24-47 | 0,1 | -0,100 | -0,100 | 0,000 |  |
| RN24-48 | 3,5 | -3,500 | -3,500 | 0,000 |  |
| RN24-49 | 12,2 | -12,200 | 0,000 | -12,200 | 2 |
| RN24-50 | 0 | 0,000 | -3,900 | 3,900 | 5 |
| RN25-01 | 1 | -1,000 | -1,000 | 0,000 |  |
| RN25-02 | 2 | -2,000 | -2,000 | 0,000 |  |
| RN25-03 | 1,2 | -1,200 | -1,200 | 0,000 |  |
| RN25-04 | 0,5 | -0,500 | -0,500 | 0,000 |  |
| RN25-05 | 0,6 | -0,600 | -0,600 | 0,000 |  |
| RN25-06 | 3,9 | -3,900 | -3,900 | 0,000 |  |
| RN25-07 | 2,9 | 2,900 | 0,000 | 2,900 | 1 |
| RN25-08 | -0,87 | -0,870 | -0,870 | 0,000 |  |
| RN25-09 | 0,33 | 0,330 | 0,000 | 0,330 | 1 |
| RN25-10 | 0 | 0,000 | -0,200 | 0,200 | 5 |
| RN25-11 | 1,8 | -1,800 | -1,800 | 0,000 |  |
| RN25-12 | 0,42 | -0,420 | -0,420 | 0,000 |  |
| RN25-13 | 0,19 | -0,190 | -0,170 | -0,020 | 3 |
| RN25-14 | 2,1 | -2,100 | -2,100 | 0,000 |  |
| RN25-15 | 1,2 | -1,200 | 0,000 | -1,200 | 5 |
| RN25-16 | 9 | -9,000 | -9,000 | 0,000 |  |
| RN25-17 | 3 | -3,000 | -3,000 | 0,000 |  |
| RN25-18 | 0,7 | -0,700 | -0,930 | 0,230 | 3 |
| RN25-19 | 5,3 | -5,300 | -5,300 | 0,000 |  |
| RN25-20 | 1 | -1,000 | -1,150 | 0,150 | 5 |
| RN25-21 | 0,9 | 0,900 | 0,900 | 0,000 |  |
| RN25-22 | 4,4 | 4,400 | 0,000 | 4,400 | 1 |
| RN25-23 | 0,83 | 0,830 | 0,000 | 0,830 | 5 |
| RN25-24 | 15 | -15,000 | -15,000 | 0,000 |  |
| RN25-25 | 2,1 | 2,100 | 2,100 | 0,000 |  |
| RN25-26 | 3,7 | 3,700 | 0,000 | 3,700 | 1 |
| RN25-27 | 3,5 | 3,500 | 3,500 | 0,000 |  |
| RN25-28 | 0,18 | 0,180 | 0,180 | 0,000 |  |
| RN25-29 | 0,65 | 0,650 | 0,650 | 0,000 |  |
| RN25-30 | 1,6 | 1,600 | 1,600 | 0,000 |  |
| RN25-31 | 1 | 1,000 | 1,000 | 0,000 |  |
| RN25-32 | 0,81 | 0,810 | 0,810 | 0,000 |  |
| RN25-33 | 4,2 | 4,200 | 0,000 | 4,200 | 5 |
| RN25-34 | 5,1 | 5,100 | 0,000 | 5,100 | 1 |
| RN25-35 | 3,2 | 3,200 | 3,200 | 0,000 |  |
| RN25-36 | 0,27 | 0,270 | 0,270 | 0,000 |  |
| RN25-37 | 10,1 | 10,100 | 0,000 | 10,100 | 1 |
| RN25-38 | 0,54 | 0,540 | 0,540 | 0,000 |  |
| RN25-39 | 8 | 8,000 | 0,000 | 8,000 | 1 |
| RN25-40 | 2 | 2,000 | 0,000 | 2,000 | 1 |
| RN25-41 | 1,26 | 1,260 | 0,000 | 1,260 | 1 |
| RN25-42 | 0,1 | 0,100 | 0,100 | 0,000 |  |
| RN25-43 | 0,2 | -0,200 | -0,200 | 0,000 |  |
| RN25-44 | 3,5 | -3,500 | -3,500 | 0,000 |  |
| RN25-45 | 0,95 | -0,950 | -0,950 | 0,000 |  |
| RN25-46 | 2 | -2,000 | -2,000 | 0,000 |  |
| RN25-47 | 1,4 | -1,400 | -1,400 | 0,000 |  |
| RN25-48 | 9,5 | exclue | 0,000 | 0,000 |  |
| RN25-49 | 0,8 | 0,800 | 0,800 | 0,000 |  |
| RN25-50 | 1,4 | 1,400 | 1,400 | 0,000 |  |
| RN25-51 | 2 | 2,000 | 0,000 | 2,000 | 1 |
| RN26-01 | 3 | 3,000 | 0,000 | 3,000 | 1 |
| RN26-02 | 0,42 | 0,420 | 0,000 | 0,420 | 1 |
| RN26-03 | 8,25 | 8,250 | 0,000 | 8,250 | 1 |
| RN26-04 | 9,51 | 9,510 | 0,000 | 9,510 | 1 |
| RN26-05 | 0,41 | 0,410 | 0,410 | 0,000 |  |
| RN26-06 | 0,01 | 0,010 | 0,010 | 0,000 |  |
| RN26-07 | 1,72 | 1,720 | 0,000 | 1,720 | 1 |
| RN26-08 | 0,22 | 0,220 | 0,220 | 0,000 |  |
| RN26-09 | 1,96 | 1,960 | 0,000 | 1,960 | 1 |
| RN26-10 | 0,89 | 0,890 | 0,000 | 0,890 | 1 |
| RN26-11 | 0,5 | 0,500 | 0,000 | 0,500 | 1 |
| RN26-12 | 0,39 | 0,390 | 0,390 | 0,000 |  |
| RN26-13 | 0,25 | 0,250 | 0,250 | 0,000 |  |
| RN26-14 | 3 | 3,000 | 0,000 | 3,000 | 1 |
| RN26-15 | 0,2 | 0,200 | 0,000 | 0,200 | 1 |
| RN26-16 | 3 | 3,000 | 0,000 | 3,000 | 1 |
| RN26-17 | 0,85 | 0,850 | 0,850 | 0,000 |  |
| RN26-18 | 15 | exclue | 0,000 | 0,000 |  |
| RN26-19 | 0,5 | 0,500 | 0,000 | 0,500 | 1 |
| RN26-20 | 1,18 | 1,180 | 0,000 | 1,180 | 2 |
| RN26-21 | 13,12 | 13,120 | 0,000 | 13,120 | 2 |
| RN26-22 | 3 | 3,000 | 0,000 | 3,000 | 1 |
| RN26-23 | 2,2 | 2,200 | 0,000 | 2,200 | 2 |
| RN26-24 | 3,6 | 3,600 | 0,000 | 3,600 | 1 |
| LP-62 | 18,6 | -18,600 | -18,600 | 0,000 |  |
| LP-decote | 2,7 | 2,700 | 2,700 | 0,000 |  |
| LP-160 | 5,8 | 5,800 | 5,800 | 0,000 |  |
| LP-capi | 12 | -12,000 | -12,000 | 0,000 |  |

### Tondelier

Trop peu d'annonces chiffrées (n = 2) : pas de total, pas de décomposition. Lignes chiffrées par la candidate : M1 -7,00, M2 -3,00.

## Limites

- Les montants des candidats sont ceux de la grille (montant_candidat) ; ils n'ont pas été recontrôlés aux sources.
- Les jugements ci-dessus changent l'annonce de certains programmes sans changer le solde vérifié ; les plus lourds sont Lisnard A5 (40), Philippe P-total (30), Zemmour (variante de 128) et Retailleau F6-1 (3).
- Un fichier `/tmp/sc/calc.py`, qui n'est pas de ce calcul, était présent dans le dossier temporaire au début du travail : il n'a pas été ouvert.
