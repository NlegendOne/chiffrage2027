# chiffrage2027

Mesure de l'impact économique des programmes des candidats à l'élection présidentielle française de 2027.

Ce dépôt porte le jeu de données, les scripts de calcul et de contrôle, et les générateurs du rapport, des deux pages interactives (« Le budget », « Et pour moi ? ») et du site **https://chiffrage2027.fr**.

chiffrage2027.fr est édité par son auteur, Nicolas Langlois d'Estaintot, sans financement ni commanditaire (mentions légales et déclaration d'intérêts sur le site). Le site n'a de lien avec aucun autre site, comparateur ou média au nom voisin. Le travail est fait avec l'assistance d'une IA (Claude), sous la décision de l'auteur : qui décide quoi est dit dans `CLAUDE.md` (règle 7) et sur le site, section « Qui a fait ce travail ».

## Ce que fait le dossier

Pour chaque candidat, le dossier relit le programme, chiffre l'effet des mesures sur le solde public en 2032 et sur le revenu de six ménages types, et confronte les chiffres annoncés à des repères publics. Les règles sont les mêmes pour tous les candidats et sont fixées avant de voir les résultats :

- ce que dit le candidat, ce que disent les tiers (avec la source et l'année) et l'analyse de l'auteur (marquée « calcul de l'auteur ») sont toujours distingués ;
- chaque chiffre est daté et sourcé, les sources primaires passant avant la presse ;
- une donnée introuvable est notée « non trouvé », jamais estimée ;
- chaque calcul est refait par un second calcul écrit sans voir le premier ;
- tout changement de méthode est daté et justifié dans le journal.

La méthode complète est sur https://chiffrage2027.fr/methode/ (texte de référence : `travail/methode.md`). Les corrections apportées depuis la première publication sont datées sur https://chiffrage2027.fr/corrections/.

## Ce que contient le dépôt

Depuis le 06/12/2026, le dossier est construit sur des tables : les données collectées vivent dans `donnees/`, tout le reste en est généré.

| Chemin | Contenu |
|---|---|
| `donnees/` | Les tables (CSV) : candidats, sources, mesures types, repères, mesures, montants annoncés, lectures propres à une ligne, variantes, transparence, ménages, paramètres de méthode, historique daté, corrections, décisions. Schéma dans `schema.json`, mode d'emploi et règles de calcul dans `LISEZ-MOI.md`. |
| `moteur/` | Le calcul principal : `grille.py` (règles de la méthode, sans aucun montant), `menages.py` (appel du simulateur), `jeu.py` (assemblage du jeu publié), `calculer.py` (écrit les sorties), `tables.py` (lecture et vérification des tables). |
| `simulateur/` | Le simulateur des ménages : `moteur.py`, son portage `moteur.js` (embarqué dans « Et pour moi ? »), le second calculateur `calc2/`, les validations `valid/`. |
| `controle/` | Les contrôles bloquants : tables, second calcul écrit sans voir le premier et son rapprochement, pages, rapport, phrases rédigées, historique, statuts des sources, relevé des changements. |
| `gabarits/` | Les gabarits : rapport et version grand public (`rapport/`, texte rédigé et blocs `[[...]]` remplis depuis les sorties), pages, feuilles de style, site, cadre du jeu de données. |
| `generation/` | Les générateurs : pages (`pages/`), rapport (`rapport.py`), site et adresses datées (`site/`). |
| `sorties/` | Ce que la chaîne produit : grille calculée, jeu de données publié, rapport, pages, relevé des changements, relevés de contrôle. Rien n'y est écrit à la main. |
| `web/` | L'interface du site (Nuxt 4, Nuxt UI 4) : elle lit la sortie du générateur du site et écrit les pages courantes de `site/`, puis les rejoue contre les pages d'origine (`web/LISEZ-MOI.md`). |
| `site/` | Le site publié, tel qu'il est servi, avec chaque version de données à son adresse datée (`/versions/AAAA-MM-JJ/`). Tout commit sur `main` est publié sur chiffrage2027.fr (Cloudflare Workers, réglages dans `wrangler.jsonc`). |
| `migration/` | Les outils joués une fois le 06/12/2026 pour passer aux tables, le catalogue des mesures types (deux relevés et leur rapprochement) et la porte de contrôle (`porte_de_controle.md`). Ils sont gardés comme trace : ils lisaient l'ancienne chaîne et ne se rejouent pas. |
| `travail/` | Le dossier de travail de la production : méthode (`methode.md`), journal (`journal_projet.md`), registre des arbitrages (`registre_arbitrages.md`), relevés des mises à jour (`releves/`), veille, contrôles datés et seconds calculs (`controle/`), fiches et notes de lecture par candidat et index daté des copies de sources (`sources/`), outil d'archivage des copies (`outils/archiver_copies.py`), polices des captures de contrôle (`polices2/`). |
| `CLAUDE.md` | Les consignes de travail de la production : règles de fond, délégation des arbitrages, mode d'emploi d'une mise à jour. Les dettes connues sont dans `travail/dettes.md`. |

