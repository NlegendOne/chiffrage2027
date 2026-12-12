# Relevé de la mise à jour planifiée du 12/12/2026

Mise à jour du samedi, reprise à 12 h 55 dans une conversation de production après l'échec d'accès de la tâche de 11 h 41 (compte rendu du projet). Branche `maj-auto-2026-12-12`, partie de `main` (cb2d2bd) ; aucune branche `maj-auto-*` en attente ; chaîne rejouée à vide avant toute modification (aucun changement, `git status` vide). Registre : A-2026-12-12-01 à 06, écrits et commités avant toute saisie (bddf521).

## Relevé des changements (copie de `sorties/releve_changements.md`)

Grille du jour comparée à la dernière grille publiée (données du 2026-12-11).

## melenchon

- ligne ajoutée : Plan pluriannuel d'investissement et de services publics outre-mer : « 2 milliards par an » (comptée -2,00 Md€)
- Planification écologique : plans d'investissement de l'État (logement et bâtiment hors rén : compté : -6.7 devient -8.2 ; autre bout : -6.7 devient -8.2 ; montant du candidat : 6.7 devient 8.2
- solde 2032 : -214,86 devient -218,36 Md€
- solde avec les mesures fragiles : -199,86 devient -203,36 Md€
- variante « floues créditées au montant du candidat » : -174,36 (D) devient -177,86 (D) ; avec les mesures fragiles, -159,36 (D) devient -162,86 (D)
- variante « totaux non détaillés crédités » : -214,86 (D) devient -218,36 (D) ; avec les mesures fragiles, -199,86 (D) devient -203,36 (D)
- variante « solde strict : économies et recettes créditées au seul chiffre du cand » : -214,86 (D) devient -218,36 (D) ; avec les mesures fragiles, -199,86 (D) devient -203,36 (D)
- variante « floues et totaux non détaillés crédités » : -174,36 (D) devient -177,86 (D) ; avec les mesures fragiles, -159,36 (D) devient -162,86 (D)
- variante « écarts confrontés au milieu » : -232,60 (D) devient -236,10 (D) ; avec les mesures fragiles, -217,60 (D) devient -221,10 (D)
- variante « écarts confrontés au maximum » : -250,34 (D) devient -253,84 (D) ; avec les mesures fragiles, -235,34 (D) devient -238,84 (D)
- variante « chiffrages de l'auteur à l'autre bout » : -287,34 (D) devient -290,84 (D) ; avec les mesures fragiles, -272,34 (D) devient -275,84 (D)
- variante « Taxe Zucman comptée sans être classée fragile » : -199,86 (D) devient -203,36 (D) ; avec les mesures fragiles, -199,86 (D) devient -203,36 (D)
- variante « Point d'indice gelé jusqu'en 2032 en l'absence de mesure (27,2) » : -242,05 (D) devient -245,55 (D) ; avec les mesures fragiles, -227,05 (D) devient -230,55 (D)


Cause de chaque changement : la ligne des plans d'investissement passe de 6,70 à 8,20 Md€ (plan « Restauration de la nature » du 08/12/2026, colonne de l'État, A-2026-12-12-01) ; la ligne ajoutée compte l'enveloppe annuelle du plan « Outre-mer » du 11/12/2026 (A-2026-12-12-02). Les soldes et toutes les variantes de Jean-Luc Mélenchon baissent de 3,5 Md€ ; aucune lettre, aucun niveau de l'axe « Et le déficit ? » ni de « Chiffres fiables ? » ne change (les deux lignes ne sont pas confrontées). David Lisnard : texte seulement (A-2026-12-12-03), aucun montant.

Contrôles : chaîne complète rejouée deux fois, la seconde sans aucun fichier modifié ; site, 42 996 vérifications, 0 écart ; second calcul, rapprochement conforme ; contrôle de l'historique : cinq lignes nouvelles (corrections C-2026-12-12-01 et 02, ligne du 12/12 à l'annexe F et son chapeau), référence réécrite. Adresse datée nouvelle : `/versions/2026-12-12/`.

## Sources lues et archivées

Copies au dépôt privé (`sources/archives/2026-12-12/`, dix fichiers), index et empreintes ici.

| Source | Document | Usage |
|---|---|---|
| S504 | Mélenchon, plan d'investissement « Restauration de la nature » (08/12/2026), PDF et page | compté (A-2026-12-12-01) |
| S505 | Mélenchon, plan thématique « Outre-mer » (11/12/2026), PDF et page | compté (A-2026-12-12-02) |
| S506 | Lisnard, compte rendu de « L'Heure de vérité » (France 2, 10/12/2026) sur son site | texte (A-2026-12-12-03) |
| sans ligne | budget2027.fr, plan de Sarah Knafo refait (20 mesures, 280 Md€) | lot à part (A-2026-12-12-05) |
| sans ligne | Polony, « 15 mesures pour changer la France » (version 1.0, 11/12/2026), PDF et page | lot à part (A-2026-12-12-06) |
| sans ligne | Attal, mesures « Voiture électrique française à 10 000 euros » et « Repas Crous à 1 euro » | lot à part (A-2026-12-12-04) |

