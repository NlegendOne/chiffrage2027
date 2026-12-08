# Passation de la conversation de production (28/11/2026, 9 h 50)

Écrite par la conversation de production qui a fait les mises à jour du 27/11 et le nettoyage de l'historique, pour la conversation neuve qui prend le lot correctif. Ce fichier ne contient aucun résultat.

## État à la passation

- **Publié** : version du 27/11/2026, sur chiffrage2027.fr et sur les trois artefacts claude.ai. `main` est à 2425469.
- **Historique réécrit le 28/11/2026.** Tout clone antérieur est à jeter : repartir d'un clone neuf des deux dépôts.
- **Deux dépôts** : `NlegendOne/presidentielle-2027` (privé pour l'instant, deviendra public par un dépôt neuf) et `NlegendOne/presidentielle-2027-sources` (privé pour toujours : copies des sources, 117 fichiers, `verifier_empreintes.py`).
- **Branche du lot correctif** : `lot-correctif-2026-11-28`, partie de `main`. Elle ne contient que du rangement : journal, CLAUDE.md, cette passation, l'index et l'empreinte de l'entretien de Lisnard au Figaro Magazine (PDF versé dans le dépôt privé). **Aucune correction du lot n'est commencée.**
- **Branches** : il ne reste que `main` et `lot-correctif-2026-11-28` (branches fusionnées supprimées par Nicolas le 28/11 ; la production n'a pas le droit de supprimer une branche distante).
- **Aucun clone local chez Nicolas** (il le confirme le 28/11) : tout est sur GitHub.

## Ce que la nouvelle conversation lit, dans cet ordre

1. `CLAUDE.md` du dépôt (règles de fond, chemins en dur, façon de travailler).
2. Projet claude.ai : `claude/prochaine-version.md` (plan validé le 28/11 à 8 h 59 ; le lot correctif est l'étape 2), puis `claude/suggestion-relecture-site.md` (groupe 1), `claude/suggestion-lisnard-figaro.md`, `claude/suggestion-sources-non-ouvertes.md`.
3. `travail/methode.md` et la fin de `travail/journal_projet.md` (entrées du 27 et du 28/11).
4. Cette passation.

## Avant toute modification

1. Cloner les deux dépôts à neuf ; se placer sur `lot-correctif-2026-11-28`.
2. Rejouer la chaîne (copie de `travail/` dans `/home/claude`, `sh construire.sh`) : 948 contrôles conformes, jeu de données identique à `travail/out_maj_2026-11-27/`. Contrôle du rapport : 189 conformes, 0 écart, contrôle 7 sans formule. Site régénéré identique à `site/`.
3. Dans le dépôt des sources : `python3 -I verifier_empreintes.py` (117 conformes).

## Décisions à inscrire au journal du projet (claude/journal.md), pas encore reportées

Le journal du dépôt les porte déjà ; le tableau des décisions de `claude/journal.md` s'arrête au 27/11, 23 h 43.

- 28/11, 0 h 13 puis 9 h 07 : rien n'est diffusé avant le rangement ; le dépôt reste privé jusqu'à la fin de la migration.
- 28/11, 8 h 47 : étape 1 de l'ouverture fusionnée ; architecture.md mis à jour (dépôt privé des sources).
- 28/11, 8 h 59 : plan de `prochaine-version.md` (lot correctif avant la migration ; statut des sources affichées ; document d'un parti ; date butoir de l'ouverture au 12/12/2026).
- 28/11, 9 h 16 : accord explicite pour le force-push de l'historique nettoyé.
- 28/11, 9 h 27 : ouverture par un dépôt public neuf (prochaine-version.md, étape 6).

## En attente de Nicolas

- **Arbitrages A3 à A6** de `claude/suggestion-sources-non-ouvertes.md`, qu'il fera dans un second temps et qu'il faut lui rappeler, avec leurs options et sans leur effet :
  - A3 : baisse de CSG de Glucksmann, mesure précise chiffrable par l'auteur ou ligne floue ;
  - A4 : version analysée de Roussel, programme de 2022 seul ou complété par les documents de 2027 ;
  - A5 : valeur à retenir pour la niche Copé ;
  - A6 : livres et vidéos non lus, lus par Nicolas ou sans effet sur les lignes.
- Lecture de `claude/suggestion-relecture-site.md`, groupes 2 à 5 (étape 4, hors du lot).

Tout ce qui ne dépend pas de ces arbitrages se fait sans attendre : groupe 1 de la relecture, notes de fabrication visibles, contrôle 7 étendu, note Lisnard, sources qui se corrigent par les règles existantes, critère « Plan chiffré publié en ligne » (écrire la règle, remonter toute différence sans trancher).

## Points d'attention laissés par l'ancienne conversation

- Les lectures de `suggestion-sources-non-ouvertes.md` ont été faites hors production, en partie par un outil qui résume : chaque chiffre et chaque numéro de page se revérifie sur le document, et chaque document lu s'archive (copie dans le dépôt privé, index et empreinte dans le dépôt principal, règle 8).
- Le contrôle du rapport lancé avec la version grand public donne 12 écarts de format (tableau à 5 colonnes, contrôle écrit pour 4) : défaut ancien, non corrigé.
- L'onglet « Rapport complet » de l'artefact se republie par import du texte, sans les liens internes : il faut les reposer (63 liens au 27/11). Le texte publié du rapport est `rapport_2026-11-27.md`, régénéré puis corrigé à la main : repartir de ce fichier, pas d'une régénération brute.
- La ligne d'état du rapport et la ligne de l'annexe F se redatent à chaque publication ; le contrôle 7 bloque « copie de travail », « à vérifier », les numéros de version.
- Les textes publics ne disent ni « réponse de Nicolas » ni « second calcul » : « choix de l'auteur ».
- GitHub n'applique pas la règle de protection de `main` tant que le dépôt est privé : aucun force-push sans accord explicite.
- Le site /signaler/ n'existe pas encore : le README et CONTRIBUTING.md y renvoient déjà, sans conséquence tant que le dépôt est privé.

## Fin du lot

Relevé des changements pour Nicolas (lignes ajoutées, verdicts et lettres qui bougent, avec leur cause), second calcul écrit sans voir le premier pour toute ligne nouvelle, feu vert de Nicolas, fusion sur `main`, republication des artefacts, entrée dans « Corrections ». Ensuite : migration en tables, dans une autre conversation neuve.
