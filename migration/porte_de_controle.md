# Porte de contrôle de la migration en tables (06/12/2026)

État de référence : commit 665d826 de `main`, étiquette `avant-migration-2026-12-06` (étiquette locale : la poussée d'une étiquette est refusée à l'atelier, erreur 403 ; à poser par Nicolas sur ce commit). Ce fichier vit dans le dépôt, pas dans le projet claude.ai : il cite des valeurs pour expliquer des écarts.

## 1. Avant la migration : la chaîne de référence rejouée deux fois

`travail/outils/lot_2026-12-05_rejouer.sh`, depuis une copie de `travail/` dans `/home/claude`, le 06/12/2026 à 19 h 16 puis 19 h 19 : sorties identiques entre les deux rejeux (889 fichiers comparés par empreinte, captures d'écran exclues), sorties suivies identiques au dépôt (hors `out/` et `design/`, exclus par la consigne), site régénéré identique à `site/`. Contrôles conformes : 70 montants de cas-types, 0 écart entre les trois calculateurs des ménages, 858 contrôles de page deux fois, 175 comparaisons du rapport, 735 montants et 362 pourcentages et euros des phrases, 25 montants après un nom de ligne, 256 lignes d'historique.

## 2. Ce que la porte compare, et le résultat

| Objet | Comparaison | Résultat |
|---|---|---|
| Grille (`migration/porte_grille.py`) | Pour chaque candidat : soldes 2032 avec et sans mesures fragiles, points de PIB, lettres, chaque ligne (compté, deux bouts, fragilité, bouts des variantes, solde strict, niveau 2032 de l'annonce, règle), « Il dit vrai » aux trois bouts et ligne à ligne, variantes (nom, soldes, lettres), solde annoncé, nombre d'annonces, écart et cinq postes | 3 864 comparaisons, 0 écart |
| Jeu de données (`migration/porte_jeu.py`) | Toutes les valeurs du jeu publié, champ par champ, dans l'ordre publié : textes, verdicts et écarts de chaque ligne, critères de transparence, variantes, deux soldes, montants des six cas-types | 8 959 valeurs, 0 écart ; 9 nombres égaux écrits sous une autre forme |
| Ménages | Cas-types du jeu contre le simulateur ; trois calculateurs sur la grille de situations, à 1 € près | 70 montants, 0 écart ; 0 écart entre calculateurs |
| Second calcul (`controle/second_calcul.py`, écrit par un agent qui n'a lu que `donnees/`) | Lignes, soldes, lettres, « Il dit vrai », solde annoncé et postes, solde strict, variantes | 1 993 comparaisons, 0 écart à la tolérance (voir § 4) |
| Rapport et version grand public | Fichiers générés depuis les gabarits et les tables contre les fichiers publiés | Identiques à l'octet (87 blocs générés, 9 retouches listées) |
| Pages | « Le budget » et « Et pour moi ? » générées contre les pages publiées | Identiques hors bloc de données ; dans le bloc, les 9 nombres ci-dessus |
| Site (`migration/comparer_site.py`) | 34 fichiers publiés contre le site régénéré | 32 identiques à l'octet ; 2 pages avec les 9 nombres ; 30 fichiers nouveaux, tous sous `/versions/2026-12-05/` ; aucun disparu |

Les 9 nombres : sept écarts nuls écrits `0` dans le jeu publié et `0.0` dans le jeu régénéré, un montant écrit `20` devenu `20.0` (taxe Zucman de Glucksmann, qui partage désormais le repère de Tondelier) et un montant écrit `15.0` devenu `15` (successions de Glucksmann). Même valeur, même affichage : les pages formatent les nombres avant de les montrer.

## 3. Ce que les règles générales ne redonnent pas : la table `lectures`

Le moteur applique les règles de `donnees/LISEZ-MOI.md`. Sur 402 lignes, 82 portent au moins une lecture propre (164 valeurs). Chaque lecture a sa nature et son motif dans la table.

| Nature | Valeurs | Ce que c'est |
|---|---|---|
| asymétrie : coût annoncé supérieur au repère | 3 | Université de Mélenchon : coût annoncé supérieur de 6 % au repère, gardé tel quel et affiché « cohérent ». |
| asymétrie : libellé du verdict | 6 | Verdict affiché « cohérent » pour un montant dans la fourchette du repère, quand les lignes du même cas s'affichent « possible » (cinq lignes) ; un verdict « cohérent » là où le repère a pris la place du chiffre annoncé (CVEC de Le Pen). |
| asymétrie : variante au maximum | 7 | Dans la variante « écarts confrontés au maximum », la ligne garde son montant compté au lieu de son bout défavorable. Cinq lignes de Tondelier, CVAE de Retailleau, postes d'Attal. |
| asymétrie : variante au milieu | 16 | Dans la variante « écarts confrontés au milieu », la ligne garde son montant compté au lieu du milieu de ses deux bouts. Lignes de Le Pen, de Tondelier, CVAE, postes d'Attal, Zucman et université de Mélenchon. |
| erreur : bout périmé dans deux variantes | 2 | Agences de Retailleau : les variantes au milieu et au maximum utilisent encore 0,54, qui n'est plus un repère de la ligne depuis le 23/11/2026 (autre bout publié : 2,0). |
| lecture documentée | 130 | Lecture écrite dans le texte de la ligne (deux chiffres du candidat, niveau 2032, autre bout, pas de double compte, précision du 05/12/2026 sur un montant inférieur au repère). Pas une asymétrie. |

Toutes sont reproduites telles que publiées. Les asymétries de variante et de libellé ne portent ni sur un solde principal ni sur une lettre principale ; celle de l'université de Mélenchon porte sur un montant compté au solde. Les lectures dites documentées le sont parce que le texte de la ligne écrit la lecture : elles n'ont pas été relues une à une contre leurs sources. Les asymétries et l'erreur sont inscrites au registre des arbitrages (06/12/2026, A-2026-12-06-45 à 50) ; aucune n'est corrigée par la migration, et leur effet n'est pas calculé.

Lignes avec une lecture documentée : `attal.a-chomage`, `attal.a-postes`, `glucksmann.g-secu`, `glucksmann.g-succ`, `le-pen.lp-capi`, `le-pen.lp-is`, `le-pen.rn24-14`, `le-pen.rn24-18`, `le-pen.rn24-43`, `le-pen.rn24-50`, `le-pen.rn25-02`, `le-pen.rn25-10`, `le-pen.rn25-15`, `le-pen.rn25-23`, `le-pen.rn25-27`, `le-pen.rn25-29`, `le-pen.rn25-45`, `lisnard.a1`, `lisnard.a5`, `lisnard.l-capi`, `lisnard.l-ens`, `lisnard.l-is`, `melenchon.d-prest`, `melenchon.m-exo2smic`, `melenchon.m-r80-juges`, `melenchon.m-r80-psy`, `melenchon.r-zucman`, `philippe.a1`, `philippe.a2`, `philippe.a4`, `philippe.p-hs`, `philippe.p-total`, `retailleau.f3-3a`, `retailleau.f3-6`, `retailleau.f4`, `retailleau.f5-4`, `retailleau.f6-1`, `retailleau.f6-2`, `retailleau.f6-3`, `retailleau.f6-5`, `retailleau.f8-4`, `retailleau.f9`, `retailleau.r-seuil0`, `tondelier.m4`, `tondelier.t-16smic`, `tondelier.t-cotisclim`, `tondelier.t-cvae`, `tondelier.t-mfs`, `tondelier.t-ordo`, `tondelier.t-ssa`, `villepin.v-bascule`, `villepin.v-decarb`, `villepin.v-fonc`, `villepin.v-fonds`, `villepin.v-ia`, `villepin.v-niches`, `zemmour.l13`, `zemmour.l16`, `zemmour.l23`, `zemmour.l24`, `zemmour.l9`, `zemmour.z-carb`, `zemmour.z-csg`, `zemmour.z-prod`.

Autres points que la migration a fait apparaître, sans lecture dans la table :
- cinq lignes confrontées dans la grille n'ont pas de bornes numériques de repère dans le jeu publié (Le Pen : retour d'impôt sur les sociétés, TVA à la source, impôt sur la fortune financière, audiovisuel public ; Mélenchon : prestations relevées de 10 %) : leurs valeurs sont des lectures, la piste de comparaison n'est pas tracée pour elles ;
- une ligne confrontée de Lisnard (C3S et CVAE) n'est pas une ligne du solde : elle est comprise dans sa baisse des impôts de production ; elle a maintenant sa ligne, de règle « incluse dans une autre ligne » ;
- cas-type du retraité, Attal : la fiche publie aux deux bouts le gel de la pension, le simulateur donne 0 à l'autre bout (pension protégée) ; la lecture publiée est dite dans le texte de la fiche et écrite dans `menages_effets` ; le contrôle des cas-types de l'ancienne chaîne ne vérifiait que le premier bout ;
- dix-huit mesures types ont plusieurs repères, chacun avec son périmètre ; le catalogue et le second relevé donnent trente pistes à relire (`migration/catalogue/rapprochement.md`).

## 4. Rapprochement du second calcul

Le second calcul a été écrit sans voir le premier, à partir des tables et de `donnees/LISEZ-MOI.md`. Premier rapprochement : 1 993 comparaisons, 4 écarts d'un centième (un poste de l'écart de Philippe, une variante de Tondelier, deux valeurs d'une variante de Zemmour). Cause unique : une somme qui tombe sur un demi-centième, arrondie au demi supérieur par le second calcul et sur le nombre binaire par le premier, qui redonne les valeurs publiées. La tolérance des soldes, postes et variantes est fixée à un centième et la règle d'arrondi est écrite dans `donnees/LISEZ-MOI.md`. Le second calcul signale aussi trois lignes confrontées sans repère (les lectures ci-dessus), deux variantes qui portent sur une ligne fragile sans la compter au solde principal (lecture littérale, conforme au publié) et une ligne de sens neutre (formule précisée).

## 5. Ce qui n'est pas encore dans la cible

- Les phrases rédigées portent leurs nombres en clair ; ils sont contrôlés contre les sorties, pas calculés. Un lien automatique entre un nombre d'une phrase et une sortie a été écarté : quand deux sorties ont la même valeur, le lien peut se tromper sans que rien ne le montre.
- Neuf lignes de l'annexe A ont dans le rapport un texte plus récent que dans les tables (`gabarits/rapport/retouches.csv`).
- Sources : 121 des 406 sources héritées ont leur copie archivée et leur empreinte rattachées (correspondance par adresse avec les index du jour) ; type, date et mode de lecture ne sont pas structurés. Montants annoncés : source, page et date restent dans les textes. Rien n'a été estimé pour combler.
- Repères : les valeurs sont en Md€ pour la mesure, sauf deux repères unitaires branchés sur un paramètre de méthode (coût par poste public, journée de détention). Le point d'indice et les autres repères par unité restent à exprimer par unité.
- Versions datées : seule la version du 05/12/2026 a son adresse `/versions/2026-12-05/` ; les versions publiées avant la migration sont dans l'historique du dépôt, pas à une adresse datée.
