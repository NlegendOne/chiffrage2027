# Second calcul de contrôle R32 (29/11/2026)

Écrit sans voir le premier calcul : aucun fichier lu sous /home/claude. Entrées : copies de `/tmp/r32_base/` (méthode, grille publiée le 29/11/2026, jeu de données) et des cinq documents de `/tmp/r32_docs/`, faites dans `/tmp/r32_second/` et `/tmp/r32_second/docs/`, lues avec `pdftotext -layout`. Calculs : `/tmp/r32_second/scripts/calcul_r32.py` (relit la grille, applique les corrections, recalcule soldes, variantes et « Il dit vrai »). Contrôle préalable : le script retrouve à 0,005 près tous les soldes, variantes et taux publiés des trois candidats avant correction.

Pages : numéro de page du PDF ; la page imprimée est donnée quand elle diffère.

Empreintes SHA-256 des documents lus :
- pap2026_travail_emploi.pdf : 0647f2547889f152b08d1c2355e5430f604f2af047fb1cfb4f82c0de7bf55ea0
- senat_np_plf2027_travail_emploi.pdf : a9f3726bc4494acf813455c2a6644b140fa704ed7e5148588fdb8dac9cc0b2de
- legifrance_arrete_ars_am_2026-01-19.txt : cc6f0e70eb870c70761d083eff1fac390c3879b5e9a549290699c3c6f2ef9270
- igf-igas_revue_absences_fp_2024-07.pdf : 5ba69facbaee3d78a1e47e0aa2b8f2cca3e11d0098f0e72c71364861c40f127a
- hcaam_quatre_scenarios_2022-01.pdf : 0f085ba408e0351c17cbd92b54275fcbc5636025349059cdc15e52a0a8f66610

---

## Point 1. Zemmour, L11 « Suppression des ARS » (1 Md€ annoncé)

### Ce que disent les documents

Ce qui finance le fonctionnement des ARS (PAP 2026, mission Travail, emploi et administration des ministères sociaux) :
- p. 238 : « Pour le financement de leurs dépenses de fonctionnement, les ARS perçoivent une subvention de l'État inscrite à l'action 33 du programme 155, ainsi que des contributions des régimes obligatoires d'assurance maladie déterminées par arrêté » ; ces recettes couvrent personnel (87 %), fonctionnement et investissement (13 %).
- p. 238 : les dépenses d'intervention sont « financées soit par l'Assurance maladie, soit par la CNSA » et portées par des budgets annexes (FIR, plan d'aide à l'investissement) : hors périmètre, non comptées.
- p. 220 : la subvention « permet de financer les dépenses de personnel et de fonctionnement des agences » ; « Son montant inscrit en projet de loi de finances pour 2026 s'établit à 627 141 633 € ».
- p. 240 : en plus de la subvention du programme 155, les ARS perçoivent « des subventions en provenance d'autres programmes budgétaires », « une contribution de l'assurance maladie » et une contribution de la CNSA (formation des médecins coordonnateurs en EHPAD, coupes PATHOS). Montants non donnés.
- p. 240 : le schéma d'emplois 2026 retire 5,7 M€ « de l'assurance maladie, financeur intégral de ces renforts en personnels » : l'assurance maladie paie bien une part du personnel.

Valeur de chaque part :

| Part | Valeurs dans les documents | Retenue | Raison |
|---|---|---|---|
| Subvention de l'État (P155, action 33) | LFI 2025 : 612 748 706 € (PAP 2026, p. 17 et 235) ; PLF 2026 : 627 141 633 € (PAP 2026, p. 220, 235, 239) ; **LFI 2026 : 625,9 M€** et PLF 2027 : 630,4 M€ (Sénat, note de présentation PLF 2027, p. 47, tableau des opérateurs ; « 630,4 millions d'euros en AE et en CP », p. 46) | **625,9 M€ (LFI 2026)** | même année que la contribution de l'assurance maladie ; la loi votée l'emporte sur le projet pour 2026 |
| Contribution de l'assurance maladie au « budget de gestion » | **183 157 282 €** pour 2026, dont régime général 177 094 777 € et MSA 6 062 505 € (arrêté du 19/01/2026, JORF du 23/01/2026, art. 1 ; total de l'annexe recalculé : 183 157 282 €) | **183,157 M€** | seule valeur publiée, année 2026 |
| Subventions d'autres programmes budgétaires | citées, sans montant (PAP, p. 240) | non trouvé | |
| Contribution de la CNSA (fonctionnement) | citée, sans montant (PAP, p. 240) | non trouvé | |
| FIR et interventions | budgets annexes (PAP, p. 238) | non compté | consigne et grille publiée |

