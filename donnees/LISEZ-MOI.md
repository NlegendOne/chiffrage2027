# Tables du dossier (donnees/)

Les tables sont la source de vérité du dossier chiffrage2027.fr. Le rapport, les pages et le site en sont générés ; aucun chiffre n'est tapé à la main dans une sortie. Ce fichier décrit les tables et les règles de calcul que le moteur leur applique. Il ne contient aucun résultat.

Licence : CC BY 4.0 (voir le README, « Comment citer »). Ces fichiers sont aussi référencés sur data.gouv.fr : https://www.data.gouv.fr/datasets/6b22b19bb9d482561688febd. Pour vérifier les tables : `python3 controle/tables.py` ; pour refaire tous les calculs et les comparer au second calcul : `sh chaine.sh --sans-site`, depuis la racine du dépôt. Les résultats calculés sont dans `sorties/` (`grille.json`, `presidentielle2027_simulateur.json`).

Ce qui manque encore dans les tables, à savoir avant de les réutiliser :
- `sources` : type, candidat, date de lecture, mode de lecture et copie archivée ne sont remplis que pour une partie des lignes ; une cellule vide veut dire « non structuré à ce jour », pas « non lu ». Les copies archivées sont dans un dépôt privé (les documents restent à leurs auteurs) ; la colonne `empreinte` permet de vérifier un document retrouvé ailleurs.
- `montants_annonces` : la source, la page et la date d'une annonce sont encore dans le texte des lignes, pas dans des colonnes.
- `candidats` : `statut_date`, `statut_source_id`, `profondeur` et `programme` sont vides.
- `decisions` est la recopie du registre des arbitrages (`travail/registre_arbitrages.md`), qui reste le texte de référence.

Format : CSV en UTF-8, séparateur virgule, une ligne d'en-tête. Le schéma (`schema.json`) donne pour chaque table sa clé, ses colonnes, leur type, les valeurs permises et les références entre tables ; `python3 controle/tables.py` le vérifie.

