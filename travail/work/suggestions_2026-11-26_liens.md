# Liens de la bibliographie : contrôle au navigateur du 26/11/2026 et arbitrages de Nicolas

Suite du relevé `travail/releves/liens_2026-11-24.md` (T7), qui laissait 38 liens non lus sans navigateur (codes 000, 202, 403, 429). Ce fichier est une suggestion pour la conversation de production : il ne modifie ni le jeu de données, ni le rapport, ni les pages.

## Méthode

1. Chaque lien est ouvert une fois en lecture simple de page (outil de lecture web). S'il échoue, il est ouvert dans un navigateur (navigateur cloud, sans compte).
2. Le titre et la date de la page sont comparés à l'intitulé de la bibliographie ; quand l'intitulé cite un chiffre, on le cherche dans la page.
3. Les vérifications « êtes-vous humain » (Cloudflare) ne sont pas franchies. Une page bloquée est seulement recherchée dans un moteur de recherche, pour savoir si elle existe : ce n'est pas une lecture.

## Arbitrages de Nicolas (26/11/2026, 9 h 57)

À appliquer par la conversation de production, qui rejoue ensuite la chaîne et les contrôles et produit le relevé des changements. Aucun chiffre ne change ; aucun verdict ni aucune lettre ne devrait bouger (à confirmer par le relevé).

### 1. S128 fusionnée avec S248 (même publication)
- Constat : l'adresse de S128 (`.../panoramas-de-la-drees/251204-minima-sociaux`) renvoie une erreur 404 (DREES, 26/11/2026). S128 et S248 désignent la même publication : DREES, *Minima sociaux et prestations de solidarité*, édition 2025, 04/12/2025. L'adresse de S248 (`.../251204-minima-sociaux-et-prestations-de-solidarite`) fonctionne.
- Chiffre porté par S128 dans le rapport : « Minima sociaux : 33,3 Md€ (2024) ». Il figure sur la page de S248 (lu le 26/11/2026) : « En 2024, 33,3 milliards d'euros ont été versés au titre des minima sociaux (1,1 % du PIB) ».
- Proposition de mise en œuvre (forme à confirmer par la production, Nicolas n'a validé que le principe) : garder S248, qui a l'adresse valide ; renvoyer vers S248 les citations de S128 ; retirer S128 de la bibliographie avec la mention « fusionnée dans S248 le 26/11/2026 ». L'identifiant S128 n'est pas réutilisé.
- Endroits relevés sur la branche `maj-2026-11` (liste non exhaustive, à compléter par `git grep S128`) : `travail/sources/ids_v612.json` ; `travail/rapport_maj/rapport_2026-11-23.md` (tableau des repères « Minima sociaux » et bibliographie) ; jeu de données et pages générés dans `travail/out_maj_2026-11/`.

### 2. S77 : adresse remplacée par l'adresse finale
- `https://www.economie.gouv.fr/node/3242311` redirige vers `https://www.economie.gouv.fr/actualites/plf-2027-les-principales-mesures-pour-les-particuliers-et-les-entreprises`.
- Même page (« PLF 2027 : les principales mesures pour les particuliers et les entreprises », écrit le 07/10/2026), lue le 26/11/2026. Seule l'adresse change.

### 3. S68 : QZ remplacé par TF1 Info, source d'origine
- L'article de QZ (« Dominique de Villepin ne confirme pas sa candidature et défend un big bang fiscal », 12/11/2026) ne fait que reprendre TF1 Info, vers qui il renvoie : `https://www.tf1info.fr/politique/elections/presidentielle/impots-j-attends-que-la-campagne-commence-pas-encore-candidat-de-villepin-esquisse-les-contours-de-son-programme-economique-2475373.html`.
- Non lu : tf1info.fr n'est pas accessible aux outils de cette conversation. Avant le remplacement, la production ouvre l'article, vérifie que les éléments repris dans la fiche de Villepin y figurent, relève le titre et la date exacts, et archive une copie. Si l'article ne tient pas, S68 reste tel quel et le point revient à Nicolas.

### 4. S324 : chiffre confirmé par Nicolas
- Le site du Journal des entreprises ne répondait pas le 26/11/2026 (deux essais, erreur du serveur). L'article existe (indexé par un moteur de recherche).
- Le chiffre de l'intitulé (niche Copé : 7,1 Md€ par an en moyenne de 2019 à 2024, d'après Les Échos) est confirmé par Nicolas le 26/11/2026, à la lecture de la page. Copie archivée à faire quand le site répond.

