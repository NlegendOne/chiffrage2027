# Relevé du lot correctif du 28/11/2026 (étape 2 du plan), pour lecture avant fusion

Branche `lot-correctif-2026-11-28`. Rien n'est fusionné ni publié. Aucun changement de gabarit de présentation ; le moteur de calcul embarqué dans la page « Et pour moi ? » est remplacé à l'identique par `simulateur/moteur.js`, comme le 25/11. Méthode : précisions décidées par Nicolas le 28/11 (plan chiffré, sources affichées), écrites dans `methode.md`.
Diff complet du jeu de données : `releves/diff_jeu_2026-11-28.md`. Rejeu : `outils/lot_2026-11-28_rejouer.sh`.

## 0. R31 : réponses de Nicolas du 28/11/2026, 23 h 47, et publication

Feu vert de fusion et de publication donné à 23 h 47, avec les réponses aux dix cas du § 5. Appliqué dans `synthese/arbitrages_r31.py` (grille), `v6_jeu.py`, `build_pour_moi.py`, `sources/maj_fiches_2026-11-28.py`, `outils/lot_2026-11-28_r31_rapport.py` et `_r31_grand_public.py` ; rapprochement : `controle/r31/rapprochement_r31.md`. Décisions prises sans voir leur effet sur les lettres. Publication le 29/11/2026.

| Cas (§ 5) | Réponse ou arbitrage | Effet |
|---|---|---|
| 1. Géoénergie d'Attal | (b) effet nul | ligne à 0 |
| 2. Enseignants de Glucksmann, 6 Md€ | (c) seconde source : trouvée et lue au navigateur le 28/11 (Ouest-France, 30/08/2026, 19 h 26, émission Franc-jeu), copie archivée | règle des deux sources remplie, ligne inchangée |
| 3. Taxe Zucman, autre bout | délégué : 4,75 (CAE, Focus n° 124) chez Mélenchon, Glucksmann et Tondelier ; le 5 n'avait été préféré le 15/11 que parce que le 4,75 était cru introuvable | variantes « avec les fragiles » à l'autre bout -0,25 ; Mélenchon, écart maximal 10,25 (taux au maximum 72,07 %, au milieu 55,26 %) |
| 4. Plus-values latentes de Glucksmann | non créditées (« pas assez précis ») ; autre bout délégué : aucun, la mesure rejoint la ligne floue des successions | solde -2,0 |
| 5. Professeurs d'Attal | délégué : 2,5 (deux sources ; la fourchette 2,5 à 3 n'en a qu'une) | solde +0,5 ; annoncé +0,25 |
| 6. +45 € de prime d'activité | (a) rien d'appliqué, sans annonce dans son programme | aucun |
| 7 et 10. Roussel | (b), puis « non chiffrable en attendant » s'il n'a pas de programme 2027 : vérifié au navigateur le 28/11 (site de campagne sans programme, page « programme » du PCF introuvable ; seul le Plan Jeunesse 2027-2032, partiel) | liste à part ; « Et pour moi ? » ne le chiffre plus ; transparence sur 2027 : 0/7 au lieu de 4/7 ; la réponse (b) est sans objet tant qu'aucun programme n'est publié |
| 8. Variante SMIC à 1 600 € de Glucksmann | délégué : retirée (annonce d'août 2026 remplacée, au registre des annonces ; elle mêlait un net au SMIC et la baisse de CSG comptée à part) | variante en moins, aucune lettre |
| 9. Successions de Glucksmann, bout favorable | délégué : 15, montant du candidat (plus de plus-values latentes à part) | aucun |
| Question « Philippe ne l'avait pas annoncé aussi ? » | revérifié : non. L'Essentiel de l'Éco (27/08) : « n'a produit aucun chiffrage » ; Public Sénat (25/08) : le coût de 2,5 Md€ est celui de l'entourage d'Attal, Philippe financerait par la baisse démographique ; LCP-AFP (24/08, copie archivée) : aucun coût, « sans dégrader les finances publiques » | correction maintenue |

| Candidat | R30 | R31 | Lettres |
|---|---|---|---|
| Attal | -86,77 ; annoncé +86,59 | -86,27 ; annoncé +86,84 | D, très enjolivés, inchangées ; variantes +21,73 (C) et +51,73 (B) |
| Glucksmann | -87,77 (avec fragiles -67,77) | -89,77 (-69,77) | D, inchangées ; autre bout -108,87 |
| Roussel | -274,84 (D, trop peu de chiffres, 4/7) | liste à part, 0/7 | sort de la grille |
| Mélenchon, Tondelier | inchangés | inchangés | inchangées |

Aussi corrigés en passant : « En une phrase » de Polony et de Riner (15/11 au lieu de 28/11, comme leur en-tête) ; ligne d'état de l'essentiel du rapport (27 au lieu de 28 novembre) ; groupe de Roussel dans le générateur du site, qui suit désormais le jeu de données (contrôle ajouté).

Remarque pour toi, sans tranchage : la règle du signe établi (15/11/2026) fait entrer dans la grille un programme d'au moins trois mesures chiffrées ; le Plan Jeunesse en compte plus de trois, mais sur la seule école. Ta décision de 23 h 47 place Roussel sur la liste à part ; la définition de la liste à part du glossaire (« moins de trois mesures ») ne dit pas ce cas. Si tu veux en faire une règle pour tous (un candidat sans programme pour l'élection en cours est sur la liste à part), elle irait au § 1 de la méthode, dans la fenêtre de l'étape 4.

