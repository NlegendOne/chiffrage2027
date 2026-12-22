# Site chiffrage2027.fr : interface Nuxt UI

Proposition du 07/12/2026, reportée le 08/12/2026 sur ce dépôt, à valider par l'auteur : l'interface du site est écrite avec Nuxt 4 et Nuxt UI 4. Les données, les textes du rapport et le moteur du simulateur ne changent pas : ils sont lus dans la sortie du générateur Python (`generation/site/construire_site.py`), qui reste la seule source.

## La chaîne

L'étape 7 de `chaine.sh` (site et adresse datée) enchaîne, depuis la racine du dépôt :

1. `python3 generation/site/publier.py site --datee-seule` : la copie de la version du jour à son adresse datée `/versions/AAAA-MM-JJ/`, dans la présentation du générateur, avec son contrôle 8 ; les pages courantes ne sont pas touchées.
2. `python3 generation/site/construire_site.py web/.v1` : la sortie du générateur, entrée de l'interface. Elle n'est pas publiée.
3. Depuis `web/` : `npm run generate`, qui enchaîne
   - `scripts/preparer.mjs` : lit `.v1` et en extrait le jeu de données, le moteur du simulateur (copié tel quel), les textes des pages, la grille lisible sans JavaScript et les polices, dans `.donnees/` et `public/` ;
   - `nuxt generate` : écrit toutes les pages en HTML dans `.output/public` ;
   - `scripts/publier.mjs` : écrit `sitemap.xml`, remplace l'heure du rendu par la date des données, vérifie qu'aucune adresse publiée ne disparaît (contrôle 8, hors `versions/`, hors `donnees/` et hors fichiers de Nuxt nommés par leur empreinte), écrit `licences-tiers.txt` puis retire les cartes de sources, et remplace les pages courantes de `site/` par cette sortie ; `site/versions/` et `site/donnees/` sont gardés tels quels.
4. Depuis `web/` : `npm run controle -- ../site`. Un écart arrête tout (code de sortie 1).
5. `python3 controle/pages/controle_statique.py` sur `site/le-budget/index.html`, comme avant.

L'étape 8 de la chaîne (données ouvertes dans `site/donnees/`, contrôle de `site/llms.txt`) suit sans changement : `llms.txt` est celui du générateur, repris tel quel.

Code tiers servi au navigateur : `publier.mjs` relit les cartes de sources de Nuxt (`sourcemap.client: 'hidden'` dans `nuxt.config.ts`), en tire la liste des paquets dont un morceau est dans `site/_code/`, et écrit leur nom, leur version, leur licence et le texte de celle-ci dans `site/licences-tiers.txt`. Les cartes ne sont jamais publiées. Le 08/12/2026 : 38 paquets, 36 sous licence MIT, les icônes Lucide (`@iconify-json/lucide`) sous ISC, et `vaul-vue` 0.4.1, qui ne déclare aucune licence dans son paquet et n'y livre pas de fichier de licence ; son dépôt source (Elliot-Alexander/vaul-vue) porte un fichier `LICENSE` MIT.