## Comment un chiffre arrive sur le site

1. Une donnée est saisie dans une table de `donnees/` : un montant annoncé par un candidat, un repère rattaché à une mesure type, un paramètre de méthode. Une donnée introuvable reste vide.
2. Le moteur applique les règles de la méthode, les mêmes pour tous. Quand une ligne demande une lecture que les règles générales ne donnent pas, cette lecture est une ligne de la table `lectures`, avec son motif.
3. Un second calcul, écrit sans voir le premier, doit donner les mêmes soldes, lettres et écarts.
4. Le rapport, les pages et le site sont générés. Les phrases rédigées gardent leurs nombres en toutes lettres : un contrôle arrête la chaîne si un nombre d'une phrase n'existe pas dans les sorties.
5. Un relevé des changements dit quelles lignes, quels soldes et quelles lettres bougent, et pourquoi.

## Rejouer la chaîne

Il faut Python 3 (bibliothèque standard, plus `markdown` pour le site), Node.js (portage du simulateur) et, pour les contrôles des pages, Playwright avec Chromium (`pip install playwright markdown`, puis `playwright install chromium`).

    sh chaine.sh --sans-site    # contrôles, calcul, second calcul, pages, rapport, relevé des changements
    sh chaine.sh                # la même chose, puis écrit site/ et l'adresse datée

La chaîne se lance depuis n'importe quel dossier, sans chemin en dur. Elle s'arrête au premier contrôle en échec. Rejouée deux fois sans changer les tables, elle donne les mêmes fichiers.

Ce qu'il faut savoir avant de s'y fier :
- les textes rédigés (fiches, annexe A, remarques) portent des nombres écrits par leurs auteurs ; ils ne sont pas calculés, ils sont contrôlés ;
- neuf lignes de l'annexe A du rapport gardent un texte un peu plus récent que celui des tables ; elles sont listées avec leur motif dans `gabarits/rapport/retouches.csv` ;
- la table `lectures` liste ce que les règles générales ne redonnent pas, chacune avec son motif ; les asymétries relevées par la migration (`migration/porte_de_controle.md`) ont été corrigées ou documentées le 06/12/2026 ;
- les sources reprises de la version du 05/12/2026 n'ont pas toutes leur copie archivée rattachée dans la table `sources` ; le contrôle des tables en donne le compte et refuse toute source nouvelle sans copie ;
- la chaîne lit trois choses hors des tables : le registre des arbitrages (`travail/registre_arbitrages.md`, recopié dans la table `decisions`), l'index des empreintes (`travail/sources/archives/empreintes.csv`) et les polices des captures (`travail/polices2/`) ;
- les autres dettes connues sont listées dans `travail/dettes.md`.

## Ce que le dépôt ne contient pas

