# Second calcul de contrôle R30 (28/11/2026)

Écrit sans voir le premier calcul (règle de fond n° 6), à partir de `controle/r30/entree/grille_r29.json` et des consignes `controle/r30/entree/consignes_second_calcul.md`. Script : `second_calcul_r30.py` (bibliothèque standard, `python3 -I`, aucun accès au réseau) ; résultats : `second_calcul_r30.json` ; situations de contrôle : `situations_controle_glucksmann.csv`. Montants en Md€ au niveau de 2032, signe du solde (coût négatif).

## 0. Cadre

**Ouvert** : les consignes ; `methode.md` ; les règles de fond de `CLAUDE.md` ; `grille_r29.json` ; `sources/philippe/fiche.json` (repère A5) ; `simulateur/calc2/calc2.py` ; les copies de sources listées par les consignes ; pour les règles du solde annoncé, `synthese/annonce_r23.py` dans son état du commit 949a7bb (lu en début de travail, quand `git status` ne montrait aucun fichier modifié ; sa version modifiée depuis n'a pas été ouverte) ; pour l'origine de la ligne G-succ, `sources/glucksmann/fiche.json` et `notes_lecture.md` ; `simulateur/baremes_2026.md` ; quelques lignes de `sources/attal/fiche.json`, `synthese/melenchon_r7.py`, `tondelier_r6.py` et `glucksmann_r20.py` (recherche de mots).

**Non ouvert** : `synthese/sources_r30.py`, `synthese/calcul_r30_csg_glucksmann.py`, `grille_finale.json` (ni sa copie), `/home/claude/calculs_r30/`, `out_maj_2026-11-28/`, `rapport_2026-11-28.md`, `releves/releve_2026-11-28*`, `controle/r30/rapprochement*`, `moteur.py` et `moteur.js` (aucun état, ni avant ni après 949a7bb), ni aucun diff des fichiers modifiés par la production pendant ce travail.

**Reproduction de R29** : avant tout changement, le script retrouve à l'identique, pour les quatre candidats, les soldes avec et sans fragiles, les sept variantes génériques, les variantes propres et le solde annoncé (avec ses cinq postes). Les mêmes fonctions calculent ensuite R30.

**Code de la page de Glucksmann** : les fonctions du barème (une vingtaine de lignes du fichier `glucks_monsalaire_index.js`, de `mf=22404.2/12` à `vM`) ont été extraites et exécutées sous Node pour obtenir des valeurs de contrôle ; le portage Python du script les retrouve à 10^-5 € près (16 salaires de 1 478 à 4 000 €), et `calc2.py` retrouve la hausse du net affichée par la page à 10^-4 € près.

## 1. Philippe, ligne A5 (enseignants +20 %)

Correction de fait. L'Essentiel de l'Éco (J. Decourt, 27/08/2026) attribue les « 2,5 à 3 Md€ » au camp de G. Attal (tableau « Coût annoncé » : Attal « 2,5 à 3 Md€/an » ; texte : « Son entourage chiffre la mesure » entre 2,5 et 3 Md€) et écrit qu'Édouard Philippe « n'a produit aucun chiffrage ». Public Sénat (25/08/2026) et l'AFP (La Gazette France, 25/08/2026) donnent pour Philippe une hausse moyenne de 20 % sur le quinquennat, sans coût.

| | R29 | R30 |
|---|---|---|
| Montant du candidat | « 2,5 à 3 » (entourage) | non chiffré par le candidat (null) |
| Catégorie | non vérifiable (coût) | chiffrage de l'auteur |
| Retenu | -5,1 | -5,1 |
| Autre bout | -7,3 | -7,3 |
| Annonce 2032 | -2,75 (milieu de la fourchette) | 0 (mesure que le candidat ne chiffre pas) |

Règles : mesure précise (+20 %, inscrite sur le site) non chiffrée par le candidat, comptée au repère commun (§ 2, règle 5) : Institut Montaigne (2022), +20 % modulés selon la carrière, 5,1 Md€ en estimation basse (§ 2, règle 6), 7,3 Md€ pour +20 % à tous les enseignants en activité à l'autre bout (fiche Philippe, A5). Confrontation : aucun montant du candidat, rien à confronter ; « Il dit vrai » reste à 0 ligne confrontée (« rien à vérifier »).

Effets : solde inchangé (-24,16) ; variante « chiffrages de l'auteur à l'autre bout » -26,38 → -28,58 ; solde annoncé 144,25 → 147,00, 6 annonces chiffrées au lieu de 7, écart 171,16 (postes : non détaillées 170,00 ; fragiles 0 ; corrigés par un repère 14,35 → 12,00 ; non chiffrées -14,63 → -9,53 ; autres lectures -1,31).

## 2. Attal, revalorisation des professeurs (ligne nouvelle A-ens)

Source du candidat : attalpresident.fr, mesure du 01/09/2026 (copie du 28/11/2026) : +200 € nets par mois pour les professeurs dès la rentrée 2027, jusqu'à 500 € nets en milieu de carrière, financée « notamment par des économies sur les dépenses sociales » ; aucun coût sur la page.

Chiffre de l'entourage : « entre 2,5 et 3 milliards d'euros » par an (L'Essentiel de l'Éco, 27/08/2026) ; 2,5 Md€ (Public Sénat, 25/08/2026 : « évalué à 2,5 milliards d'euros par son entourage » ; AFP, 25/08/2026 : « coût annuel évalué à 2,5 milliards » ; Public Sénat, 31/08/2026 : « évalué par son équipe à 2,5 milliards »).

| Champ | Valeur |
|---|---|
| Montant du candidat | « 2,5 à 3 » (entourage, annuel) |
| Catégorie | coût du candidat |
| Retenu | -3,0 (bout le moins favorable de la fourchette, § 2, règle 7, comme T-postes et L-IS) |
| Autre bout | -2,5 |
| Confrontation | non confrontée, comme G-ens : le repère commun (Institut Montaigne, 2022) ne couvre que le plancher pour tous ; la part modulée jusqu'à 500 € n'a pas de paramètre publié |
| Verdict | aucun (ligne non confrontée, non vérifiable au sens du § 3) |
| Financement | « notamment » des économies sur les dépenses sociales : non détaillé, non crédité (coût compté en entier, § 2, règle 5) |
| Annonce 2032 | -2,75 (milieu de la fourchette, règle du solde annoncé) ; écart de 0,25 dans « autres lectures de l'auteur » |

## 3. Attal, plan eau (ligne A-eau)

Mesure du 10/08/2026 : 600 M€ de crédits existants redéployés, 400 du Plan eau et 200 du Fonds vert ; prêts de long terme de la Banque des Territoires pour les réseaux. Crédits nommés, levier précis : effet nul (catégorie neutre, retenu 0, autre bout 0, annonce 0, non comptée parmi les annonces).

## 4. Attal, géoénergie (ligne A-geo), non arbitrée

Mesure du 25/06/2026 : subventions doublées, « pour les porter à 160 millions d'euros par an dès 2027 », « sans dépense supplémentaire », l'enveloppe venant de budgets sous-consommés « notamment la biomasse ».

- Lecture (a) : coût compté, financement non crédité (liste ouverte). Hausse : 160 - 80 = 0,08 Md€ par an (niveau actuel de 80 M€ déduit du doublement, calcul de l'auteur sur les chiffres du candidat ; niveau de 2026 non trouvé dans une source officielle). Catégorie « autofinancement non crédité » ; retenu -0,08 ; 0 au bout favorable ; annonce 0 (« sans dépense supplémentaire »), comptée parmi les annonces.
- Lecture (b) : effet nul (catégorie neutre, 0 partout, non comptée parmi les annonces).

## 5. Glucksmann, baisse de la CSG (ligne nouvelle G-CSG)

### Barème lu dans le code de la page
Copie : `attente_sources/2026-11-28/b/glucks_monsalaire_index.js` (page monsalaire.glucks2027.fr, « Hausse du SMIC et baisse de la CSG dès le 1er septembre 2027 », « CSG progressive jusqu'à 4 000 € net par mois avant impôt sur le revenu », « La CRDS reste inchangée »).

- SMIC brut du modèle : 22 404,2 / 12 = 1 867,02 € ; nouveau SMIC : × 1,093 = 2 040,65 € brut.
- Assiette S = 0,9825 × brut. La CSG déductible (6,8 % de S) est remplacée par un barème progressif par tranches de S, seuils en multiples de 0,9825 × 1 867,02 € (1,4 / 1,6 / 2 / 2,2 / 2,6 / 3), soit 2 568,08 / 2 934,95 / 3 668,69 / 4 035,56 / 4 769,29 / 5 503,03 € ; taux 2,6 / 8,1 / 9,1 / 9,1 / 9,3 / 9,3 % ; 9,3 % au-delà. CSG non déductible (2,4 %) et CRDS inchangées.
- Condition du code : net actuel au plus 4 000 € et S au plus 5 503,03 €.
- Baisse mensuelle : 84,21 € au nouveau SMIC ; maximum 107,86 € à 1,4 SMIC (assiette 2 568,08 €, net 2 069,10 €) ; 54,71 € à 4 000 € net.
- Au-delà de 4 000 € net (décision 5) : au solde, aucune baisse ; à l'autre bout, prolongation de la décroissance observée : la dernière tranche publiée a un taux de 9,3 %, la baisse y diminue de 2,5 % de l'assiette par euro ; elle vaut 41,09 € à 3 SMIC (S = 5 503,03 €) et s'éteint à S* = 5 503,03 + 41,09 / 0,025 = 7 146,60 € (brut 7 273,90 €, net 5 786,72 €). Formule : baisse(S) = max(0 ; 0,068 S - CSG_nouvelle(S)), avec CSG_nouvelle(S) = somme des tranches + 9,3 % × (S - 5 503,03) au-delà.

### Du barème individuel au coût total (calcul de l'auteur, § 2, règle 5)
Choix : la base de CSG de la ligne A-brut d'Attal (et Z-CSG de Zemmour), répartie par secteur, multipliée par la part de la CSG que la mesure retire, calculée sur la distribution des salaires en équivalent temps plein (EQTP).

coût = B_privé × b̄_privé / c̄_privé + B_public × b̄_public / c̄_public

- Bases : CSG d'activité 107,1 Md€ (DREES, 2024), deux tiers sur les salaires du privé, B_privé = 71,40, et 18,3 % sur ceux du public, B_public = 19,60 (CCSS, juin 2025) ; total 91,0. Autre bout : 95,0 (tout sauf les indépendants, autre bout de A-brut), le surplus de 4,0 au taux de baisse du privé.
- b̄ : baisse moyenne par EQTP = intégrale sur p de baisse(q(p)), q interpolé linéairement entre les quantiles publiés ; salaires sous le nouveau SMIC net (1 615,37 € avant baisse) portés au nouveau SMIC.
  - Privé : Insee Première n° 2132 (octobre 2026), figure 4 (p. 3), salaires nets en EQTP de 2025 : D1 1 519, D2 1 702, D3 1 861, D4 2 034, D5 2 238, D6 2 497, D7 2 850, D8 3 386, D9 4 441, P95 5 730, P99 10 552 €. Sous D1, tout le monde est sous le nouveau SMIC.
  - Public : Insee Références 2026, fiche « Salaires dans la fonction publique » (parue le 02/07/2026), figure 2 : D1 1 730, Q1 2 000, médiane 2 450, Q3 3 120, D9 3 950 € (2024) ; bornes de l'auteur : q(0) = 1 426 € (SMIC net de 2025, Insee Première n° 2132, p. 2), q(1) = 6 444 € calé pour retrouver le net moyen de 2 740 € (figure 1).
- c̄ : CSG moyenne par EQTP. Privé : 9,2 % × 0,9825 × 3 693 € (brut moyen en EQTP, Insee Première n° 2132, figure 1, p. 1) = 333,81 €. Public : 9,2 % × assiette du brut qui donne le net moyen de 2 740 € dans le modèle de la page = 312,87 €.

| | Baisse moyenne (€/mois) | CSG moyenne (€/mois) | Part retirée | Coût |
|---|---|---|---|---|
| Privé, plafond de 4 000 € | 78,61 | 333,81 | 23,551 % | 16,82 |
| Public, plafond de 4 000 € | 82,56 | 312,87 | 26,388 % | 5,17 |
| **Retenu** | | | | **-21,99** |
| Privé, prolongation | 81,69 | 333,81 | 24,473 % | 18,45 (base 75,40) |
| Public, prolongation | 84,52 | 312,87 | 27,015 % | 5,29 |
| **Autre bout** | | | | **-23,75** |

Contrôle d'ordre de grandeur : les bases divisées par 12 × c̄ donnent 17,8 millions d'EQTP dans le privé et 5,2 millions dans le public.

Lectures de l'auteur signalées : la mesure vaut pour tous les salariés, privé et public, cadres compris, quelle que soit la situation familiale ; les effets de la baisse sur l'impôt sur le revenu et sur la prime d'activité ne sont pas comptés (§ 2, règle 11).

Sensibilités (Md€, coût) : prolongation seule (base 91,0) 22,77 ; base 95,0 seule 22,93 ; privé placé au SMIC du 1er décembre 2026 21,67 (autre bout 23,49) ; seuils réindexés sur le SMIC du 1er décembre 2026 22,33, sur le nouveau SMIC 23,79 ; CSG moyenne du privé recalculée par le modèle 22,75.

## 6. Glucksmann, hausse du SMIC (ligne G-SMIC)

Hausse du SMIC brut publiée par le simulateur : 2 040,65 € au 1er septembre 2027. Même règle de proportion que chez Mélenchon (Institut Montaigne, 2024 : 19,2 Md€ pour +14,39 %), masse publique comprise (aucune mesure de Glucksmann sur le point d'indice).

- Retenu : 2 040,65 / 1 897,35 - 1 = +7,553 % ; 19,2 × 7,5526 / 14,39 = **-10,08** (R29 : -17,60).
- Autre bout : 2 040,65 / 1 867,02 - 1 = +9,300 % ; 19,2 × 9,2998 / 14,39 = **-12,41** (R29 : -20,05).
- Catégorie inchangée (chiffrage de l'auteur), annonce 0.

## 7. Glucksmann, financement (G-succ et G-pvlat)

Page, « Comment c'est financé » : hausse de la taxation des héritages de plus de 2 M€ (taux marginaux) ; réforme du pacte Dutreil (dégressif) ; imposition des plus-values latentes transmises par héritage, « aujourd'hui effacées au décès ».

- **G-succ** n'est plus neutre : la mesure de salaire qu'elle finançait est chiffrée à part (G-SMIC, G-CSG). Elle porte les deux leviers sans taux ni paramètre : ligne floue, non créditée (§ 2, règle 3) ; montant du candidat 15 (Public Sénat, 24/08/2026) ; retenu 0 ; bout favorable 15 - 2,1 = 12,9 (les plus-values latentes sont comptées à part) ; confrontation gardée (CAE, 2021 : 9 à 19 Md€, écart 0 à 6) ; annonce 0 (recette affectée par le candidat à la mesure de salaire), comptée parmi les annonces chiffrées.
- **G-pvlat** (ligne nouvelle) : le chiffrage de Terra Nova s'applique, au même levier et au même champ (successions seulement, plus hauts patrimoines) : G. Hannezo, Terra Nova, 09/02/2022, p. 11 : base annuelle taxable des seules successions « environ 15 milliards d'euros », taux moyen de 20 %, droits de mutation imputés à 30 % : 15 × 0,2 × (1 - 0,3) = 2,1 Md€ (note 36 ; « autour de 2 milliards », p. 1 et 11), rendement « de croisière ». Catégorie chiffrage de l'auteur (origine : chiffrage d'un promoteur, Terra Nova, 2022) ; retenu **+2,1** ; autre bout **0** (taux non dit par le candidat, montée en charge non publiée : traitement prévu à défaut de chiffrage). L'ordre de grandeur de 4,5 Md€ transposé des États-Unis (p. 10) vise une mesure plus large (donations, tous patrimoines) et n'est pas retenu. Reste dans le solde strict (chiffrage d'un tiers).

## 8. Glucksmann, prime d'activité « recalibrée avec un objectif de coût global constant »

Règle 11 et repère du SMIC tels qu'écrits : la baisse de CSG est comptée sans son effet mécanique sur la prime d'activité (ni sur l'impôt) ; la hausse du SMIC est comptée au repère de l'Institut Montaigne tel qu'il est écrit dans la grille ; un recalibrage qui rend à la prime ce que la mesure lui retire mécaniquement laisse sa dépense au niveau actuel. **Aucune ligne n'en résulte.** Deux réserves dans les cas sans règle (contenu du repère de 19,2 Md€ ; 45 € ajoutés au forfaitaire dans le code de la page).

## 9. Glucksmann, « Et pour moi ? » (`simulateur/calc2/calc2.py`, modifié en place)

La mesure « smic » de Glucksmann (`t_glucksmann`) remplace le SMIC à 1 700 € net par : brut porté à max(brut, 2 040,65 €) ; puis, si le net actuel est au plus 4 000 €, baisse de CSG du barème de la page sur l'assiette du nouveau brut (niveau « paramètres publiés ») ; au-delà de 4 000 € net, aucune baisse (niveau « lecture de l'auteur », lecture retenue au solde). Les cadres ont le même barème. Les autres paramètres (prime d'activité, impôt) sont ceux du calculateur (barèmes 2026), sans le recalibrage de la prime.

Impôt sur le revenu (lecture de l'auteur signalée) : la baisse porte sur la part déductible de la CSG, la part non déductible (2,4 %) et la CRDS ne changent pas ; le salaire imposable (net + 2,4 % + 0,5 % de l'assiette) monte donc du montant de la baisse, comme dans le code de la page (`ZR(v, u, d)`).

Contrôles : `python3 -I calc2.py` s'exécute ; sur 6 720 situations (quatre situations, seul ou en couple, 0 à 3 enfants, 22 revenus, deux revenus du conjoint, avec ou sans enfant de moins de 3 ans, 65 ans ou non), la situation de base, toutes les mesures et tous les totaux des autres candidats et la fonction de transmission sont identiques avant et après la modification ; seule la mesure de Glucksmann change (2 784 situations).

Dix situations de contrôle (salarié seul, non cadre, sans enfant ; gain annuel de revenu disponible) :

| Net mensuel | Niveau | Brut avant → après | Hausse du net (€/mois) | dont baisse de CSG | Gain annuel (calc2) | Gain annuel de la page |
|---|---|---|---|---|---|---|
| 1 501,94 | paramètres publiés | 1 897,35 → 2 040,65 | 197,64 | 84,21 | **1 714,23** | 1 676,77 |
| 1 600 | paramètres publiés | 2 021,23 → 2 040,65 | 99,58 | 84,21 | **833,35** | 1 082,40 |
| 1 650 | paramètres publiés | 2 084,39 | 86,01 | 86,01 | **692,49** | 1 009,32 |
| 2 000 | paramètres publiés | 2 526,54 | 104,26 | 104,26 | **568,87** | 1 108,87 |
| 2 500 | paramètres publiés | 3 158,17 | 99,23 | 99,23 | **1 019,50** | 1 019,50 |
| 3 000 | paramètres publiés | 3 789,80 | 84,95 | 84,95 | **744,20** | 744,20 |
| 3 999 | paramètres publiés | 5 045,10 | 54,74 | 54,74 | **479,57** | 479,57 |
| 4 000 | paramètres publiés | 5 046,34 | 54,71 | 54,71 | **479,30** | 479,30 |
| 4 001 | lecture de l'auteur | 5 047,59 | 0 | 0 | **0** | hors plage |
| 6 000 | lecture de l'auteur | 7 539,81 | 0 | 0 | **0** | hors plage |

Sans prime d'activité (2 500 € et plus), calc2 retrouve exactement le gain de la page. En dessous, l'écart vient de la prime d'activité : la page ajoute 45 € au forfaitaire (recalibrage) et utilise ses propres paramètres de bonification ; calc2 garde le barème 2026, sans recalibrage.

## 10. Tondelier, niche Copé (T-Cope)

Cour des comptes, observations définitives S2026-0514 (délibérées le 19/03/2026, publiées en juin 2026), pages vérifiées : 7,1 Md€ par an en moyenne de 2019 à 2024, à comportement constant, après fiabilisation avec la DLF (p. 27, p. 30 titre 2.1.3, p. 31, p. 43 ; « autour de 7 Md€ » dans la synthèse, p. 8) ; 5,7 Md€ pour 2025 dans le PLF 2026 (p. 8 et p. 11). Retenu 7,1 (inchangé) ; autre bout 5,7 au lieu de 5,0. Solde inchangé ; variante « chiffrages de l'auteur à l'autre bout » -106,28 → -105,58 (avec fragiles -101,28 → -100,58).

## 11. Soldes 2032 et lettres

| | Solde | « Ça tient » | Avec fragiles | Lettre | Strict | « Il dit vrai » | Solde annoncé |
|---|---|---|---|---|---|---|---|
| Philippe | -24,16 (R29 -24,16) | D | -24,16 | D | -24,16 | rien à vérifier | 147,00 (6 annonces) |
| Attal, lecture (a) | -86,85 (R29 -83,77) | D | -86,85 | D | -86,85 | D (67,79 %) | 86,59 (10) |
| Attal, lecture (b) | -86,77 | D | -86,77 | D | -86,77 | D (67,79 %) | 86,59 (9) |
| Glucksmann | -87,66 (R29 -75,30) | D | -67,66 (R29 -55,30) | D | -87,66 | rien à vérifier (2 lignes) | -46,00 (5) |
| Tondelier | -38,68 (inchangé) | D | -18,68 | D | -38,68 | rien à vérifier | trop peu d'annonces chiffrées |

Variantes qui changent la lettre « Ça tient » :
- Philippe : totaux non détaillés crédités, 104,05 (A) ; floues et totaux, 104,05 (A).
- Attal (a) : totaux non détaillés crédités, 21,15 (C) ; floues et totaux, 21,15 (C) ; total de 150 Md€ crédité en entier, 51,15 (B). Attal (b) : 21,23 (C), 21,23 (C), 51,23 (B).
- Glucksmann : aucune (variantes de -108,86 à -74,76 ; avec fragiles de -103,86 à -54,76).
- Tondelier : postes au programme de juillet seulement, avec fragiles 0,41 (C) ; inchangé depuis R29.

Aucune lettre principale ne change par rapport à R29 ; aucune lettre « Il dit vrai » ne change.

## 12. Cas sans règle (listés, non tranchés)

1. Attal, A-ens : le haut de la fourchette (3 Md€) n'est rapporté que par un titre (L'Essentiel de l'Éco) ; 2,5 Md€ l'est par trois (Public Sénat deux fois, AFP). Si la règle des deux sources (§ 4) s'applique bout par bout, seul 2,5 vaut : solde +0,5 (-86,35 en lecture a, -86,27 en lecture b), aucune lettre ne change.
2. Attal, A-ens : contrôle du seul plancher (+200 € nets pour tous) contre le repère commun non fait, comme pour G-ens. Élément pour l'arbitrage : 200 € font 6,5 % du salaire net moyen des enseignants de 2024 (3 090 €, DEPP, cité par L'Essentiel de l'Éco), soit environ 2,4 Md€ sur les 7,3 Md€ de Montaigne pour +20 % (salaires de 2019) : sous la fourchette de l'entourage ; non utilisé.
3. Attal, A-geo : lecture (a) ou (b), non arbitrée ; niveau de 2026 des subventions à la géoénergie non trouvé (80 M€ déduits du doublement).
4. Glucksmann, G-CSG : distributions prises telles que publiées (privé 2025, public 2024), sans revalorisation, comme la base de CSG de 2024 ; placées au SMIC du 1er décembre 2026, le coût baisse de 0,31 (21,67).
5. Glucksmann, G-CSG : seuils du barème en euros du modèle (multiples du SMIC de juin 2026), comme dans le code (« Paramètres figés à la date du modèle ») ; réindexés sur le SMIC du 1er décembre 2026 : 22,33 ; sur le nouveau SMIC : 23,79.
6. Glucksmann, G-CSG : net en EQTP de l'Insee (après les contributions salariales de complémentaire santé et de prévoyance) lu comme le net du simulateur (sans mutuelle) ; CSG moyenne du privé tirée du brut moyen publié ; recalculée par le modèle sur le net moyen : 22,75.
7. Glucksmann, G-CSG : temps partiel : la distribution en EQTP revient à proratiser les seuils ; la page ne vaut que pour le temps plein et ne dit rien du temps partiel.
8. Glucksmann, G-CSG : agents publics traités avec le modèle de cotisations du privé non cadre ; bornes q(0) et q(1) de la distribution publique choisies par l'auteur ; apprentis et stagiaires sous le SMIC comptés à la baisse du nouveau SMIC, leur exonération de CSG non isolée (part non publiée dans les copies locales).
9. Glucksmann, G-CSG : l'autre bout cumule la prolongation (décision 5) et la base de 95,0 (autre bout de A-brut) : 23,75 ; prolongation seule : 22,77.
10. Glucksmann, G-pvlat : chiffrage d'un promoteur fait sur ses propres paramètres (taux de 20 %, anciens redevables de l'ISF, droits imputés à 30 %), le candidat ne donnant pas de taux ; niveau de 2032 d'un rendement « de croisière » perçu à la revente, montée en charge non trouvée ; autre bout 0 ou 2,0 (« autour de 2 milliards ») ; chiffre de 2022 non revalorisé ; interaction avec la hausse des droits de succession non chiffrée.
11. Glucksmann, G-succ : ligne floue (règle 3) ou total sans les mesures qui le composent (règle 4), sans effet sur les lettres ; confrontation au repère du CAE gardée ; annonce comptée zéro (recette affectée à la mesure de salaire), +15 sinon (solde annoncé -31,0) ; comptée parmi les annonces chiffrées (5 ; 4 sinon).
12. Glucksmann, prime d'activité : le contenu du repère de l'Institut Montaigne (19,2 Md€) pour la prime d'activité n'est pas dans les copies locales : s'il déduit une économie de prime, le recalibrage la reprendrait et ferait un coût ; le code de la page ajoute 45 € au montant forfaitaire (personne seule), paramètre absent du texte (« Il ne s'agit pas d'une hausse uniforme de la prime »), ni chiffré au solde ni appliqué dans « Et pour moi ? ».
13. Glucksmann, variante « SMIC à 1 600 € en deux ans (annonce précédente, 8,6) » : calculée comme en R29, à la place de G-SMIC (-86,19 ; avec fragiles -66,19), mais son sens a changé (la hausse publiée est en brut, avec une baisse de CSG à part) ; à garder ou retirer par la production.

## 13. Fichiers

- `controle/r30/second/second_calcul_r30.py` (script), `second_calcul_r30.json` (soldes, lettres, variantes, lignes touchées, calculs, cas sans règle, situations), `situations_controle_glucksmann.csv`, le présent fichier.
- `simulateur/calc2/calc2.py` : `t_glucksmann`, `glk_baisse_csg`, `glk_csg_deductible` et constantes `GLK_*` ajoutés ; mesure et total de Glucksmann branchés dessus ; rien d'autre ne change. Aucun commit.
- Copies de sources lues le 28/11/2026, à archiver par la production : celles des consignes (aucune autre).
