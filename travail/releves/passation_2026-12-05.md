# Passation du 05/12/2026 : où reprendre

Écrite par la conversation de production du 05/12/2026 (« plan de travail »), pour la session suivante. Elle ne contient aucun résultat nouveau.

## État

- Branche `maj-2026-12-05` (dépôt principal et dépôt des sources), poussée, **non fusionnée**. Elle contient la suite du lot du 29/11 (R32) et R33 (six cas tranchés, `registre_arbitrages.md`, relevé `releves/releve_2026-12-05.md`). `main` publie toujours la version du 28/11.
- Chaîne rejouée et conforme : `sh outils/lot_2026-12-05_rejouer.sh` depuis `/home/claude`, après `cp -a travail/. /home/claude/` et `cp -an <dépôt des sources>/travail/. /home/claude/` ; durée : une minute. Le site se régénère depuis `travail/` par `python3 -I site_gen/construire_site.py ../site`.
- Depuis le shell de la session, `curl` atteint les sites publics (Public Sénat, Yahoo, Économie Matin lus ainsi le 05/12) : une page se télécharge, se lit et s'archive par `outils/archiver_copies.py` sans passer par le navigateur.
- Règle de délégation à trois niveaux en vigueur (CLAUDE.md, règle 7 ; `registre_arbitrages.md`) : une décision déléguée s'écrit au registre et se commite avant le rejeu.

## Ordre de travail restant (validé par Nicolas le 05/12/2026)