### Calcul

- Repère : 625,9 + 183,157 = 809,057 M€, soit **0,809 Md€** (calcul de l'auteur, données officielles 2026).
- Écart au chiffre du candidat : 1,000 - 0,809 = **0,191 Md€** (surestimé ; écart minimum et maximum identiques, un seul repère).
- Composante L11 : retenu, favorable, défavorable, milieu et écart maximum appliqué passent de 0,627 à 0,809 (+0,182).

### Effet sur Zemmour

| | Publié | Recalculé |
|---|---|---|
| Solde 2032 (hors fragiles) | -17,54 (-0,58 pt) | **-17,35** (-17,354 ; -0,57 pt) |
| Solde avec fragiles | 2,96 (0,10 pt) | **3,15** (3,146 ; 0,10 pt) |
| Lettres « Ça tient » | D ; C avec fragiles | D ; C (inchangées) |
| Solde annoncé : écart | 157,54 | 157,35 |
| Poste « chiffres corrigés par un repère » | 12,57 | 12,39 |

Variantes (toutes décalées de +0,182, L11 comprise dans chacune ; aucune lettre ne change) :

| Variante | Publié | Recalculé |
|---|---|---|
| floues créditées | -3,14 / 17,36 | -2,95 / 17,55 |
| totaux non détaillés crédités | 90,59 / 111,09 | 90,78 / 111,28 |
| solde strict | -57,14 / -36,64 | -56,95 / -36,45 |
| floues et totaux crédités | 104,99 / 125,49 | 105,18 / 125,68 |
| écarts confrontés au milieu | -24,63 / -4,13 | -24,44 / -3,94 |
| écarts confrontés au maximum | -31,72 / -11,22 | -31,53 / -11,03 |
| chiffrages de l'auteur à l'autre bout | -23,64 / -3,14 | -23,45 / -2,95 |
| CSG au chiffre du livre (87,5) | 2,06 / 22,56 | 2,25 / 22,75 |
| Carburants au tiers de l'accise (10,5) | -17,54 / 11,46 | -17,35 / 11,65 |
| Total de 280 Md€ crédité en entier | 90,59 / 111,09 | 90,78 / 111,28 |

« Il dit vrai » (montant confronté inchangé, 77,7) :

| | Publié | Recalculé |
|---|---|---|
| ecarts_min | 20,333 | **20,151** |
| ecarts_max | 26,753 | **26,571** |
| ecarts_milieu | 23,543 | 23,361 |
| taux | 0,26169 (C) | **0,25934 (C)** |
| taux_milieu | 0,303 (C) | 0,30066 (C) |
| taux_max | 0,34431 (C) | **0,34197 (C)** |

« En une phrase » : part des montants vérifiés qui enjolivent, 26,2 % devient 25,9 %. La lettre reste C, à 0,9 point du seuil de 25 %.

### Restent non trouvés dans ce périmètre
- Montant des subventions d'autres programmes budgétaires aux ARS.
- Montant de la contribution de la CNSA au fonctionnement.
- Contribution de l'assurance maladie pour 2027 (arrêté non paru dans les documents) : pas de repère 2027 complet.
- Le « 623 M€ au PLF 2025 » de la grille publiée n'est dans aucun document fourni ; le PAP 2026 donne 612,7 M€ en LFI 2025 (p. 17 et 235).
- Le « milliard et demi » d'assurance maladie cité par un amendement (grille publiée) ne correspond pas à la contribution au fonctionnement : l'arrêté fixe 183 M€ pour 2026 ; le reste relève sans doute des interventions (FIR), non vérifié.

### Points sans règle écrite
- Repère incomplet : les deux parts non trouvées ne peuvent que relever le repère et réduire l'écart. Options : (a) garder 0,809, la règle « non trouvé, jamais d'estimation » ; (b) traiter l'écart comme borné par le haut et le signaler dans le texte ; (c) autre lecture au choix de Nicolas.
- Année du repère : 2026 est la seule année où les deux parts sont connues. Lecture possible : PLF 2027 (630,4) plus contribution 2026 (183,157) = 0,814, années mélangées. Non retenue ici.
- La note du Sénat écrit « + 2,3 % » dans le texte (p. 47) et « + 0,7 % » dans le tableau (630,4 / 625,9 = + 0,72 %). Le tableau est retenu, sans effet sur les montants.

### Textes du jeu de données à reprendre
Le repère publié dit « document budgétaire non ouvert » et « connue par l'exposé de l'amendement II-2909 » : le PAP 2026 est maintenant lu (p. 220, 235, 238 à 240), comme la note du Sénat (p. 46 et 47) et l'arrêté du 19/01/2026. repere_min_md et repere_max_md : 0,809 ; ecart_min_md et ecart_max_md : 0,191.

---

## Point 2. Retailleau, F3-6 « Absentéisme (3 jours de carence, autorisations d'absence) » (3,0 Md€ annoncés)

### Montants de la revue IGF-IGAS (juillet 2024), par versant

Jours de carence. Tableau 1 de la synthèse, titre « Leviers d'économies budgétaires » (PDF p. 7, page imprimée 3), en M€, « hors compte d'affectation spécial « Pensions » pour la FPE » :

| Levier | FPE | FPT | FPH | Total |
|---|---|---|---|---|
| 2e jour de carence | 67 | 74 | 33 | 174 |
| 2e et 3e jours de carence | **112** | **122** | **54** | **289** |
| 90 % de la rémunération | 300 | 300 | 300 | 900 |

- Même chiffrage, plus détaillé, dans l'annexe IV, tableau 12 (PDF p. 224, page imprimée 24 de l'annexe ; « Direction du budget, à partir de données 2022 ») : FPE (État et opérateurs en paye à façon) 113 pour un jour (situation actuelle), 67 au passage à 2 jours, 112 au passage à 3 jours, dont opérateurs 6, 5 et 8 ; FPT 94, 74, 122 ; FPH 42, 33, 54 ; total 249, 174, 289. Texte : « 112 M€ pour le budget de l'État et 289 M€ toute fonction publique avec le passage à trois jours de carence », l'État étant défini comme « FPE et opérateurs ».
- Somme des versants pour trois jours : 112 + 122 + 54 = 288, le total imprimé est 289 (arrondi de la source).
- 0,289 (trois versants) et 0,112 (État) : **vérifiés**.