## 1. Ce qui bouge

Deux passes sur la même branche : R29 (10 h 30, textes seulement) puis R30 (soir, sources ouvertes et arbitrages A3 à A6, décisions de 9 h 55, 10 h 05 et 10 h 32, prises avant le calcul de leur effet). **Aucune lettre ne change.**

**Lignes ajoutées (R30)**

| Candidat | Ligne | Retenu (autre bout) | Cause |
|---|---|---|---|
| Attal | Professeurs : +200 € nets dès 2027, jusqu'à +500 € en milieu de carrière | -3,0 (-3,0) ; annoncé -2,75 | § 6.7 : chiffre de son entourage, 2,5 à 3 Md€ (L'Essentiel de l'Éco, 27/08 ; 2,5 selon Public Sénat et l'AFP, 25/08) ; borne la moins favorable ; non confrontée, comme G-ens de Glucksmann |
| Attal | Plan eau (600 M€ redéployés) | 0 | ta décision de 10 h 32 (crédits nommés) |
| Glucksmann | Baisse de la CSG sur les salaires jusqu'à 4 000 € net | -21,99 (-23,76) | A3 : barème lu dans le code du simulateur ; calcul de l'auteur sur les distributions Insee (privé 2025, public 2024) et la CSG de 2024 (DREES) ; autre bout : extinction du barème et base de 95 Md€, comme l'autre bout d'Attal |
| Glucksmann | Plus-values latentes transmises par héritage | +2,0 (+2,0) | A3 : chiffrage de tiers trouvé, Terra Nova (2022), « autour de 2 milliards » (point 4 du § 5) |

**Lignes modifiées (R30)**

| Candidat | Ligne | Avant | Après | Cause |
|---|---|---|---|---|
| Philippe | A5, enseignants +20 % | « non vérifiable (coût) », candidat 2,5 à 3 ; annoncé -2,75 | « chiffrage de l'auteur », candidat non chiffré ; -5,1 (-7,3) inchangé ; annoncé 0 | § 6.7, erreur de fait : la fourchette est celle de l'entourage d'Attal ; la carte de vérification de la ligne disparaît |
| Glucksmann | SMIC | 1 700 € net : -17,60 (-20,05) | 2 040,65 € brut : -10,08 (-12,41) | A3 : SMIC brut, même règle que Mélenchon |
| Glucksmann | Successions | neutre (15 reversés) | floue, non créditée (15 au bout favorable) | A3 : successions de plus de 2 M€ et Dutreil sans taux |
| Tondelier | Niche Copé | 7,1 (5,0) | 7,1 (5,7) | A5 (10 h 05) |

