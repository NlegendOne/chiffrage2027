# chiffrage2027.fr : données ouvertes

Les tables de données et les sorties calculées du site https://chiffrage2027.fr, servies telles quelles. État au 2026-12-19 ; dernière publication le 2026-12-21.

Licence : Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/deed.fr

Citer : « chiffrage2027.fr, Nicolas Langlois d'Estaintot, données au 2026-12-19, CC BY 4.0 », avec un lien vers https://chiffrage2027.fr et l'indication des modifications éventuelles.

Les mêmes fichiers sont référencés sur data.gouv.fr : https://www.data.gouv.fr/datasets/6b22b19bb9d482561688febd

## À lire avant de réutiliser

- https://chiffrage2027.fr/llms.txt : comment lire les verdicts, les deux soldes et les dates.
- https://chiffrage2027.fr/methode/ : les règles de calcul et de lecture, les mêmes pour tous les candidats.
- https://chiffrage2027.fr/corrections/ : toutes les corrections, datées.
- Une cellule vide (ou null) veut dire « donnée introuvable », jamais zéro.
- « calcul de l'auteur » : chiffre calculé par l'auteur, et non repris d'un candidat ou d'un tiers.
- Ces données ne constituent ni un classement, ni une note d'ensemble, ni une recommandation de vote. Citez un verdict mot pour mot, avec sa date et le lien vers la fiche du candidat.

## Fichiers

L'index complet (taille, empreinte SHA-256, nombre de lignes) est dans [index.json](index.json).