### 5. S206 fusionnée avec S196 (arbitrage délégué par Nicolas à Claude le 26/11/2026, 10 h 07)
- Constat : S196 (`/programme/economie.html`) et S206 (`/programme/economie`) mènent à la même page, « Programme économique de Dominique de Villepin : 20 propositions » (lue le 26/11/2026). Le site ne propose pas de PDF de ce texte : le lien « Télécharger la synthèse » mène à une image JPG (`/img/programme-economie.jpg`).
- Le « PDF, 5 p. » de l'intitulé de S206 est le fichier lu le 15/11/2026 (`e4d9c2a8-Programme__conomique_de_Dominique_de_Villepin___20_propositions.pdf`, sans adresse publique). Les notes de lecture le disent identique à la page (`travail/sources/villepin/notes_lecture.md`, « même texte, sans date »). Son texte est archivé dans `travail/sources/pdf_texte/villepin_projet_economique_20_propositions.txt` ; le PDF lui-même n'est pas dans le dépôt.
- Décision : même traitement que S128 et S248 (une publication, une source). Garder S196, qui porte les constats de lecture ; ajouter à son intitulé ou à sa note « lu aussi en copie PDF de 5 p. le 15/11/2026, texte archivé » ; retirer S206 de la bibliographie avec la mention « fusionnée dans S196 le 26/11/2026 ». L'identifiant S206 n'est pas réutilisé.
- Endroits relevés : `travail/sources/ids_v612.json` ; bibliographie de `travail/rapport_maj/rapport_2026-11-23.md` ; fiche de Villepin (`travail/sources/villepin/inventaire.json`, source V0). Aucun chiffre ne change.
- Décision réversible : si Nicolas préfère garder deux entrées, corriger seulement l'intitulé de S206 (copie PDF de la page, sans adresse publique).

### 6. S321 : version française d'EUR-Lex
- Remplacer `https://eur-lex.europa.eu/eli/dir/2022/542/oj` (s'ouvre en anglais) par `https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32022L0542`, qui donne le texte de la directive en français (vérifié le 26/11/2026). Même acte, intitulé inchangé (décision de Nicolas, 26/11/2026).

## État des 38 liens au 26/11/2026

| Source | Résultat | Détail |
| --- | --- | --- |
| S57 | lu, conforme | Redirige vers le stockage du parti ; tract de 2 pages |
| S71 | lu, conforme | Article du 17/07/2026 |
| S85 | lu, conforme | Mis à jour le 16/10/2026 |
| S113 | lu, conforme | |
| S126 | lu, conforme | |
| S128 | **mort (404)** | Voir arbitrage 1 |
| S141 | lu, conforme | 10/06/2026 |
| S204 | lu, conforme | 240 € par mois et par enfant, 23 p. |
| S248 | lu, conforme | 1,40 million (AAH) et 1,84 million (RSA) trouvés |
| S249 | lu, conforme | 754 460 trouvé |
| S280 | lu, conforme | 21,26 trouvé |
| S289 | lu, conforme | 76,7 % et 23,3 % trouvés |
| S309 | lu, conforme | 5,3 Md€ trouvé |
| S324 | site en panne | Voir arbitrage 4 |
| S321 | lu, conforme | S'ouvre en anglais ; voir décision 6 |
| S20 | lu, conforme | 04/06/2026 (le jeu dit « 2026 ») |
| S56 | lu, conforme | 27/05/2026 (le jeu dit « 2026 ») |
| S60 | bloqué (Europe 1), existe | Trouvé par un moteur de recherche, non lu |
| S68 | lu, conforme | Voir arbitrage 3 |
| S76 | lu, conforme | Publié le 09/11/2026, modifié le 12/11/2026 |
| S77 | lu, conforme | Voir arbitrage 2 |
| S101 | bloqué (Europe 1), existe | Trouvé par un moteur de recherche (annonce du 07/01/2026), non lu |
| S115 | lu, conforme | 18/11/2025 |
| S145 | lu, conforme | 20/02/2025 (le jeu dit « 2025 ») |
| S152 | lu, conforme | Seuils 2026 |
| S160 | bloqué (Cloudflare), existe | Trouvé par un moteur de recherche, non lu |
| S196 | lu, conforme | |
| S205 | lu, conforme | 28/08/2026 |
| S206 | lu, conforme | Même page que S196 ; voir décision 5 |
| S232 | lu, conforme | |
| S234 | conforme (ouvert par Nicolas) | Vérification Cloudflare ; ouvert à la main par Nicolas le 26/11/2026 : site du mouvement de Cazeneuve, page d'accueil affichée |
| S254 | lu, conforme | 0,42 % du RNB trouvé |
| S279 | lu, conforme | 07/04/2026 ; -15,2 % trouvé |
| S299 | lu, conforme | Avril 2026 |
| S323 | lu, conforme | 15/12/2023 |
| S326 | bloqué (Cloudflare), existe | Trouvé par un moteur de recherche (publié le 01/06/2026, modifié le 13/08/2026), non lu |
| S328 | lu, conforme | Vidéo sur la chaîne officielle d'Éric Zemmour (meeting de Toulon) ; lecture demandant un compte |
| S329 | lu, conforme | 258 propositions, 25 chapitres trouvés |

Bilan : 32 conformes (dont S234, ouvert par Nicolas), 1 mort (S128), 4 bloqués mais existants (S60, S101, S160, S326), 1 site en panne (S324, chiffre confirmé par Nicolas).

## Restent ouverts
- S60, S101, S160, S326 : existence établie, contenu non relu au navigateur.
