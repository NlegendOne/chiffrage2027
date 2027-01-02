# Relevé des changements

Grille du jour comparée à la dernière grille publiée (données du 2026-12-27).

Aucun changement : la grille du jour est celle qui est publiée.

---

## Compléments de la mise à jour planifiée du 02/01/2027 (écrits à 12 h 11, horloge du système)

**Verdict du lot : aucune donnée de la grille ne change.** Aucun solde, aucun niveau des deux axes, aucune ligne de « Chiffres fiables ? » ne bouge. Changent : trois phrases sur le budget 2027 (rapport et résumé), trois sources (S697 à S699), une correction (C-2027-01-02-01), la date de mise à jour et « État au », portés au 02/01/2027, avec la ligne de l'annexe F et l'adresse datée du jour.

Branche `maj-auto-2027-01-02`, partie de `main` (1aab1b8). La production a une branche non fusionnée, `contre-expertise-2026-12-28`, qui touche les mêmes tables (`sources`, `corrections`, `historique`) et emploie S684 à S696 : les numéros pris ici commencent à S697, mais la colonne `ordre` de `sources` (653 à 655) suit celle de `main` et sera à reprendre dans la seconde branche fusionnée, avec la chaîne rejouée.

### Sources lues et archivées

- La veille du matin n'a pas écrit de relevé daté de la semaine : recherche faite par la tâche (trois agents de relevé, 78 recherches), versée dans `veille/2027-01-02.md`.
- Plans de tous les sites de `veille/sites_campagne.json` par requête directe vers 11 h 45, comparés à l'instantané du 26/12/2026 (nouvel instantané : `veille/plans/2027-01-02.json`). Nouvelles, modifiées, retirées : Attal 21, 150, 0 ; Lisnard 37, 27, 7 ; Polony 122, 30, 11 ; Dupont-Aignan 1, 5, 0 ; Philippe 0, 6, 0 ; Retailleau 4, 0, 4 ; marinelepen.com 1, 0, 0 ; Riner 8, 0, 0 ; Écologistes 4, 0, 4 ; Glucksmann, Roussel, Cazeneuve : aucun changement ; Zemmour : plan de nouveau lisible (13 pages sans date) ; RN : pas de plan, page Communiqués relue.
- Gabriel Attal : 152 pages téléchargées (21 actualités nouvelles, 131 pages modifiées hors pages d'équipe) ; 126 comparées ligne à ligne à leur copie du 22 ou du 26/12/2026 : aucun texte de mesure ne change.
- David Lisnard, Nicolas Dupont-Aignan, Natacha Polony, Marine Le Pen (deux sites), Bruno Retailleau, Édouard Philippe, Fabien Roussel, Raphaël Glucksmann, Teddy Riner, Éric Zemmour et budget2027.fr : pages nouvelles ou modifiées, ou à défaut page d'accueil et listes d'actualités, lues par requête directe (robots.txt lus, robots admis).
- Budget 2027 : page « La décision en bref » du Conseil constitutionnel et deux fiches de vie-publique.fr, lues par l'outil de lecture sur des copies du 1er et du 2 janvier 2027 ; archivées en extraits recopiés, signalés comme tels.
- Sept copies versées au dépôt privé, branche `copies-maj-auto-2027-01-02` (index : `sources/archives/2027-01-02/INDEX.md`).

### Cas et cause de chaque verdict (registre, A-2027-01-02-01 à 11)

- Niveau 1, texte corrigé : le budget 2027 n'est plus en attente d'une saisine, les deux lois sont promulguées depuis le 30/12/2026 (deux sources concordantes). Aucune ligne de la grille n'en dépend.
- Niveau 1, rien ne change : pages modifiées d'Attal ; Lisnard (paramètres déjà connus, propos d'un soutien) ; tribune du site de Dupont-Aignan ; plan de l'eau de Riner, connu par une seule source ; autres sites.
- Niveau 1, décidé et non saisi (lot à part pour la production) : six éléments sans montant des lettres aux professions d'Attal, à citer parmi ses mesures non chiffrées.

### Cas laissés à Nicolas

- Fusion de cette branche, et son ordre avec `contre-expertise-2026-12-28`.
- Deux réponses à des courriels du 26/12/2026, dues le 02/01/2027 (A-2027-01-02-10) : préparées, à envoyer par lui.
- La veille hebdomadaire n'a rien écrit cette semaine : à regarder.

### Pages à ouvrir à la main

- https://melenchon2027.fr/ : robots.txt refusé à la requête directe (403) et illisible par l'outil de lecture ; rien lu cette semaine.
- https://lafrancehumaniste.fr/ : requête directe refusée (403) ; d'après l'outil de lecture, 127 adresses au plan, dont 49 datées du 31/12/2026 (programme, « Réussir à nouveau », questions fréquentes) ; deux pages lues en résumé seulement. À relire contre les extraits du 26/12/2026.