**Soldes et lettres**

| Candidat | Publié (27/11) | Après | « Ça tient » | « Chiffres fiables ? » | Solde annoncé |
|---|---|---|---|---|---|
| Attal | -83,8 | -86,8 | D inchangée | très enjolivés, inchangé (67,8 %) | +89,3 → +86,6 |
| Glucksmann | -75,3 (avec fragiles -55,3) | -87,8 (-67,8) | D inchangée (avec fragiles D) | trop peu de chiffres, inchangé | -46,0 inchangé |
| Philippe | -24,2 | -24,2 | D inchangée | inchangé | +144,3 → +147,0 |
| Tondelier | -38,7 | -38,7 | D inchangée | inchangé | inchangé |

Variantes qui changent la lettre : Attal, totaux crédités +24,2 → +21,2 (C, inchangée) et 150 Md€ crédités +54,2 → +51,2 (B, inchangée). Autres variantes : Glucksmann « chiffrages de l'auteur à l'autre bout » -92,7 → -106,9 ; Philippe idem -26,4 → -28,6 ; Tondelier idem -106,3 → -105,6.

**Ménages (« Et pour moi ? »)** : Glucksmann C1 +1 712 → +1 714 € (SMIC brut et CSG, 1 699,58 € net au lieu de 1 700 €, cotisations du moteur) ; C2 non chiffré → +2 176 € ; C3 à C5 sans effet (au-delà de 4 000 € net, aucune baisse : lecture du solde). Niveau « paramètres publiés ».

**Transparence** : Philippe, « Total en euros » (R29) et « Horizon précisé » (R30, ta réponse 5.2 b) : non → oui, 4 critères sur 7 ; Attal, « Horizon précisé » (R29) : oui, 4 sur 7. Critère « Plan chiffré » (option A) vérifié sur les treize fiches qui ont des critères : aucune réponse ne change.

**Erreurs de fait corrigées (publiées)** : coût des enseignants de Philippe (§ 6.7) ; taxe Zucman : le rapport et la fiche de Mélenchon disaient introuvables les 4,75 Md€ du CAE, qui figurent dans le Focus n° 124 (octobre 2025, p. 15) ; la relecture avait cherché dans le n° 118 (borne retenue inchangée : 5).

## 2. Groupe 1 de la relecture : 17 points, chacun corrigé à sa source