Une fois, avant la première chaîne : `cd web && npm ci` (la chaîne s'arrête si `web/node_modules` manque). `site/` reste le dossier servi par Cloudflare (`wrangler.jsonc`), sans étape de compilation de leur côté : tout commit de `site/` sur `main` est publié.

Pour travailler sur l'interface : `npm run dev`.

Deux générations des mêmes entrées donnent un site identique à l'octet près : l'identifiant de build est une empreinte des entrées (`buildId` dans `nuxt.config.ts`) et l'heure du rendu est fixée par `publier.mjs`. Un `git diff` de `site/` ne montre donc que ce qui a changé.

## Ce que vérifie le contrôle

`scripts/controle.mjs` rejoue les deux pages d'origine (« Le budget », « Et pour moi ? ») sans navigateur (`scripts/origine.mjs`) et compare :

- les entrées : les blocs de données lus dans `.v1` sont ceux des deux pages sorties de la chaîne (`sorties/pages/`), les textes de l'axe « Et le déficit ? » sont ceux de `sorties/axe_deficit.json`, le jeu est celui que la chaîne publie (`sorties/presidentielle2027_simulateur.json`, codes de règles internes retirés comme dans les pages), le moteur est `simulateur/moteur.js`, et la page du rapport porte les nombres de sa source (`sorties/rapport/rapport.md`) dans le même ordre, hors lignes ajoutées par le générateur aux parties repliées ;
- la logique du budget : phrase de réponse, résumé de chaque candidat, lignes vérifiées (d'abord les lignes confrontées à un repère, puis toutes, bouton compris), comparaison de chaque paire de candidats ;
- le simulateur : 34 situations, avec et sans tri, avec et sans aide au logement, les six profils types (largeur des barres de la facture comprise) et la transmission, texte par texte et montant par montant, et la note des candidats retirés ;
- les textes fixes de `app/utils/textes.ts`, qui doivent figurer tels quels dans les pages d'origine ;
- le site généré : chaque nombre affiché est relu par sa clé (`data-k`) et doit valoir la donnée ; sa formule (`data-calc`) doit être celle de la page d'origine, mot pour mot, et aucune formule d'origine ne doit manquer ; les textes du rapport sont repris sans retouche ; sur la fiche d'un candidat de la grille ou de la liste à part, la phrase et le tableau du rapport qui ne sont pas affichés sont bien ses deuxième et troisième éléments, et tout ce qu'ils disent est affiché plus haut, ligne par ligne à son libellé ; le titre et la signature du rapport sont dans l'en-tête de sa page, avant son texte ; chaque ancienne page existe encore avec son titre ; liens, ancres, plan du site, document complet, espaces insécables (hors grille sans JavaScript, relue par `controle_statique.py` avec ses espaces ordinaires), aucun tiret cadratin, aucun appel extérieur, aucun texte de travail ; chaque icône nommée dans `app/` est dans le paquet servi au navigateur.

Les copies datées (`site/versions/`) ne sont pas contrôlées ici : ce sont les pages publiées à leur date, dans leur présentation d'alors.

Résultat le 08/12/2026, sur l'état de `main` du 08/12/2026 (252ec1d, axe « Et le déficit ? ») : 37 771 vérifications, 0 écart (dont les 19 034 nombres du rapport, 388 nombres affichés relus par leur clé, 123 formules comparées à l'origine, 42 formules d'origine retrouvées, 124 vérifications des éléments non affichés des fiches, 30 des cartes des candidats et 9 du taux à l'autre bout). La grille statique passe `controle_statique.py` (0 erreur), `llms.txt` passe `controle_llms.py` (0 écart), et deux passages des étapes 7 et 8 donnent les mêmes 173 fichiers hors `versions/`. L'étape 4 (captures) n'a pas été rejouée sur ce poste, faute du module Python `playwright`.

## Report sur les changements du 05 au 07/12/2026

La refonte a été écrite sur les données du 05/12/2026, puis reportée sur l'état de `main` du 07/12/2026. Ce qui a été repris :

- données, rapport, fiches et moteur : régénérés depuis les sorties du jour, sans saisie ;
- pages nouvelles : « L'essentiel » (`/en-bref/`), « Quand un programme se contredit » (`/incoherences/`), « Signaler une erreur » (`/signaler/`), avec leur chapeau et leur ligne de date ; liens au pied de page et sur l'accueil ;
- « Ça tient ? » avec son point d'interrogation partout ; nouveau chapeau de l'accueil, nouvelle mention de l'assistance d'une IA au pied de page ;
- rapport et corrections repliés par partie (`details.partie`, `details.corr`) : une ancre ou un lien vers une partie l'ouvre, l'impression ouvre tout (`TexteRepris.vue`) ;
- fiche d'un candidat : « En bref » s'ouvre sur la phrase de la fiche du rapport (autre bout des fourchettes, autres lectures publiées) ; tuile « Ce que nous avons pu vérifier » ; ligne « État au » sous le titre ; renvoi à l'annexe A au-dessus du détail ;
- graphique des soldes : rond des mesures fragiles retiré (leur solde reste dans l'infobulle de chaque ligne et dans le tableau), trait de l'écart en légende, « D'où vient l'écart » sous chaque ligne sur la page du budget ;
- lignes vérifiées : d'abord celles qui sont confrontées à un repère, bouton « Afficher toutes les lignes », compte des lignes masquées ;
- simulateur : tri sur le milieu de chaque fourchette, effet du programme sur le déficit dans un bloc à part sous la liste, sans barre et dans les deux sens, rappel sans chiffre dans chaque ligne (15/12/2026), liste « Ne change rien pour ce profil », note des candidats retirés ;
- grille lisible sans JavaScript de la page du budget, reprise du générateur, et date « État au » dans le HTML servi.

## Report sur l'axe « Et le déficit ? » (08/12/2026)

Reprise du diff de la refonte sur `main` du 08/12/2026, qui remplace la lettre « Ça tient ? » par l'axe « Et le déficit ? » :

- textes de l'axe lus tels quels dans `sorties/axe_deficit.json`, via le bloc `axe` de la page d'origine (`scripts/preparer.mjs` l'écrit dans `.donnees/axe.json` ; le contrôle vérifie qu'il est identique au fichier de la chaîne) ; aucun n'est recomposé, et un champ vide n'affiche rien ;
- plus aucune lettre à l'écran : graphique (légende « Moitié du chemin vers 3 % » et « Chemin entier », libellé de l'axe dans l'infobulle et le nom accessible de chaque ligne), grille, fiches, comparaison, cartes des candidats, accueil ; la pastille ne sert plus qu'à « trop peu de chiffres vérifiables » ;
- grille de la page du budget rangée par niveau (sous 3 %, réduit, creuse ; « inchangé » seulement s'il compte un programme), chaque nom suivi de son `libelle_court`, au même corps que le nom ;
- « En bref » d'une fiche : la forme courte de la page d'origine (`phrase` dans `grille.ts`) ; la forme complète reste dans le rapport ;
- tuile « Ce que nous avons pu vérifier » : le solde, puis le libellé de l'axe et ses réserves, avec « selon le calcul de l'auteur » quand aucun montant n'est confronté à un repère, comme la tête de fiche du générateur ; ligne « Choix de calcul qui changent le résultat » ;
- tuile « Chiffres fiables ? » : le taux à l'autre bout des fourchettes, absent du jeu publié, repris tel quel de la tête de fiche du générateur (`autreBoutFiables`, « fiches, autre bout » au contrôle) ;
- phrase du losange du graphique des soldes, sur l'accueil et sur « Le budget » : celle de la page d'origine (« la somme, faite par l'auteur, des annonces chiffrées du candidat, qui peut différer du total qu'il affiche »), en texte fixe contrôlé (`T_BUDGET.losange`) ;
- page des candidats : chaque carte de la grille reprend telles quelles les lignes « Ce que le programme annonce » et « Et le déficit ? » de la carte de l'accueil du générateur (`scripts/preparer.mjs`), puis « Chiffres fiables ? » ; le contrôle les cherche mot pour mot (« cartes des candidats ») ;
- compteurs de l'accueil : programmes qui ramènent le déficit sous 3 %, qui le creusent, et ceux qui le réduisent ou le laissent inchangé quand il y en a ;
- fiche courte d'un candidat de la grille : le tableau de résultats est masqué (`.sans-resultat`), sa phrase n'étant plus dans la fiche du site ;
- étape 8 de la chaîne gardée : `publier.mjs` ne touche plus `site/donnees/`.

## Infobulles

Les formules et la méthode s'ouvrent en infobulle (`app/components/InfoBulle.vue`), au survol, au clavier et au toucher. Aucune définition n'est écrite dans les gabarits :

- `Terme.vue` reprend le glossaire du rapport, et `Verdict.vue` la règle de chaque verdict écrite dans la méthode ; `scripts/preparer.mjs` les extrait dans `.donnees/glossaire.json` et s'arrête si une définition manque ;
- les seuils de « Chiffres fiables ? », le sens de « Et le déficit ? », la définition des deux axes, la transparence et les niveaux de confiance viennent du jeu de données ; les formules (`÷`, sommes) des champs de calcul du jeu ; les autres textes de `app/utils/textes.ts` ;
- les dix règles de calcul du jeu (`meta.grille.regles`) sont réparties par sujet dans trois infobulles, chacune dans une seule (`app/composables/glossaire.ts`).

## Vérifications faites dans un navigateur (07/12/2026)

Hors chaîne, avec un Chromium sans interface, sur le site généré à partir des données du 05/12/2026, avant le report :

- infobulles : 892 ouvertes une à une sur toutes les pages et tous les états (chaque verdict, deux paires de candidats, six profils, « Ma situation » depuis chaque profil, transmission), aucune vide, 59 titres distincts ;
- formules et méthode : 142 formules et passages de méthode des données et de `textes.ts` recherchés un par un : 114 en infobulle, 28 écrits en clair à l'écran, aucun absent, aucun dans une section repliable seulement ;
- sens des formules : les 175 infobulles de calcul ouvertes sont recalculées à partir de leur propre texte, du jeu de données et des tableaux des fiches du rapport, puis comparées au nombre affiché à côté d'elles (divisions en points de PIB et en pourcentages, totaux d'annonces et écart poste par poste, sommes des lignes de dix fiches, revenu disponible, facture par ménage) : 175 conformes. Seul arrondi à connaître, hérité de la page d'origine et gardé : la facture par ménage est arrondie à l'euro, puis à la dizaine (704,98 € s'affiche 710 €) ;
- contenu des infobulles : les 86 textes de méthode distincts relus un à un en regard de l'élément qui les ouvre ; ceux qui ont été ajoutés ou déplacés ensuite (lettre « Ça tient » du graphique et des fiches, légende du simulateur) relus de même ;
- mise en page : 30 états en 1 280 px et en 390 px, mesurés puis regardés un par un sur leur planche ; 28 pages et états mesurés aussi à 320 px. Aucun débordement horizontal aux trois largeurs, un seul titre de niveau 1 par page, aucun saut de niveau, aucun texte sous 12 px, contraste d'au moins 4,5 (l'onglet actif du simulateur, texte blanc sur l'indicateur bleu nuit, est mesuré à part), interligne d'au moins 1,5, lignes de 96 caractères au plus sur grand écran, cibles tactiles d'au moins 24 px (sauf les deux cases à cocher du simulateur, dont le libellé est la cible, et le lien d'évitement, visible au clavier seulement) ;
- navigation interne : toutes les pages parcourues sans rechargement, en bureau et en mobile, sans erreur ni icône manquante.
- mode sombre (ajouté après le report, données du 07/12/2026) : treize pages en clair et en sombre, en 1 280 px et en 390 px ; aucun débordement, aucune erreur, aucun appel extérieur, aucun texte sous le contraste de 4,5 (3 pour un grand titre) hors l'onglet actif du simulateur, mesuré à part comme en clair ; le choix fait au bouton tient d'une page à l'autre et après rechargement, et l'impression repasse en clair.

## Avant et après, mesuré (07/12/2026)

Pages d'origine (`.v1`) et nouvelles pages ouvertes côte à côte, à 1 280 px ; texte visible au chargement ; données du 05/12/2026.

| Page | Mots visibles | Nombres visibles | Hauteur | Mots par écran | Part de la surface couverte par du texte |
|---|---|---|---|---|---|
| Accueil | 665, puis 799 | 57, puis 56 | 2 300 px, puis 4 665 px | 260, puis 154 | 21,4 %, puis 13,8 % |
| Le budget | 4 113, puis 1 075 | 495, puis 129 | 12 568 px, puis 5 691 ou 5 826 px | 295, puis 170 ou 166 | 18,5 %, puis 13,0 % ou 12,7 % |
| Et pour moi ? | 1 643, puis 618 | 136, puis 80 | 5 802 px, puis 4 095 px | 255, puis 136 | 18,0 %, puis 11,1 % |
| Fiche d'un candidat (Marine Le Pen) | 12 670, puis 1 381 | 1 284, puis 158 | 24 011 px, puis 5 538 px | 475, puis 224 | 27,9 %, puis 17,5 % |
| Méthode | 5 515, puis 5 625 | 526, puis 533 | 9 947 px, puis 16 182 px | 499, puis 313 | 32,4 %, puis 23,1 % |

La page du budget a deux hauteurs selon la visite : sa liste à part met deux cartes par ligne, et la hauteur d'une ligne est celle de sa carte la plus longue ; elle dépend donc de l'ordre tiré au hasard.

À 390 px, hauteur de page : accueil 4 420 px, puis 8 229 px ; budget 19 468 px, puis 9 857 px ; simulateur 8 520 px, puis 6 016 px ; fiche 64 756 px, puis 9 211 px ; méthode 23 433 px, puis 31 202 px (ses tableaux s'y lisent en fiches, sans défilement horizontal).

Ce qui ne s'affiche plus au chargement reste dans le site : les vérifications ligne à ligne et la comparaison de deux candidats ont leur page (`/le-budget/verifications/`, `/le-budget/comparer/`), les fiches ont la leur, les définitions et les formules s'ouvrent en infobulle, et l'annexe des calculs de chaque fiche est repliée sous ses huit titres. Le contrôle vérifie que tous les nombres et tous les textes du rapport sont toujours dans les pages.

## Relecture indépendante (07/12/2026)

Un relecteur sans contexte, distinct de l'agent qui a écrit l'interface, a jugé le site sur ses propres captures et mesures : seuls le site servi et les sources lui ont été donnés. Huit critères : interface simple et lisible ; design aéré ; seulement l'essentiel ; accueil ; séparation du budget et du simulateur ; menu collant et pied de page ; direction artistique moderne mais sérieuse ; formules et méthode en infobulles. Les défauts relevés à chaque passage ont été corrigés avant le suivant. Dernier passage, sur la refonte écrite à partir des données du 05/12/2026 : les huit critères tenus, aucune régression. Le report sur les changements du 05 au 07/12/2026 n'a pas été soumis à ce relecteur.

Finitions qu'il laisse en liste, non traitées :

- liste à part du budget : deux cartes par ligne de même hauteur, donc une carte courte étirée à côté d'une longue (136 px de vide au bureau, jusqu'à 233 px à 768 px), environ deux visites sur trois ; une hauteur stable demanderait une carte par ligne, ou un ordre qui ne soit plus tiré au hasard, ce qui touche une règle de l'auteur ;
- tableau des chiffres du budget (lettres retirées depuis, le 08/12/2026) : la lettre sur une seconde ligne dans chaque case à partir de 1 074 px, des noms sur deux lignes entre 1 074 et 1 100 px ; dans les fiches, la lettre à la ligne à 320 et 360 px et juste au-dessus du seuil des deux fiches de front ;
- simulateur à 1 280 × 900 : le nom et le montant du premier résultat sont dans le premier écran, sa barre est sous le pli ;
- rapport : tableaux larges serrés entre 897 et 1 023 px, tableaux de nombres longs une fois en fiches entre 641 et 896 px ;
- détails : trois présentations des codes de source, cartes « Liste à part » de la page des candidats en trois et une, choix du comparateur absent de l'adresse, deux icônes d'information seules sur leur ligne à 320 px.

Points de texte relevés pendant la relecture et laissés à l'auteur, la mise en forme n'y changeant rien : « cinq programmes » dans le rapport et 4 ailleurs ; 425 924 € à côté de 425 920 € dans l'onglet de la transmission ; « Diminuer le de 10 % les postes administratifs » dans le rapport ; titre de la fiche d'un candidat sans programme chiffré (« ce qu'il coûte, ce qui est vérifié ») ; intitulé « Sans les mesures fragiles » du tableau des chiffres, plus court que celui de la légende du graphique.

## Organisation

- `app/utils/grille.ts`, `simulateur.ts`, `format.ts` : la logique des deux pages d'origine, reprise sans changement de règle. Aucun nombre n'est écrit dans les gabarits.
- `app/pages/` : `/` (accueil), `/le-budget/` et ses deux sous-pages, `/et-pour-moi/`, `/candidats/`, une page par candidat, `/rapport/`, `/methode/`, `/corrections/`, `/annonces-modifiees/`, `/en-bref/`, `/incoherences/`, `/signaler/`, `/mentions-legales/`. Toutes les adresses de l'ancien site sont gardées, adresses datées comprises.
- `app/components/` : en-tête fixe, pied de page, graphique des soldes, infobulles (formules et méthode), panneau des sources.
- Mode sombre : il suit le réglage de l'appareil ; le bouton de l'en-tête le change, et ce choix seul est gardé dans le navigateur (`localStorage`, clé `nuxt-color-mode`, jamais envoyé), rien avant un clic. Ses couleurs sont les siennes, plus claires, et non l'inverse du clair (`.dark` dans `app/assets/css/main.css`) : données, annonces et contexte validés pour le daltonisme et contre le fond ; les verdicts gardent leur symbole, comme en clair. L'impression se fait toujours en clair (`app/app.vue`).
- Tableaux du rapport : les en-têtes passent à la ligne ; un tableau de quatre colonnes au plus a la largeur du texte, un tableau plus large prend toute la place disponible, et à partir de huit colonnes ses cellules se resserrent. Sous 640 px, un tableau de trois colonnes ou plus s'affiche en fiches, une par ligne, chaque valeur sous l'intitulé de sa colonne (`data-label`, posé sur chaque cellule par le générateur ; `scripts/preparer.mjs` s'arrête s'il en manque un) ; jusqu'à 896 px, il en va de même à partir de quatre colonnes. Mesuré dans un navigateur : aucun des 135 tableaux ne dépasse son cadre de 641 à 1 920 px (onze largeurs). Si un tableau devait défiler dans son cadre, une ombre au bord le signalerait. Règles dans `app/assets/css/main.css` ; le texte des cellules n'est pas touché.
- Fiche d'un candidat : l'annexe des calculs est repliée ; ses huit parties sont listées au-dessus, et un lien vers l'une d'elles (de la page ou d'ailleurs) ouvre l'annexe avant le défilement (`app/pages/[slug].vue`). Le texte reste dans la page, d'un seul tenant. Pour un candidat de la grille, le tableau de résultats de la fiche courte n'est pas affiché : « En bref » s'ouvre sur la forme courte de « En une phrase », et « Le résultat en détail » donne les mêmes résultats avec leurs formules (`.sans-resultat` dans `app/assets/css/main.css` ; le contrôle le vérifie candidat par candidat). `.sans-rappel` (phrase et tableau) reste pour une fiche qui porterait encore sa phrase. Pour la liste à part, le tableau n'est pas affiché non plus (`.sans-tableau`) : « En bref » donne ses lignes en deux, les trois premières disant la même chose ; la phrase n'y est masquée que lorsqu'elle est, mot pour mot, celle de « En bref » (`phraseReprise`, calculé par `scripts/preparer.mjs`), et l'annexe, de quelques paragraphes, se replie derrière un seul bouton, sans la liste de ses parties (`detailCourt`). La fiche du candidat retiré reste entière.
- Fiche d'un candidat de la grille : les trois chiffres clefs portent toute leur ligne de résultat (montant, libellé de l'axe ou mot, précision) ; « Le résultat en détail » ne les répète pas.
- « Le résultat en détail » et « Comparer » : chaque ligne donne d'abord son résultat (libellé de l'axe ou mot) et son montant, puis son commentaire en second niveau, ses postes en liste (`teteEtSuite` dans `app/utils/grille.ts`, `Resultat.vue`) ; le bilan publié par le candidat donne sa phrase et sa source, puis l'écart avec notre total, puis ses raisons (`bilanEnDeux`, `Bilan.vue`) ; les mesures juridiquement fragiles sont en liste (`parBlocs`, `parMesures`). Les fonctions de texte ne changent pas : le contrôle les compare toujours à la page d'origine. Un libellé suivi d'une icône d'information garde l'icône sur la ligne de son dernier mot (`Libelle.vue`).
- « Comparer » avec un candidat de la liste à part : sa phrase « Sans objet : liste à part… » s'écrit une fois, à la première ligne ; ses cases suivantes sont grisées (« Sans objet » pour un lecteur d'écran), et une ligne sans objet pour les deux candidats ne s'affiche pas. Le tirage au hasard prend deux candidats de la grille.
- Carte d'une ligne vérifiée : le chiffre du candidat s'écrit avec deux décimales quand une seule l'arrondirait (0,75 Md€ et non 0,8 Md€), comme sous la barre : la carte ne donne qu'un arrondi du même montant.
- Simulateur : chaque onglet met ses réglages à gauche et ses résultats à droite ; les trois onglets se lisent en entier jusqu'à 320 px. Le sous-menu du budget, qui défile sur petit écran, s'ouvre sur la page affichée (`EnteteSection.vue`). La légende des barres (gain, partie hachurée et trait du zéro, facture du programme) est au-dessus des résultats, avec leur méthode en infobulle ; la phrase de la facture y est dite une fois en entier, chaque ligne n'en garde que le montant.
- Graphique des soldes : les signes et les repères (moitié du chemin vers 3 %, chemin entier) sont au-dessus ; chaque ligne ouvre son infobulle, qui donne le libellé de l'axe. « Voir les chiffres en tableau » : un tableau quand son cadre fait au moins 928 px de large, sinon une fiche par candidat, chaque valeur sous l'intitulé de sa colonne, deux fiches de front à partir de 576 px (requête de conteneur, `GraphiqueSoldes.vue`) ; un montant ne se sépare pas de ses points de PIB ; de 320 à 1 280 px, rien ne dépasse du cadre ni de la page (dix largeurs mesurées, accueil et budget).
- Mots de la grille, règles de calcul, niveaux de confiance : expliqués en infobulle là où ils s'affichent, et non plus dans des sections repliées en bas de page. Une phrase (`AideInfobulles.vue`) dit comment les ouvrir, sous le graphique, les fiches, les vérifications et la liste des candidats.
- Pages de texte : le titre est dans le bandeau commun (`PageTexte.vue`) ; celui du rapport et sa signature y sont portés par `scripts/preparer.mjs`. Le sommaire est à côté du texte à partir de 1 280 px, replié au-dessus sinon, sauf pour le rapport, qui ouvre sur le sien.
- Mise en forme commune : sections alignées à gauche, texte de second niveau en 15 px, cartes à coins de 12 px, boutons de 6 px (`app/assets/css/main.css`).
- Une infobulle posée sur une pastille (mot, niveau de confiance, « juridiquement fragile ») est signalée par une icône, le soulignement pointillé ne s'y voyant pas.
- Page « Corrections » : les sous-titres de la section montent d'un niveau, pour un plan de page sans saut ; texte et ancres inchangés (`scripts/preparer.mjs`).
- Espaces insécables : mêmes règles que le générateur (`app/utils/typo.mjs`), posées à la compilation dans les gabarits et à l'affichage dans les textes venus des données.
- L'ordre des candidats est tiré au hasard à chaque visite dans les graphiques et les résultats ; les menus et les listes de navigation sont en ordre alphabétique. « Comparer » propose aussi deux candidats tirés au hasard.

## Dépendances

`nuxt`, `@nuxt/ui`, `tailwindcss`, `typescript`, `@iconify-json/lucide`, installées dans `web/` avec npm. Polices et icônes sont servies par le site : aucun appel à un service extérieur. Le code de ces paquets qui part au navigateur est listé, avec ses licences, dans `site/licences-tiers.txt`.

## À savoir

- Le générateur Python a besoin du module `markdown`, et l'étape 4 de la chaîne du module `playwright` (captures), absents du Python du poste où cette branche a été préparée. Les étapes 1 à 3 et l'étape 7 y ont été rejouées le 07/12/2026 avec un environnement Python qui avait `markdown` (3.11.4), sans rien installer ; `sorties/` est resté identique. Le 08/12/2026, sur ce dépôt : toutes les étapes sauf les trois lignes de captures de l'étape 4 (`verif_budget_v3.py`, `test_pour_moi_v3.py`, `controle_design.py`), `sorties/` inchangé.
- Hérité des pages d'origine et gardé : l'espace fine entre les milliers (étroite dans la police de titrage), et l'arrondi de la facture par ménage à l'euro puis à la dizaine.
- `404.html` est écrite sans rendu serveur par Nuxt : son contenu sans script vient de `app/spa-loading-template.html`.
- Chaque page n'est rendue qu'une fois, à son adresse avec barre finale (`nitro.prerender.ignore` dans `nuxt.config.ts`). Sans cela, deux rendus écrivaient le même fichier en même temps et pouvaient en abîmer la fin ; le contrôle « document complet » le vérifie.