La règle de la tâche retient la fusion tant que ces deux sites n'ont pas été lus dans un navigateur ou par Nicolas.

### Contrôles

Avant toute modification : chaîne sans le site conforme, relevé « aucun changement », dépôt propre. Après la saisie : chaîne complète rejouée, puis rejouée encore sans qu'aucun fichier ne change ; tous les contrôles conformes ; référence de l'historique récrite (659 lignes). Node 22 présent, `npm ci` fait.

### Limites

- Les trois pages officielles sur le budget sont connues par l'outil de lecture, qui rend des phrases choisies par un petit modèle sur une copie gardée en mémoire : à relire sur la page ; le Journal officiel et l'article liminaire du texte promulgué n'ont pas été lus. Le montant des allègements généraux dans la loi de financement promulguée reste non trouvé.
- La recherche de presse est un relevé de secours, plus court que la veille habituelle (six recherches par candidat).
- Les pages du site d'Attal ont été lues par extraction du texte et comparaison automatique, les lettres aux professions en entier.
- La pièce jointe d'un courriel (24 pages) a été lue par extraction : début, fin, recherche de toute mention du site.

---

## Rectification de 12 h 19 : la veille du matin existait

Le relevé de la veille a été écrit dans le projet vers 11 h 43, une minute après la lecture du projet par la tâche. Il est versé (`veille/2027-01-02.md`) ; la recherche de la tâche est gardée (`veille/2027-01-02_recherche_de_secours.md`). Ce qui est écrit plus haut sur une veille absente est faux.

Rapprochement (registre, A-2027-01-02-12 à 17) : les deux relevés concordent sur les plans des sites, le budget et les notices. La veille apporte en plus : une seconde source de presse pour le plan de l'eau de Teddy Riner (le chiffre n'est plus à une seule source ; à lire et à citer par la production) ; les documents de la version 2 du Plan Climat du PCF, publiés le 26/12/2026 (lot à part, second relevé à l'aveugle) ; une page thématique de Dominique de Villepin lue dans le navigateur, dont les chiffres sont ceux des lignes en place ; le soutien de Daniel Fasquelle à David Lisnard ; la fenêtre de trois mois des notices relue en entier ; les paramètres sociaux et fiscaux au 1er janvier 2027. Le verdict du lot ne change pas : aucune donnée de la grille ne bouge.

Pages à ouvrir à la main, précisé : melenchon2027.fr présente une page de vérification dans le navigateur aussi, elle ne se contourne pas ; lafrancehumaniste.fr se lit dans le navigateur, une page sur quarante-neuf l'a été.

---

## Complément de 13 h 09 : les deux sites sont lus

**Verdict du lot inchangé : aucune donnée de la grille ne change.** S'ajoutent des textes sur la fiche de Dominique de Villepin, deux sources (S700, S701) et une correction (C-2027-01-02-02). La section « Pages à ouvrir à la main » ci-dessus est soldée. Détail : registre, A-2027-01-02-18 à 28.

- **lafrancehumaniste.fr**, lu dans le navigateur intégré (robots admis) : 127 adresses, 49 datées du 31/12/2026, toutes lues ; les 78 autres, antérieures au 22/11/2026 ou sans date, ont été rechargées et cherchées par mots-clés. Corps des 25 chapitres identique, mot pour mot, aux copies du 23/11/2026 ; ajoutés : résumés de 15 thèmes et questions fréquentes. Aucun montant nouveau.
- **melenchon2027.fr**, lu dans le Chrome de Nicolas, à sa demande (le navigateur intégré reçoit une page de vérification, non touchée) : 187 pages, 4 nouvelles et 12 modifiées depuis le 26/12/2026, annonces de réunions, lues ; aucune page de programme modifiée. Date du chiffrage : non trouvé. Pass'Sport à 200 € et loi Carle : textes déjà instruits, sans montant. Aucun plan ni livret nouveau.
- **Cas laissés à Nicolas** : statut des synthèses de Dominique de Villepin (A-22), lecture de sa bascule vers la CSG (A-23), « alignement de la fiscalité du capital sur celle du travail » (A-24). Ils ne bloquent pas la fusion : rien n'en est saisi.
- **Contrôles** : chaîne sans le site, puis complète, conformes ; rejouée deux fois, arbre identique à l'octet près. Référence de l'historique récrite (661 lignes).
- **Limites** : pour la page « Questions fréquentes » et trois synthèses de Dominique de Villepin, pas de copie antérieure, la date d'apparition des éléments relevés n'est pas établie ; `llms-full.txt`, vidéos et images non ouverts. Les PDF des plans de Jean-Luc Mélenchon n'ont pas été retéléchargés : adresses et dates des pages inchangées, empreintes non recalculées.