| N° | Constat | Correction | Source corrigée |
|---|---|---|---|
| 1 | Zemmour : « aucune cible, aucun horizon » contre le tableau Transparence ; remarques d'avant Toulon | Résumé réécrit ; trois remarques refaites sur la grille (plan repris à Toulon ; 171,87 rattachés et 108,13 non rattachés sur 280 ; liste des mesures non chiffrées) ; texte de la ligne CSG (107,1 retenu, 108,1 à l'autre bout) | `synthese/lot_r29.py`, texte rédigé du rapport |
| 2 | Philippe : tableau Transparence sur l'ancienne version ; deux dates de lecture ; « deux choix changent la lettre », un seul donné | Critères réalignés (§ 1) ; en-tête de la fiche : lu le 15/11 (version du 12/11) et relu le 23/11 (version du 18/11) ; « un choix de calcul change la lettre, avec ou sans les lignes floues » (les deux variantes donnent le même solde) | `sources/maj_fiches_2026-11-28.py`, rapport |
| 3 | « Plan chiffré publié en ligne » : Zemmour oui, Le Pen non, règle non écrite | Règle appliquée écrite sur les deux fiches ; valeur inchangée ; différence remontée (§ 5) | fiches |
| 4 | Annexe C : plan écrit du RN « introuvable » | Texte refait : dossier du 6 octobre lu le 23/11 sur une copie hébergée par un tiers ; « Programmes partiels » recalculé sur le critère (Le Pen, Mélenchon, Retailleau ; Zemmour à 49-52 %) | rapport |
| 5 | Polony rangée sous « préférence nationale » | Phrase corrigée (priorité à la production française dans la commande publique) | rapport |
| 6 | « Les douze premières » fiches de la grille | « Les onze premières… les trois suivantes… la dernière, sur un candidat retiré » (contrôlé sur le jeu) | rapport |
| 7 | « Et pour moi ? », Transmission : « Autres candidats : aucune mesure chiffrable » | Phrase complétée : Lisnard supprime aussi les droits en ligne directe, même montant que pour Zemmour (même calcul dans le moteur). **C'est une phrase écrite dans le gabarit** : je n'ai touché qu'au texte, pas à la mise en page. Ajouter une ligne Lisnard au bloc serait un changement de gabarit (étape 4). | `pages_v2/gabarits/et-pour-moi.html`, `build_pour_moi.py` |
| 8 | Mélenchon : « 50,0 à 50,0 » en face de -40,8 ; remarques contredisant le tableau | Texte de la ligne refait (49 - 8,2 = 40,8 ; 58,8 à l'autre bout), libellé tronqué complété ; remarques purgées (carence, classes de 19, crèches, gratuité : chiffrées) | `lot_r29.py` |
| 9 | Attal : intitulé « droit au brut » de l'ancienne mesure ; deux dates pour les 40 Md€ ; « aucun horizon sur le site » | Intitulé de la ligne refait (CSG sur les salaires) ; les deux dates sont justes et dites ensemble (juin 2025, Moneyvox du 30/06/2025, relu ; reprise d'avril 2026) ; critère corrigé (§ 1) | fiche, `lot_r29.py`, rapport |
| 10 | Glucksmann : borne « 4,75 (CAE) » dite introuvable sur la même page | La grille retenait déjà 5 (tribune d'économistes, S118) depuis le 15/11 : seul le texte était faux, il est refait. Aucun montant ne change. | `lot_r29.py` |
| 11 | Lisnard : « valeur la plus favorable » annoncée, l'autre bout compté sur une ligne | Règle écrite en tête de la section 5 de sa fiche (règles 6 et 7) ; texte de la ligne d'impôt sur les sociétés refait ; procureurs retirés de la liste « non chiffrées » (ils sont chiffrés) | rapport, `lot_r29.py` |
| 12 | Villepin : « candidature non confirmée » ; « lu en entier » contre le détail | Remarque refaite ; résumé aligné sur le mode de lecture réel (outil qui restitue un relevé, deux fois, lignes à montant relues sur la page) | `lot_r29.py`, rapport |
| 13 | Le Pen : capitalisation et CVEC dites non chiffrées ; « Juridiquement fragile : idem » après un « non trouvé » | Remarque refaite ; motif écrit en toutes lettres sur les deux lignes de contribution à l'UE (le « non trouvé » venait d'une clause retirée au nettoyage) ; comparateur retiré de la remarque sur les peines plancher (méthode, § 4) | `lot_r29.py` |
| 14 | Ruffin au présent sous le bandeau de retrait | « Ancien candidat… candidature retirée le 21 novembre 2026 », aux deux endroits | rapport |
| 15 | Décomptes différents entre /methode/, /rapport/ et /le-budget/ | Revérifiés le 28/11 sur le jeu : 58 montants confrontés (et non 53) ; 9 reposent sur le seul repère de l'Institut Montaigne (5 de 2024, 4 de 2022), phrase régénérée et datée ; 19 mesures juridiquement fragiles dans les soldes. **Non corrigé** : le filtre des cartes compte les lignes au verdict « juridiquement fragile » (8), pas les mesures fragiles (19) ; l'expliquer demande une phrase de gabarit sur /le-budget/ (étape 4). | rapport |
| 16 | Riner et Polony : « aucun programme chiffré » à une date antérieure à celle du site | Revérification du 28/11 par recherche web : rien de chiffré trouvé (Riner : programme annoncé « dans les semaines qui suivent », AFP du 14/11 ; Polony : rien de nouveau). Date portée au 28/11 partout. Limite : une recherche, pas une lecture de leurs sites. | `grille_finale.py`, `v6_jeu.py`, `corrections_v69.py`, rapport |
| 17 | Tondelier : deux calculs « avant rapprochement » ; « transmis à l'auteur » ; ligne « non comptée » et comptée ; coût par poste périmé | Fiche et remarque disent la suite : -2,9 et -21,3, puis -14,1 après rapprochement (publié le 16/11), puis le solde actuel (postes annoncés le 12/11, quatre mesures chiffrées le 23/11) ; liste « données non trouvées » purgée ; 59 700 € partout. **Non fait** : « fichier transmis à l'auteur » (§ 6, T1). | `lot_r29.py`, rapport |

