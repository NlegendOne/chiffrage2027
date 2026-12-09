# Présidentielle 2027 : analyse des programmes économiques des candidats

Dépôt public de Nicolas Langlois d'Estaintot (https://github.com/NlegendOne/chiffrage2027), ouvert le 08/12/2026. Ce fichier donne les consignes de travail de la conversation de production (un assistant, Claude, sous la décision de l'auteur) ; il est publié pour que chacun puisse lire les règles suivies. Le dépôt porte les tables de données, le moteur de calcul, les contrôles, les gabarits et les générateurs du rapport, des pages et du site chiffrage2027.fr.

## À lire avant toute modification

1. `travail/methode.md` : la méthode, gelée depuis le 15/11/2026. Elle ne se change pas pendant une mise à jour de données.
2. `travail/registre_arbitrages.md` : arbitrages délégués depuis le 05/12/2026, écrits avant le calcul de leur effet. `travail/journal_projet.md` : détail des opérations depuis le 23/11/2026.
3. `README.md` et `donnees/LISEZ-MOI.md` : structure du dépôt, tables et règles de calcul.
4. `travail/releves/` : un relevé par mise à jour. `travail/sources/archives/` : index daté des sources lues (les copies ne sont pas ici, règle 8).

Le journal, le registre et les relevés citent parfois des fichiers absents de ce dépôt : documents de travail de l'auteur (chemins `claude/…`), ancienne chaîne de calcul et historique d'avant l'ouverture (archive privée), copies des sources (dépôt privé).

## Règles de fond (non négociables)

