# Second calcul de contrôle R15 (23/11/2026)

Écrit sans voir le premier calcul : `synthese/audit_r15.py`, `synthese/grille_finale.json`, `releves/` et `journal_projet.md` n'ont pas été lus. Lus : `methode.md` (§ 1 à 3) et `/tmp/grille_r14.json` (point de départ).

Script : `second_calcul_r15.py` ; résultat : `second_calcul_r15.json`. Md€, coût négatif.

## Règles appliquées

- Solde 2032 = somme des « retenu » non fragiles et non null ; solde avec fragiles = somme de tous les « retenu » non null. Somme non arrondie, puis arrondi à 2 décimales.
- Contrôle de départ : les soldes recalculés sur la grille R14 retrouvent les soldes enregistrés pour les six candidats.
- « Ça tient » : A à partir de 72,48 ; B à partir de 36,24 ; C à partir de 0 ; D en dessous.
- « Il dit vrai » : taux = somme des écarts min / somme des montants ; milieu = moyenne des écarts min et max ; max = écarts max. A sous 10 %, B de 10 à 25 %, C de 25 à 50 %, D au-delà. Moins de 3 lignes : « rien à vérifier ».
- Retailleau F3-6, écarts calculés ici : écart min = 3,0 - 0,356 = 2,644 ; écart max = 3,0 - 0,179 = 2,821.

## Résultats

| Candidat | Solde 2032 (avant) | Avec fragiles (avant) | Ça tient / avec fragiles | Il dit vrai : taux min, milieu, max | Lettres min, milieu, max |
|---|---|---|---|---|---|
| Tondelier | -35,49 (-30,29) | -15,49 (-10,29) | D / D | sans objet (0 ligne) | rien à vérifier |
| Lisnard | -210,08 (-209,97) | -207,38 (-207,27) | D / D | 26,238 % ; 28,960 % ; 31,683 % (3 lignes, inchangé) | C, C, C |
| Mélenchon | -167,87 (-169,62) | -152,87 (-154,62) | D / D | 39,362 % ; 56,244 % ; 73,127 % (13 lignes) | C, D, D |
| Philippe | -29,81 (-25,45) | -29,81 (-25,45) | D / D | sans objet (0 ligne) | rien à vérifier |
| Le Pen | -39,87 (-39,89) | -22,97 (-22,99) | D / D | 14,007 % ; 31,372 % ; 48,737 % (14 lignes) | B, C, C |
| Retailleau | 47,66 (50,30) | 51,26 (53,90) | B / B | 23,044 % ; 26,281 % ; 29,519 % (12 lignes) | B, C, C |

## Ce qui bouge

- Aucune lettre « Ça tient » ne change, avec ou sans fragiles.
- Aucune lettre « Il dit vrai » principale ne change. Seule lettre qui bouge : Retailleau au milieu, de B (23,105 %) à C (26,281 %).
- Sommes « Il dit vrai » : Mélenchon 113,4 confrontés, écarts 44,636 / 63,781 / 82,926 ; Le Pen 72,43, écarts 10,145 / 22,7225 / 35,3 ; Retailleau 64,2, écarts 14,794 / 16,8725 / 18,951.

## Points à rapprocher du premier calcul

- Les lignes nouvelles (Tondelier, Lisnard, Mélenchon, Philippe) sont comptées non fragiles et hors « Il dit vrai », faute d'indication contraire dans la consigne.
- Tondelier T-classes : retenu 0, donc sans effet sur le solde ; seul l'autre bout (-1,398) bouge.
- Les sommes des écarts sont refaites à partir des lignes, pas à partir des totaux arrondis de la grille R14.
- Les soldes à l'autre bout ne sont pas recalculés (non demandés) ; les autres bouts de chaque ligne sont gardés dans le JSON.