## 3. Notes de fabrication et contrôle 7

Retirées ou traduites : « à rouvrir à la main » (Attal : page ouverte le 28/11, elle ne donne pas de coût, les 660 M€ viennent de son amendement) ; « Sans objet : la fiche d'origine… » (4 fiches) ; « question ouverte » ; « idem » ; « à ce stade » ; « dans cette version » ; codes internes (N4, N6, M-carence, T-AAH, T-equip, RN25-13, R-rachats, R2 et R3, F3-6) ; heure d'une décision.

Contrôle 7 étendu (`controle_textes_travail.py`) : notes de fabrication et codes internes de lignes, d'arbitrages et de passes de calcul. Essayé sur la version publiée : il retrouve les notes ci-dessus. Sur la version corrigée : 0. Il laisse passer « calcul de contrôle », qui est un mot de la méthode publiée.

## 4. Note Lisnard (Figaro Magazine, 26/11/2026)

Appliquée telle que validée, après relecture du PDF archivé (14 pages) : aucun montant budgétaire ; entretien ajouté aux documents lus ; quatre mesures sans montant listées non chiffrées ; économie « inférieur à 130 euros par place » non créditée ; « il manque 30 000 places » est un constat, aucune ligne nouvelle ; l'engagement de vingt mille places est relu sur son site (page mise à jour le 27/11/2026, et non plus le 16/10). Les 15 000 places ne sont pas mentionnées (source primaire non retrouvée). Aucune lettre ne change.

## 5. Ce qu'aucune règle écrite ne couvre (répondu le 28/11/2026 à 23 h 47 : § 0)