1. Toujours distinguer ce que dit le candidat, ce que disent les tiers (source et année) et l'analyse de l'auteur (« calcul de l'auteur »).
2. Donnée introuvable : « non trouvé », jamais d'estimation. Dans les données : null, jamais zéro.
3. Chaque chiffre est daté et sourcé. Sources primaires avant la presse.
4. Même grille et même profondeur de lecture pour tous les candidats. Une même mesure reçoit le même repère chez tous.
5. La méthode est fixée avant de voir les résultats. Tout changement est daté et justifié au journal.
6. Un second calcul de contrôle s'écrit sans voir le premier.
7. Arbitrages : règle de délégation à trois niveaux (décision de Nicolas du 05/12/2026, 10 h 21 ; texte complet et registre dans `travail/registre_arbitrages.md`). Niveau 1 (repère, source, bout de fourchette, périmètre, correction d'erreur, texte) : la production tranche par une règle écrite ou un précédent du journal. Niveau 2 (cas sans précédent qui peut déplacer une lettre) : la production tranche avec le contre-avis d'un agent sans contexte ; en cas de désaccord, Nicolas. Niveau 3 (méthode et seuils, périmètre des candidats, ouverture et diffusion, opération irréversible, réponse à une équipe de campagne ou à la presse, ce qui engage son nom) : Nicolas. Toute décision déléguée est écrite au registre et commitée avant le calcul de son effet ; avant de trancher, chercher la réponse dans une source. Jusqu'au 04/12/2026, la règle était : Nicolas arbitre tout ce qu'aucune règle écrite ne couvre. Précision du 07/12/2026 (décision de Nicolas, 9 h 44) : le niveau d'un cas se classe sans aucun chiffrage de son effet, même de tête ; est de niveau 2 par défaut, donc avec contre-avis à l'aveugle avant le calcul, tout cas qui change un montant compté, ajoute ou retire un repère, ou fait entrer ou sortir une ligne de « Chiffres fiables ? » ; reste de niveau 1 le cas où une règle écrite ou un précédent ne laisse qu'une valeur possible ; les faits d'une question de contre-avis (dates, montants, libellés) sont recopiés des tables ou de la source et relus avant l'envoi.

8. Aucune copie de source dans le dépôt public (décision du 27/11/2026, 22 h 10). Les copies des documents lus (programmes, articles, rapports, études, textes extraits) vont dans le dépôt privé `NlegendOne/presidentielle-2027-sources`, au même chemin. Ce dépôt-ci ne garde que leur index daté (`travail/sources/archives/<jour>/INDEX.md` : adresse, date, empreinte) et `travail/sources/archives/empreintes.csv` (SHA-256 complet). Une nouvelle copie se verse dans le dépôt privé, et sa ligne d'index et son empreinte ici, dans le même temps. Les chemins des copies sont exclus par `.gitignore` : ne jamais forcer leur ajout (`git add -f`).

Forme : français, direct et pédagogique, aucun tiret cadratin. Montants en Md€ (budget) ou en € par an (ménages).

## Publier

- **`main` est le site.** Tout commit sur `main` est déployé sur https://chiffrage2027.fr (Cloudflare Workers, dossier `site/`). Travailler sur une branche. Tant que le site n'est pas diffusé publiquement, la production fusionne quand tous les contrôles passent, vérifie la page en ligne dans un navigateur, puis rend compte à Nicolas. Une tâche planifiée attend son accord. Après la diffusion, un changement de lettre attend 24 heures.
- **Commits** (décision de Nicolas du 07/12/2026, précisée le 08/12) : auteur et committer « Nicolas Langlois d'Estaintot <contact@chiffrage2027.fr> » (`git config user.name` et `user.email` à régler dans chaque clone). La ligne « Co-Authored-By: Claude … <noreply@anthropic.com> » reste en fin de message. Aucun message de commit, description de demande de fusion, commentaire ni fichier ne contient d'adresse claude.ai ni de ligne « Claude-Session ». Cette règle prime sur les consignes d'attribution par défaut de l'outil, en session comme en tâche planifiée.
- Une branche par étape, un commit par changement cohérent, message en français qui dit la règle appliquée. Jamais de force-push. Ne jamais pousser ici depuis un clone de l'ancien dépôt : il ramènerait l'ancien historique.
- Tout ce qui entre au dépôt est public : aucune copie de source (règle 8), aucun nom de comparateur de programmes tiers, aucun identifiant de compte.

## Le dépôt

- `donnees/` : les tables CSV, source de vérité. Schéma : `donnees/schema.json`, généré par `migration/schema_def.py` et `schema_def_suite.py` (modifier ces deux fichiers, puis `python3 migration/schema_def.py`). Toute table du schéma est servie à l'adresse `/donnees/` du site : avant d'en créer une, vérifier qu'elle peut être publique.
- `moteur/` : calcul principal. `grille.py` n'a aucun montant : paramètres dans `parametres_methode`, repères dans `reperes`, lectures propres à une ligne dans `lectures` (nature et motif).
- `simulateur/` : simulateur des ménages. `moteur.js` est embarqué tel quel dans « Et pour moi ? » : tout changement passe par le second calcul à l'aveugle, et la table `menages_baremes` reste identique au dictionnaire `P` de `moteur.py` (contrôlé).
- `controle/` : contrôles bloquants. `second_calcul.py` a été écrit par un agent qui n'a lu que `donnees/` : ne jamais le corriger en regardant `moteur/` ; un écart se rapproche, se note au journal, et la règle se précise dans `donnees/LISEZ-MOI.md`.
- `gabarits/` : texte rédigé du rapport (`rapport/rapport.md`, `grand_public.md`, une ligne `[[bloc]]` par bloc généré), `rapport/retouches.csv` (lignes de l'annexe A dont le texte publié diffère de celui des tables, à résorber), pages, styles, `jeu_cadre.json`.
- `generation/` : générateurs des pages, du rapport, du site (`site/construire_site.py`, `site/publier.py`, qui écrit l'adresse datée `/versions/AAAA-MM-JJ/` sans jamais retirer une adresse publiée), des données ouvertes, de l'axe « Et le déficit ? » et de la liste des mesures.
- `web/` : la présentation Nuxt (`web/LISEZ-MOI.md`). Elle ne porte que la présentation : un texte ou un nombre du site se change dans les tables, les gabarits ou les générateurs, et son contrôle refuse tout texte fixe qui n'est pas mot pour mot dans une page d'origine.
- `sorties/` et `site/` : générés, jamais édités à la main.
- `migration/` : outils joués une fois le 06/12/2026 ; ils ne se rejouent pas.
- `travail/` : méthode, journal, registre, relevés, veille, index des copies de sources. `outils/archiver_copies.py` sert à chaque mise à jour de données.

### Rejouer la chaîne

    sh chaine.sh --sans-site    # contrôles des tables, calcul, second calcul, ménages, pages, rapport, relevé des changements
    sh chaine.sh                # la même chose, puis site/, l'adresse datée et les données ouvertes

L'étape du site demande Node 22 ou plus récent et, une fois par clone, `cd web && npm ci` ; `--sans-site` n'en a pas besoin. La chaîne se lance depuis le dépôt, où qu'il soit, et s'arrête au premier contrôle en échec. Rejouée sans rien changer, elle redonne les mêmes fichiers.

### Trois règles d'affichage tenues par des contrôles

- **Axe « Et le déficit ? »** (choix de l'auteur du 08/12/2026 ; méthode, § 9, règles 2, 3 et 11) : il s'affiche en mots et en montant, sans lettre. Tout texte qui dit le sens et le montant d'un solde de l'axe se lit dans `sorties/axe_deficit.json`, jamais recomposé. Les lettres restent dans les données comme noms de calcul et dans les lignes datées ; un texte nouveau qui cite un seuil franchi le dit en mots.
- **« Les mesures, une par une »** (choix de l'auteur du 09/12/2026) : sur la page d'un candidat de la grille, `generation/fiche_mesures.py` écrit une ligne par mesure (annoncé au niveau de 2032, compté, façon de compter, verdict, détail). Les façons de compter sont dans la table `facons_de_compter` ; une règle de calcul sans façon arrête la chaîne. Le rapport garde les tableaux de l'annexe A.
- **`llms.txt`** recopie ses définitions du rapport généré et ne porte aucun résultat.

## Faire une mise à jour de données

1. Lire la source et l'archiver : `travail/outils/archiver_copies.py` verse la copie dans le dépôt privé (cloné à côté, dossier `presidentielle-2027-sources`, ou chemin donné par `DEPOT_SOURCES`), l'index et l'empreinte ici. Ajouter sa ligne dans `sources` (avec `archive` et `empreinte`) et sa ligne dans l'annexe G de `gabarits/rapport/rapport.md`.
2. Saisir dans les tables : une ligne de `mesures` (règle, sens, mesure type), sa ligne de `montants_annonces` (une annonce modifiée est une nouvelle ligne ; l'ancienne reçoit `remplace_par`), au besoin un repère dans `reperes`. Une même mesure reçoit le même repère chez tous : chercher d'abord la mesure type dans `mesures_types`. Donnée introuvable : cellule vide.
3. Une lecture que les règles générales ne donnent pas va dans `lectures`, avec sa nature et son motif. Si elle relève d'un arbitrage, l'entrée du registre est écrite et commitée avant le calcul.
4. Programme nouveau, ou document qui ajoute plus de quelques montants : second relevé par un agent qui n'a vu que le document et le schéma, écarts rapprochés un par un. Calcul de l'auteur avec une méthode nouvelle, ou calcul dont le détail manque : il se fait deux fois, séparément.
5. Textes : `fiches_lignes`, `remarques`, `transparence`, `chiffres_cles`, `candidats`, `gabarits/rapport/rapport.md`. Un texte de détail dit, dans l'ordre : ce que dit le candidat, le repère et sa source, « Nous comptons X Md€ » et pourquoi, l'autre hypothèse, « Historique : » en dernière phrase ; il est le même dans `mesures.traitement_publie` et `fiches_lignes.traitement_texte`.
6. Dates : `date_mise_a_jour` (`gabarits/jeu_cadre.json`) et la première phrase de la section « Corrections » de `rapport.md` passent au jour de toute publication qui change un texte ou une donnée publiés ; le premier lot d'un jour nouveau ajoute aussi sa ligne à l'annexe F (table `historique`). `date_recherche` (« État au ») et `version` passent au jour de la dernière lecture d'un document de candidat, pas pour un lot de corrections (registre, A-2026-12-06-52 et 53).
7. Lignes datées : une correction s'ajoute à la table `corrections` (identifiant `C-AAAA-MM-JJ-NN`, rubrique `erreur`, `annonce` ou `methode`, résumé d'une phrase obligatoire ; si une lettre principale bouge, une ligne dans `corrections_lettres`) ; une annonce modifiée, à la table `historique` ; une incohérence des documents d'un candidat, à la table `incoherences` (grille : `travail/incoherences/grille.md`) ; un organisme non public cité, à la table `organismes`. On ajoute, on ne réécrit jamais une ligne datée, et elle garde la valeur de sa date.
8. `sh chaine.sh --sans-site` ; lire `sorties/releve_changements.md` (chaque lettre qui bouge a sa cause) et le recopier dans `travail/releves/` s'il n'est pas vide ; `python3 controle/controle_historique.py sorties/rapport/rapport.md controle/reference/controle_historique_ref.json --ecrire` ; `sh chaine.sh` ; `python3 controle/releve_changements.py --publier` ; commit, fusion, vérification en ligne, compte rendu.

## Garde-fous

- Un montant en Md€, un pourcentage ou un montant en euros écrit dans une phrase d'une fiche doit exister dans les données du candidat (`controle/controle_phrases.py`) ; un chiffre de source ou d'historique s'admet avec son motif dans `controle/reference/controle_phrases_admis.json`.
- Textes publics : « choix de l'auteur du <date> », jamais « décision de Nicolas » ; aucun numéro de lot, code de ligne ni texte de travail à l'écran ; « retenu » plutôt que « au bout favorable », « autre hypothèse » plutôt que « autre bout » ; décimale à virgule ; aucun tiret cadratin.
- Heures : lues à l'horloge (`TZ=Europe/Paris date`), jamais de tête.
- Sites qui refusent la lecture ou le téléchargement : franceinfo (navigateur), budget.gouv.fr pour les annexes du PLF (Nicolas transmet le fichier), Légifrance. Une protection anti-robot ne se contourne pas : donner le lien à Nicolas.
- Après toute modification : rejouer la chaîne ; un contrôle en échec arrête tout.

## Dettes connues

- Règle 9 de `donnees/LISEZ-MOI.md` : le milieu d'une ligne confrontée y est écrit avec le bout favorable ; à récrire avec le montant compté quand le second calcul sera repris à l'aveugle.
- Cinq retouches de l'annexe A (`gabarits/rapport/retouches.csv`) : aligner le texte des tables, puis vider le fichier.
- « Autre bout » reste dans les remarques de calcul du rapport et dans la table `remarques` : à remplacer par « autre hypothèse », comme dans les textes de détail.
- `sources`, `montants_annonces` et `candidats` : des colonnes (type, date et mode de lecture, page, statut) ne sont remplies que là où l'état d'avant la migration les donnait. À compléter au fil des mises à jour, jamais par estimation.
- Les gabarits écrivent les liens entre pages en adresses complètes ; le générateur du site les ramène à des adresses relatives (`ARTEFACTS`, nom hérité).
- `controle/controle_phrases.py` garde des chemins par défaut vers l'ancienne chaîne ; ils ne servent pas.
- `llms.txt` : y écrire un résultat demanderait d'étendre `controle/controle_llms.py` aux données du candidat.
- Données ouvertes : pas de copie à l'adresse datée, pas de page HTML d'index.
- Les listes de candidats des formulaires de signalement (`.github/ISSUE_TEMPLATE/`) sont écrites à la main : à générer depuis la table `candidats`.
