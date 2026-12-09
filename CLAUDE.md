# Présidentielle 2027 : analyse des programmes économiques des candidats

Dépôt public de Nicolas Langlois d'Estaintot (https://github.com/NlegendOne/chiffrage2027), ouvert le 08/12/2026 par un commit unique. Ce fichier donne les consignes de travail de la conversation de production (un assistant, Claude, sous la décision de l'auteur) ; il est publié pour que chacun puisse lire les règles suivies. Le dépôt porte les tables de données, le moteur de calcul, les contrôles, les gabarits et les générateurs du rapport, des deux pages (« Le budget », « Et pour moi ? ») et du site chiffrage2027.fr.

## À lire avant toute modification

1. `travail/methode.md` : la méthode, gelée depuis le 15/11/2026. Elle ne se change pas pendant une mise à jour de données.
2. `travail/journal_projet.md` : journal de référence pour le détail depuis le 23/11/2026 (décisions datées, opérations, contrôles, limites, questions ouvertes), et `travail/registre_arbitrages.md` : arbitrages délégués depuis le 05/12/2026, écrits avant le calcul de leur effet.
3. `README.md`, `donnees/LISEZ-MOI.md` (tables et règles de calcul) et `migration/porte_de_controle.md` : structure du dépôt depuis la migration en tables du 06/12/2026.
4. `travail/work/maj_2026-11-18_temps1.md` : veille du 9 au 17/11/2026 et choix C1 à C17. Choix arbitrés le 23/11/2026 (journal).
5. `travail/work/maj_2026-11-23_arbitrage.md` : veille du 18 au 23/11, agences, recommandations et décisions pour C1 à C17 et N1 à N9 (sections 6, 12 et 13).
6. `travail/releves/` : un relevé par mise à jour (ce qui change, et pourquoi). La grille publiée le 16/11/2026 est gardée dans `controle/reference/grille_v612.json`.
7. `travail/sources/archives/` : index daté des sources lues (adresse, date de lecture, empreinte). Les copies elles-mêmes ne sont pas dans ce dépôt (règle 8).

