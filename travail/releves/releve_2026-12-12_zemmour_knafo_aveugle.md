# Relevé à l'aveugle : budget2027.fr, « le plan de Sarah Knafo » (copie du 12/12/2026)

Heure du relevé (lue avec `TZ=Europe/Paris date`) : 12/12/2026, 13 h 38 (heure de Paris).

## Document lu et conventions

- **Document** : `/home/claude/dl/aveugle/budget2027_plan_knafo_2026-12-12.html`, copie du 12/12/2026 de https://www.budget2027.fr/ (adresse canonique donnée par la page : `<link rel="canonical" href="https://www.budget2027.fr/">`). 1 024 lignes, 115 598 octets, SHA-256 `22ef74b18d4273dffdca36e9771ede84284aa62811a99fec5be1198fb41923e2`.
- **Titre de la page** (`<title>`) : « 280 milliards de dépenses en moins : le plan de Sarah Knafo ».
- **Signature** : en-tête « Sarah Knafo », pied « © 2026 Sarah Knafo · budget2027.fr ». Le texte de la page ne nomme ni Éric Zemmour, ni un parti, ni une candidature ; le seul lien visible avec la campagne d'Éric Zemmour est dans le code : l'icône (`favicon`) et la photo d'accueil sont servies depuis `assets.ericzemmour.fr`.
- **Second fichier lu** : `/home/claude/dl/aveugle/schema.json` (SHA-256 `ebf9adcae881b5d4aa45f98079827775b27e883b0ec6b945423e8740905589b5`), lu seulement pour savoir quels champs comptent (montant, sens, horizon, source, page ou ancre). Aucun autre fichier, aucun dossier du projet, aucune recherche web.
- **Lecture** : tout le HTML, y compris l'en-tête (`<meta>`), les attributs (`data-valeur`, `alt`, `aria-label`), les deux scripts et la fenêtre surgissante (`<dialog>`) du livre. Les images intégrées en base64 (couverture du livre, logos de libraires) n'ont pas été regardées.
- **Recopie** : intitulés recopiés tels qu'écrits, apostrophes comprises. Les montants de la page sont en « Md€ » ou en « milliards » sans décimale.
- **Ancre** : chaque élément porte l'identifiant de section de la page (`#accueil`, `#constat`, `#dossier`, `#bilan`, `#verdict`) et le numéro de ligne de la copie HTML.
- **Sens** (légende de la demande) : E = économie ou dépense en moins ; R = recette nouvelle ; D = dépense nouvelle ; BP = baisse de prélèvement ; ? = la page ne permet pas de le dire. Le sens noté est celui que la page affiche (étiquette ou rubrique où elle range l'élément), sans requalification.
- **Horizon** : l'en-tête du dossier dit « Montants en milliards d'euros, pour l'année 2032. » (ligne 367) ; l'accueil dit « 20 mesures d'économies, chiffrées une à une, pour l'année 2032. » (ligne 320) ; le bilan dit « En milliards d'euros, pour l'année 2032. » (ligne 575).

## Tableau des mesures (20 lignes du dossier, `#dossier`)

Toutes ces lignes sont présentées par la page comme des « mesures d'économies » (ligne 320) qui s'ajoutent au compteur « Économies cumulées » (ligne 621). Dans le code, chaque ligne est un `<li class="mesure" data-valeur="…">` ; la valeur de l'attribut est relevée dans la colonne « Code ».

| N° | Intitulé tel qu'écrit | Montant | Paramètre écrit | Année / horizon | Sens | Bloc de la page | Code | Ligne HTML |
|---|---|---|---|---|---|---|---|---|
| 1 | Suppression de 800 000 postes d'agents publics. | 43 Md€ | 800 000 postes | 2032 (en-tête du dossier) | E | 01 L'État, ses agences et les collectivités | data-valeur="43" | 381 à 385 |
| 2 | Suppression d'agences et d'opérateurs de l'État. | 30 Md€ | aucun | 2032 | E | 01 | data-valeur="30" | 386 à 390 |
| 3 | Gains de productivité grâce à l'intelligence artificielle. | 5 Md€ | aucun | 2032 | E | 01 | data-valeur="5" | 391 à 395 |
| 4 | Recentrage des collectivités locales sur leurs compétences. | 22 Md€ | aucun | 2032 | E | 01 | data-valeur="22" | 396 à 400 |
| 5 | Prestations sociales non contributives réservées aux Français. | 19 Md€ | aucun | 2032 | E | 02 Immigration, Europe et aide au développement | data-valeur="19" | 414 à 418 |
| 6 | Autres économies sur l'immigration et l'asile. | 9 Md€ | aucun | 2032 | E | 02 | data-valeur="9" | 419 à 423 |
| 7 | Suppression de l'aide publique au développement. | 14 Md€ | aucun | 2032 | E | 02 | data-valeur="14" | 424 à 428 |
| 8 | Retour au budget de l'Union européenne d'avant le Covid. | 18 Md€ | année de référence : « d'avant le Covid » (aucune année écrite) | 2032 | E | 02 | data-valeur="18" | 429 à 433 |
| 9 | Fin de l'assistanat. | 37 Md€ | aucun | 2032 | E | 03 Modèle social | data-valeur="37" | 447 à 451 |
| 10 | Retraites. | 13 Md€ | aucun | 2032 | E | 03 | data-valeur="13" | 452 à 456 |
| 11 | Lutte contre les abus du modèle social. | 12 Md€ | aucun | 2032 | E | 03 | data-valeur="12" | 457 à 461 |
| 12 | Limitation à trois ans du RSA. | 6 Md€ | durée : trois ans | 2032 | E | 03 | data-valeur="6" | 462 à 466 |
| 13 | Retrait des aides sociales aux délinquants et criminels. | 3 Md€ | aucun | 2032 | E | 03 | data-valeur="3" | 467 à 471 |
| 14 | Suppression de niches fiscales. | 28 Md€ | aucun | 2032 | E (rangée par la page parmi les économies ; voir « Ce que la page ne dit pas ») | 04 Niches et guichets publics | data-valeur="28" | 485 à 489 |
| 15 | Fin de la politique du chèque. | 10 Md€ | aucun | 2032 | E | 04 | data-valeur="10" | 490 à 494 |
| 16 | Fin du soutien public aux énergies renouvelables. | 8 Md€ | aucun | 2032 | E | 04 | data-valeur="8" | 495 à 499 |
| 17 | Fin de la politique de la ville. | 7 Md€ | aucun | 2032 | E | 04 | data-valeur="7" | 500 à 504 |
| 18 | Réforme de l'enseignement supérieur et de la formation professionnelle. | 20 Md€ | aucun | 2032 | E | 05 Formation, audiovisuel et autres | data-valeur="20" | 518 à 522 |
| 19 | Privatisation de l'audiovisuel public. | 4 Md€ | aucun | 2032 | E | 05 | data-valeur="4" | 523 à 527 |
| 20 | Autres économies. | 4 Md€ | aucun | 2032 | E | 05 | data-valeur="4" | 528 à 532 |

Accroches des blocs (texte de la page) : 01 « Un État exemplaire, pour de vrai. » ; 02 « L'argent des Français, pour les Français. » ; 03 « La solidarité nationale, pour la nation. » ; 04 « Supprimer, pas raboter. » ; 05 « Fin des rentes. »

Contrôle du code (calcul du relevé) : pour les 20 lignes, la valeur de `data-valeur` est identique au montant affiché (`mesure-montant`). Aucun autre attribut, texte caché ou donnée structurée ne précise un levier, une liste ou une source pour ces lignes.

## Tableau des autres montants (dépenses nouvelles, totaux, chiffres cités)

| Réf. | Intitulé tel qu'écrit | Montant | Année / horizon | Sens | Endroit de la page | Ligne HTML |
|---|---|---|---|---|---|---|
| A1 | Défense | 16 Md€ | 2032 (note du bilan) | D (liste « Nouvelles dépenses ») | `#bilan`, colonne « Nouvelles dépenses » | 548 |
| A2 | Santé | 7 Md€ | 2032 | D | `#bilan`, « Nouvelles dépenses » | 549 |
| A3 | Intérieur et justice | 3 Md€ | 2032 | D | `#bilan`, « Nouvelles dépenses » | 550 |
| A4 | École | 3 Md€ | 2032 | D | `#bilan`, « Nouvelles dépenses » | 551 |
| A5 | Petites communes et outre-mer | 3 Md€ | 2032 | D | `#bilan`, « Nouvelles dépenses » | 552 |
| A6 | Nouvelles dépenses (« 32 milliards pour l'essentiel » ; « 32 milliards financent ce qui doit l'être : la défense, la santé, la sécurité, l'école, les petites communes et l'outre-mer ») | − 32 Md€ dans « Le calcul » | 2032 | D (total) | `#bilan`, titre, chapeau et « Le calcul » | 540, 541, 559 |
| A7 | Économies (« 312 milliards d'économies ») | 312 Md€ | 2032 | E (total) | `#bilan`, titre, chapeau et « Le calcul » | 540, 541, 558 |
| A8 | Baisse des dépenses | 280 Md€ | 2032 (note du bilan) ; voir A16 pour « par an » | E net (total net de A6, selon « Le calcul ») | `#bilan`, « Le calcul » ; repris en titre de page, accueil, constat, verdict, partages | 560 (et 6, 7, 315 à 316, 338, 357, 580, 584 à 587) |
| A9 | 140 pour baisser les impôts / « 140 Md€ pour baisser les impôts » | 140 Md€ | 2032 (note du bilan) | BP (affectation annoncée, sans liste d'impôts) | `#accueil` (titre), `#bilan` (partage), `<meta name="description">`, partages | 317, 567 à 568, 7, 9 |
| A10 | + 140 pour résorber le déficit / « 140 Md€ pour résorber le déficit » | 140 Md€ | 2032 (note du bilan) | sans objet dans la légende (affectation à la réduction du déficit) | `#accueil` (titre), `#bilan` (partage), `<meta name="description">`, partages | 318, 571 à 572, 7, 9 |
| A11 | Sous-total bloc 01 L'État, ses agences et les collectivités | ≈ 100 Md€ | 2032 | E | `#dossier`, bloc 01 | 377 |
| A12 | Sous-total bloc 02 Immigration, Europe et aide au développement | ≈ 60 Md€ | 2032 | E | `#dossier`, bloc 02 | 410 |
| A13 | Sous-total bloc 03 Modèle social | ≈ 71 Md€ | 2032 | E | `#dossier`, bloc 03 | 443 |
| A14 | Sous-total bloc 04 Niches et guichets publics | ≈ 53 Md€ | 2032 | E | `#dossier`, bloc 04 | 481 |
| A15 | Sous-total bloc 05 Formation, audiovisuel et autres | ≈ 28 Md€ | 2032 | E | `#dossier`, bloc 05 | 514 |
| A16 | Jauge « Plan Knafo » ; note : « Baisse des dépenses annoncée, en milliards d'euros par an. » | 280 Md€ | « par an » (aucune année écrite dans la jauge) | E net | `#constat`, `#balance` | 356 à 359 |
| A17 | Sébastien Lecornu : « Annonce 54 milliards d'économies et propose les quelques maigres expédients habituels. » ; jauge « Plan Lecornu » | 54 Md€ | « par an » (note de la jauge) ; aucune année ni source écrite | E (chiffre d'un tiers cité par la page) | `#constat`, duels et `#balance` | 337, 352 à 353, 359 |
| A18 | « 800 000 postes en moins » (face à « ne supprime pas un seul poste ») | 800 000 postes | aucune | E (paramètre, même nombre que la mesure 1) | `#constat`, duels | 342 |
| A19 | « Supprimer les agences » (face à « Veut diminuer l'enveloppe des agences ») | aucun montant | aucune | E (sans montant ; voir mesure 2) | `#constat`, duels | 345 à 346 |
| A20 | Nombre de mesures : « 20 mesures d'économies », « 20 mesures. Pièce par pièce. », « Voir les 20 mesures », compteur « 0 mesure sur 20 » | 20 mesures | 2032 | sans objet | `#accueil`, `#dossier`, compteur | 320, 322, 366, 624 |
| A21 | Code du compteur : `var OBJECTIF = 312;` (cible de la barre « Économies cumulées » ; le compteur additionne les `data-valeur`) | 312 Md€ | aucune | E (total) | script, ligne 629 ; `<aside id="compteur">` | 620 à 624, 629, 677 |

Éléments datés ou chiffrés sans rapport avec le budget (relevés pour être complet) : « © 2026 Sarah Knafo » (ligne 617) ; livre « Le Casse du siècle », « Paru le 2 septembre · Éditions Fayard » sans année (ligne 992), ISBN 9782213733135 dans les adresses Fayard et Leclerc (lignes 600, 957, 981) ; dans le code, l'image de partage s'appelle `assets-budget2026/partage-280-milliards-sarah-knafo.jpg` (lignes 13 et 18 : le dossier s'appelle « budget2026 » alors que le domaine est « budget2027 ») et la photo d'accueil `photo_2025-08-27_17-18-09.jpg` (ligne 107).

Nombre d'éléments relevés : 20 mesures, 5 dépenses nouvelles (A1 à A5), 10 totaux et sous-totaux (A6 à A15), 6 autres chiffres ou mentions (A16 à A21) : 41 éléments, plus 4 mentions datées hors budget.

## Vérification des sommes (calcul du relevé)

| Somme | Détail | Résultat du relevé | Chiffre de la page | Écart |
|---|---|---|---|---|
| Bloc 01 | 43 + 30 + 5 + 22 | 100 | ≈ 100 Md€ | 0 |
| Bloc 02 | 19 + 9 + 14 + 18 | 60 | ≈ 60 Md€ | 0 |
| Bloc 03 | 37 + 13 + 12 + 6 + 3 | 71 | ≈ 71 Md€ | 0 |
| Bloc 04 | 28 + 10 + 8 + 7 | 53 | ≈ 53 Md€ | 0 |
| Bloc 05 | 20 + 4 + 4 | 28 | ≈ 28 Md€ | 0 |
| Économies | 100 + 60 + 71 + 53 + 28 (et somme des 20 `data-valeur`) | 312 | 312 Md€ ; `OBJECTIF = 312` | 0 |
| Nouvelles dépenses | 16 + 7 + 3 + 3 + 3 | 32 | 32 Md€ | 0 |
| Baisse des dépenses | 312 − 32 | 280 | 280 Md€ | 0 |
| Partage | 140 + 140 | 280 | 280 Md€ | 0 |

Toutes les sommes tombent juste. Les sous-totaux sont précédés de « ≈ » alors que les sommes des lignes les donnent exactement.

## Ce que la page ne dit pas

- **Aucune source, aucune méthode** : la page ne cite aucun document de chiffrage, aucune source de données, aucune hypothèse, aucune base de comparaison (tendanciel, budget d'une année donnée, euros courants ou constants). Elle ne dit pas que les chiffres viennent du livre « Le Casse du siècle » ; elle renvoie seulement vers sa commande et vers sarahknafo.fr. Le code ne contient aucune donnée structurée (pas de JSON-LD, pas de commentaire, pas de texte caché).
- **Aucune date de publication ni de mise à jour** : seulement « © 2026 ».
- **Aucune trajectoire** : ni montée en charge année par année avant 2032, ni solde public, ni dette, ni pourcentage du PIB.
- **Les 140 Md€ pour « baisser les impôts »** : aucune liste d'impôts, aucun taux, aucun calendrier.
- **Les 140 Md€ pour « résorber le déficit »** : aucun niveau de déficit visé ni année.
- **Leviers non décrits** (la ligne n'a qu'un intitulé et un montant) : mesure 2 (quelles agences et quels opérateurs), 3 (quels gains), 4 (quelles compétences), 5 (quelles prestations, quelle condition), 6 (« Autres économies sur l'immigration et l'asile »), 9 (« Fin de l'assistanat » : quelles aides), 10 (« Retraites » : aucun levier, aucun paramètre), 11 (quels abus), 13 (quelles aides), 14 (quelles niches), 15 (quels chèques), 16 (quels soutiens), 17, 18 (quelle réforme), 19 (calendrier, produit de cession éventuel), 20 (« Autres économies »).
- **Paramètres incomplets** : mesure 1, ni calendrier ni répartition des 800 000 postes (État, collectivités, hôpitaux) ; mesure 8, l'année de référence « d'avant le Covid » n'est pas écrite et la page ne dit pas s'il s'agit de la contribution de la France au budget de l'Union ; mesure 12, la page ne dit pas d'où partent les trois ans ni pour qui.
- **Sens de la mesure 14** : la page range « Suppression de niches fiscales » parmi les « économies » et dans les « 280 milliards de dépenses en moins » ; elle ne dit pas par quel canal l'effet passe (dépense ou recette).
- **Effets en retour** : la page ne dit pas si les montants sont bruts ou nets d'effets sur les recettes ou sur d'autres dépenses.
- **Dépenses nouvelles** : aucun détail du contenu des 16, 7, 3, 3 et 3 Md€. Le chapeau cite « la sécurité » ; la liste dit « Intérieur et justice ».
- **Horizon de la jauge** : la jauge du constat dit « en milliards d'euros par an » pour 280 Md€, sans année, alors que le dossier et le bilan disent « pour l'année 2032 ». Le chiffre de 54 Md€ attribué à Sébastien Lecornu n'a ni date, ni année, ni source.
- **Attribution** : le texte de la page ne nomme ni Éric Zemmour ni un parti ; il ne dit pas que ce plan est le programme d'un candidat.

## Limites

- Relevé d'une copie statique du 12/12/2026 ; la page en ligne peut avoir changé depuis. Les scripts de la copie ne chargent aucune donnée extérieure (ils animent le compteur et ouvrent la fenêtre du livre), donc la copie contient tous les chiffres que le HTML affiche.
- Images non regardées : couverture du livre et logos (base64), image de partage `partage-280-milliards-sarah-knafo.jpg` et photo d'accueil (non présentes dans la copie). Une image peut porter des chiffres que ce relevé ne voit pas.
- Le sens noté est l'étiquette de la page, pas une qualification budgétaire. Aucun montant n'a été jugé, corrigé ni classé.
- Le schéma n'a servi qu'à choisir les champs à relever ; aucune valeur n'a été saisie dans les tables.
- Seuls deux fichiers ont été lus, sans recherche web : rien n'a été vérifié contre une autre source (livre, site de Sarah Knafo, déclarations, presse).
