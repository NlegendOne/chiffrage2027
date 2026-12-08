# R35 (05/12/2026) : rapprochements, Gabriel Attal, brochure « Un temps d'avance » du 02/12/2026

## 1. Deux relevés de la brochure

Premier relevé : lecture de la production (pages 16, 17, 20 et 21 en détail, le reste en entier). Second relevé, à l'aveugle, par un agent qui n'a lu que le PDF : `second_releve_brochure_attal.md` (135 éléments). Le tableau de la page 21 est identique dans les deux (17 lignes ; 20, 32 et 98 ; total 150 ; toutes les additions tombent juste). Le second relevé a signalé ce que le premier avait laissé passer : les montants de la page 17 diffèrent de ceux du tableau pour quatre postes, et le troisième étage est écrit « économies cumulées sur la période 2029-2032 ». Les décisions 09 et 10 du registre, écrites sur le premier relevé seul, ont été remplacées par 12 et 13 avant tout calcul de grille.

## 2. Deux contre-avis demandés à l'aveugle (niveau 2)

| Question | Production (registre) | Contre-avis | Accord |
|---|---|---|---|
| Lecture de la CSG | plafond pour tous au principal, seuil publié à côté | idem, certitude « moyenne » | oui |
| Étages 1 et 2 du tableau | montants annuels, en vigueur en 2032 | idem, certitude « faible » : la règle 1 ne prévoit pas un montant daté d'une année antérieure | oui |
| Étage 3 | divisé par quatre | idem | oui |
| 100 000 postes | 0,75 annoncé ; 5,97 au solde | idem | oui |
| Assurance chômage | 4 | idem | oui |
| Année blanche sur les prestations | 5 annoncé ; 7,1 au solde | idem | oui |
| Année blanche de l'État | précise, 10 | idem, certitude « moyenne » | oui |
| Économies de la page 17 | comptées une fois | idem | oui |
| Autres lignes | floues | idem | oui |

Points où, selon le contre-avis, les règles écrites ne suffisent pas, à porter à une fenêtre de méthode (niveau 3, Nicolas) : (a) montant annuel daté d'une année antérieure à 2032 ; (b) cumul divisé par sa durée, qui donne une moyenne et non le niveau de 2032 ; (c) ordre d'application de la règle 7 puis du précédent du montant inférieur au repère, qui efface l'écart qu'aurait montré le chiffre le plus détaillé (8 pour les prestations) ; (d) même précédent quand le chiffre bas vient d'un cumul et que le calendrier des départs n'est pas publié.

## 3. Deux calculs du coût de la CSG

| Md€ | Premier calcul (`synthese/calcul_r35_csg_attal.py`) | Second calcul, à l'aveugle (`second/second_calcul_csg_attal.py`) | Écart |
|---|---|---|---|
| Lecture au plafond, base de 91 | 65,83 | 66,37 | 0,54 |
| Lecture au seuil | 30,69 | 31,22 | 0,53 |
| Lecture au plafond, base de 95 | 68,72 | 69,29 | 0,57 |

Concordants à moins de 1 %. Le premier calcul est retenu (même machinerie que la ligne de CSG de Glucksmann, R30). Variantes du second calcul pour la lecture au plafond : 64,70 (distribution du privé appliquée aux deux secteurs) à 68,75 (tout par le modèle).

Conséquence à dire : la part des euros embellis d'Attal est de 51,9 % avec le premier calcul et de 53,0 % avec le second ; avec la variante basse du second (64,70), elle serait de 49,6 %, sous le seuil de 50 %. La lettre D de « Chiffres fiables ? » n'est donc pas robuste à l'incertitude du calcul, et elle devient A dans l'autre lecture du texte. Les deux sont écrits dans la fiche publiée.

## 4. Recalcul de la grille

Avant (29/11 puis R34) : solde -86,27 (D) ; 67,8 % (D), trois montants ; annoncé +86,84 ; transparence 4/7.
Après R35 : solde -52,10 (D) ; 51,9 % (D), quatre montants ; annoncé +20,34 ; strict -62,10 ; transparence 5/7.
Somme de contrôle : -65,83 - 10 - 2,5 - 0,66 - 0,179 + 10 + 7,1 + 5,97 + 4 = -52,10.
Chaîne rejouée le 05/12/2026 : 856 contrôles conformes ; rapport, 177 comparaisons conformes, 0 écart ; contrôle 7, aucune formule ; statuts de source conformes.