1. **Géoénergie d'Attal** (ton message de 10 h 32 s'arrête après le plan eau) : (a) 0,08 Md€ compté, financement « notamment la biomasse » non crédité (liste ouverte) ; (b) effet nul. La ligne n'est pas encore dans la grille (interrupteur `GEO` de `synthese/sources_r30.py`).
2. **Enseignants de Glucksmann, 6 Md€** : une seule source indépendante (Public Sénat, 31/08) ; Sud Radio (03/09) en reprend le texte ; Ouest-France inaccessible ; émission non regardée. (a) garder ; (b) C13 : le chiffre ne fonde plus la ligne ; (c) une seconde source par toi. Statu quo d'ici ta réponse.
3. **Taxe Zucman, autre bout** : 5 (tribune, choix du 15/11) ou 4,75 (CAE, Focus n° 124). Statu quo à 5.
4. **Plus-values latentes de Glucksmann** (appliqué, à confirmer) : crédit de 2 Md€ (Terra Nova, 2022, promoteur, « rendement de croisière », estimation dite très grossière, à ses propres paramètres, taux de 20 %). Le second calcul la recalcule à 2,1 et met 0 à l'autre bout. Options : (a) 2 et 2 ; (b) 2 et 0 ; (c) non créditée.
5. **Professeurs d'Attal, deux sources** (relevé par le second calcul) : 3 Md€ n'est rapporté que par L'Essentiel de l'Éco, 2,5 Md€ par trois titres. (a) fourchette de l'entourage, 3 au solde (appliqué) ; (b) règle des deux sources borne par borne : 2,5.
6. **Prime d'activité de Glucksmann** : le code de son simulateur ajoute 45 € au montant forfaitaire de la prime d'activité (paramètre absent du texte de la page). (a) rien (appliqué : barème actuel) ; (b) l'appliquer dans « Et pour moi ? » comme paramètre publié ; au solde, « coût global constant » ne change rien.
7. **Roussel, A4** : le livre de 2022 est compté par un total (300 Md€ par an, dont 27 pour 500 000 embauches) ; le Plan Jeunesse 2027 (lu et revérifié) chiffre 90 000 enseignants (3,5 Md€ en 2032 à 38 700 € par poste ; 5,37 au coût commun), un volet scolaire de 8,5 Md€ par an financé par 3,5 Md€ pris à la défense et 5 Md€ repris sur les aides aux entreprises, 25 Md€ de prêts à taux zéro sur cinq ans et 5 Md€ d'urgence pour les lycées. Dire « la même mesure » qu'une part du total de 2022 suppose de découper ce total. (a) garder le total de 2022 et citer les documents de 2027 sans effet ; (b) remplacer dans le total la part des embauches de 2022 par les lignes de 2027 avec leur financement ; (c) ajouter les lignes de 2027 au total de 2022. Rien n'est appliqué aux montants ; seule la description dit « indicatif ».
8. **Variante « SMIC à 1 600 € en deux ans (8,6) » de Glucksmann** : gardée, mais son sens a changé (la hausse publiée est en brut, la CSG à part) : garder ou retirer.
9. **Successions de Glucksmann au bout favorable** : 15 (montant du candidat, août 2026, appliqué) ou 13 (15 moins les plus-values latentes créditées à part, lecture du second calcul) ; sans effet sur les lettres.
10. **Phrase-réponse de Roussel** : elle est construite par le gabarit ; dire « indicatif » demande un changement de gabarit (étape 4). La description (première phrase du résumé) le dit dans ce lot.

## 6. Sources : fait, revérifié, reste

Lus sur le document le 28/11 et archivés (dépôt privé, 148 copies conformes ; index et empreintes identiques dans les deux dépôts) : site d'Attal (173 pages), Moneyvox, Nouvelle Énergie, Figaro (R29) ; pour R30, 24 copies : simulateur de Glucksmann et son code, site de Glucksmann, Insee (fonction publique 2024), Terra Nova 2022, CAE Focus 118 et 124, L'Essentiel de l'Éco, Public Sénat (25/08 et 31/08), Sud Radio, AFP, Cour des comptes (Copé), HCAAM 2022, PAP 2026, Plan Jeunesse du PCF, franceinfo (12/11), LCP (14/10), chapitre 19 de Villepin, deux pages du RN, PDF des Écologistes. La revue IGF-IGAS et l'Insee Première n° 2132 étaient déjà archivées.

Revérifiés sur le document (écarts avec la passe hors production) : revue IGF-IGAS, tableau 1 à la p. 7 du PDF (et non p. 4), autorisations d'absence p. 36 ; PAP 2026, 627 141 633 € au tableau de la p. 17 du PDF ; Cour des comptes, Copé, 7,1 aux p. 8, 27, 30, 31 et 43, 5,7 aux p. 8 et 11 ; HCAAM, p. 75, 79 et 80 ; Plan Jeunesse, p. 4 à 11 ; LCP : l'adresse de l'article est celle de « natacha-polony-annonce-sa-candidature » ; chapitre 19 de Villepin : aucun horizon. Focus n° 118 : ne chiffre pas la taxe Zucman (le chiffre est au n° 124).