- **Les copies des sources.** Les documents lus restent à leurs auteurs ; le dépôt donne leur adresse, leur date de lecture et leur empreinte (voir « Sources » plus bas).
- **L'ancienne chaîne de calcul et l'historique d'avant l'ouverture.** Jusqu'au 06/12/2026, le dossier était produit par une suite de scripts ; elle a servi de référence à la migration en tables (`migration/porte_de_controle.md`) et ne tourne plus. Ce dépôt a été ouvert le 08/12/2026 par un commit unique ; l'ancienne chaîne et l'historique antérieur sont gardés dans une archive privée. Le journal, le registre et les relevés citent parfois ses fichiers (`travail/synthese/…`, `travail/outils/…`, `travail/out…`).
- **Les documents de travail de l'auteur.** Le journal et le registre renvoient à des fichiers nommés `claude/…` (état et ordre de travail, dossiers d'arbitrage) : ce sont des notes de travail, non publiées. Les décisions qu'ils préparent sont, elles, datées dans le journal, le registre et la page Méthode du site.

## Données ouvertes

Les tables de `donnees/`, leur schéma, la grille calculée et le jeu publié sont aussi servis tels quels par le site, à l'adresse stable https://chiffrage2027.fr/donnees/ (index : `index.json` ; mode d'emploi : `LISEZ-MOI.md`), sous licence CC BY 4.0. Les mêmes fichiers sont référencés sur data.gouv.fr : https://www.data.gouv.fr/datasets/6b22b19bb9d482561688febd. Le fichier https://chiffrage2027.fr/llms.txt explique aux outils d'IA comment lire et citer les verdicts. Script : `generation/donnees_ouvertes.py` ; contrôles : `controle/controle_llms.py`.

## Licences

Ce dépôt porte deux licences, selon la nature du contenu.

| Contenu | Licence |
|---|---|
| Données (tables, jeux JSON et CSV), méthode, rapport, textes des pages et des fiches, visuels générés | [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/deed.fr) (CC BY 4.0), texte complet dans `LICENSE-CC-BY-4.0.txt` |
| Code (scripts de calcul et de contrôle, générateurs du rapport, des pages et du site) | MIT, texte dans `LICENSE` |
| Polices Archivo et Libre Franklin (`site/polices/`, `gabarits/site/polices/`, `travail/polices2/`) | SIL Open Font License 1.1, fichiers `OFL*.txt` à côté des polices. Elles ne sont pas couvertes par les deux licences ci-dessus. |
| Code tiers servi au navigateur par le site (`site/_nuxt/`, icônes) | Licences de ses auteurs (MIT, ISC), listées paquet par paquet avec leur texte dans `site/licences-tiers.txt`, écrit à chaque construction par `web/scripts/publier.mjs`. Il n'est pas couvert par les deux licences ci-dessus. |

### Comment citer

Toute réutilisation des données ou des textes doit mentionner :

> chiffrage2027.fr, Nicolas Langlois d'Estaintot, données au [date de la version utilisée], CC BY 4.0

avec un lien vers https://chiffrage2027.fr et l'indication des modifications éventuelles.

La licence n'autorise pas à laisser entendre que l'auteur approuve une réutilisation ou une version modifiée (CC BY 4.0, section 2(a)(6)). Seuls https://chiffrage2027.fr et ce dépôt font foi.

### Sources

Les documents lus (programmes, articles, rapports, études) restent la propriété de leurs auteurs et ne sont pas redistribués ici. Pour chacun, le dépôt donne l'adresse d'origine, la date de lecture et l'empreinte SHA-256 de la copie lue (`travail/sources/archives/*/INDEX.md` et `travail/sources/archives/empreintes.csv`). L'empreinte permet de vérifier qu'un document retrouvé ailleurs est bien celui qui a été lu.

### Signaler une erreur

Une erreur, une annonce oubliée, une règle contestée : [ouvrir un signalement](https://github.com/NlegendOne/chiffrage2027/issues/new/choose) avec l'un des trois formulaires (un point par issue, avec sa source), ou écrire à contact@chiffrage2027.fr pour ne pas le rendre public. Procédure complète : https://chiffrage2027.fr/signaler/ et `CONTRIBUTING.md`.
