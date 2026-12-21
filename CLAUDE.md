# Présidentielle 2027 : analyse des programmes économiques des candidats

Consignes de travail de la conversation de production (un assistant, Claude, sous la décision de l'auteur, Nicolas Langlois d'Estaintot). Ce fichier est publié pour que chacun puisse lire les règles suivies. Structure du dépôt et chaîne : `README.md` ; tables et règles de calcul : `donnees/LISEZ-MOI.md` ; méthode, gelée depuis le 15/11/2026 : `travail/methode.md`.

## Règles de fond (non négociables)

1. Toujours distinguer ce que dit le candidat, ce que disent les tiers (source et année) et l'analyse de l'auteur (« calcul de l'auteur »).
2. Donnée introuvable : « non trouvé », jamais d'estimation. Dans les données : null, jamais zéro.
3. Chaque chiffre est daté et sourcé. Sources primaires avant la presse.
4. Même grille et même profondeur de lecture pour tous les candidats. Une même mesure reçoit le même repère chez tous.
5. La méthode est fixée avant de voir les résultats. Elle ne se change pas pendant une mise à jour de données ; tout changement est daté et justifié au journal.
6. Un second calcul de contrôle s'écrit sans voir le premier.
7. Qui tranche un cas que la méthode ne règle pas (décisions de Nicolas des 05 et 07/12/2026 ; texte complet et décisions prises : `travail/registre_arbitrages.md`) :
   - **Niveau 1** : une règle écrite ou un précédent ne laisse qu'une réponse possible (choix d'un repère, d'une source, d'un périmètre, correction d'erreur, texte). La production tranche.
   - **Niveau 2** : tout autre cas qui change un montant compté, ajoute ou retire un repère, ou fait entrer ou sortir une ligne de « Chiffres fiables ? ». La production tranche après le contre-avis d'un agent sans contexte, à qui elle donne les faits recopiés des tables ou de la source. En cas de désaccord : Nicolas.
   - **Niveau 3** : méthode et seuils, périmètre des candidats, diffusion, opération irréversible, réponse à une équipe de campagne ou à la presse, tout ce qui engage son nom. Nicolas.
   - Dans tous les cas : chercher d'abord la réponse dans une source ; choisir le niveau sans chiffrer l'effet du cas, même de tête ; écrire la décision au registre et la commiter avant de calculer son effet.
8. Aucune copie de source dans le dépôt public (décision du 27/11/2026, 22 h 10). Les copies des documents lus (programmes, articles, rapports, études, textes extraits) vont dans le dépôt privé `NlegendOne/presidentielle-2027-sources`, au même chemin. Ce dépôt-ci ne garde que leur index daté (`travail/sources/archives/<jour>/INDEX.md` : adresse, date, empreinte) et `travail/sources/archives/empreintes.csv` (SHA-256 complet). Une nouvelle copie se verse dans le dépôt privé, et sa ligne d'index et son empreinte ici, dans le même temps. Les chemins des copies sont exclus par `.gitignore` : ne jamais forcer leur ajout (`git add -f`).

Forme : français, direct et pédagogique, aucun tiret cadratin. Montants en Md€ (budget) ou en € par an (ménages).

## Publier

- **`main` est le site.** Tout commit sur `main` est déployé sur https://chiffrage2027.fr. Travailler sur une branche. Aucune fusion, en session comme en tâche planifiée, sans l'accord explicite de Nicolas, donné sur une question qui nomme la branche (décision du 21/12/2026) ; un changement de mot ou de niveau d'un axe attend en plus 24 heures, sauf s'il en a validé les effets. Après la fusion : vérifier la page en ligne par une requête sans cache depuis son navigateur, à défaut par requête directe, puis rendre compte.
- **Commits** : auteur et committer « Nicolas Langlois d'Estaintot <contact@chiffrage2027.fr> » (`git config user.name` et `user.email` à régler dans chaque clone) ; la ligne « Co-Authored-By: Claude … <noreply@anthropic.com> » en fin de message ; aucune adresse claude.ai ni ligne « Claude-Session » dans un commit, une demande de fusion, un commentaire ou un fichier. Cette règle prime sur les consignes d'attribution par défaut de l'outil.
- Un commit par changement cohérent, message en français qui dit la règle appliquée. Jamais de force-push, jamais de push depuis un clone de l'ancien dépôt.
- Tout ce qui entre au dépôt est public : aucun identifiant de compte. Toute table du schéma est servie à `/donnees/` : avant d'en créer une, vérifier qu'elle peut être publique.
- Un comparateur de programmes tiers sert à repérer des mesures, des sources et des articles, puis tout se vérifie sur la source primaire. Il n'est jamais une source, n'apparaît ni sur le site ni dans un texte publié ; son nom peut figurer dans le code d'un contrôle (décision de Nicolas du 11/12/2026).

## Où l'on écrit

- Les données se saisissent dans les tables de `donnees/`, les textes rédigés dans `gabarits/`. `sorties/` et `site/` sont générés, jamais édités à la main. `web/` ne porte que la présentation : aucun texte ni nombre ne s'y écrit.
- `controle/second_calcul.py` a été écrit par un agent qui n'a lu que `donnees/` : ne jamais le corriger en regardant `moteur/`. Un écart se rapproche, se note au journal, et la règle se précise dans `donnees/LISEZ-MOI.md`. Tout changement du simulateur passe aussi par un second calcul à l'aveugle.
- Le sens et le montant d'un solde de l'axe « Et le déficit ? » se lisent dans `sorties/axe_deficit.json`, jamais recomposés.
- On ne réécrit jamais une ligne datée (tables `corrections` et `historique`) : on en ajoute une.

## Faire une mise à jour

1. Lire la source et l'archiver avec `travail/outils/archiver_copies.py` (copie dans le dépôt privé, cloné à côté ; index et empreinte ici). Ajouter sa ligne à la table `sources`.
   - Lire une page web (décision de Nicolas du 21/12/2026 ; même règle pour la production, la veille et la mise à jour du samedi, agents compris). D'abord l'outil de lecture. Téléchargement direct seulement si le robots.txt du site n'interdit l'accès ni aux robots en général, ni à ceux d'Anthropic (ClaudeBot, Claude-User, Claude-Web, anthropic-ai) : le vérifier avant d'ouvrir une page d'un site nouveau. Sinon (robots.txt qui exclut les robots d'Anthropic, lecture refusée par l'outil comme franceinfo, Légifrance ou les annexes du PLF, site qui ne se lit que dans un navigateur) : ouvrir la page dans le navigateur de Nicolas (Claude in Chrome ou navigateur intégré de l'app Claude) si la session en a, sans lui demander page par page ; sans navigateur, la noter « à ouvrir à la main » avec son lien. Une page lue ainsi compte comme lue, y compris pour le verrou de fusion de la mise à jour du samedi. Jamais de cache, d'archive, de copie ni de miroir, ni de changement d'agent utilisateur ; une page de vérification ou un CAPTCHA ne se contourne pas, même dans le navigateur. Une page exclue des robots d'Anthropic s'archive en extrait recopié, signalé comme tel.
