# Second calcul de contrôle : trois lignes (prévention santé, hébergement, EPIDE)

Date : 23/11/2026. Calcul écrit sans lire aucun fichier du dépôt ni de `/home/claude/synthese/`. Sources publiques seulement, lues en ligne le 23/11/2026.

Convention : coût annuel pour les finances publiques, niveau atteint en 2032, calcul statique, euros de l'année des données (aucune revalorisation, aucun effet de comportement, aucune montée en charge). Valeur basse = valeur sourcée la plus favorable au candidat. Les sources ont été lues par extraction de texte des PDF (outil de lecture en ligne) : les pages citées sont celles rendues par l'outil, à revérifier à l'œil sur le PDF avant publication.

## Tableau de synthèse

| Mesure | Valeur basse (Md€/an) | Valeur haute (Md€/an) | Source principale |
|---|---|---|---|
| 1. Prévention en santé +50 % | 3,20 (financeurs publics seuls) | 4,60 (tous financeurs, Covid-19 inclus) | DREES, comptes de la santé, édition 2026, fiche 27 (données 2025) |
| 2. 30 000 places d'hébergement | 0,24 (hôtel) ; 0,32 si centre d'hébergement d'urgence | 0,47 (CHRS) | Rapport spécial AN n° 1996 annexe 5 (PLF 2026), données 2024 ; avis Sénat n° 142 tome II |
| 3. 5 000 places en EPIDE | 0,145 (coût par jeune 2022) | 0,211 (coût par jeune 2020) ; 0,186 avec la dernière année connue (2023) | Cour des comptes, observations définitives S2025-0760, tableau 10 |

## 1. Dépenses de prévention en santé accrues de 50 %

Formule : coût = 50 % x base annuelle des dépenses de prévention.

Source : DREES, « Les dépenses de santé en 2025. Résultats des comptes de la santé. Édition 2026 », fiche 27 « Les dépenses de prévention », p. 173 à 178 (tableaux 1 et 2). Publiée le 01/10/2026. Dernière édition disponible. Données 2025.
Adresse : https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-09/CNS2026%20-%20Fiche%2027%20-%20Les%20d%C3%A9penses%20de%20pr%C3%A9vention.pdf
Page de l'édition : https://www.drees.solidarites-sante.gouv.fr/publications-communique-de-presse-infographie-documents-de-reference/261001-les-d%C3%A9penses-de-sant%C3%A9-en-2025-edition-2026-panorama-de-la-drees
Source d'origine ouverte : oui (PDF de la DREES, lu deux fois).

