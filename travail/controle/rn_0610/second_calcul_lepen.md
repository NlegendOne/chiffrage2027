# Le Pen : second calcul de contrôle (dossier du RN du 6/10/2026 et retraites du 17/11/2026)

23/11/2026. Calcul écrit sans voir le premier : ni `synthese/lepen_r14.py`, ni `synthese/grille_finale.json`, ni `controle/rn_0610/releve_A.json`, ni aucun fichier qui contient « lepen_r14 » ou « R14 » n'a été ouvert. Pour la même raison, `journal_projet.md`, `synthese/grille_finale.py`, la fiche de Ruffin et `controle/tondelier_controle.*` n'ont pas été lus (ils contiennent la chaîne « R14 »). Les repères de Ruffin viennent donc de la grille publiée seulement.

Données : `controle/rn_0610/releve_B.json` (125 mesures, diapositives 24 à 26). Résultat ligne par ligne : `second_calcul_lepen.json`.

## Résultat

| | Md€ | Points de PIB | Lettre |
|---|---|---|---|
| Solde 2032, hors fragiles | -47,35 | -1,57 | D |
| Solde 2032 avec fragiles | -28,53 | -0,94 | D |
| Bout favorable (floues, neutres et retours crédités, hors fragiles) | +95,50 | | |
| Bout défavorable (hors fragiles) | -63,53 | | |

« Il dit vrai » : 13 lignes confrontées, 72,24 Md€ ; écarts minimum 15,14 ; écarts maximum 35,30 ; taux 20,96 % : **B** (48,9 % avec les écarts maximum).

