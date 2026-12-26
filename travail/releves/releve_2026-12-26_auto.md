# Relevé des changements

Grille du jour comparée à la dernière grille publiée (données du 2026-12-26).

Aucun changement : la grille du jour est celle qui est publiée.

---

## Compléments de la mise à jour planifiée du 26/12/2026 (écrits à 12 h 12, horloge du système)

**Verdict du lot : aucune donnée de la grille ne change.** Aucun solde, aucun niveau des deux axes, aucune ligne de « Chiffres fiables ? » ne bouge. Changent : des textes (calendrier du scrutin, remarques de la fiche de Natacha Polony), trois sources (S645 à S647), deux corrections (C-2026-12-26-10 et 11). « État au » reste au 26/12/2026.

Branche `maj-auto-2026-12-26`, partie de `main` (65aabaa). Une conversation de production a le même jour une branche non fusionnée, `decisions-saisies-2026-12-26`, qui touche les mêmes tables (`sources`, `corrections`) : les deux se fusionnent l'une après l'autre, `main` refusionnée dans la seconde et la chaîne rejouée ; numéros pris ici à la suite des siens (S644, C-2026-12-26-09, A-2026-12-26-14), à vérifier à ce moment.

### Sources lues et archivées

- Veille du 26/12/2026 versée (`veille/2026-12-26.md`).
- Plans de tous les sites de `veille/sites_campagne.json`, par requête directe vers 11 h 45, comparés à l'instantané du 19/12/2026 (nouvel instantané : `veille/plans/2026-12-26.json`). Nouvelles, modifiées, retirées : Attal 27, 267, 0 ; Lisnard 11, 22, 5 ; Mélenchon 2, 12, 22 ; Philippe 6, 15, 0 ; Retailleau 4, 0, 4 ; Polony 174, 37, 92 (cahier de doléances, listes) ; Dupont-Aignan 1, 1, 0 ; Glucksmann 0, 1, 0 ; Écologistes 2, 0, 2 ; Cazeneuve aucun changement ; Roussel (120 pages), Riner (18) et marinelepen.com (63) : premier instantané. Mêmes comptes que la veille du matin, à une actualité d'Attal près.
- Gabriel Attal : 100 pages de programme datées du 23 ou du 24/12/2026 et 27 pages nouvelles téléchargées ; les 88 pages de mesures comparées ligne à ligne à leur copie du 22/12/2026 : aucun texte de mesure ne change (gabarit, actualités liées, liens vers le comparateur de la campagne) ; aucune somme nouvelle en millions ou en milliards sur les autres (A-2026-12-26-18).
- Natacha Polony : livret « École » du 21/12/2026 (32 p.), téléchargé, lu en entier (S645).
- Calendrier : page du gouvernement du 23/12/2026 (S646) et article de Toute l'Europe du 24/12/2026 (S647), lus par l'outil de lecture, qui a servi des copies du 25 et du 26/12/2026 ; archivés en extraits recopiés, signalés comme tels.
- Éric Zemmour : accueil de son site et de budget2027.fr lus par l'outil de lecture (copie du 26/12/2026 pour le second) : vingt mesures et totaux inchangés, rien sur l'assurance chômage.
- Fabien Roussel : les quatre documents entrés au plan de son site le 21/12/2026 ont les empreintes de copies déjà archivées (28/11 et 19/12/2026).
- Quatre copies versées au dépôt privé, branche `copies-maj-auto-2026-12-26`, posée sur `copies-2026-12-26` (index : `sources/archives/2026-12-26/INDEX.md`).

### Cas et cause de chaque verdict (registre, A-2026-12-26-15 à 22)

- Niveau 1, textes corrigés : le scrutin a lieu les 11 et 25 avril 2027, et non les 18 avril et 2 mai (rapport, résumé grand public, périmètre du dossier, calendrier de l'annexe) ; décret attendu fin janvier 2027 ; limite des parrainages au 5 mars 2027, selon la presse.
- Niveau 1, document lu : livret « École » de Natacha Polony ; la hausse des professeurs qu'il reprend est déjà comptée ; ses autres mesures n'ont ni montant ni paramètre suffisant, elles rejoignent la liste de ses mesures non chiffrées.
- Niveau 2, contre-avis à l'aveugle concordant : le coût du baccalauréat que le livret cite (1,5 Md€ par an) n'est pas une économie annoncée ; cité, non compté, comme pour ses propos du 16/12/2026.
- Niveau 1, rien ne change : pages modifiées d'Attal ; éléments à une seule source ou dits par un tiers (Dupont-Aignan, député RN, porte-parole du PCF, France Travail chez Sarah Knafo).

### Cas laissés à Nicolas

- Niveau 3 : redater le « gel » de la revue générale (il visait les 17 et 18 avril et les 1er et 2 mai 2027) et la consigne des tâches planifiées, qui date le second tour du 2 mai 2027.
- Niveau 3 : critère des 2 %. Dans la seule notice d'intentions de vote de la semaine (n° 10442), Dupont-Aignan et Riner sont à 1 % dans les trois hypothèses selon le relevé de la veille ; la fenêtre de trois mois n'est pas relue ici.
- Signalements : réponse à l'issue n° 2 (due le 28/12/2026) et aux quatre courriels du 24/12/2026 (dues le 31/12/2026), préparées, à valider.
- Dépôt privé : trois branches de copies à fusionner sur sa branche principale (`copies-2026-12-25`, `copies-2026-12-26`, `copies-maj-auto-2026-12-26`, chacune contenant la précédente).

### Pages à ouvrir à la main

Aucune pour un site de campagne : lafrancehumaniste.fr (robots.txt refusé à la requête directe à 11 h 45) a été lu en entier par la production dans le navigateur de Nicolas le 26/12/2026 ; ericzemmour.fr (même refus) a été lu par l'outil de lecture. Non lus, sans effet sur une ligne : le comparateur mis en ligne par la campagne de Gabriel Attal, le communiqué de la présidence de la République du 23/12/2026, et les pages de presse que la veille liste comme non ouvertes.

### Contrôles

Chaîne complète rejouée deux fois après chaque lot, aucun fichier modifié au second passage ; tous les contrôles conformes ; référence de l'historique récrite (610 lignes). Avant toute modification : chaîne sans le site conforme, relevé « aucun changement », dépôt propre.

### Limites

- La page du gouvernement et l'article de presse sur le calendrier sont connus par l'outil de lecture, qui rend des phrases choisies par un petit modèle sur une copie gardée en mémoire : à relire sur la page à la première occasion. Les deux sources concordent sur les dates du scrutin.
- Les pages « par public » et les actualités d'Attal ont été lues par extraction des chiffres, pas phrase à phrase.
- La méthode a été relue jusqu'au début du § 8 ; la fin (limites, règles d'affichage) n'a pas été relue dans cette session.