Chiffres lus (2025, M€) :
- Ensemble de la prévention : 9 198 (9,2 Md€), +6,8 % sur un an. 2024 révisé : 8 615.
- Dont Covid-19 : 132 (vaccination 104, dépistage 28). La fiche parle de dépenses « résiduelles (0,1 milliard d'euros) ».
- Hors Covid-19 : 9 066. Ce total n'est pas publié tel quel : soustraction faite par le contrôleur sur le tableau 1.
- Par financeur (tableau 2) : Sécurité sociale 2 639 ; administrations publiques centrales et locales 3 768 ; entreprises 2 194 ; organismes complémentaires 464 ; ménages 51. Total affiché 9 198.
- Périmètre : prévention primaire et secondaire au sens des comptes de la santé (prévention tertiaire exclue ; une partie de la prévention individuelle médicalisée est comptée dans les soins et n'est pas dans cette base).

Calculs :

| Périmètre de la base | Base (M€) | +50 % (Md€) |
|---|---|---|
| Financeurs publics seuls (Sécurité sociale + administrations publiques centrales et locales), Covid-19 inclus | 6 407 | 3,20 |
| Tous financeurs, hors Covid-19 | 9 066 | 4,53 |
| Tous financeurs, Covid-19 inclus | 9 198 | 4,60 |

Valeur basse retenue : 3,20 Md€. Valeur haute : 4,60 Md€.

Limites et points à arbitrer :
- Le choix du périmètre de financeurs fait l'essentiel de l'écart (3,20 contre 4,5 à 4,6). Les entreprises (2 194 M€, surtout la prévention au travail) ne sont pas une dépense publique : une hausse de 50 % de leur part ne pèse sur les finances publiques que si l'État la prend à sa charge. Le programme ne dit pas, à ma connaissance, quel périmètre il vise : non vérifié ici (programme non lu).
- Financeurs publics hors Covid-19 : non trouvé (la fiche ne ventile pas le Covid-19 par financeur). L'écart maximal serait de 132 M€ sur la base, soit 0,07 Md€ sur le résultat.
- Séparation État / collectivités territoriales, et Assurance maladie seule : non trouvé dans la fiche.
- Anomalie de lecture : les cinq lignes de financeurs lues au tableau 2 somment à 9 116 M€, soit 82 M€ de moins que le total affiché (9 198), et les pourcentages lus somment à 99,1 %. Une ligne a pu échapper à l'extraction du texte. À revérifier sur le PDF. Effet possible sur la valeur basse : au plus 0,04 Md€.
- L'édition 2025 donnait 8 731 M€ pour 2024 ; l'édition 2026 révise 2024 à 8 615 M€. Seule l'édition 2026 est utilisée.

## 2. 30 000 places d'hébergement supplémentaires (programme 177)

Formule : coût = 30 000 places x coût moyen par place et par jour x 365.

Sources :
- A. Assemblée nationale, rapport n° 1996, annexe n° 5 « Cohésion des territoires : logement et hébergement d'urgence », rapport spécial de François Jolivet sur le PLF 2026, enregistré le 23/10/2025, p. 47 à 49. Coûts moyens unitaires 2024. Source d'origine ouverte : oui (rapport parlementaire) ; la source première de ces coûts unitaires (administration, probablement la DIHAL) n'a pas été ouverte.
  Adresse : https://www.assemblee-nationale.fr/dyn/17/rapports/cion_fin/l17b1996-tiii-a5_rapport-fond.pdf
- B. Sénat, avis n° 142 (2025-2026), tome II, « Hébergement, parcours vers le logement et insertion des personnes vulnérables », Nadia Sollogoub, commission des affaires sociales, déposé le 24/11/2025. Coûts par nuitée, année non précisée dans le texte. Source d'origine ouverte : oui (avis lu en version intégrale).
  Adresse : https://www.senat.fr/rap/a25-142-2/a25-142-2_mono.html

Chiffres lus (euros par jour et par place) :

| Type de place | Source A (2024) | Source B (année non précisée) |
|---|---|---|
| Nuitée hôtelière | 22,10 | 22,11 |
| Centre d'hébergement d'urgence (CHU) | 29,30 | 29,01 |
| CHRS (insertion) | 41,80 | 43,05 |

Calculs (30 000 places, 365 jours) :

| Type de place | Coût par place et par an | Coût total (Md€) |
|---|---|---|
| Hôtel, 22,10 € (A) | 8 066,5 € | 0,242 |
| Hôtel, 22,11 € (B) | 8 070,2 € | 0,242 |
| CHU, 29,01 € (B) | 10 588,7 € | 0,318 |
| CHU, 29,30 € (A) | 10 694,5 € | 0,321 |
| CHRS, 41,80 € (A) | 15 257,0 € | 0,458 |
| CHRS, 43,05 € (B) | 15 713,3 € | 0,471 |

Valeur basse retenue : 0,24 Md€ (30 000 places à l'hôtel). Valeur haute : 0,47 Md€ (30 000 places en CHRS). Si l'on écarte l'hôtel, la valeur basse devient 0,32 Md€ (CHU).

Limites et points à arbitrer :
- Le type de places (hôtel, CHU, CHRS) fait tout l'écart. La mesure ne le précise pas dans l'énoncé reçu.
- Ce sont des coûts moyens de fonctionnement du parc existant, pas des coûts de création. Coût d'investissement ou d'ouverture d'une place nouvelle : non trouvé.
- Coût unitaire dans un document budgétaire au sens strict (projet annuel de performances 2026 ou 2027 du programme 177) : non trouvé. Le PAP 2024 du programme 177, seul ouvert, ne donne aucun coût par place d'hébergement. Le PAP 2027 n'a pas été trouvé en ligne.
- Repères lus dans le rapport général du Sénat n° 139 (PLF 2026, tome III, annexe 5, Sophie Primas, https://www.senat.fr/rap/l25-139-35-1/l25-139-35-1_mono.html) : 20,6 M€ votés en LFI 2025 pour ouvrir 2 000 places (enfants et femmes proches de la maternité). Le rapport ne donne pas de coût par place et ne dit pas si le montant vaut pour une année pleine. La division (10 300 € par place) serait un calcul du contrôleur, cohérent avec le coût CHU, non retenu dans la fourchette.
- Revue de dépenses IGF, IGA, IGAS sur l'hébergement d'urgence (mai 2025) : non ouverte (accès refusé par le site du ministère de l'intérieur).
- Contexte lu : parc de 203 000 places, dont environ 64 000 à l'hôtel en 2025 ; sous-budgétisation du programme signalée par les deux rapporteurs.

## 3. 5 000 places de plus en EPIDE

Formule : coût = 5 000 x coût moyen annuel de l'accueil d'un volontaire.

Source principale : Cour des comptes, cinquième chambre, observations définitives « Suivi de la communication sur l'établissement public d'insertion dans l'emploi (Épide), exercices 2021 à 2024 », référence S2025-0760, délibérées le 11/04/2025, mises en ligne le 16/06/2025. Tableau n° 10, p. 45 (« évolution du coût moyen de l'accueil d'un volontaire », source Épide) ; tableaux 5 et 7 ; annexe n° 1.
Adresse : https://www.ccomptes.fr/sites/default/files/2025-06/20250616-S2025-0760-Suivi-communication-Etablissement-pour-linsertion-dans-lemploi-Epide.pdf
Source d'origine ouverte : oui. Le chiffre de 2023 a aussi été lu dans une reprise de presse (Banque des territoires), concordante.

Chiffres lus (tableau 10, coût moyen par jeune, en euros, et taux d'occupation moyen) :

| Année | Coût moyen par jeune | Taux d'occupation |
|---|---|---|
| 2019 | 30 288 | 71,4 % |
| 2020 | 42 245 | 62,5 % |
| 2021 | 34 727 | 62,4 % |
| 2022 | 28 972 | 83,7 % |
| 2023 | 37 294 | 88,3 % |

Définition lue : ensemble des charges de tous les centres, sauf les dépenses exceptionnelles (projets immobiliers par exemple). Chiffres fournis par l'Épide ; la Cour indique ne pas avoir vérifié la méthode ni les calculs.

Calculs (5 000 unités) :

| Coût unitaire | Année | Coût total (Md€) |
|---|---|---|
| 28 972 € | 2022 | 0,145 |
| 30 288 € | 2019 | 0,151 |
| 37 294 € | 2023 (dernière année) | 0,186 |
| 42 245 € | 2020 (crise sanitaire) | 0,211 |

Valeur basse retenue : 0,145 Md€ (2022). Valeur haute : 0,211 Md€ (2020, année de crise sanitaire à faible occupation). Avec la dernière année connue (2023) : 0,186 Md€.

Limites et points à arbitrer :
- Le coût publié est un coût par jeune accueilli, pas un coût par place. Coût par place installée et coût par place occupée : non trouvé (la Cour cite ces deux indicateurs sans en publier les valeurs). Or une place accueille plus d'un jeune par an : 4 193 jeunes admis en 2024 pour 2 955 places (total des capacités de l'annexe n° 1, additionné par le contrôleur ; la Cour n'écrit pas ce total). Appliquer un coût par jeune à 5 000 places sous-estime donc probablement le coût par place.
- Le dénominateur du coût par jeune n'est pas défini dans le texte lu. Contrôle de cohérence : 37 294 € x 3 880 jeunes admis en 2023 = 144,7 M€, au-dessus des charges totales 2023 (137,31 M€, tableau 7). Le dénominateur n'est donc pas le nombre d'admis.
- Repère hors fourchette sourcée, calcul du contrôleur à partir de deux chiffres de la Cour : charges totales 2024 provisoires 144,59 M€ (tableau 7, investissement compris) / 2 955 places = environ 48 900 € par place et par an, soit 0,245 Md€ pour 5 000 places. À ne pas publier comme chiffre de la Cour.
- Coût d'investissement de nouveaux centres : non trouvé en coût unitaire. La Cour cite une enveloppe de 10 M€ pour des sites « cœur de quartier » (jusqu'à quatre centres de 30 volontaires) et une estimation de 150 M€ (novembre 2022) pour rénovation, accessibilité, énergie et nouveaux centres. Non inclus.
- 5 000 places de plus, c'est plus qu'un doublement et demi du parc actuel (2 955 places dans 20 centres).

Document budgétaire lu en complément : projet annuel de performances 2026, mission Travail et emploi, programme 102, p. 71 à 78 (https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1088047/file/PAP2026_BG_Travail_emploi_TB.pdf). Source d'origine ouverte : oui. Chiffres lus : subvention pour charges de service public du programme 102 de 71,41 M€ en LFI 2025 et 73,91 M€ au PLF 2026 ; 35,96 M€ du programme 147 en 2025 ; allocation des volontaires 9,89 M€ (2025) et 10,51 M€ (2026) ; 20 centres ; près de 4 000 jeunes accueillis par an, 3 764 intégrés en 2024 ; plafond de 1 142 ETPT. Le PAP ne donne ni nombre total de places ni coût par place ou par volontaire : non trouvé. Le texte de la p. 78 annonce 35,9 M€ du programme 147 au PLF 2026 alors que le tableau de la même page affiche 0 : incohérence de la source, signalée.

## Ce qui n'a pas été fait

- Aucune comparaison avec le premier calcul (non lu, par construction).
- Le programme du candidat n'a pas été lu : les énoncés des trois mesures sont ceux de la commande.
- Aucun PDF n'a été archivé localement : les copies datées restent à faire si ces sources sont retenues.
