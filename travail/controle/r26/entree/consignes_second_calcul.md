# Second calcul de contrôle de la mise à jour du 27/11/2026 (R26) : consignes

Ce calcul s'écrit **sans voir le premier**. Il recalcule, à partir de la grille publiée le 26/11/2026, l'effet des décisions et des faits listés ci-dessous, puis donne les soldes et les lettres de chaque candidat.

## Ce que tu peux lire, et rien d'autre

- `controle/r26/entree/grille_publiee_2026-11-26.json` : la grille publiée le 26/11/2026 (point de départ ; ses montants sont les entrées).
- `controle/r26/entree/consignes_second_calcul.md` : ce fichier.
- `methode.md` : la méthode (règles du § 1 et du § 2, dont les règles 9, 13 et 14 du 27/11/2026).
- `controle/r23/second_calcul_annonce.md` : la règle du « solde annoncé » telle qu'appliquée par un précédent second calcul (définitions seulement).
- `sources/archives/2026-11-27/` (copies des sources, et `INDEX.md`) ; au besoin les copies plus anciennes de `sources/archives/`.

Interdits : tout autre fichier du dépôt, en particulier `synthese/` (dont `maj_r26.py` et `grille_finale.json`), `out_maj_2026-11-27/`, `sources/*/fiche.json`, `sources/maj_fiches_2026-11-27.py`, `releves/`, `journal_projet.md`, `rapport_maj/`, l'historique git au-delà de la branche `main`. Pas de recherche en ligne.

## Définitions (rappel, détail dans la méthode)

- Solde 2032 : somme des montants retenus des lignes non fragiles ; solde avec fragiles : somme de toutes les lignes. Lettre « Ça tient » : A ≥ 72,48 ; B ≥ 36,24 ; C ≥ 0 ; D < 0 (même lettre calculée aussi avec les fragiles).
- Solde strict : solde 2032 moins les économies et recettes créditées au seul chiffre du candidat (sans repère, sans chiffrage d'un tiers, sans calcul de l'auteur sur une donnée officielle) ; dans la grille, le champ `strict_sortie` d'une ligne porte le montant qui sort.
- « Il dit vrai » : somme des écarts minimum ÷ somme des montants confrontés (lignes de `il_dit_vrai.lignes`) ; A < 10 %, B < 25 %, C < 50 %, D au-delà ; moins de trois lignes confrontées : « rien à vérifier ».
- Ligne confrontée : coût retenu = -(montant annoncé + écart minimum) ; économie ou recette retenue = montant - écart minimum. Un montant annoncé plus favorable que le repère (coût annoncé supérieur au repère, économie annoncée inférieure au repère) cède la place au repère, écart nul (§ 2, règle 6, précision v6.8).
- Solde annoncé : voir `controle/r23/second_calcul_annonce.md` ; une ligne nouvelle annoncée avec un montant y entre à son montant annoncé ; une ligne retirée en sort.

## Décisions à appliquer (arbitrages de Nicolas du 27/11/2026, décidés avant le calcul de leur effet)

- D1 : coût d'un poste public = 58 700 € par emploi en équivalent temps plein (méthode, § 2, règle 9), pour tous, à la place de 50 600 €. Vérifie toi-même la division sur les tableaux de l'Insee archivés (`T_7301_fr.xlsx` : rémunération des salariés des administrations publiques, 2024 ; `T_1109_fr.xlsx` : emploi en équivalent temps plein, 2024) et dis si tu trouves 58 700 € à la centaine près.
- D2 : coût d'une journée de détention = 129,33 € (méthode, § 2, règle 13), à la place de 105 €. Autre bout : aucun.

