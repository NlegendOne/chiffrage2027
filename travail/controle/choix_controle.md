# Calcul de contrôle : choix d'interprétation

Contrôle fait le 15/11/2026, sans avoir lu le premier calcul (dossier synthese non ouvert), à partir des seules fiches `sources/<candidat>/fiche.json`. J'ai lu les scripts `build_fiche.py` et les notes de lecture pour comprendre les champs. Toute l'arithmétique est dans `controle.py` et le résultat dans `grille_controle.json`. Les notes sur 100 de la méthode v6 ne servent pas.

## 1. Conventions

- Montants en Md€ par an en 2032. Signe positif : le déficit baisse. Signe négatif : il se creuse.
- Le chemin vaut 72,5 Md€ (de 5,4 % du PIB en 2026 à 3 % en 2032). Lettres « Ça tient » : A si le solde atteint 72,5 ; B s'il atteint 36,25 ; C s'il est positif ou nul ; D s'il est négatif.
- Calcul statique : on additionne l'effet des mesures. Ni dérive à politique inchangée, ni apport de la croissance.
- Chaque composante porte trois valeurs : la valeur retenue (règles ci-dessous), un bout favorable et un bout défavorable au candidat. La lettre se lit sur la valeur retenue. Les bouts sont affichés.
- « Il dit vrai » : taux = somme des écarts retenus / somme des montants confrontés. A sous 10 % ; B de 10 à 25 % (25 compris) ; C au-delà de 25 et jusqu'à 50 % ; D au-delà de 50 %. Moins de 3 lignes confrontées : « rien à vérifier ».

## 2. Choix d'interprétation

Pour chaque choix : ce que je retiens, pourquoi (une phrase), et si l'autre choix change une lettre.

**C1. Écart retenu pour les lignes confrontées : l'écart minimum, sur les deux axes.**
Pourquoi : la fourchette d'écart vient du désaccord entre sources, c'est notre incertitude, et la méthode dit qu'elle profite au candidat. Le texte des verdicts de la v6 allait dans le même sens : un chiffre situé dans la fourchette des repères est « cohérent ».
Effet d'un autre choix :
- « Il dit vrai », avec l'écart au milieu : Ruffin passe de A à B (24,8 %), Le Pen de A à B (22,7 %), Mélenchon de B à C (34,0 %).
- « Il dit vrai », avec l'écart maximum : Ruffin passe à C (48,9 %), Le Pen à C (36,5 %), Retailleau de B à C (27,1 %).
- « Ça tient » : la lettre avec fragiles de Ruffin passe de C à D, avec l'écart au milieu comme avec le maximum.
Limite : le haut des repères est parfois le chiffre d'un promoteur de la mesure, par exemple G. Zucman pour la taxe Zucman.

**C2. Économies ou recettes « non vérifiables » : créditées seulement si la mesure a des paramètres précis.**
Si la mesure est précise mais sans repère public, je crédite le montant du candidat, parce que l'incertitude est la nôtre. Si la ligne n'a ni levier, ni liste, ni paramètre (taux, seuil, périmètre), je ne la crédite pas, parce que c'est l'imprécision du candidat, qui ne le protège pas. C'est la règle de la méthode pour les mesures sans chiffrage (précises : chiffrées ; floues : non chiffrées), appliquée aux deux côtés du solde.
Les lignes sur la fraude sans instrument chiffrable sont classées floues.
Lignes floues non créditées :
- Ruffin : rationalisation des aides hors gel des allègements (5).
- Philippe : 50 Md€ d'aides aux entreprises (50).
- Retailleau, 42,1 au total : opérateurs (5), base zéro (11,5), « autres » du périmètre (4,9), contrôles par l'IA (1,6), fraude aux aides (0,7), fraude retraites (2), fraude aux prestations (2,4), gestion de la Sécurité sociale (4), collectivités (10).
- Villepin : fiscalité carbone (9), fraude (2,5).
- Zemmour : IA (5), fraude (2,5), autres structures (1), visas (0,7), associations (1,5).
- Le Pen : État (20,7), retraites (17,5), reste des collectivités (7,15), agences (3,4).
- Mélenchon, 47,4 au total : niches sans liste (22), sept taxes aux paramètres non publiés (23,4), fraude (2).
Effet d'un autre choix (créditer aussi les lignes floues) : Ruffin passe de D à C, Philippe de D à B, Retailleau de B à A. Chez Le Pen, la lettre avec fragiles passe de D à C.