Appliqué : Tondelier (lien public, S209 retiré) ; Glucksmann (simulateur, L'acte I lu comme contexte et non lu, son fichier étant en erreur le 28/11 ; Votons retiré du rapport) ; Attal (173 pages) ; Copé ; correction CAE ; Le Pen (règle du plan chiffré, site du RN revérifié) ; Roussel (description).

**Reste à faire, non commencé** (ordre du § 5 de la note) :
- ARS (Z1), jours de carence (RT1), HCAAM (M1) : documents revérifiés et archivés, textes des fiches et du rapport non encore réécrits ; valeur de la LFI 2026 pour l'ARS non cherchée.
- Villepin (V1 chapitre 19 au lieu de Votons, « fin de quinquennat » à retirer ; V2 loi de programmation militaire, Légifrance refuse mon outil ; V3, S68 à retirer), Polony (LCP et Le Monde au lieu de France-Vote ; Le Monde non relu), Lisnard (S58, S59), Zemmour (S105, ligne 24, statut du livre), Le Pen (comptes rendus de la conférence du 06/10 au lieu de « non regardée »), Ruffin (S231, Selectra), Arthaud ; Roussel (S201 : l'adresse publique complète du livre de 2022 n'est pas retrouvée, pcf.fr refuse mon outil) ; S93 et S94 encore dans la bibliographie du jeu.
- Textes communs (« Accès aux sources officielles », limites, tableau « Accès aux documents » de l'annexe E) et contrôle automatique des statuts de source (A1).
- Conséquence : la règle des sources affichées est écrite dans `methode.md` et sur /methode/, mais pas encore appliquée à toutes les fiches. À ne pas publier en l'état : soit je termine ces points avant la fusion, soit le paragraphe de /methode/ dit qu'elle est en cours d'application.

## 7. Contrôles (29/11/2026, après R31)

| Contrôle | Résultat |
|---|---|
| Avant modification, clone neuf (28/11, matin) | 948 conformes ; jeu, pages et site identiques à la version publiée ; rapport 189 conformes, 0 écart |
| Second calcul R30, écrit sans voir le premier (`controle/r30/second/`) | lignes, soldes, lettres et variantes conformes ; écarts expliqués dans `controle/r30/rapprochement_r30.md` |
| R31 rapproché du second calcul de R30 (`controle/r31/rapprochement_r31.md`) | Attal et Glucksmann retrouvés à 0,01 près (arrondi de la CSG, déjà relevé) ; aucune ligne nouvelle dans un solde |
| Chaîne | 856 contrôles conformes, 0 erreur (pages v2 et v3 ; 974 avant R31 : les contrôles des montants de Roussel dans « Et pour moi ? » ne s'appliquent plus) ; contrastes et clavier conformes |
| Trois calculateurs des ménages | moteur.py / second calculateur : 0 écart au-delà de 1 € ; moteur.py / moteur.js : 0 (moteur inchangé depuis R30) |
| Rapport | 177 comparaisons conformes, 0 écart (189 avant R31 : les résultats de Roussel sortent du rapport) ; aucune mention interdite ; contrôle 7 : aucune formule |
| Dépôt privé des sources | 151 copies, 151 conformes ; empreintes identiques dans les deux dépôts |
| Site régénéré | liens et ancres vérifiés par le générateur ; groupe de chaque fiche contrôlé contre le jeu de données |

## 8. Artefacts à republier après ton accord

1. Fusion de la branche sur `main` : chiffrage2027.fr se redéploie seul (pages candidats, /rapport/, /methode/, /corrections/, /le-budget/, /et-pour-moi/, accueil).
2. Artefact « Le budget » : `out_maj_2026-11-28/pages_v3/le-budget.html` (soldes d'Attal et de Glucksmann, fiches, date).
3. Artefact « Et pour moi ? » : `out_maj_2026-11-28/pages_v3/et-pour-moi.html` (mesure de Glucksmann : moteur et cas-types ; bloc Transmission ; date).
4. Artefact du rapport : onglet « Rapport complet » `rapport_maj/rapport_2026-11-28.md` (liens internes à reposer) ; onglet « Version grand public » `rapport_maj/grand_public_2026-11-28.md` (trois lignes du tableau et la date).

Publication le 29/11/2026 : la ligne de l'annexe F et la section « Corrections » le disent (données au 28/11/2026). Feu vert de Nicolas : 28/11/2026, 23 h 47.