Conventions des cellules :
- cellule vide : donnée absente ou introuvable (null). Jamais zéro pour dire « absent ».
- nombre : écrit comme en JSON (`25` entier, `25.0` décimal, point décimal).
- booléen : `oui` ou `non`. Liste : éléments séparés par ` ; `. Colonne de type json : une valeur JSON.
- montants en milliards d'euros (Md€) pour le budget, en euros par an pour les ménages.
- un identifiant n'est jamais réattribué ; une donnée collectée n'est jamais écrasée (une nouvelle annonce est une nouvelle ligne qui nomme celle qu'elle remplace).

## Les tables de la grille

| Table | Contenu |
|---|---|
| `parametres_methode` | Valeurs de référence communes à tous (point de PIB, chemin vers 3 %, seuils des lettres, seuil de 3 %, coût par poste public, journée de détention, nombre de ménages, SMIC), chacune avec sa source et la date de la décision. |
| `candidats` | Les candidats, leur statut, leur adresse sur le site (`slug`), leur place : `grille`, `liste à part`, `retiré`, `hors grille`. |
| `sources` | Sources citées, avec l'adresse, la copie archivée dans le dépôt privé et son empreinte quand elles existent. |
| `mesures_types` | Catalogue commun des mesures. Un repère appartient à une mesure type, pas à un candidat. |
| `reperes` | Chiffres de comparaison. `valeur_min` et `valeur_max` : fourchette en Md€ de la grandeur de la mesure, sans signe. Repère unitaire : `parametre_methode` nomme le paramètre de méthode, `facteur` le multiplie, le résultat est en euros par unité. |
| `mesures` | Une ligne par mesure d'un candidat. |
| `montants_annonces` | Ce que le candidat annonce pour la mesure. |
| `lectures` | Lectures propres à une ligne : valeur que les règles générales ne redonnent pas, avec son motif. |
| `variantes` | Variantes de calcul publiées à côté du solde. |
| `totaux_annonces` | Totaux annoncés par les candidats, bilan qu'ils publient, annonce globale sans ligne. |
| `fiches_lignes`, `remarques`, `transparence`, `documents_lus`, `chiffres_cles`, `trajectoires`, `mesures_cles` | Textes rédigés et données d'affichage des fiches. |
| `menages_*` | Profils, barèmes, paramètres et textes de « Et pour moi ? ». |
| `situation_depart`, `trajectoire_reference` | Point de départ des finances publiques. |
| `historique` | Sections datées du rapport (annexe F, annonces modifiées) : une ligne garde la valeur de sa date. |
| `corrections` | Section « Corrections » et page /corrections/ : une ligne par paragraphe d'une correction, avec sa date et sa rubrique (erreur, annonce, méthode). Une ligne datée n'est jamais réécrite. |
| `corrections_lettres` | Résultats de la grille qui ont bougé, tels que la correction nommée les écrit (tableau en tête de la section « Corrections ») : « Chiffres fiables ? » quand son niveau change ; « Et le déficit ? », depuis le 14/12/2026, quand son mot change ou quand le solde vérifié bouge d'au moins 5 Md€, avant et après en mots et en montant. Après le 14/12/2026, « avant » et « après » s'écrivent en mots, sans la lettre du niveau (contrôle bloquant du générateur) ; les lignes antérieures gardent leur texte. |
| `decisions` | Arbitrages délégués (registre). |

## Colonnes qui servent au calcul

Table `mesures` :
- `candidat_id`, `ligne_id`, `ordre` : la ligne et sa place.
- `sens` : effet de la mesure sur le solde public. `améliore` (économie, recette) vaut +1, `dégrade` (coût, baisse de prélèvement) vaut -1, `neutre` vaut 0.
- `regle` : la règle de la méthode appliquée à la ligne (voir plus bas).
- `fragile` : mesure juridiquement fragile. Elle sort du solde principal et entre dans le solde « avec les mesures fragiles ».
- `repere_id` : le repère de la ligne, s'il existe. `parametre_min`, `parametre_max` : paramètre publié par le candidat pour un repère unitaire (nombre de postes, de places).
- `compte_chiffres_fiables` : la ligne compte pour l'axe « Il dit vrai » (affiché « Chiffres fiables ? »). `ordre_chiffres_fiables` : son rang. `montant_confronte` : montant confronté quand il diffère du montant retenu par le candidat.
- `poste_repere` : dans l'écart entre solde annoncé et solde vérifié, la ligne va au poste « chiffres corrigés par un repère » sans être de règle « confrontée ».

Table `montants_annonces` (une ligne en vigueur par mesure : celle dont `remplace_par` est vide) :
- `retenu_dans_total_md` : le montant que le candidat retient (sans signe). `montant_texte` : annonce chiffrée en toutes lettres quand elle n'a pas de montant unique.
- `niveau_2032_md` : lecture de l'annonce au niveau de 2032, signée (positive si elle améliore le solde). `exclue` : annonce remplacée par une annonce plus récente portée par une autre ligne, hors du solde annoncé.
- Le candidat « chiffre » la ligne si `retenu_dans_total_md` ou `montant_texte` est rempli et si la règle n'est pas `hors programme`.

Table `lectures` : pour la ligne `mesure_id`, la valeur de `champ` est celle de la colonne `valeur`, à la place de la valeur calculée. Champs : `retenu`, `favorable`, `defavorable`, `ecart_min`, `ecart_max`, `milieu`, `ecart_max_applique`, `strict_sortie`, `si_floues_creditees`, `categorie_verdict`.

## Règles de calcul d'une ligne

Notations : s le sens (+1, -1, 0) ; M le niveau 2032 de l'annonce (`niveau_2032_md`) quand le candidat chiffre la ligne, sinon rien ; [bas, haut] la fourchette du repère en Md€. Pour un repère unitaire, valeur de l'unité = paramètre de méthode x facteur, et bas = haut = paramètre du candidat x valeur de l'unité / 1 milliard, arrondi à trois décimales ; si le candidat donne une fourchette de paramètre, le paramètre compté est le moins favorable au solde (le plus petit pour une ligne qui améliore le solde, le plus grand pour une ligne qui le dégrade), l'autre sert au bout favorable.

Arrondis : le moteur arrondit le nombre binaire (fonction `round` de Python). Une somme qui tombe exactement sur un demi-centième peut donc différer d'un centième d'un arrondi décimal au demi supérieur ; le rapprochement des deux calculs admet cet écart d'un centième sur les soldes, les postes et les variantes. Pour les écarts d'une ligne de sens neutre, la formule est celle du sens +1.

Chaque ligne reçoit trois valeurs signées : `retenu` (compté au solde), `favorable` et `defavorable` (les deux bouts).

1. Règles « créditées au chiffre du candidat » (`non vérifiable précise`, `coût du candidat`, `enveloppe`, `enveloppe ou coût du candidat`, `à risque`, `ajustement`, `chiffrage du candidat hors total`, `lecture du candidat`, `autofinancement non crédité`) : retenu = favorable = defavorable = M.
2. Règles « non créditées » (`non vérifiable floue`, `non rattaché`, `retour mécanique non crédité`, `non créditée (mécanisme)`) : retenu = 0, favorable = M, defavorable = 0.
3. Règles « nulles en 2032 » (`neutre`, `ponctuelle`, `croissance`, `hors programme`, `non chiffrée`, `incluse dans une autre ligne`) : les trois valeurs sont 0.
4. `non trouvé` : aucune valeur (null), la ligne ne compte nulle part.
5. Règles « chiffrées » (`chiffrage de l'auteur`, `calcul de l'auteur`, `chiffrage d'un tiers`, `hausse déjà votée`) : si s = +1, favorable = haut et defavorable = bas ; si s = -1, favorable = -bas et defavorable = -haut ; retenu = favorable (notre incertitude profite au candidat). Avec une fourchette de paramètre du candidat, retenu et defavorable se calculent sur le paramètre compté, favorable sur l'autre.
6. `confrontée` : soit c le montant confronté (`montant_confronte`, à défaut la valeur absolue de `retenu_dans_total_md`).
   - si s = +1 : écart min = max(0, c - haut), écart max = max(0, c - bas) ; si s = -1 : écart min = max(0, bas - c), écart max = max(0, haut - c). Arrondis à trois décimales.
   - seuil : un écart strictement positif et strictement inférieur à `seuil_ecart_nul` x c est nul (à chaque bout séparément).
   - si s = +1 : retenu = c - écart min, defavorable = c - écart max ; si s = -1 : retenu = -(c + écart min), defavorable = -(c + écart max). Arrondis à trois décimales.
   - montant moins favorable au solde que le repère : si s = +1, bas > c et bas - c >= seuil x c, alors retenu = haut et defavorable = c ; si s = -1, c > haut et c - haut >= seuil x c, alors retenu = -bas et defavorable = -c.
   - favorable = retenu.
7. Les écarts (min et max) se calculent de la même façon pour toute ligne qui a un repère et un montant confronté, et qui est de règle `confrontée` ou compte pour « Chiffres fiables ? ».
8. Les lectures de la ligne remplacent ensuite les champs nommés.
9. Pour une ligne `confrontée` dont favorable et defavorable existent : `milieu` = (favorable + defavorable) / 2, arrondi à trois décimales, et `ecart_max_applique` = defavorable, calculés après les lectures de retenu, favorable et defavorable ; une lecture de `milieu` ou de `ecart_max_applique` les remplace. Pour les autres lignes, ces deux champs sont vides.
10. `strict_sortie` = retenu si la règle est `non vérifiable précise`, si retenu > 0, si la ligne n'a pas de repère et si `poste_repere` est faux ; vide sinon. Une lecture le remplace.

Réduction plafonnée au budget (22/12/2026, méthode, § 3 ; registre A-2026-12-22-38 et 54) : règle `confrontée`, repère de bas nul et de haut égal au budget de la politique visée, `compte_chiffres_fiables` à non, et une lecture `strict_sortie` égale au montant retenu (le budget est un plafond, la ligne reste créditée au seul chiffre du candidat). Agences sans liste (registre A-2026-12-22-48) : règle `non vérifiable floue`, repère du gouvernement, `compte_chiffres_fiables` à oui, et une lecture `favorable` au haut du repère.

Règle `hausse déjà votée` (22/12/2026, méthode, § 2, règle 21 ; registre A-2026-12-22-07) : une ligne par candidat de la grille, au même repère, sauf pour celui qui gèle la dépense ou renonce à la hausse. Ce n'est pas une mesure du candidat : la ligne a son poste dans l'écart entre les deux soldes, et n'est jamais une annonce.

Repères de la mesure type `enseignants_revalorisation` (règle écrite le 17/12/2026, registre A-2026-12-17-24 ; aucun montant ne change) : une hausse que l'Institut Montaigne chiffre lui-même prend son chiffrage (+10 % : 3,3 Md€, S239 ; +20 % : 6,67 Md€, S238, primaire et secondaire, public et privé) ; une autre hausse se calcule par point, à 0,33 Md€, la plus favorable des deux valeurs par point que donnent ces chiffrages (0,33 et 0,3335 ; méthode, § 2, règle 6). L'autre hypothèse prend le supérieur, au prorata des 7,3 Md€ de +20 % (0,365 Md€ par point), quand le candidat ne dit pas si le supérieur est concerné (registre, A-2026-12-05-37).

## Règles de calcul d'un candidat (ceux dont `grille_statut` vaut `grille`)

- Solde 2032 = somme des `retenu` des lignes non fragiles, arrondie à deux décimales. Solde avec les mesures fragiles = solde + somme des `retenu` des lignes fragiles, arrondi à deux décimales. En points de PIB : solde / `point_pib_md`, deux décimales.
- Chemin = `chemin_points_pib` x `point_pib_md`, arrondi à deux décimales. Lettre « Ça tient » : A si solde >= chemin x `seuil_solde_a` ; B si solde >= chemin x `seuil_solde_b` ; C si solde >= 0 ; D sinon. Même règle pour le solde avec les mesures fragiles.
- « Il dit vrai » : lignes qui comptent, dans l'ordre de `ordre_chiffres_fiables`. S'il y en a moins de `seuil_nombre_montants` : pas de lettre (« rien à vérifier »). Sinon montant confronté = somme des montants confrontés, écarts min et max = sommes des écarts, écarts au milieu = (min + max) / 2, tous arrondis à trois décimales ; taux = écarts min / montant confronté, cinq décimales ; lettre A si taux < `seuil_fiable_a`, B si < `seuil_fiable_b`, C si < `seuil_fiable_c`, D sinon (comparaisons sur le quotient non arrondi). Mêmes calculs au milieu et au maximum.
- Solde annoncé (méthode, § 9, règle 14). Pour chaque ligne non `exclue` : a = `niveau_2032_md` (0 si vide), v = 0 si la ligne est fragile, sinon `retenu` (0 si vide). Si le candidat chiffre la ligne : total += a, et le nombre d'annonces chiffrées augmente de 1 sauf si la règle est `neutre`. L'écart a - v va à un poste : « mesures juridiquement fragiles » si la ligne est fragile ; sinon « hausse déjà votée, commune à tous » si la règle est `hausse déjà votée` ; sinon « mesures que le candidat ne chiffre pas » s'il ne la chiffre pas ; sinon « économies et recettes non détaillées ou non créditées » si la règle est `non vérifiable floue`, `non rattaché`, `non créditée (mécanisme)`, `retour mécanique non crédité`, `croissance`, `autofinancement non crédité` ou `hors programme` ; sinon « chiffres corrigés par un repère » si la règle est `confrontée` ou si `poste_repere` est vrai ; sinon « autres lectures de l'auteur ». Une ligne de `totaux_annonces` de périmètre `annonce globale sans ligne` ajoute sa valeur au total et à son poste, et compte pour une annonce. Total et postes arrondis à deux décimales ; écart = total - solde 2032. Avec moins de `seuil_nombre_montants` annonces chiffrées : pas de solde annoncé.
- Solde strict = somme des `retenu` des lignes non fragiles, en comptant 0 pour celles dont `strict_sortie` est rempli et non nul ; deux décimales.
- Variantes génériques (table `variantes`, type `générique`) : même somme que le solde, en remplaçant la valeur de certaines lignes. « floues créditées au montant du candidat » : `favorable` pour la règle `non vérifiable floue`, sinon `si_floues_creditees` s'il est rempli, sinon `retenu` ; « totaux non détaillés crédités » : `favorable` pour `non rattaché` ; « floues et totaux non détaillés crédités » : les deux ; « écarts confrontés au milieu » : `milieu` (à défaut `retenu`) pour `confrontée` ; « écarts confrontés au maximum » : `ecart_max_applique` (à défaut `retenu`) pour `confrontée` ; « chiffrages de l'auteur à l'autre bout » : `defavorable` (à défaut `retenu`) pour `chiffrage de l'auteur` et `calcul de l'auteur`. Variantes propres : `substitutions` donne la valeur de chaque ligne nommée par son `ligne_id` (null : son `favorable`) ; `fragiles_comptees` nomme les lignes fragiles comptées dans le solde principal de la variante.
