# Relevé des changements

Grille du jour comparée à la dernière grille publiée (données du 2026-12-05).

## le-pen

- variante « écarts confrontés au milieu » : -76,70 (D) devient -83,68 (D) ; avec les mesures fragiles, -61,58 (D) devient -72,16 (D)

## retailleau

- variante « écarts confrontés au milieu » : +37,71 (B) devient +36,29 (B) ; avec les mesures fragiles, +40,76 (B) devient +39,34 (B)
- variante « écarts confrontés au maximum » : +32,96 (C) devient +30,12 (C) ; avec les mesures fragiles, +35,46 (C) devient +32,62 (C)

## tondelier

- variante « écarts confrontés au milieu » : -42,51 (D) devient -43,30 (D) ; avec les mesures fragiles, -22,51 (D) devient -23,30 (D)
- variante « écarts confrontés au maximum » : -42,51 (D) devient -44,09 (D) ; avec les mesures fragiles, -22,51 (D) devient -24,09 (D)


## Compléments de la production (22 h 34, horloge du système)

Lot de corrections issu de la migration en tables, branche `corrections-2026-12-06`. Décisions : registre, A-2026-12-06-45, 46 et 49 (écrites à 22 h 06, avant tout calcul), 51 et 52 (écrites à 22 h 26, avant le calcul). Accord de Nicolas pour lancer le lot : 22 h 19. Aucune source lue dans ce lot.

### Cause de chaque changement

- Retailleau, variantes au milieu et au maximum : la ligne « Agences et opérateurs : structures » utilisait encore 0,54 (commission d'enquête du Sénat), qui n'est plus un repère de la ligne depuis le 23/11/2026 ; elle suit ses bouts publiés (milieu 2,5 au lieu de 1,77 ; maximum 2,0 au lieu de 0,54). La ligne de la CVAE gardait son montant compté (0) ; elle suit la définition (milieu -2,15 ; maximum -4,3). Les deux effets se compensent en partie.
- Le Pen, variante au milieu : dix lignes gardaient leur montant compté (suppression de la CVAE, prestations de solidarité réservées, AME remplacée par l'AMU, impôt sur la fortune financière, TVA sur les énergies, fiscalité des donations, prêt « jeunes ménages », permis de conduire, audiovisuel public, chèques réservés de la ligne RN25-30) ; elles prennent la moyenne du montant compté et de l'autre bout. Sa variante au maximum était déjà conforme.
- Tondelier, deux variantes : la ligne des rénovations gardait son montant compté (-13,77) ; elle prend -14,56 au milieu et -15,35 au maximum. Ses quatre autres lignes du livret ont un montant compté égal à l'autre bout : lectures retirées, sans effet.
- Mélenchon (taxe Zucman, université), Le Pen (politique de la ville), Attal (postes) : lectures superflues retirées ou requalifiée, sans effet (A-2026-12-06-51).

### Ce que le relevé généré ne liste pas

- Le Pen, suppression de la CVEC : catégorie et verdict affichés « favorable au solde » au lieu de « cohérent » (A-2026-12-06-49). Aucun montant.
- Jeu publié : pour Retailleau, la variante « écarts confrontés au maximum », seule de ces variantes à figurer parmi celles qui changeraient la lettre, passe de 32,96 à 30,12 (35,46 à 32,62 avec les mesures fragiles). Lettre de la variante inchangée.
- Date de publication : `date_mise_a_jour` au 06/12/2026, « État au » inchangé (05/12/2026) ; nouvelle adresse `/versions/2026-12-06/`, celle du 05/12/2026 intacte (A-2026-12-06-52).
- Page Corrections : deux entrées datées du 6 décembre 2026 dans le bloc en cours ; date de dernière mise à jour de la section.

### Contrôles

Chaîne complète rejouée deux fois, 142 fichiers identiques d'un rejeu à l'autre. Contrôle des tables : 0 erreur. Second calcul : 1 993 comparaisons, 0 écart. Ménages : 70 montants, 0 écart. Pages : 858 contrôles conformes. Rapport : 175 comparaisons conformes ; phrases : 735 montants et 362 pourcentages ou euros lus, 0 introuvable ; historique : 256 lignes de référence, 2 nouvelles, 0 écart. Site : 94 fichiers, contrôle 8 conforme.

### Correction de la chaîne, hors données

Les deux pages de `sorties/pages_base/` portaient la date de l'horloge (« Page générée le »), si bien qu'un rejeu fait un autre jour modifiait deux fichiers suivis. La date est désormais celle des données (`date_mise_a_jour`), comme sur le site. Sans cela, le passage à blanc du 08/12/2026 aurait trouvé deux fichiers modifiés après le rejeu.

### Cas laissés à Nicolas

- A-2026-12-06-47 : libellé du verdict quand le montant est dans la fourchette du repère (cinq lignes).
- « État au » : date des recherches restée au 05/12/2026 alors que des sources ont été lues le 06/12/2026 (point à reprendre n° 139).