1. **Lot « exactitude »** : `claude/suggestion-exactitude-chiffres.md` du projet (29/11). Groupe A d'abord (erreurs qui entrent dans un calcul), puis B (textes périmés), D (socle), E (sources), C (choix de calcul, désormais délégués : niveaux 1 et 2), F. Chaque point non marqué « recontrôlé » se relit sur sa source avant correction. Second calcul pour toute ligne nouvelle ou recalculée.
2. **Mise à jour de données** : veille du 30/11 (`veille/2026-11-30.md`), veille du 30/11 au jour de la reprise à refaire pour les 15 candidats, question 26 du journal (crèches privées lucratives de Mélenchon), programme 2027 de Roussel, budget 2027, notations.
3. **Publication** : une seule fusion sur `main` quand tout passe, puis compte rendu à Nicolas. La date « État au » ne doit pas dépasser la date jusqu'à laquelle la veille est intégrée.
4. **Automatisation**, puis **migration en tables** (session dédiée), fenêtre de présentation et de méthode, ouverture du dépôt (le 12/12 est indicatif : l'ouverture suit la migration). Encart de questions en langage naturel sur le site : après la migration.

## Lot « exactitude », point A1 : vérifié, pas encore appliqué

- Public Sénat du 09/10/2026, relu le 05/12 (copie archivée, `sources/archives/2026-12-05/`) : « Autour d'un milliard d'euros » est le coût que Gabriel Attal donne pour la défiscalisation des pensions alimentaires. Le passage sur Édouard Philippe (allocation familiale unique de 350 € par mois dès le premier enfant) ne donne aucun coût. L'erreur relevée par la relecture est confirmée.
- Philippe, ligne A6 : le chiffre du candidat est à retirer (null). Barème dégressif et prestations fusionnées non publiés : mesure non chiffrable, non chiffrée (règle 5). À répercuter sur le solde annoncé, le critère de transparence qui totalise ses montants (point B16 de la relecture), la fiche, le jeu et le rapport.
- Attal : la mesure « Défiscaliser les pensions alimentaires » est sur son site (page de mesure du 28/08/2026, copie dans `sources/archives/2026-11-28/attal_mesures_2026-11-28.tar.gz`, sans coût). Le coût « autour d'un milliard d'euros » est rapporté par Public Sénat (09/10) et, d'après un résultat de recherche non encore ouvert, par linfodurable.fr (https://www.linfodurable.fr/presidentielle-gabriel-attal-promet-un-soutien-renforce-aux-familles-monoparentales-58736) : à ouvrir pour remplir la règle des deux sources (C13), puis ligne nouvelle « coût du candidat », comptée en entier (règle 5), avec second calcul. À noter : un amendement d'Attal sur le même sujet a été adopté à l'Assemblée le 15/10/2026 dans le PLF 2027, rejeté depuis en première lecture (résultat de recherche, non vérifié) ; limite 4 de la méthode si la mesure entre au budget.

## Repères pour les points suivants du groupe A (lus dans la grille, rien de vérifié)

- A2, Mélenchon, taxe sur les transactions financières (`R-ttf`) : 5,0 annoncés, repère 3,0 « Institut Montaigne, 2024 » sans source liée ; la relecture trouve 9,3 Md€ chez Montaigne (législatives 2024) pour un autre périmètre. À lire sur la page de l'institut et sur le document de LFI (S83) avant de choisir entre repère corrigé et « non vérifiable » faute de périmètre commun (limite 9).
- A4, Mélenchon, « ajustement » de 25 Md€ (`M-ajust`) : non crédité au solde, mais compté dans le solde annoncé ; à relire p. 6 du document de LFI.
- A5, Retailleau, C3S (`F14-C3S`) : 5,3 annoncés, écart nul aujourd'hui ; annexe 3 du PLFSS 2026 à lire (p. 44).
- A9, Zemmour, Anah (`L8`) : 6,0 annoncés, 4,4 retenus, 1,2 à l'autre bout ; LCP du 15/10/2026 (copie archivée) et AFP à relire.

## À décider par Nicolas (niveau 3)

Les trois artefacts claude.ai (rapport, « Le budget », « Et pour moi ? ») doublonnent le site, et le doc du rapport se republie à la main (63 liens internes reposés à chaque fois) : une publication automatique n'est pas possible tant qu'ils restent des sources de vérité. Proposition faite à Nicolas le 05/12 : les figer avec un renvoi vers chiffrage2027.fr, le site devenant la seule publication.

## R35 en cours (Attal, brochure « Un temps d'avance » du 02/12/2026) : point d'étape de 11 h 09 (heure du commit)

Fait et commité sur `maj-2026-12-05` : brochure, texte extrait et site archivés (index du 05/12) ; second relevé à l'aveugle (`controle/r35/second_releve_brochure_attal.md`) ; décisions A-2026-12-05-08, 11, 12 et 13 au registre (09 et 10 remplacées) ; calcul de l'auteur du coût de la CSG (`synthese/calcul_r35_csg_attal.py` : lecture B 65,83 ; lecture A 30,69 ; B sur la base de 95 : 68,72).

En attente : second contre-avis à l'aveugle sur le tableau (questions Q1 à Q7) ; second calcul à l'aveugle de la CSG (`controle/r35/second/`).

Reste à écrire, dans cet ordre : `synthese/attal_r35.py` (grille : A-brut 40 contre 65,83, autre lecture 30,69, autre bout 68,72 ; A-postes 0,75 contre 5,97 ; A-chomage 4 ; A-gel confrontée, 5 contre 7,1 ; nouvelle ligne A-etat, 10, créditée au seul chiffre du candidat ; A-total, A-frein et A-orga remplacées par une ligne des économies floues du tableau, à zéro) et son branchement dans `grille_finale.py` et `annonce_r23.py` (solde annoncé) ; `maj_jeu_r35.py` (textes, BILAN, retrait de la limite datée d'Attal posée par R34) ; fiche (`sources/maj_fiches_2026-12-05.py`) ; rapport et grand public (`outils/lot_2026-12-05_r35_rapport.py`) ; registre des annonces modifiées ; relevé ; journal.

Non fait dans R35, à dire comme limite datée : les cas types de « Et pour moi ? » décrivent encore la version précédente du droit au brut (250 € à 2 200 € nets, en proportion du salaire) ; le moteur (`simulateur/moteur.py`, `moteur.js`, gabarit) est à mettre à jour dans un lot à part (jusqu'à 270 €, deux lectures), avec son second calcul.

Point à signaler à Nicolas (niveau 2) : la lecture de la CSG (plafond pour tous, ou seuil à 3 000 € bruts) change la lettre « Chiffres fiables ? » d'Attal ; le chiffre du candidat (40 Md€) est plus proche de la lecture écartée (30,69) que de la lecture retenue (65,83).

## R35 terminé (vers 11 h 30, heure de l'horloge) ; piège rencontré

R35 est appliqué de bout en bout (grille, fiche, jeu, rapport, grand public, site). Piège : la boucle qui recopie de `/home/claude` vers le dépôt les fichiers suivis modifiés écrase les fichiers édités dans le dépôt depuis la dernière copie (registre, journal, relevés, index d'archives). Avant de recopier, resynchroniser le dépôt vers `/home/claude` (`cp -a travail/. /home/claude/`), ou ne recopier que les sorties de la chaîne.
Moteur de « Et pour moi ? » fait à 12 h (R36, registre A-2026-12-05-16). Reste pour Attal : pensions alimentaires (seconde source à ouvrir). Le gabarit `pages_v2/gabarits/et-pour-moi.html` embarque une copie de `simulateur/moteur.js` : la remplacer à l'identique à chaque changement du moteur, sinon le contrôle de design sort des erreurs.