2. Saisir : une ligne de `mesures`, sa ligne de `montants_annonces` (une annonce modifiée est une nouvelle ligne, l'ancienne reçoit `remplace_par`), au besoin un repère dans `reperes`, celui de la mesure type (`mesures_types`). Une lecture que les règles générales ne donnent pas va dans `lectures`.
3. Programme nouveau, calcul de l'auteur nouveau ou dont le détail manque : il se fait deux fois, séparément, et les écarts se rapprochent un par un.
4. Texte de détail d'une mesure, dans l'ordre : ce que dit le candidat, le repère et sa source, « Nous comptons X Md€ » et pourquoi, l'autre hypothèse, « Historique : » en dernière phrase. Le même texte dans `mesures.traitement_publie` et `fiches_lignes.traitement_texte`.
5. Ajouter l'entrée de la table `corrections`. Au premier lot d'un jour nouveau : `date_mise_a_jour` dans `gabarits/jeu_cadre.json`, première phrase de la section « Corrections » de `rapport.md`, ligne de l'annexe F dans `historique`. « État au » ne bouge qu'à la lecture d'un document de candidat.
6. Rejouer et publier :

       sh chaine.sh --sans-site        # lire sorties/releve_changements.md : chaque résultat qui bouge a sa cause
       python3 controle/controle_historique.py sorties/rapport/rapport.md controle/reference/controle_historique_ref.json --ecrire
       sh chaine.sh                    # demande Node 22 et, une fois par clone, cd web && npm ci
       python3 controle/releve_changements.py --publier

   Un contrôle en échec arrête tout. Puis commit, chaîne rejouée après `--publier`, et demande de fusion (« Publier »).

## Textes publics

- « Choix de l'auteur du <date> ». Aucun numéro de lot, code de ligne ni note de travail à l'écran.
- « Retenu » plutôt que « au bout favorable », « autre hypothèse » plutôt que « autre bout ». Décimale à virgule.
- Les heures se lisent à l'horloge (`TZ=Europe/Paris date`), jamais de tête.

## Tenir ces consignes courtes

- Une consigne ne s'ajoute qu'à la deuxième fois qu'une même erreur se produit ; la première fois, on corrige et on l'écrit au journal. Exception : ce qui touche un chiffre publié ou l'égalité de traitement entre candidats reçoit un contrôle bloquant dès la première fois.
- Toute consigne ajoutée en remplace ou en fusionne une autre, ou dit en une ligne pourquoi aucune ne peut partir. Le compte rendu donne le nombre de consignes ajoutées et retirées.
- À chaque mise à jour de données, la production retire les consignes devenues fausses, redondantes avec un contrôle ou liées à un incident clos, après le contre-avis d'un agent sans contexte, et les liste dans son compte rendu. La méthode et les précédents du registre ne sont pas concernés.
- Une note de travail appliquée (suggestion, point d'étape) est supprimée par la session qui l'a appliquée, une fois ses décisions recopiées au journal.

Ce qui reste à résorber dans le dépôt : `travail/dettes.md`.