Seconde source : cherchée dans la presse pour les deux plans de Jean-Luc Mélenchon (12/12), non trouvée ; documents du candidat, source primaire (méthode, § 4). Pour David Lisnard, la dépêche AFP reprise par France 24 (10/12, lue par la veille sur le PDF fourni par Nicolas) dit le même seuil.

## Sites de campagne lus par leur plan

Instantané : `veille/plans/2026-12-12.json` (premier instantané ; comparaison avec la date « relu_le » de `veille/sites_campagne.json`, le 06/12/2026, à défaut avec les copies archivées). Méthode : robots.txt, puis plans déclarés, par requête directe ; pages modifiées depuis le 06/12/2026 relues et comparées aux copies archivées (texte et montants). Pages sans date dans leur plan : comparées aux copies archivées quand elles existent ; leur date de référence est cet instantané.

| Candidat | Pages | Constat |
|---|---|---|
| Attal | 456 (226 datées du 06/12 ou après) | site refondu (184 mesures au lieu de 173) ; les montants relevés sont ceux de la brochure du 02/12 déjà comptée, sauf deux mesures nouvelles sans montant (A-2026-12-12-04) |
| Glucksmann | 17 (10) | section « Révolution écologique » en pages : mêmes montants que le livret déjà lu (S211) |
| Le Pen (RN) | pas de plan (404) | communiqués, conférences de presse et vidéos relus : aucune annonce chiffrée nouvelle ; vidéos sans texte (méthode, § 4) |
| Lisnard | 2 109 (82) | désindexation précisée (A-2026-12-12-03) ; « 80 milliards » la première année et « près de 30 milliards » de réorganisation : étapes des 200 Md€ déjà lus, sans changement de niveau en 2032 |
| Mélenchon | 189 (34) | deux plans nouveaux comptés ; les autres plans en pages reprennent les PDF déjà lus (S374 à S385) ; plans « Laïcité » et « Condition animale » sans montant d'engagement |
| Philippe | 86 (5) | rien de nouveau |
| Retailleau | 215 (0 ; 25 sans date) | robots.txt lisible par requête directe ; pages sans date sans copie archivée, montants déjà connus (simulateurs) |
| Tondelier | 388 (77), plan lu dans le navigateur intégré | « Projet 2027 » en 66 pages : aucun montant absent du programme déjà lu (S341) ni du livret du 24/11 (S391) ; vote des adhérents jusqu'au 13/12 |
| Villepin | 113 (0 ; 44 sans date) | 25 pages identiques aux copies archivées ; rien de nouveau |
| Zemmour | 12 sans date ; budget2027.fr sans plan | plan de Sarah Knafo refait (A-2026-12-12-05) |
| Cazeneuve | 54 (0) | hors du dossier ; rien |
| Polony | 5 112 (185) | « 15 mesures » (A-2026-12-12-06) |
| Dupont-Aignan | 6 991 (aucune page du projet après le 10/12) | ajouté à la liste des sites ; rien de nouveau |
| Roussel, Riner | site non trouvé (12/12) | — |

Pages à ouvrir à la main : aucune (le plan des Écologistes, refusé aux requêtes directes, a été lu dans le navigateur intégré).

## Statuts et critère des 2 %

Tondelier : vote des adhérents en cours (10 au 13/12), aucun résultat. Cazeneuve (retrait annoncé par un comparateur) et Riner (rumeur relayée par un agrégateur) : non vérifiés, rien changé. Polony : sous 2 % dans les notices de la semaine, mais au-dessus dans deux notices de Cluster17 (terrain du 9 au 10/11 et du 24 au 26/11/2026, jusqu'à 3,3 %) : le critère reste rempli jusqu'à fin février 2027 au moins.

## Signalements

Aucune issue sur le dépôt public. Un courriel à contact@chiffrage2027.fr dans les 30 jours : le 10/12/2026, objet « Remarque sur le site » (date limite de réponse : 17/12/2026) ; question générale, sans point précis à vérifier ni à corriger.

## Laissé pour la suite (lots à part)

- Zemmour : plan refait de budget2027.fr ; relevé complet, second relevé à l'aveugle, puis classement ligne par ligne (A-2026-12-12-05).
- Polony : « 15 mesures », protocole complet, puis place sur la grille ou la liste à part au niveau 2, avec contre-avis (A-2026-12-12-06).
- Attal : coût officiel de l'extension du repas à 1 € à tous les étudiants (04/05/2026), voiture électrique à 10 000 € (A-2026-12-12-04).