Autorisations spéciales d'absence (ASA). Synthèse § 3.5 (PDF p. 36, page imprimée 26) et annexe IV § 4.2 (PDF p. 236, page imprimée 36), même texte : « un gain de 310 k jours soit 1 400 ETP pour un coût salarial de 67 M€ » :
- FPE : 140 k jours, 620 ETP, « coût employeur de 32 M€ » ;
- FPT : 110 k jours, 480 ETP, 21 M€ ;
- FPH : 70 k jours, 300 ETP, 15 M€.
- Somme des versants : 32 + 21 + 15 = 68, le total imprimé est 67 (arrondi de la source).
- 0,067 pour les trois versants : **vérifié** (valeur de la revue elle-même, plus seulement de ses reprises par la presse ou l'iFRAP).

### Recalcul

- Retenu (trois versants) : 0,289 + 0,067 = **0,356** (inchangé ; par versants, 0,288 + 0,068 = 0,356).
- Autre bout « État seul », cohérent : carence FPE 0,112 + ASA FPE 0,032 = **0,144**. Le 0,179 publié additionnait la carence de l'État seul (0,112) et les ASA des trois versants (0,067) : deux périmètres différents.
- Milieu : (0,356 + 0,144) / 2 = 0,250 (au lieu de 0,268).
- Écart minimum : 3,0 - 0,356 = 2,644 (inchangé). **Écart maximum : 3,0 - 0,144 = 2,856** (au lieu de 2,821, +0,035).

### Effet sur Retailleau

- Solde 2032 : **51,34 inchangé** (54,94 avec fragiles) ; lettres B et B inchangées.
- Variantes : « écarts confrontés au maximum » 46,82 / 49,32 devient **46,78 / 49,28** ; « écarts confrontés au milieu » 49,08 / 52,13 devient **49,06 / 52,11** ; autres variantes inchangées ; aucune lettre ne change. Somme des « defavorable » : 53,58 devient 53,54.
- « Il dit vrai » (montant confronté 64,2) : ecarts_min 11,114 inchangé, taux 0,17312 (B) inchangé ; **ecarts_max 15,271 devient 15,306 ; taux_max 0,23787 devient 0,23841, lettre_max B inchangée** (à 1,2 point du seuil de 25 %) ; ecarts_milieu 13,193 devient 13,210, taux_milieu 0,2055 devient 0,20576 (B).
- Jeu de données (ligne F3-6) : repere_min_md 0,179 devient 0,144 ; ecart_max_md 2,821 devient 2,856 ; texte « 0,179 à l'autre bout (État seul) » à remplacer par « 0,144 (État seul : 0,112 de carence et 0,032 d'autorisations d'absence) » ; la mention « revue connue par un compte rendu (Localtis) » et « chiffre de l'IGF, cité par la Fondation iFRAP » peut céder la place à la revue elle-même, maintenant lue.

### Comment la revue qualifie les 67 M€ des ASA (relevé, sans trancher)
- Le titre du § 3.5 et de l'annexe IV § 4.2 parle de « gain d'efficience équivalent à 1 400 ETP » ; le chiffre est donné comme un « coût salarial » ou un « coût employeur ».
- Les ASA ne figurent pas dans le tableau 1, intitulé « Leviers d'économies budgétaires » (p. 7), qui ne contient que les jours de carence et le taux de 90 %.
- La revue distingue trois sortes de gains (rapport, PDF p. 12, page imprimée 2) : « des gains d'efficience par la réduction du nombre de jours non travaillés mais payés », « des économies budgétaires directes » (prise en charge de la rémunération des absents) et « des économies budgétaires indirectes » (remplacements, heures supplémentaires, ETP).
- L'annexe IV (PDF p. 201, page imprimée 1) précise que les gains d'efficience remplacent des jours payés non travaillés par des jours travaillés, « sans générer d'économies budgétaires ».
- Conclusion de lecture : la revue présente les 67 M€ comme la valeur en salaire d'un gain d'efficience (1 400 ETP de temps de travail retrouvé), pas comme une économie budgétaire. Ils ne deviennent une économie que si l'employeur supprime les postes correspondants, ce que la revue ne chiffre pas.

### Points sans règle écrite
- Créditer ou non un gain d'efficience au solde. Options : (a) garder les ASA (0,356 ; État seul 0,144) ; (b) les retirer, la revue ne les comptant pas en économies budgétaires (0,289 ; État seul 0,112) ; (c) les garder au retenu et les retirer à l'autre bout (0,356 ; 0,112). Le cas de la grille le plus proche : gains de productivité sans paramètre, non crédités (Zemmour, L2), mais là il n'y avait aucun chiffre.
- Interaction avec les 90 % : le tableau 12 chiffre les 2e et 3e jours sur des jours payés à plein traitement (données 2022). Depuis la loi de finances pour 2025, ces jours seraient payés à 90 %, d'après la grille publiée, et l'économie serait un peu plus faible. Montant non trouvé, non estimé.
- Le titre du § 3.2.7 de l'annexe IV (PDF p. 224) annonce « 72 M€ ou 120 M€ d'économies budgétaires », alors que le texte et le tableau 12 donnent 67 et 112 M€ pour l'État, opérateurs compris (le total 174 ou 289 n'est retrouvé qu'avec 67 et 112). Le tableau 12 est retenu, comme dans la grille. Cela ressemble à une addition en double des opérateurs (5 et 8), non vérifié.
- Même repère chez Philippe (P-carence : 0,289, État seul 0,112) : il ne contient pas d'ASA, il est donc cohérent et n'est pas touché.

---

## Point 3. Mélenchon, « T-« 100 % Sécu » » et « M-franchises »

### Ce que dit le rapport du HCAAM (janvier 2022, scénario 3, section 2.3.4)

- **Ce que mesure 18,8 Md€** : la hausse des remboursements de l'assurance maladie obligatoire, « à comportements de recours des patients et d'offre inchangés » (p. 75), sur les données de 2017 (tableau 10, p. 76, « Ines-Omar 2017, calculs DREES »). Le périmètre est la dépense opposable : ville à 100 %, hôpital (tickets modérateurs, participations forfaitaires, forfait journalier), tickets modérateurs de tous les médicaments, 100 % santé et soins dentaires conservateurs (p. 75). Les dépassements d'honoraires et la liberté tarifaire restent hors champ. L'annexe 4 (p. 134) le dit aussi : « hausse des remboursements pour la Sécurité sociale de 18,8 milliards d'euros ».
- **Coût complet pour les finances publiques : 22,5 Md€** (titre du § 2.3.4.4, p. 79 ; p. 80 : « la réforme conduirait les finances publiques à prendre en charge 22,5 Mds d'euros » ; p. 134). Détail à l'annexe 4 (p. 134) : 18,8 de remboursements, plus 3,6 de perte de TSA, plus 0,130 de perte nette sur les dispositifs liés aux complémentaires (C2S contributive -0,230, CSG, CRDS et forfait social sur les participations employeurs -0,610, impôt sur le revenu -0,100, contrats Madelin +0,265, aides aux fonctionnaires +0,032, hausse du forfait social +0,510). 18,8 + 3,6 + 0,13 = 22,53.
- **Le chiffre 22,4 ne figure pas dans le rapport.** Le texte de la p. 79 donne une perte de TSA de 3,5 Md€ (3,6 dans l'annexe, p. 134) : 18,8 + 3,5 + 0,13 = 22,43. C'est peut-être l'origine du 22,4 de la presse, non vérifié. Le total écrit par le HCAAM est 22,5, aux p. 79, 80 et 134.
- **Franchises et participations forfaitaires : comprises dans les deux chiffrages.**
  - p. 75 : le coût de 18,8 « serait ramené à 17,4 Md € si [...] les franchises et participations forfaitaires en ville (1,4 Md € en 2017) étaient maintenues » ;
  - tableau 10, note (p. 76) : la ville est comptée « y compris ici avec la suppression des franchises et participations forfaitaires en ville » ;
  - p. 80 : 22,5 Md€, « ou 21,1 Mds en cas de maintien des franchises et participations forfaitaires en ville » ;
  - p. 134 : 18,8 Md€ « en incluant le remboursement des participations forfaitaires et franchises médicales ».
  - Montant : **1,4 Md€ (2017)**, en ville. La participation forfaitaire hospitalière est comprise dans la ligne hôpital (p. 75). Le rapport ne ventile pas ce 1,4 Md€ entre médicaments, actes et transports.

### Recalcul sans double compte

Le « M-franchises » publié porte 0 au retenu (« peut les comprendre, non vérifié ») et -2,5 à l'autre bout. Or la fin des franchises est comprise dans le 18,8 du retenu comme dans le coût complet de l'autre bout. Le -2,5 à l'autre bout s'ajoutait donc au 22,4, qui les contient déjà : double compte de 1,4 Md€ (valeur 2017).

Calcul principal (seules valeurs du HCAAM, une seule année, 2017) :

| Composante | Retenu | Favorable | Défavorable (autre bout) |
|---|---|---|---|
| T-« 100 % Sécu » | -18,8 (inchangé) | -18,8 | **-22,5** (au lieu de -22,4 ; coût complet, franchises comprises) |
| M-franchises | 0 (inchangé, maintenant **vérifié** : compris dans T) | 0 | **0** (au lieu de -2,5 ; compris dans T aux deux bouts) |
| Ensemble des deux | -18,8 | -18,8 | **-22,5** (au lieu de -24,9 ; +2,4) |

Effet sur Mélenchon :
- **Solde principal (retenu) : inchangé, -183,81** (-168,81 avec fragiles) ; lettres D et D inchangées. Sur les règles écrites, je ne trouve pas de raison qui oblige à le changer : le 18,8 est la valeur sourcée la plus favorable (§ 2, règle 6) et il comprend déjà les franchises. Voir quand même la lecture par la règle 14, plus bas.
- **Solde à l'autre bout (somme des « defavorable »)** : -284,36 devient **-281,96** hors fragiles (+2,40) ; -279,61 devient **-277,21** avec fragiles.
- Variante « chiffrages de l'auteur à l'autre bout » : -255,28 / -240,28 devient **-252,88 / -237,88** ; lettre D inchangée.
- Autres variantes : inchangées (elles partent du retenu ou ne touchent pas ces lignes).
- « Il dit vrai » : inchangé (ces deux lignes sont des chiffrages de l'auteur, non confrontées) ; taux 0,3845 (C), taux_max 0,72066 (D).
- Traitement à réécrire : « M-franchises : 0 ; compris dans le chiffrage du HCAAM (18,8 Md€ au retenu, 22,5 à l'autre bout, dont 1,4 Md€ de franchises et participations forfaitaires en ville en 2017 ; p. 75, 76, 80, 134) » ; « T : 18,8 (hausse des remboursements de l'AMO) à 22,5 (coût complet pour les finances publiques), HCAAM, janvier 2022, lu le 29/11/2026 », à la place de « HCAAM 2022 (presse) » et de 22,4.

### Points sans règle écrite
- **Valeur des franchises à l'autre bout.** Options :
  - (a) calcul principal ci-dessus, valeurs du HCAAM seules (2017) : T -22,5, M 0, ensemble -22,5 ;
  - (b) le coût complet hors franchises plus la valeur la plus récente des franchises : T -21,1 et M -2,5, ensemble -23,6. Le 2,5 Md€ (Cour des comptes, 2025) vient de la grille publiée ; le document n'est pas fourni et je ne l'ai pas vérifié. Cela mêle une simulation de 2017 et une valeur de 2025. Dans ce cas, la somme des « defavorable » serait -283,06 hors fragiles et la variante « chiffrages de l'auteur à l'autre bout » -253,98.
- **Règle 14 au retenu.** Si 1,4 Md€ (2017) et 2,5 Md€ (2025) sont deux valeurs officielles du même indicateur, à niveau de source égal, la règle 14 désigne la plus récente, y compris au retenu : T -17,4 et M -2,5, ensemble -19,9 au lieu de -18,8, soit un solde principal de -184,91 (-1,10). Ce n'est pas établi : le HCAAM ne donne que la ville, le périmètre du chiffre de la Cour n'a pas été lu, et le 1,4 est un élément d'une simulation d'ensemble de 2017. À arbitrer par Nicolas ; non appliqué ici.
- **Règle 11 et coût complet.** Le 22,5 comprend des effets mécaniques sur d'autres assiettes (TSA, CSG, CRDS, forfait social, impôt sur le revenu). La règle 11 compte une dépense sans ces effets, « seule exception, le chiffrage d'un tiers qui inclut ces effets, repris tel quel ». Ici le tiers donne les deux chiffres (18,8 sans les effets, 22,5 avec), et la règle ne dit pas lequel retenir. La grille met 18,8 au retenu (règle 6) et le coût complet à l'autre bout ; je garde ce choix.
- **Périmètre et année** (limites 9 et 14) : le scénario du HCAAM couvre la dépense opposable, hors dépassements, et suppose que la moitié des assurés quittent leur complémentaire (p. 78). Le programme parle de « complémentaires intégrées ». Les montants sont ceux de 2017, non revalorisés.

---

## Résumé des chiffres

| Point | Valeur publiée | Valeur recalculée | Effet |
|---|---|---|---|
| 1. Zemmour L11 | repère 0,627 (PLF 2026, État seul) ; écart 0,373 | **0,809** (625,9 LFI 2026 + 183,157 assurance maladie 2026) ; **écart 0,191** | solde -17,54 devient **-17,35** ; avec fragiles 2,96 devient **3,15** ; « Il dit vrai » : ecarts_min 20,151, ecarts_max 26,571, taux **0,25934 (C)**, taux_max **0,34197 (C)** ; aucune lettre ne change |
| 2. Retailleau F3-6 | 0,356 ; autre bout 0,179 | 0,356 (vérifié) ; **autre bout État seul 0,144** (0,112 + 0,032) | solde 51,34 inchangé ; écart max 2,821 devient **2,856** ; taux_max 0,23787 devient **0,23841 (B)** ; variante maximum 46,82 devient 46,78, milieu 49,08 devient 49,06 |
| 3. Mélenchon T et M-franchises | T -18,8 / -22,4 ; M 0 / -2,5 | T -18,8 / **-22,5** ; M 0 / **0** (franchises comprises dans les deux chiffrages du HCAAM, 1,4 Md€ en 2017) | solde -183,81 inchangé ; somme des « defavorable » -284,36 devient **-281,96** (+2,40) ; variante « chiffrages de l'auteur à l'autre bout » -255,28 devient **-252,88** ; lettres et « Il dit vrai » inchangés |