**C3. Total d'économies annoncé mais non détaillé (« non rattaché ») : non crédité.**
Pourquoi : c'est le cas type d'imprécision du candidat, et un total sans mesures ne se vérifie pas.
Concerne : Lisnard (192 sur 200), Attal (138 sur 150), Le Pen (49,7 à 54,7 sur 140), le reste des 65 Md€ de Villepin (2,2) et l'« ajustement » de 25 Md€ de Mélenchon.
Effet d'un autre choix :
- Attal passe de D à A (93,1).
- Le Pen : la lettre avec fragiles passe de D à C.
- Lisnard reste D (-10,3), et ne passe à C (23,9) que si l'on retient aussi la lecture « 40 Md€ à la dette » (C6).
- Le Pen passe à C, et à B avec fragiles, si l'on crédite à la fois les floues et le non-rattaché.

**C4. Coût annoncé mais non détaillé : compté en entier.**
Pourquoi : l'imprécision ne protège pas le candidat, et un coût promis pèse sur le solde même sans ventilation.
Concerne : Roussel (300), Le Pen (10 de baisses d'impôts et 15 de droits nouveaux), Attal (droit au brut, 40, chiffre du parti).
Aucune lettre ne change.

**C5. Fourchette donnée par le candidat : le milieu, sauf s'il retient un chiffre dans son total.**
C'est la règle de la méthode pour « Il dit vrai », appliquée aussi à « Ça tient » pour que les deux axes partent du même chiffre.
Exemples : Retailleau chômage 4,5 et 7,5 ; Philippe enseignants 2,75 ; Ruffin logement des jeunes 2,0 ; Zemmour 17,5, 2,5 et 1,5.
Aucune lettre ne change.

**C6. Deux chiffres différents du candidat pour la même mesure : le moins favorable.**
Pourquoi : l'imprécision du candidat ne le protège pas. L'autre chiffre est mis au bout favorable.
Cas :
- Villepin, niches : 12 Md€ au déficit selon la clé des tiers, 43,3 selon les « deux tiers de 65 ».
- Retailleau : âge de départ 9 ou 12 ; bonus du 3e enfant 3 ou 1,5 ; hébergement OQTF 0,19 ou 0,5.
- Lisnard : 40 Md€ à la dette ou à la « modernisation de l'État », retenus en dépense.
- Zemmour, carburants : un tiers de l'accise ou 40 centimes. Je retiens 40 centimes, la promesse la plus récente.
Effet d'un autre choix : Villepin passe de C à B (47,2). Les autres lettres ne bougent pas.

**C7. Un seul chiffre, mais une formulation ambiguë : le chiffre du candidat, la lecture littérale au bout défavorable.**
Pourquoi : quand un document du candidat confirme son chiffre, la lecture la plus large n'est pas la sienne.
Cas :
- Mélenchon, pensions et prestations +10 % : 8 retenus, 40 en lecture littérale.
- Philippe, enseignants : 2,75 retenus, 11,1 en lecture haute.
- Villepin, bascule des cotisations vers la CSG : neutre, ou 30 Md€ non couverts si « un peu plus d'un point » vaut un point.
- Le Pen : mesures jeunes comprises dans les enveloppes de 30 et 15, ou ajoutées (6,8).
Aucune lettre ne change.

**C8. Horizon 2032 : la valeur de fin de mandat si elle existe, sinon la dernière valeur publiée, sans extrapolation.**
Pourquoi : extrapoler serait estimer à la place du candidat, ce que la règle « non trouvé » interdit.
Cas :
- Ruffin : moyenne annuelle du mandat pour les dépenses nouvelles, et santé à 9 Md€ (2030).
- Mélenchon : budget 2027 pris pour 2032.
- Le Pen : lignes datées 2027.
- Philippe : les 30 Md€ « en année pleine » sont retenus, alors que la réforme monte en charge « en moins de dix ans ». Le repère daté 2032 (20,7) est au bout défavorable.
Effet d'un autre choix :
- Une montée en charge linéaire des dépenses de Ruffin ajouterait 7,0 Md€ de coût. Ruffin resterait D (-11,5), et C avec fragiles (7,0).
- Philippe au repère 2032 resterait D.

**C9. Montant pluriannuel : divisé par sa durée.**
Pourquoi : c'est l'hypothèse neutre quand le calendrier n'est pas publié.
Cas : Glucksmann 200 sur cinq ans, soit 40 par an ; Retailleau IA 9,8 sur cinq ans, soit 1,96 ; Ruffin logement 8 à 12 sur cinq ans ; Attal IA 100 sur dix ans, soit 10.
Aucune lettre ne change.

**C10. Recette ponctuelle : nulle en 2032.**
Pourquoi : le solde de 2032 est un flux, et une recette de 2027 ne le réduit pas.
Cas : la contribution exceptionnelle de 50 Md€ de Glucksmann, la taxe pétrolière 2026-2027 de Tondelier, les surprofits du raffinage de Ruffin.
Effet d'un autre choix : étaler les 50 Md€ sur cinq ans laisse Glucksmann en D (-23,6 avec fragiles).

**C11. Croissance et effets de comportement : jamais crédités.**
Pourquoi : la méthode exclut tout gain au-delà du consensus, et les auto-financements invoqués sont des effets de comportement.
Cas :
- Villepin : environ 60 Md€ attendus de la croissance, que la grille statique ne compte pas.
- Roussel : 230 Md€ attendus du plein emploi.
- Philippe : « un quart » de l'effort par la croissance.
- Retailleau : seuil « zéro cotisation » compté à son coût statique de 4,3 ; retour de TVA sur les 9 000 € par logement et gain du statut du bailleur non crédités.
Effet d'un autre choix : aucune lettre ne change. Roussel resterait D même en créditant ses 230 Md€ (-68).

**C12. Mesures juridiquement fragiles.**
Je retiens comme fragiles les lignes « à risque » des fiches. J'y ajoute la taxe Zucman (Ruffin, Mélenchon, Glucksmann) et la contribution exceptionnelle de Glucksmann : le plan de Ruffin écrit lui-même que la taxe présente « des risques importants » (décision 2012-662 DC), et la règle d'une même grille interdit de la traiter autrement chez les autres.
Les fragiles sont hors de la lettre et comptés au montant vérifié dans la lettre avec fragiles. Un coût juridiquement fragile, comme la TVA à 5,5 % sur les carburants de Le Pen, reste compté : une promesse fragile ne coûte pas moins.
Effet d'un autre choix :
- Ruffin, avec la taxe Zucman non fragile comme dans sa fiche : passe de D à C (14,0).
- Retailleau : deux lignes « à risque » relèvent de la comptabilité nationale plutôt que du droit (réserves 7,5 ; cotisation de 1 % versée sur des comptes individuels 6). Si on les retire aussi de la lettre avec fragiles, celle-ci passe de A à B (69,3).

**C13. Chiffrages de l'auteur : l'hypothèse sourcée la plus favorable, l'autre bout affiché, et le même coût unitaire pour tous.**
Je prends 50 600 € par poste (Cour des comptes 2026) pour tous les candidats. Cela donne 250 000 postes à 12,65 chez Philippe, contre 12,1 dans sa fiche, et 200 000 postes à 10,12 chez Le Pen, que sa fiche ne chiffrait pas.
Autres chiffrages :
- Zemmour, 40 centimes sur 47,5 Md de litres : 19,0. Le volume vient de l'Ufip, cité dans la fiche Ruffin.
- Retailleau, 9 000 € pour 270 000 logements : 2,4.
- Lisnard, IS à 20 % : 0 retenu, 6,6 au bout défavorable.
- Zemmour, CSG des actifs : 108,1 retenus. Les 87,5 attribués au livre par la presse, non vérifiés, sont au bout favorable.
Effet d'un autre choix : aucune lettre ne change, ni avec les chiffrages à l'autre bout, ni sans les postes de Le Pen, ni avec la CSG à 87,5.

**C14. Une vérification peut aussi corriger en faveur du candidat.**
La CVAE est déjà supprimée en 2030 en droit actuel. Le coût de 4,3 annoncé par Retailleau compte donc pour 0 en 2032.
Effet d'un autre choix : Retailleau reste B (53,3).

**C15. Doubles comptes retirés.**
- Retailleau : le volet État de l'immigration (3) figurait à la fois en fiche 4 et en fiche 9 (le livret fait 200 pour un total de 197). Ajustement d'arrondi du chômage : -0,1.
- Le Pen : les effectifs des collectivités (0,8) sont inclus dans les 200 000 postes.
Aucune lettre ne change.

**C16. Liste à part : seulement quand le signe du solde ne peut pas être établi avec les fiches.**
Cela vaut quand il n'y a ni total du candidat ni cible, et que des mesures précises non chiffrées pèsent des deux côtés.
- Tondelier : CSG, PFU et cotisations côté recettes ; SMIC, garantie d'autonomie, AAH, salaires publics côté dépenses.
- Cazeneuve : aucun montant budgétaire.
Cas limites placés sur la grille :
- Lisnard : 96 % des économies ne sont pas détaillées, mais il publie un total et ses usages.
- Glucksmann : programme partiel, mais les mesures non chiffrées sont presque toutes des coûts, donc le signe est sûr.
- Roussel : programme de 2022 non confirmé ; même avec sa propre croissance, son solde reste négatif.
Effet d'un autre choix : une lettre D disparaîtrait de la grille si l'un de ces trois passait sur la liste à part.

**C17. « Il dit vrai » : règles de lecture.**
Seuil de 3 lignes confrontées, quel que soit le montant. Le Pen est notée sur 3 petites lignes (6,2 Md€ en tout), à 9,0 %, tout près de la limite de 10 %.
Les lignes où le candidat se trompe contre lui-même comptent au dénominateur avec un écart nul : C3S et CVAE de Retailleau, enseignement supérieur de Mélenchon.
Deux taux sont proches de 25 % : Mélenchon 24,7 % (B) et Zemmour 25,8 % (C).
Effet d'un autre choix : confronter la ligne « 5 ans de séjour » de Retailleau au repère de la fiche Lisnard laisse sa lettre à B (16,6 %).

**C18. Mesures précises non chiffrées faute de donnée dans les fiches.**
Le contrôle est fait sans web. Ces mesures comptent pour 0, ce qui flatte le solde quand ce sont des coûts.
- Philippe : IR des jeunes parents, 3 000 € de réduction, 500 € au premier emploi, heures supplémentaires.
- Retailleau : épargne retraite, intérêts d'emprunt, salaires des professeurs.
- Attal : année blanche, une économie précise.
- Mélenchon : fin des exonérations au-dessus de 2 SMIC.
- Glucksmann : leasing, pompes à chaleur.
- Zemmour : fonctionnement des places de prison.
Le cas le plus exposé est Villepin : la suppression des impôts de production (repère de 23,8 Md€) ou une bascule CSG non neutre le ferait passer de C à D.

## 3. Résultats du contrôle

| Candidat | Solde 2032 retenu (Md€) | Fourchette | Ça tient | Avec fragiles | Il dit vrai (écart min) | Écart au milieu | Écart max |
|---|---|---|---|---|---|---|---|
| Ruffin | -4,5 | -37,4 à 8,9 | D | C (14,0) | 0,7 % A | 24,8 % B | 48,9 % C |
| Tondelier | liste à part | | | | rien à vérifier | | |
| Philippe | -11,1 | -35,8 à 39,15 | D | D | rien à vérifier (1 ligne) | | |
| Retailleau | 57,6 | 45,1 à 108,8 | B | A (82,8) | 16,1 % B | 21,6 % B | 27,1 % C |
| Lisnard | -202,3 | -210,0 à 23,9 | D | D | rien à vérifier (2 lignes) | | |
| Villepin | 15,9 | -44,6 à 60,9 | C | C | rien à vérifier (1 ligne) | | |
| Cazeneuve | liste à part | | | | rien à vérifier | | |
| Roussel | -298,0 | -298,0 | D | D | rien à vérifier (1 ligne) | | |
| Zemmour | -79,1 | -90,5 à -39,3 | D | D (-34,8) | 25,8 % C | 29,8 % C | 33,7 % C |
| Le Pen | -76,7 | -88,7 à 14,9 | D | D (-38,7) | 9,0 % A | 22,7 % B | 36,5 % C |
| Mélenchon | -148,2 | -194,3 à -75,8 | D | D (-133,2) | 24,7 % B | 34,0 % C | 43,3 % C |
| Glucksmann | -53,6 | -56,9 à -53,6 | D | D (-33,6) | rien à vérifier (1 ligne) | | |
| Attal | -44,9 | -46,3 à 93,1 | D | D | rien à vérifier (2 lignes) | | |

La fourchette est celle sans fragiles. Ses bouts combinent tous les choix favorables ou tous les choix défavorables à la fois.

## 4. Limites

- Je n'ai utilisé que les fiches, avec deux emprunts entre fiches (coût par poste, volume de carburant). Je n'ai fait aucune recherche nouvelle.
- La frontière entre ligne précise et ligne floue (C2) est un jugement, ligne par ligne. Il est écrit dans le champ `traitement` de chaque composante.
- Les statuts qui touchent au périmètre (Roussel 2022, Villepin non confirmé, Zemmour par le plan Knafo) sont signalés mais ne changent pas le calcul.