Lignes et variantes de la grille publiée qui dépendent d'un coût par poste (nombre de postes tel qu'écrit par les programmes) : Tondelier T-postes (350 000 ; autre bout 250 000) et T-classes (classes de 19 et de 12 : 24 730 à 27 626 postes, borne défavorable seulement), variante « Postes au programme de juillet seulement » (30 200) ; Philippe P-postes (250 000 en moins) et le total P-total (les postes y sont retirés du total de 150 Md€) ; Lisnard L-procureurs (2 225) ; Mélenchon D-ens (10 000, le candidat compte 0,5 Md€ : ligne à confronter) et D-classes (24 730 - 10 000 ; 27 626 - 10 000 à l'autre bout) ; Attal A-postes (100 000 en moins, le candidat compte 7 Md€, ligne confrontée) et A-magistrats (3 000) ; Retailleau F3-1 (400 000 en moins, le candidat compte 25 Md€, ligne confrontée) ; Zemmour L1 (800 000 en moins, le candidat compte 40 Md€, ligne confrontée) ; Roussel R2 (500 000 postes, le candidat compte 27 Md€, confrontée) et son total R1 (300 Md€ de dépenses, dont R2 compté au repère). Cherche s'il en existe d'autres dans la grille et signale-les.

Lignes qui dépendent du coût d'une journée de détention : Le Pen RN25-20 (30 000 places), Lisnard L-prisons (20 000), Zemmour Z-prisons (100 000) ; fonctionnement = places x 365 x coût par jour.

## Faits nouveaux (veille du 24 au 26/11/2026) à traiter par les règles de la méthode

1. Zemmour, assurance chômage (CNews et Europe 1, 26/11/2026 ; deux sources de presse : compte rendu d'Europe 1, Économie Matin archivé) : douze mois d'indemnisation au plus au lieu de dix-huit, allocation de 75 % du salaire puis 50 %, trois mois de travail pour un mois indemnisé, aucune indemnisation après une rupture conventionnelle ; « la réforme du chômage va rapporter 30 milliards ». Aucun chiffrage d'un tiers de ces paramètres trouvé (l'Unédic a chiffré la réforme de 2024, 4 à 5,4 Md€, autre mesure). Ligne nouvelle.
2. Zemmour, successions : « les droits de succession en ligne directe » (entretien au JDD du 15/11/2026, extrait archivé), « transmissions par voie directe » (26/11/2026). La grille publiée compte la suppression de tous les droits de succession (Z-succ). Données : droits de succession de 2023, 15,7 Md€ (déjà dans la grille) ; part payée en ligne directe : DG Trésor, Documents de travail n° 2021/5, tableau 1 (copie archivée). Donations : 20,8 Md€ de droits de mutation à titre gratuit en tout (succession et donation) dans la même série. Le candidat dit 8 Md€ (une seule source).
3. Zemmour, retraites : 64 ans puis 65 ans à partir de 2032, passage progressif à la capitalisation pour les personnes nées après 1980 (une seule source, compte rendu d'Europe 1) ; ni calendrier, ni paramètres, ni montant.
4. Zemmour, impôts de production : 16 Md€ (une seule source, 26/11/2026) ; la grille publiée a la ligne Z-prod, floue, non chiffrée.
5. Zemmour, total annoncé : 280 Md€ (140 pour les baisses d'impôts, 140 pour le déficit) ; la grille publiée a un total non détaillé Z-total. Recalcule-le si la ligne 1 change ce qui est détaillé.
6. Le Pen, intercommunalités : le 24/11/2026 (message sur X, dépêche AFP), la suppression des EPCI et des métropoles (ligne RN24-04 du dossier du 06/10/2026) est remplacée par la liberté des maires d'y adhérer ou d'en sortir.
7. Le Pen, impôt sur les sociétés (débat de l'U2P, LCI, 25/11/2026 ; AFP reprise par BFM Business, archivée ; Les Echos reprises par Quartz) : barème progressif à cinq tranches, baisse de 3,2 Md€ pour les TPE et de 3,0 Md€ pour les PME ; « à enveloppe constante » selon une seule source (Les Echos), par une tranche supérieure plus haute pour les plus grandes entreprises, sans taux ni seuil.
8. Mélenchon, gratuité de l'école (point R1 du doc de suggestions) : ligne D-cantine de la grille publiée, chiffrée par le candidat à 3,6 Md€ (cantine). Son programme (archivé : `melenchon2027_p4_chapitre2_education.html`) vise la gratuité réelle de l'éducation publique (cantine, transport, périscolaire, manuels, fournitures). Institut Montaigne 2022 (archivé) : 7,2 Md€ par an pour le public, 8,7 avec le privé sous contrat.
9. Lisnard, successions (R4) : « la suppression des droits de succession en ligne directe – ce qui règle par ailleurs la transmission des entreprises familiales » (page « Changer de logiciel fiscal », archivée). La grille publiée a une ligne L-transm (transmission des entreprises). Même mesure que Zemmour : même repère (règle de fond 4). La même page rend aussi la CSG et la CRDS entièrement déductibles de l'impôt sur le revenu : dis si tu trouves un chiffrage.
10. Attal, classes (R5) : « moins de 20 élèves par classe en moyenne en primaire » (archivé : `attal_vingt_eleves_par_classe.html`). Données de la DEPP (RERS 2026, chapitres 2 et 3, rentrée 2025), les mêmes que pour les classes de 19 de Mélenchon et de Tondelier : 5 260 602 élèves du premier degré public hors ULIS et UEEA, 252 144 classes ; avec les élèves d'ULIS et d'UEEA, le nombre de classes à 20 élèves monte à 265 782. Un poste par classe nouvelle.
11. SMIC (R7) : au 1er décembre 2026, 1 501,94 € net par mois (décret n° 2026-1082 du 25/11/2026 ; copie service-public archivée), au lieu de 1 502 € écrits dans la grille. Recalcule les lignes de hausse du SMIC qui partent de ce niveau (Mélenchon, Glucksmann) avec la même formule que la grille publiée, et dis si l'arrondi change un montant.

## Ce que tu rends

Dans `controle/r26/second/` : `second_calcul_r26.md` (une phrase de jugement par ligne touchée, avec la règle appliquée) et `second_calcul_r26.json` (pour chaque candidat de la grille : lignes touchées avec retenu, favorable, défavorable ; solde 2032 ; solde avec fragiles ; solde strict ; les deux lettres ; « Il dit vrai » : somme des écarts, somme des montants, taux, lettre ; solde annoncé et nombre d'annonces). Signale chaque cas où aucune règle écrite ne tranche, avec les options, sans trancher.