Répartition des 129 lignes (125 du dossier et 4 du projet retraites) : 28 précises créditées (+31,76) ; 35 floues non créditées (101,77 au bout favorable) ; 10 neutres (23,29 au bout favorable) ; 5 retours non crédités (9,79) ; 18 coûts du candidat (-41,93) ; 6 coûts non vérifiables (-14,95) ; 4 enveloppes (-32,30) ; 12 confrontées (+5,72 hors retour d'IS) ; 5 à risque ; 2 ponctuelles ; 1 non rattachée (3,6) ; 1 calcul de l'auteur (prisons) ; 2 remplacées (retraites).

## Choix faits

1. **Niveau 2032 = valeur 2031 du tableau** (§ 2, règle 1, montant « à terme »). Deux exceptions, écrites : la TICPE au niveau de 2017 (3,9 en 2027, puis 0 dans le tableau) est comptée -3,9, par le choix C5 accepté le 23/11 (un niveau de taxe est permanent s'il n'est pas dit temporaire), 0 au bout favorable ; même lecture pour la « suppression des taxes à faible rendement » (-0,2, 0 au bout favorable).
2. **Retraites** : les deux lignes du dossier (réforme 9,5 ; réparation 15) sont remplacées par le projet du 17/11 tel quel : -18,6 ; +2,7 ; +5,8 ; capitalisation 0.
3. **Les 200 000 postes en moins** (annonce de presse du 6/10, absente du dossier) ne sont pas ajoutés : le dossier chiffre ses baisses d'effectifs dans ses propres lignes (collectivités 3,75 ; hôpitaux 0,8 ; 35 h dans la FPT 1,3), et les compter en plus ferait un double compte (règle C12). Variante : 200 000 x 50 600 € = 10,12 à la place des lignes 24-3 et 25-49 (+5,57 ; +4,27 si la ligne des 35 h est aussi remplacée).
4. **Transferts entre administrations publiques comptés neutres** : FCTVA (0,4), cotisation employeur des collectivités à la CNRACL (3,2), TVA reprise aux collectivités (3,4), part de TSCA aux SDIS (coût de 1,2 au bout défavorable).
5. **Opérations sans effet sur le solde, neutres** : bons du Trésor à intérêt précompté (4,2 ; les intérêts sont enregistrés en droits constatés), certificats d'économies d'énergie et de production de biogaz (8,0 et 1,26 ; même traitement que Retailleau R-CEE), TURPE (2,0 ; tarif des réseaux, hors administrations), vente de HLM (0,83 ; opération sur actifs).
6. **Retours non crédités (règles 10 et 11)** : retour d'IS (4,59), retour de TVA (0,33), baisse des dépenses liées à l'insécurité (2,0), charge de la dette (3,04), obligation de pointer (0,15).
7. **Coûts comptés en entier** quand ils sont annoncés sans repère : CFE (8,1), Dutreil (1,75), TVA nulle sur 100 produits (3,5), mesures sectorielles (15), recherche (9), familles de travailleurs (5,3), outre-mer (3), etc.
8. **Lignes floues** : toute ligne sans levier, liste ni paramètre, toute lutte contre la fraude sans base ni taux, toute liste ouverte (« etc. »), toute hausse sans montant de la hausse. Les plus lourdes : agences (10,1), dépenses indues (9,51), prix national de l'électricité (9,34), coûts hospitaliers (8,25), IS assis sur le chiffre d'affaires (7,5), marchés publics (5,8), parc immobilier (5,1), autoroutes (4,4).

## Classements discutables

| Ligne | Mesure | Classement retenu | Pourquoi c'est discutable | Effet de l'autre choix |
|---|---|---|---|---|
| 24-18 | TVA à la source (18,0) | Confrontée, 10,0 crédités, écart 8 à 12 | Instrument précis mais rendement de fraude ; seul repère trouvé (DGFiP 2024, 6 à 10 Md€) est présenté par la DGFiP comme un minorant ; l'écart de la Commission (6,0 % en 2022) n'a pas de montant en euros trouvé. Repère nouveau, chez aucun autre candidat | Floue : solde -57,35 ; précise non bornée : -39,35 ; non confrontée : « Il dit vrai » 13,2 % (B) |
| 24-21 | Prestations de solidarité après 5 ans de travail (12,2) | Fragile, confrontée, 6,7 avec fragiles, écart 5,5 à 10,6 | La condition porte sur 5 ans de travail et non de résidence : j'ai monté le haut du repère de 2,7 à 6,7 (retrait de toutes les aides non contributives aux extra-européens, même étude Montaigne 2022) | Repère identique à Lisnard et Retailleau (1,6 à 2,7) : écart minimum 9,5, taux 26,5 %, **lettre C** ; non confrontée (comme E1 publié) : 16,1 % sur 60,04, lettre B |
| 26-21, 26-20, 26-23 | Contribution à l'UE (13,12), pondération climatique (1,18), droits de douane (2,2) | À risque (décision sur les ressources propres, unanimité) | Même obstacle que E4 et Zemmour L15 ; les droits de douane et la pondération sont rangés au même titre | Comptées : solde +16,5 |
| 24-49 | TVA à 5,5 % sur toutes les énergies (-12,2) | Fragile, confrontée (12 à 17), écart 0 à 4,8 | Exclure un coût fragile améliore « Ça tient » (limite 1) ; même traitement que LP-TVA et Roussel | Non fragile : solde -59,55 |
| 24-30 | Taxe de 14 % sur les transferts vers les pays tiers (1,92) | À risque | Obstacle tiré de l'article 63 § 2 TFUE (paiements avec les pays tiers), sans décision ni avis trouvé qui vise la mesure | Précise créditée : solde -45,43 |
| 24-3 | Effectifs des collectivités (3,75) | Précise créditée | Aucun nombre de postes ; créditée comme une enveloppe de coupe (Retailleau F4) | Floue : -51,10 |
| 25-35 | Logement social, dont fin de l'exonération de taxe foncière (3,2) | Précise créditée | Un levier nommé (« dont »), le reste sans détail | Floue : -50,55 |
| 25-39, 25-33 | CEE (8,0), intérêts précomptés (4,2) | Neutres | Lecture de comptabilité nationale ; le RN y voit des gains | Crédités : +12,2 |
| 24-2, 24-7, 24-8 | FCTVA, CNRACL, TVA des collectivités (7,0) | Neutres (transferts entre administrations) | Les collectivités, tenues à l'équilibre, pourraient réduire leurs dépenses d'autant | Crédités : +7,0 |
| 24-14 | Retour d'IS (4,59) | Non crédité, mais confronté (écart 0,32 à 1,24) | Même traitement que Retailleau F8-4, avec un calcul de l'auteur (25 % de la baisse) | Non confronté : taux 21,9 % (B) |
| 25-20 | 30 000 places de prison (1,0 par an) | Calcul de l'auteur : fonctionnement 1,15 (1,40) | Le 1,0 du candidat est la construction, encore en cours en 2032 au rythme du tableau | Construction ajoutée : -48,35 |
| 24-50 | TICPE au niveau de 2017 (3,9 puis 0) | -3,9 (choix C5) | C5 a été tranché avant la lecture du tableau, qui met la ligne à 0 dès 2028 | 0 : -43,45 |
| 25-6 | Subvention au 3e enfant pour les « jeunes ménages français » (3,9) | Coût compté, non fragile | La condition de nationalité est fragile, la dépense ne l'est pas : la sortir de la lettre améliorerait le solde | Fragile : -43,45 hors fragiles |
| 24-43 | IFF à la place de l'IFI (5,0) | Confrontée au repère de l'ISF rétabli (2,0 à 4,5), écart 0,5 à 3,0 | L'ISF n'est pas la même mesure ; il sert de borne haute (l'IFF taxe une assiette plus étroite) | Non vérifiable : écart minimum 14,64 |
| 25-29 | Politique de la ville (0,65) | Confrontée, écart nul | « Réforme » sans paramètre ; le montant égale tout le programme 147 | Floue : -48,0 |

Aucun de ces choix pris seul ne change la lettre « Ça tient » (D) ; seul le repère de la ligne 24-21 fait passer « Il dit vrai » de B à C.

## Repères utilisés et fichier d'origine

| Thème | Repère | Fichier |
|---|---|---|
| C3S | environ 5 Md€ (PLFSS 2026), écart nul | `sources/retailleau/fiche.json` F14-C3S |
| CVAE | nulle en 2032 en droit actuel (loi 2025-127, art. 62) | `sources/retailleau/fiche.json` F14-CVAE ; `synthese/relecture_r5.py` point 16 (Philippe A2) |
| Retour d'IS | non crédité (règle 11), montant confronté au taux d'IS de 25 % | `synthese/grille_v612.json` Retailleau F8-4 |
| CFE | pas de repère de la CFE seule (Montaigne 2022 : CFE et C3S, 9,1 à 10,1) | `synthese/maj_r13.py` V-prod ; `synthese/relecture_r5.py` point 8 |
| AME | AME remplacée par une aide d'urgence : 0,7 (Montaigne 2024) ; fin sans remplacement 1,21 à 1,57, autre mesure | `sources/lisnard/fiche.json` A7 ; `sources/zemmour/fiche.json` L17 ; `synthese/relecture_r5.py` |
| Prestations selon la durée de séjour | Montaigne 2022 : 2,1 (1,6 à 2,7) ; retrait total pour les extra-européens 6,7 | `synthese/decisions_r10.py` ; `sources/lisnard/fiche.json` A6 |
| Prestations selon la nationalité | à risque (89-269 DC ; CEDH Gaygusuz), non confrontée | `sources/le-pen/fiche.json` E1 ; `sources/zemmour/fiche.json` L3 |
| Audiovisuel public | 2,0 (Montaigne 2024, programme du RN) à 3,82 (PLF 2027) | `sources/zemmour/fiche.json` L21 |
| Politique de la ville | programme 147 : 0,65 (Sénat, 2026) | `sources/zemmour/fiche.json` L7 |
| Agences | aucune structure nommée : floue (règle N1) | `work/maj_2026-11-23_arbitrage.md` § 2 et § 7 ; `synthese/maj_r13.py` |
| Prisons | 105 € (Cour des comptes 2023) ou 128 € par journée de détention | `synthese/relecture_r5.py` points 24 et 26 |
| Permis de conduire | 1 335 € à 1 800 € par permis | `sources/le-pen/fiche.json` J3 ; `synthese/relecture_r5.py` point 13 |
| Part fiscale | 3,4 (Montaigne 2024) | `sources/le-pen/fiche.json` J2 |
| IR des moins de 30 ans | 3,7 sans plafond : borne haute seulement | `sources/le-pen/fiche.json` J1 ; `synthese/relecture_r5.py` point 1 |
| Prestations réservées / visas | hausse sans montant : floue | `sources/zemmour/fiche.json` L18 |
| Associations « hors intérêt général » | critère non défini : floue | `synthese/grille_v612.json` Zemmour L22 (Retailleau F5-4 créditée sur un rapport cité) |
| Budget de l'UE | à risque, pas de baisse unilatérale | `sources/le-pen/fiche.json` E4 ; `sources/zemmour/fiche.json` L15 |
| Rachats d'actions, superdividendes | taux et assiette non publiés : floue | `synthese/grille_v612.json` Mélenchon R-rachats, R-superprofits |
| TVA sur les énergies | 12 à 17 toutes énergies (Terra Nova, novembre 2026 ; gouvernement 17) ; fragile | `sources/le-pen/notes_lecture.md` ; `work/maj_2026-11-18_temps1.md` LP10 ; `synthese/decisions_r11.py` (Roussel R-tva) |
| ISF / IFF | ISF rétabli 4,5 (Institut Avant-garde 2026) ; 2,0 à l'autre bout | `synthese/grille_v612.json` Tondelier T-ISF ; `synthese/maj_r13.py` V-ISF |
| Apprentissage dans le supérieur | repère de Ruffin E3 (bas 0,6) | `synthese/grille_v612.json` Ruffin E3 |
| APD | mission APD 3,17 : borne haute seulement ; coupe chiffrée créditée comme Retailleau F4 | `sources/zemmour/fiche.json` L14 ; `synthese/grille_v612.json` Retailleau F4 |
| CEE | hors budget : neutre | `synthese/grille_v612.json` Retailleau R-CEE |
| Hausse de 1,4 point sur le capital | 2,7 à 2,8 sur tous les revenus du capital, autre assiette que le PFU | `synthese/grille_v612.json` Tondelier T-CSGcap |
| TVA à la source (nouveau) | manque à gagner de TVA 6 à 10 Md€ (DGFiP Analyses n° 07, 03/09/2024, minorant) ; 6,0 % en 2022 (Commission, relayé par la Tax Foundation) | recherche du 23/11/2026, pages non archivées |

## Points à signaler

- Les lignes floues pèsent 101,77 Md€ au bout favorable : c'est l'essentiel de l'écart entre le solde retenu (-47,35) et le solde du candidat (140,3 par la somme des lignes).
- Deux repères sont nouveaux et non archivés (DGFiP 2024, Tax Foundation) ; le repère de Terra Nova (novembre 2026) n'est connu que par la note du 18/11.
- La taxe de 14 % sur les transferts est classée fragile sur le seul texte du traité ; à confirmer par une source juridique avant toute publication.