| Fichier | Contenu |
| --- | --- |
| [tables/parametres_methode.csv](tables/parametres_methode.csv) | Paramètres de méthode : valeurs de référence communes à tous les candidats (methode.md), chacune avec sa source et sa date. |
| [tables/candidats.csv](tables/candidats.csv) | Candidats du périmètre, dans l'ordre du jeu publié. Le statut de grille (grille, liste à part, retiré, hors grille) suit les règles du § 1 de la méthode. |
| [tables/sources.csv](tables/sources.csv) | Sources citées. Un identifiant n'est jamais réattribué. archive et empreinte : copie dans le dépôt privé presidentielle-2027-sources. |
| [tables/mesures_types.csv](tables/mesures_types.csv) | Catalogue commun des mesures types : un repère appartient à une mesure type, pas à un candidat. |
| [tables/reperes.csv](tables/reperes.csv) | Chiffres de comparaison. valeur_min et valeur_max en Md€ (grandeur de la mesure, sans signe), ou repère unitaire dont la valeur est un paramètre de méthode (parametre_methode x facteur, en € par unité). |
| [tables/mesures.csv](tables/mesures.csv) | Une ligne par mesure d'un candidat (ligne de la grille). regle : règle de la méthode appliquée ; sens : effet sur le solde public. |
| [tables/montants_annonces.csv](tables/montants_annonces.csv) | Montants annoncés par les candidats (table d'ajout seul : une annonce remplacée garde sa ligne, remplace_par nomme la suivante). niveau_2032_md : lecture au niveau de 2032 (méthode, § 2, règle 1), signée. |
| [tables/lectures.csv](tables/lectures.csv) | Lectures propres à une ligne : valeur publiée que les règles générales du moteur ne redonnent pas, avec son motif. nature : lecture documentée (règle ou décision écrite), ou asymétrie (à corriger par une correction datée). |
| [tables/variantes.csv](tables/variantes.csv) | Variantes de calcul publiées à côté du solde. générique : même définition pour tous ; propre : substitutions de valeurs pour les lignes nommées (null = bout favorable de la ligne). |
| [tables/fiches_lignes.csv](tables/fiches_lignes.csv) | Textes rédigés des lignes affichées dans les fiches (verdict, chiffre de comparaison, traitement). Les nombres de ces textes sont contrôlés contre les sorties. |
| [tables/totaux_annonces.csv](tables/totaux_annonces.csv) | Totaux annoncés par les candidats. Ils servent aux variantes et à l'affichage, jamais au solde principal (méthode, § 2, règle 4). perimetre « bilan du candidat » : bilan d'ensemble publié par le candidat, affiché à côté du solde annoncé ; « annonce globale sans ligne » : annonce chiffrée comptée dans le solde annoncé sans ligne propre. |
| [tables/transparence.csv](tables/transparence.csv) | Les sept critères de transparence (méthode, § 1), en oui ou non, chacun justifié. « Non trouvé » vaut non. |
| [tables/documents_lus.csv](tables/documents_lus.csv) | Documents lus pour chaque candidat, dans l'ordre d'affichage (un même document peut être cité deux fois). |
| [tables/remarques.csv](tables/remarques.csv) | Remarques de calcul affichées dans la fiche de chaque candidat (textes rédigés, contrôlés contre les sorties). |
| [tables/chiffres_cles.csv](tables/chiffres_cles.csv) | Case « Ce que dit le programme » : chiffres clés du candidat, chacun avec sa source. |
| [tables/trajectoires.csv](tables/trajectoires.csv) | Trajectoire de déficit et de dette annoncée par le candidat. |
| [tables/mesures_cles.csv](tables/mesures_cles.csv) | Mesures phares par thème, telles que le candidat les chiffre (cout_annonce positif = dégradation du solde). cles : champs facultatifs présents, dans l'ordre publié. |
| [tables/menages_profils.csv](tables/menages_profils.csv) | Cas-types de « Et pour moi ? » et leurs variantes de calcul. simulation : paramètres passés au simulateur (revenus nets mensuels, situation) ; affiche : cas-type publié. |
| [tables/menages_baremes.csv](tables/menages_baremes.csv) | Barèmes de l'année de référence du simulateur des ménages (simulateur/moteur.py, dictionnaire P). Contrôle : table identique au moteur. |
| [tables/menages_effets.csv](tables/menages_effets.csv) | Effet de chaque programme sur chaque cas-type : textes rédigés et façon de lire le montant dans les sorties du simulateur (min_calcul, max_calcul). Montants : sorties, jamais saisies. null = mesure non chiffrable. |
| [tables/menages_parametres.csv](tables/menages_parametres.csv) | Paramètres des mesures qui touchent les ménages, tels que les candidats les publient. |
| [tables/menages_non_chiffrables.csv](tables/menages_non_chiffrables.csv) | Mesures annoncées pour les ménages, non chiffrables faute de paramètre publié. |
| [tables/situation_depart.csv](tables/situation_depart.csv) | Situation de départ des finances publiques : indicateurs, période, source. |
| [tables/trajectoire_reference.csv](tables/trajectoire_reference.csv) | Trajectoire à politique inchangée (scénario de référence d'un tiers). |
| [tables/lectures_fiabilite.csv](tables/lectures_fiabilite.csv) | Autre lecture publiée à côté de « Chiffres fiables ? » : la ligne nommée est confrontée à un autre chiffre de comparaison. |
| [tables/decisions.csv](tables/decisions.csv) | Décisions et arbitrages datés (registre des arbitrages délégués ; les décisions de l'auteur sont au journal des décisions). |
| [tables/historique.csv](tables/historique.csv) | Sections datées du rapport (annexe F, annonces modifiées par les candidats ; les corrections sont dans la table corrections depuis le 07/12/2026) : une ligne garde la valeur de sa date, elle n'est jamais recalculée depuis le jeu du jour. Table d'ajout : on ajoute des lignes, on ne réécrit pas les anciennes. |
| [tables/corrections.csv](tables/corrections.csv) | Section « Corrections » du rapport et page /corrections/ (depuis le 07/12/2026 ; avant, dans la table historique). Une ligne par paragraphe, ligne de tableau ou point de liste d'une correction, dans l'ordre (ligne). date : jour de la correction ; rubrique : erreur (erreur, oubli ou texte inexact corrigé, données de contexte mises à jour), annonce (document ou annonce d'un candidat lu, candidatures), methode (règle, repère, choix de calcul, présentation). resume : une phrase « ce qui change pour le lecteur », sur la première ligne de la correction, obligatoire après le 07/12/2026. Table d'ajout : une ligne datée n'est jamais réécrite. |
| [tables/corrections_lettres.csv](tables/corrections_lettres.csv) | Lettres principales qui ont bougé (« Ça tient ? », « Chiffres fiables ? »), telles que la correction nommée les écrit ; tableau en tête de la section « Corrections ». Ni les variantes de calcul ni le solde avec les mesures juridiquement fragiles. |
| [tables/incoherences.csv](tables/incoherences.csv) | Incohérences relevées dans les documents d'un candidat (grille : travail/incoherences/grille.md, fixée le 07/12/2026 avant toute lecture) : deux passages de documents publiés par le candidat, sa campagne ou son parti en son nom, qui font deux énoncés incompatibles sur une même mesure ou un même total. releves : deux (cas trouvé par les deux relevés indépendants) ou un (trouvé par un seul, vérifié par la production sur le document). |
| [tables/organismes.csv](tables/organismes.csv) | Organismes non publics cités comme repère ou comme source (groupes de réflexion, ONG, fédérations, syndicats, organismes paritaires) : qui ils sont, d'après leurs propres documents (décision de Nicolas du 07/12/2026, 20 h 15 : la même description factuelle pour chacun, sans jugement). orientation : seulement celle que l'organisme affiche lui-même ; sinon vide. |
| [tables/facons_de_compter.csv](tables/facons_de_compter.csv) | Façons de compter une mesure dans le solde de 2032, telles que la page d'un candidat les affiche dans « Les mesures, une par une » (choix de l'auteur du 09/12/2026). Elles regroupent les règles de calcul d'une ligne (colonne regle de la table mesures) sans en changer aucune. condition : « fragile » (toute ligne juridiquement fragile, quelle que soit sa règle), « remplacée » (ligne exclue du solde annoncé parce qu'une annonce plus récente la remplace), « creuse » ou « réduit » (selon le signe du montant compté), « toutes ». |
| [tables/fiches_liste_a_part.csv](tables/fiches_liste_a_part.csv) | Phrase d'ouverture de la page d'un candidat de la liste à part (choix de l'auteur du 09/12/2026) : elle dit en une ou deux phrases pourquoi rien n'est chiffré. Les trois rubriques de la page reprennent les paragraphes de la fiche du rapport. |
| [tables/schema.json](tables/schema.json) | Schéma des tables : colonnes, types, clés, références, description de chaque table. |
| [tables/LISEZ-MOI.md](tables/LISEZ-MOI.md) | Mode d'emploi des tables et règles de calcul. |
| [grille.json](grille.json) | La grille calculée : pour chaque candidat, les deux soldes, les lettres (noms de calcul), les variantes de calcul et le détail ligne par ligne. |
| [axe_deficit.json](axe_deficit.json) | L'axe « Et le déficit ? » tel qu'il s'affiche : pour chaque candidat de la grille, le libellé (mot, montant, part du chemin vers 3 %), ses phrases de réserve, et le libellé des autres soldes publiés (avec les mesures fragiles, choix de calcul). |
| [presidentielle2027_simulateur.json](presidentielle2027_simulateur.json) | Le jeu publié, celui que les pages « Le budget » et « Et pour moi ? » embarquent : candidats, mesures, budget, ménages, textes de méthode. |