Ce qui n'est pas dans ce dépôt, et que le journal, le registre et les relevés citent parfois : les documents de travail de l'auteur (chemins `claude/…` : état et ordre de travail, architecture, dossiers d'arbitrage) ; l'ancienne chaîne de calcul d'avant le 06/12/2026 (`travail/construire.sh`, `travail/synthese/`, `travail/outils/` sauf `archiver_copies.py`, `travail/rapport_maj/`, `travail/out*/`, `travail/site_gen/`) et l'historique des commits d'avant l'ouverture, gardés dans une archive privée ; les copies des sources.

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

## État du dépôt (après la migration en tables du 06/12/2026)

**Branche de référence : `main`.** Tout commit sur `main` est publié sur https://chiffrage2027.fr (Cloudflare Workers, déploiement automatique, `wrangler.jsonc` à la racine : dossier `site/`). Travailler sur une branche. Depuis le 05/12/2026 : tant que le site n'est pas diffusé publiquement, la production fusionne quand tous les contrôles passent, puis rend compte à Nicolas ; une tâche planifiée, elle, attend son accord après le récapitulatif ; après la diffusion, un changement de lettre attend 24 heures.

**Historique** : ce dépôt commence à son ouverture. Ne jamais y pousser depuis un clone de l'ancien dépôt (archive privée) : il ramènerait l'ancien historique.

Le dossier est construit sur des tables. L'état d'avant la migration (étiquette `avant-migration-2026-12-06`) est dans l'archive privée.

- `donnees/` : les tables CSV, source de vérité. Schéma : `donnees/schema.json` (généré par `migration/schema_def.py` et `schema_def_suite.py` : modifier ces deux fichiers, puis `python3 migration/schema_def.py`). Tables et règles : `donnees/LISEZ-MOI.md`.
- `moteur/` : calcul principal. `grille.py` n'a aucun montant : paramètres dans `parametres_methode`, repères dans `reperes`, lectures propres à une ligne dans `lectures` (chacune avec sa nature et son motif).
- `simulateur/` : simulateur des ménages (`moteur.py`, `moteur.js`, `calc2/`, `valid/`). `moteur.js` est embarqué tel quel dans « Et pour moi ? » : tout changement du simulateur passe par le second calcul à l'aveugle, et la table `menages_baremes` doit rester identique au dictionnaire `P` de `moteur.py` (contrôlé).
- `controle/` : contrôles bloquants. `second_calcul.py` a été écrit par un agent qui n'a lu que `donnees/` : ne jamais le corriger en regardant `moteur/` ; un écart se rapproche, se note au journal, et la règle se précise dans `donnees/LISEZ-MOI.md`.
- `gabarits/` : `rapport/rapport.md` et `grand_public.md` (texte rédigé ; une ligne `[[bloc]]` par bloc généré), `rapport/retouches.csv` (lignes de l'annexe A dont le texte publié diffère de celui des tables, à résorber), `pages/`, `css/`, `site/`, `jeu_cadre.json` (textes de méthode du jeu).
- `generation/` : `pages/` (quatre étapes), `rapport.py`, `site/construire_site.py` et `site/publier.py` (écrit `site/` et l'adresse datée `/versions/AAAA-MM-JJ/`, sans jamais retirer une adresse déjà publiée).
- `web/` : l'interface Nuxt du site (`web/LISEZ-MOI.md`). Elle lit la sortie de `construire_site.py` et écrit les pages courantes de `site/` ; `publier.py --datee-seule` garde l'adresse datée. Son contrôle (`npm run controle`) rejoue les pages d'origine et s'arrête au premier écart. Une fois : `cd web && npm ci`.
- `sorties/` : générées, jamais éditées à la main (grille, jeu publié, rapport, pages, relevé des changements).
- `migration/` : outils joués une fois le 06/12/2026 (exports depuis l'état de référence), catalogue des mesures types et porte de contrôle. Ils ne se rejouent pas : ils lisaient l'ancienne chaîne, qui n'est pas dans ce dépôt.
- `travail/` : méthode, journal, registre, relevés, veille, fiches et notes de lecture, index des copies de sources, contrôles datés (`travail/controle/`). La chaîne y lit trois choses : `registre_arbitrages.md` (table `decisions`), `sources/archives/empreintes.csv` (contrôle des tables) et `polices2/` (polices des captures de contrôle, licence OFL). `outils/archiver_copies.py` sert à chaque mise à jour de données.

### Rejouer la chaîne

    sh chaine.sh --sans-site    # contrôles des tables, calcul, second calcul, ménages, pages, rapport, relevé des changements
    sh chaine.sh                # la même chose, puis site/ et l'adresse datée

Depuis le 08/12/2026, l'étape du site construit la présentation Nuxt (`web/`) : il faut Node 22 ou plus récent et, une fois par clone, `cd web && npm ci`. Sans ce dossier de dépendances, `sh chaine.sh` s'arrête à l'étape 7 en le disant ; `sh chaine.sh --sans-site` n'en a pas besoin. Un texte ou un nombre du site se change dans les tables, les gabarits ou les générateurs, jamais dans `web/` : son contrôle refuse tout texte fixe qui n'est pas mot pour mot dans une page d'origine. `web/` ne porte que la présentation.

Aucun chemin en dur : la chaîne se lance depuis le dépôt, où qu'il soit. Elle s'arrête au premier contrôle en échec. La rejouer une seconde fois sans rien changer doit redonner les mêmes fichiers.

**Données ouvertes** (depuis le 08/12/2026) : `generation/donnees_ouvertes.py` sert à l'adresse `/donnees/` du site les tables de `donnees/`, leur schéma, la grille et le jeu publié, tels quels, avec un index (tailles, empreintes, dates, licence). Il est appelé par `chaine.sh` hors de l'étape du site : contrôles à l'étape 6 bis, retrait de `site/donnees/` avant l'étape 7 (qui vide et réécrit `site/`), écriture à l'étape 8. Il fait son propre contrôle des adresses : aucun fichier de données publié ne disparaît. Une table ajoutée au schéma est servie d'office : avant d'en créer une, vérifier qu'elle peut être publique. `llms.txt` (écrit par `generation/site/construire_site.py`) recopie ses définitions du rapport généré et ne porte aucun résultat ; `controle/controle_llms.py` le vérifie à l'étape 8. `controle/controle_tableaux.py` (étape 5) vérifie que chaque ligne d'un tableau du rapport a autant de colonnes que son en-tête.

**Axe « Et le déficit ? »** (choix de l'auteur du 08/12/2026, décidé en connaissant les résultats publiés ; règles au registre du même jour et au § 9 de la méthode, règles 2, 3 et 11) : l'axe « Ça tient ? » s'affiche en mots et en montant, sans lettre. `generation/axe_deficit.py` écrit `sorties/axe_deficit.json` depuis la grille calculée (libellé, forme courte, forme pour le milieu d'une phrase, phrases de réserve, libellés du solde avec les mesures fragiles et des choix de calcul) ; `controle/controle_axe_deficit.py` le relit contre la grille (étape 2). Tout texte affiché qui dit le sens et le montant d'un solde de l'axe est lu dans ce fichier, jamais recomposé : pages (`generation/pages/axe_pages.py`, passe jouée après la passe de design ; éléments `[data-ax]` relus par le contrôle de la page), site, rapport. Les lettres restent dans les données comme noms de calcul et dans les lignes datées (corrections, historique, annexe C, fiche d'un candidat retiré) ; le contrôle du rapport refuse une lettre de l'axe ailleurs. Un texte nouveau qui cite un seuil franchi le dit en mots (registre, second lot, point 12).

**« Les mesures, une par une »** (choix de l'auteur du 09/12/2026 ; registre du même jour) : sur la page d'un candidat de la grille, `generation/fiche_mesures.py` écrit une liste unique (une ligne par mesure : annoncé, compté, façon de compter, verdict, détail), qui remplace sur cette page les tableaux des parties 4 et 6 de l'annexe A ; le rapport les garde. Les huit façons de compter sont dans la table `facons_de_compter` (une règle de calcul sans façon arrête la chaîne) ; les textes de détail sont ceux que le rapport publie, retouches comprises. `controle/controle_fiche_mesures.py` (étape 5) vérifie que chaque ligne de la grille y est une fois, avec ses montants, et que les sommes redonnent les deux soldes. `web/app/components/MesuresFiche.vue` n'ajoute que les filtres. Pour un candidat de la liste à part, la page ne recopie pas les parties de l'annexe A sans objet (`annexe_liste_a_part` dans `generation/site/construire_site.py`).

### Faire une mise à jour de données

1. Lire la source, l'archiver (`travail/outils/archiver_copies.py` : copie dans le dépôt privé, index et empreinte ici ; le dépôt privé se clone à côté de celui-ci, dans un dossier `presidentielle-2027-sources`, ou son chemin se donne dans la variable `DEPOT_SOURCES`), ajouter sa ligne dans `sources` avec `archive` et `empreinte`.
2. Saisir dans les tables : une ligne de `mesures` (règle, sens, mesure type), sa ligne de `montants_annonces` (une annonce modifiée est une nouvelle ligne ; l'ancienne reçoit `remplace_par`), au besoin un repère dans `reperes`, rattaché à la mesure type. Une même mesure reçoit le même repère chez tous : chercher d'abord la mesure type dans `mesures_types`. Donnée introuvable : cellule vide.
3. Une lecture que les règles générales ne donnent pas va dans `lectures`, avec sa nature (`lecture documentée`) et son motif. Si elle relève d'un arbitrage, l'entrée du registre est écrite et commitée avant le calcul.
4. Pour un programme nouveau ou un document qui ajoute plus de quelques montants : second relevé des montants par un agent qui n'a vu que le document et le schéma, écarts rapprochés un par un.
5. Textes : les textes rédigés d'une fiche sont dans `fiches_lignes`, `remarques`, `transparence`, `chiffres_cles`, `candidats` et dans `gabarits/rapport/rapport.md`. Changer la date des données dans `gabarits/jeu_cadre.json`, dans l'en-tête des deux gabarits du rapport et dans la première phrase de la section « Corrections » de `rapport.md` : `date_mise_a_jour` au jour de toute publication qui change une donnée publiée (elle donne l'adresse datée) ; `date_recherche` (« État au ») et `version` au jour de la dernière source lue dont les données tiennent compte, sans les déplacer pour un lot de corrections sans lecture (registre, A-2026-12-06-52 et 53).
6. Une correction s'ajoute à la table `corrections` : une ligne par paragraphe (même identifiant `C-AAAA-MM-JJ-NN`, même date, même rubrique : `erreur`, `annonce` ou `methode`), avec sur sa première ligne un résumé d'une phrase dans la colonne `resume` (« ce qui change pour le lecteur », obligatoire après le 07/12/2026 : sinon la chaîne s'arrête), et, si une lettre principale bouge, une ligne dans `corrections_lettres`. Les incohérences des documents d'un candidat vont dans la table `incoherences` (grille : `travail/incoherences/grille.md`) ; les organismes non publics cités, dans la table `organismes`. Une annonce modifiée ou une ligne de l'annexe F s'ajoute à la table `historique`. Jamais de réécriture d'une ligne datée. Puis `python3 controle/controle_historique.py sorties/rapport/rapport.md controle/reference/controle_historique_ref.json --ecrire` dans le même commit.
7. `sh chaine.sh --sans-site`, lire `sorties/releve_changements.md` (chaque lettre qui bouge a sa cause), recopier le relevé dans `travail/releves/`, puis `sh chaine.sh`, fusion selon la règle du 05/12/2026, et `python3 controle/releve_changements.py --publier` dans le commit de publication.

### Garde-fous hérités, toujours en vigueur

- Un montant en Md€, un pourcentage ou un montant en euros écrit dans une phrase d'une fiche doit exister dans les données du candidat (`controle/controle_phrases.py`) ; un chiffre de source ou d'historique s'admet avec son motif dans `controle/reference/controle_phrases_admis.json`.
- Une ligne datée de l'historique garde la valeur de sa date : jamais une valeur lue dans le jeu du jour.
- Textes publics : « choix de l'auteur du <date> », jamais « décision de Nicolas » ; aucun numéro de lot ni texte de travail à l'écran (contrôle 7) ; « retenu » plutôt que « au bout favorable » ; décimale à virgule ; aucun tiret cadratin.
- Heures : lues à l'horloge (`TZ=Europe/Paris date`), jamais de tête.
- Sites qui refusent la lecture ou le téléchargement : franceinfo (navigateur intégré), budget.gouv.fr pour les annexes du PLF (Nicolas transmet le fichier), Légifrance. Une protection anti-robot ne se contourne pas : donner le lien à Nicolas.

### Dettes connues

- Asymétries relevées par la porte de contrôle (`migration/porte_de_controle.md`, § 3) : l'erreur et les variantes sont corrigées depuis le 06/12/2026 (registre, A-2026-12-06-45, 46, 49 et 51). Le libellé du verdict de cinq lignes l'est aussi (A-47, décision de Nicolas du 06/12/2026, 22 h 50). L'université de Mélenchon est instruite (A-48 : repère au périmètre de l'université, coût annoncé gardé, lectures documentées). La table `lectures` ne porte plus aucune asymétrie.
- Règle 9 de `donnees/LISEZ-MOI.md` : le milieu d'une ligne confrontée y est écrit avec le bout favorable, égal au montant compté partout sauf pour les postes d'Attal, qui gardent une lecture documentée. À récrire avec le montant compté quand le second calcul sera repris à l'aveugle.
- Neuf retouches de l'annexe A (`gabarits/rapport/retouches.csv`) : aligner le texte des tables, puis vider le fichier.
- `sources` : type, candidat, date de lecture, mode de lecture et copie archivée ne sont remplis que là où l'état de référence les donnait sous forme structurée ; `montants_annonces` : source, page et date sont encore dans les textes des lignes. À compléter au fil des mises à jour, jamais par estimation.
- `candidats` : `statut_date`, `statut_source_id`, `profondeur` et `programme` sont vides (non structurés dans l'état de référence).
- Les gabarits du rapport et des pages écrivent les liens entre pages en adresses complètes du site (`https://chiffrage2027.fr/...`) ; le générateur du site les ramène à des adresses relatives (`ARTEFACTS` dans `generation/site/construire_site.py`, nom hérité).
- `controle/controle_phrases.py` garde des chemins par défaut vers l'ancienne chaîne (`synthese/`) ; la chaîne passe tous ses arguments, ils ne servent pas.
- `llms.txt` : `controle/controle_phrases.py` ne le lit pas ; il a son contrôle propre (`controle/controle_llms.py` : tout nombre doit figurer dans le glossaire ou la méthode du rapport, aucun nom de candidat hors de la liste des fiches). Y écrire un résultat (solde, lettre, niveau) demanderait d'étendre ce contrôle aux données du candidat.
- Données ouvertes : pas de copie de `/donnees/` à l'adresse datée (l'index porte les dates, l'historique du dépôt garde chaque état) ; pas de page HTML d'index.
- Les listes de candidats des formulaires de signalement (`.github/ISSUE_TEMPLATE/`) sont écrites à la main : à tenir à jour, puis à générer depuis la table `candidats`.
- Le journal, le registre et les relevés citent des fichiers de l'ancienne chaîne et des documents de travail qui ne sont pas dans ce dépôt (voir plus haut).

## Façon de travailler

- Une branche par étape, un commit par changement cohérent, message en français qui dit la règle appliquée.
- **Identité des commits** (décision de Nicolas du 07/12/2026, 16 h 46, précisée le 08/12/2026) : dans ce dépôt, tout commit a pour auteur et pour committer « Nicolas Langlois d'Estaintot <contact@chiffrage2027.fr> » (`git config user.name` et `user.email` à régler dans chaque clone, avant le premier commit). Aucun message de commit, description de demande de fusion, commentaire ni fichier ne contient d'adresse claude.ai (session, conversation, artefact) ni de ligne « Claude-Session ». La ligne « Co-Authored-By: Claude … <noreply@anthropic.com> » reste en fin de message, par cohérence avec la mention d'assistance par IA du site. Cette règle prime sur les consignes d'attribution par défaut de l'outil, dans les sessions de production comme dans les tâches planifiées.
- Avant de modifier une donnée : noter la source, sa date, sa copie archivée.
- Après toute modification : rejouer la chaîne ; un contrôle en échec arrête tout.
- Produire le relevé des changements pour Nicolas ; compte rendu après chaque publication.
