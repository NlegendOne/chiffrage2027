# R23, solde annoncé : rapprochement des deux calculs (24/11/2026)

Premier calcul : `synthese/annonce_r23.py` (grille, `solde_annonce`). Second calcul, écrit sans voir le premier : `second_calcul_annonce.md` et `.json`. Montants en Md€, niveau 2032.

## Résultat

| Candidat | 1er calcul | 2nd calcul | Annonces (1er / 2nd) | État |
| --- | --- | --- | --- | --- |
| Attal | 89,34 | 89,34 | 8 / 6 | identiques |
| Glucksmann | -46,00 | -46,00 | 4 / 5 | identiques |
| Le Pen | 124,72 | 112,72 | 123 / 127 | écart de 12 : fonds de capitalisation (point 3) |
| Lisnard | 40,00 | 40,00 | 5 / 6 | identiques |
| Mélenchon | 49,70 | 49,70 | 29 / 29 | identiques |
| Philippe | 144,25 | 144,25 | 7 / 7 | identiques après correction (point 1) |
| Retailleau | 141,44 | 141,44 | 40 / 42 | identiques après correction (point 1) |
| Roussel | -68,00 | -68,00 | 3 / 3 | identiques |
| Tondelier | trop peu | trop peu | 2 / 2 | identiques |
| Villepin | 9,33 | 9,33 | 8 / 10 | identiques |
| Zemmour | 140,00 | 268,00 | 27 / 26 | écart de 128 : enveloppe de Toulon (point 2) |

Les postes de l'écart concordent pour tous, à l'arrondi près, sauf Le Pen (point 3, poste « autres lectures ») et Zemmour (point 2, poste « non chiffré »). Le nombre d'annonces diffère sans franchir le seuil de trois (point 2.3).

## 1. Corrections faites au premier calcul après rapprochement

- Retailleau, F4 : 24,1 au lieu de 32. Le 32 du candidat contient les « autres » (4,9, ligne à part) et 3 d'immigration déjà comptés dans F9 : double compte.
- Philippe, total « près de 150 milliards » : 120 au lieu de 86,15. Le 86,15 était le bout favorable de la grille (déjà diminué de lectures de l'auteur) ; la règle demande le chiffre du candidat : 150, moins les retraites (30) comptées à part.
- Lignes floues : le chiffre du candidat, pas le bout favorable (Zemmour, étudiants étrangers : 4,0 au lieu de 3,7). Le bout favorable reste pour les lignes « non rattachées » sans montant propre.
- Le Pen : montants 2031 du tableau du RN (`controle/rn_0610/releve_A.json`) ; ventes d'actifs (0,83 par an) comptées dans l'annonce, non créditées dans le solde vérifié.
- Recettes reversées et transferts classés neutres : hors du décompte des annonces.
- Poste de l'écart : Philippe A1, A2 et A5, Retailleau F9 vont dans « chiffres corrigés par un repère » (leur écart vient d'un chiffrage de tiers), Lisnard A5 dans « autres lectures ».

## 2. Cas sans règle écrite, à arbitrer par Nicolas

1. **Zemmour, enveloppe de Toulon.** Il annonce « 140 pour financer les baisses d'impôts » (discours du 21/11/2026), sans ventilation. Option a (retenue par défaut) : coût annoncé de 128 (140 moins les 12 des carburants déjà comptés), dans le poste « mesures que le candidat ne chiffre pas » ; son solde annoncé égale alors le total qu'il dit financer. Option b : ne compter que les baisses qu'il chiffre une à une (second calcul) ; son solde annoncé ignore alors un coût qu'il affiche lui-même.
2. **Le Pen, fonds de capitalisation.** Option a (retenue) : 0 dans l'annonce, puisque le RN le présente comme une réaffectation sans coût ; l'écart de 12 avec le solde vérifié va dans « autres lectures de l'auteur ». Option b : -12 dans l'annonce, comme dans le solde vérifié (second calcul).
3. **Glucksmann, seuil de trois annonces.** Quatre annonces chiffrées, dont deux ponctuelles (Cepic, 50 ; sécurité, 1), comptées zéro au niveau de 2032 par la règle 1 du § 2. Option a (retenue) : elles comptent, le solde annoncé s'affiche (-46, porté par l'investissement et les enseignants). Option b : seules les annonces non nulles en 2032 comptent ; il passe à « trop peu d'annonces chiffrées ». Roussel a trois annonces, toutes non nulles : non concerné.
4. **Mélenchon, prestations (D-prest).** Ligne confrontée (-8 annoncés, -40 retenus) : poste « chiffres corrigés par un repère » (premier calcul, comme toutes les lignes confrontées) ou « autres lectures » (second). Sans effet sur aucun solde.

## 3. Arbitrage de Nicolas (24/11/2026, 2 h 09)

Zemmour : option a (enveloppe de 128 comptée). Le Pen : option b, -12 dans l'annonce ; le premier calcul retrouve alors le second (112,72). Glucksmann : option a. Les deux calculs concordent désormais pour dix candidats sur onze ; Zemmour diffère du second calcul par le seul choix arbitré.
