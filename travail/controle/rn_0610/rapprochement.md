# Dossier du RN du 6/10/2026, diapositives 23 à 26 : rapprochement des deux relevés (23/11/2026)

- Relevé A : conversation de production (`releve_A.json`). Relevé B : sous-agent qui n'a lu que le PDF (`releve_B.json`, contrôles dans `controles_B.md`). Les deux lectures sont visuelles (images à 300 ppp).
- **125 mesures de part et d'autre (50, 51 et 24 par diapositive), 625 cellules : aucun écart** de montant, de libellé ni de type d'effet.
- Contrôle externe commun : les sommes par type d'effet retrouvent les cinq sous-totaux imprimés par le RN (baisse des dépenses 166,3 ; hausse des impôts 18,0 ; gains fiscaux 58,7 ; baisse des recettes 49,1 ; hausse des dépenses 53,7, en 2031), pour les cinq années.

## Incohérences internes au document (relevées par les deux lecteurs)

| Point | Constat |
|---|---|
| Solde net 2031 | 140,32 par la somme des 125 lignes ; 141,7 (« coût total annuel », diap. 26) ; 136,2 (« total net », diap. 23) |
| Contribution positive | Supérieure de 1,1 à 2,3 Md€ selon l'année à la somme de ses trois « dont » |
| Diapositive 23 | N'a pas d'agrégat pour la ligne Environnement (−0,10) ni pour « Mesures du Gouvernement PLF 2027 acceptées par le RN » (+3,60) ; Compétitivité et Programme présidentiel diffèrent de 0,1 à 0,6 de la somme de leurs lignes |
| Marches annuelles | 32,4 / 20,4 / 10,5 / 6,5 (diap. 23) contre 32,0 / 20,7 / 10,5 / 6,9 (diap. 26) |

Ces écarts sont publiés tels quels. La grille part des lignes, pas des totaux du document.

## Second calcul de la fiche (23/11/2026, soir)

Premier calcul : `synthese/lepen_r14.py`. Second calcul : sous-agent qui n'a lu ni le premier ni la grille recalculée (`second_calcul_lepen.json` et `.md`).

- Avant rapprochement : −12,67 (premier) contre −47,35 (second), soit 34,68 d'écart, entièrement expliqué par 25 lignes.
- Le second calcul est retenu sur 22 lignes, chaque fois parce qu'une règle ou un précédent écrit le soutient : agences sans structure nommée floues (N1, section 7) ; TICPE permanente (C5, retenu par défaut) ; impôt sur le chiffre d'affaires floue (Mélenchon, R-is) ; AME au repère de Lisnard (A7, 0,7) ; fraude sans base floue (Retailleau F5-2, F10-1) ; coûts de gestion floues (Retailleau F11) ; liste ouverte floue (Zemmour L12) ; hausse sans montant floue (Zemmour L18) ; effet de comportement non crédité (règle 10) ; transfert entre administrations neutre (TSCA aux SDIS) ; IFF au repère de l'ISF ; prestations après cinq ans d'emploi confrontées (1,6 à 6,7) ; enveloppes de coupe sur un périmètre nommé créditées (effectifs des collectivités, APD, comme Retailleau F4) ; autoroutes nationalisées non créditées (rachat non chiffré) ; prisons au coût de fonctionnement (Lisnard, Zemmour) ; retour d'IS, TVA sur les énergies, apprentissage confrontés.
- Le premier calcul est gardé sur 3 lignes :
  - TVA prélevée à la source : 15 (Cour des comptes, 2019) plutôt que 10 (DGFiP, 2024) : la règle 6 prend la valeur sourcée la plus favorable ; 10 à l'autre bout (+5,0) ;
  - taxe de 14 % sur les transferts vers les pays tiers : non fragile, aucun obstacle documenté par une source (le second calcul l'écrit lui-même « à confirmer ») ; variante publiée (+1,92) ;
  - train de vie de l'État : institutions nommées, liste au sens de la règle 2 (+0,54).
- Après rapprochement : **−39,89 Md€** hors fragiles, −22,99 avec fragiles (écart au second calcul : +7,46, soit la somme des trois choix ci-dessus). « Il dit vrai » : 13 montants confrontés (72,24 Md€), écarts minimum 10,15, taux 14,0 % ; le second calcul trouve 21,0 % avec ses repères de la TVA à la source.
