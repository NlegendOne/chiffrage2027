# Barèmes 2026 et règles de calcul du simulateur « Et pour moi ? » (v4)

Périmètre : une personne seule n'a pas d'enfant (le parent isolé est hors périmètre). Nouvelles entrées v3 : « moins30_1 » et « moins30_2 » (la personne 1, ou le conjoint, a moins de 30 ans ; sans effet pour les retraités).

Document de référence unique pour les calculateurs. Calcul **statique, en année pleine, sans effet sur l'emploi ni sur les prix**. Montants en euros. Sauf mention, aucun arrondi intermédiaire : on garde les flottants jusqu'au résultat.

Statut des sources : [O] source officielle (service-public.gouv.fr, caf.fr, impots.gouv.fr, Légifrance, douane, administrations) ; [S] source secondaire reprise du calculateur v4, signalée comme telle.

## 1. Constantes générales

| Paramètre | Valeur | Source |
|---|---|---|
| SMIC horaire brut | 12,51 € au 1er décembre 2026 | [O] service-public A17008, décret n° 2026-1082 du 25/11/2026 (S338) ; jusqu'au 17/12/2026, ce texte affichait le SMIC du 1er juin 2026 (12,31 €, S172), alors que le calcul utilisait déjà celui du 1er décembre |
| SMIC mensuel brut / net (35 h) | 1 897,35 € / 1 501,94 € | [O] idem |
| Plafond mensuel / annuel de la Sécurité sociale (PSS / PASS) | 4 005 € / 48 060 € | [O] entreprendre.service-public F33351 (vérifié le 08/10/2026) |
| Inflation retenue pour l'« année blanche » | 1,8 % | hypothèse de l'auteur (v4) |
| Salaire net moyen du privé (2024) | 2 733 € par mois | [S] Insee via La finance pour tous (S171) |
| Nombre de ménages | 31 400 000 | [S] Insee via Moneyvox (S162) |

## 2. Salariés (entrée : salaire **net** mensuel N par actif)

Brut mensuel B tel que net(B) = N, par dichotomie (précision 1e-9 €). La CET crée une baisse du net de quelques euros au passage du PSS : la fonction est croissante sur [0, PSS] et sur ]PSS, +∞[. **Règle fixée (v2)** : si net(PSS) ≥ N, chercher B dans [0, PSS] ; sinon dans ]PSS, +∞[.

T1 = min(B, PSS) ; T2 = min(max(B − PSS, 0), 7 × PSS).

Cotisations salariales (hors CSG-CRDS) :
- vieillesse plafonnée 6,90 % × T1 ; vieillesse déplafonnée 0,40 % × B — [O] CSS art. D242-4 ;
- retraite complémentaire Agirc-Arrco 3,15 % × T1 + 8,64 % × T2 ; CEG 0,86 % × T1 + 1,08 % × T2 — [S] WebLex (S151), régime Agirc-Arrco ;
- CET 0,14 % × B, **seulement si B > PSS** (sinon 0) — [S] idem ;
- cadre seulement : APEC 0,024 % × min(B, 4 × PSS) — [S] idem.

CSG-CRDS : assiette S = 0,9825 × min(B, 4 PSS) + max(B − 4 PSS, 0). CSG 9,2 % × S (dont 6,8 % déductible, 2,4 % non déductible), CRDS 0,5 % × S — [O].

net(B) = B − cotisations − 0,097 × S.

Salaire imposable mensuel = N + (0,024 + 0,005) × S.

Vérification : au SMIC, B = 1 897,35 donne N = 1 501,94 à 0,01 € près (non-cadre).

## 3. Retraités (entrée : pension **brute** mensuelle p par retraité ; âge : moins de 65 ans ou 65 ans et plus, identique pour les deux conjoints)

Pension annuelle P = 12 p. Taux selon le revenu fiscal de référence (RFR) et le nombre de parts — [O] service-public A15466 (vérifié le 01/06/2026) :

| Taux | Total prélevé (CSG + CRDS + Casa) | dont CSG déductible | Applicable si RFR ≤ |
|---|---|---|---|
| zéro | 0 % | 0 % | 13 048 + 3 484 × d |
| réduit | 4,3 % | 3,8 % | 17 057 + 4 555 × d |
| médian | 7,4 % | 4,2 % | 26 472 + 7 066 × d |
| normal | 9,1 % | 5,9 % | au-delà |

d = nombre de demi-parts au-delà de 1 = 2 × (parts − 1). Contrôle : 2 parts → 20 016 / 26 167 / 40 604 ; 3 parts → 26 984 / 35 277 / 54 736.

Pension nette = P × (1 − total). Pension imposable = P × (1 − déductible). Le taux dépend du RFR, qui dépend de la CSG déductible. **Règle fixée (v2)** : pour un taux t, notons h(t) le taux que donne le RFR calculé avec la part déductible de t. On retient t* = le plus bas des quatre taux (zéro, réduit, médian, normal, dans cet ordre) tel que h(t) soit inférieur ou égal à t. Si un point fixe existe, c'est lui ; sinon (alternance entre deux taux), c'est le plus élevé des deux. Pension nette, pension imposable, RNI et RFR sont ensuite calculés avec t*. Le même taux s'applique aux deux pensions d'un couple. Les parts utilisées pour les seuils sont les parts fiscales du foyer telles qu'elles sont retenues pour l'impôt (y compris quand une mesure supprime le quotient familial des enfants).

Simplification assumée : pas de cotisation maladie de 1 % sur les retraites complémentaires, pas de lissage sur deux ans.

## 4. Indépendants au réel, artisan ou commerçant (entrée : revenu professionnel annuel R **avant** cotisations personnelles)

[O] entreprendre.service-public F33351 (vérifié le 08/10/2026). Assiette unique A = 0,74 × R (abattement de 26 %, bornes jamais atteintes entre 15 000 et 150 000 €). x = A / PASS.

Taux qui s'appliquent **à toute l'assiette** (interpolation linéaire entre les bornes) :
- maladie-maternité : 0 % si x < 0,2 ; de 0 à 1,5 % entre 0,2 et 0,4 ; de 1,5 à 4 % entre 0,4 et 0,6 ; de 4 à 6,5 % entre 0,6 et 1,1 ; de 6,5 à 7,7 % entre 1,1 et 2 ; de 7,7 à 8,5 % entre 2 et 3 ;
- allocations familiales : 0 % si x ≤ 1,1 ; de 0 à 3,1 % entre 1,1 et 1,4 ; 3,1 % au-delà.

Autres cotisations :
- indemnités journalières 0,5 % × A si A ≥ 0,4 × PASS, sinon 0 ;
- retraite de base 17,87 % × min(A, PASS) + 0,72 % × max(A − PASS, 0) ;
- retraite complémentaire 8,1 % × min(A, PASS) + 9,1 % × min(max(A − PASS, 0), 3 PASS) ;
- invalidité-décès 1,3 % × min(A, PASS) ;
- formation professionnelle (commerçant) 0,25 % × PASS = 120,15 €.

CSG 9,2 % × A (6,8 % déductible), CRDS 0,5 % × A.

Revenu disponible avant impôt = R − cotisations − CSG − CRDS. Revenu imposable = R − cotisations − 6,8 % × A. Revenu d'activité retenu pour la prime d'activité = revenu imposable / 12.

## 5. Impôt sur le revenu 2026 (revenus 2025) — [O] brochure pratique IR 2026 (S154), LF n° 2026-103

- Salaires : abattement de 10 % **par personne**, minimum 509 €, maximum 14 555 € (sans dépasser le salaire) — valeurs v4.
- Pensions : 10 % par pensionné avec un minimum de 454 € (sans dépasser la pension), plafond **par foyer** de 4 439 € — [S] (S155).
- Indépendants : revenu imposable du § 4, sans abattement.
- RNI = somme des revenus nets catégoriels. Abattement des personnes de 65 ans et plus : 2 822 € si RNI ≤ 17 670 € ; 1 411 € si RNI ≤ 28 430 € ; doublé si les deux conjoints ont 65 ans et plus. RFR = RNI − cet abattement (aucun autre élément).
- Parts : seul 1, couple 2 ; + 0,5 pour chacun des deux premiers enfants, + 1 à partir du troisième.
- Barème par part : 0 % jusqu'à 11 600 ; 11 % jusqu'à 29 579 ; 30 % jusqu'à 84 577 ; 41 % jusqu'à 181 917 ; 45 % au-delà.
- Plafonnement du quotient familial : impôt = max(barème(R/N) × N, barème(R/N0) × N0 − 1 807 × 2 (N − N0)), N0 = 1 (seul) ou 2 (couple).
- Décote si l'impôt brut est inférieur à 1 982 € (seul) ou 3 277 € (couple) : décote = 897 € (seul) ou 1 483 € (couple) − 45,25 % × impôt brut ; impôt = max(0, brut − décote).
- Impôt non recouvré s'il est inférieur à 61 € (impôt = 0).

## 6. Allocations familiales (au 1er avril 2026) — [O] caf.fr, barème des allocations familiales ; BMAF 478,16 € (S164)

Montants mensuels nets de CRDS, ressources = RNI du foyer **avant** l'abattement des 65 ans et plus (approximation statique des ressources N−2). Aucune allocation pour 0 ou 1 enfant.

| Enfants | Tranche 1 | Tranche 2 | Tranche 3 |
|---|---|---|---|
| 2 | 152,25 (RNI ≤ 79 980) | 76,13 (RNI ≤ 106 604) | 38,06 |
| 3 | 347,32 (RNI ≤ 86 644) | 173,66 (RNI ≤ 113 268) | 86,83 |

Enfants supposés de moins de 14 ans : ni majoration pour âge ni forfait.

**Complément dégressif (v4, CSS D521-2 ; service-public)** : au-dessus d'un plafond, le montant mensuel est celui de la tranche atteinte, augmenté de max(0, (plafond dépassé + 12 × montant de la tranche atteinte − ressources) / 12). Soit, avec R les ressources : si s1 < R ≤ s2 : t2 + max(0, (s1 + 12 t2 − R) / 12) ; si R > s2 : t3 + max(0, (s2 + 12 t3 − R) / 12).

## 7. Prime d'activité — [O] service-public F2882 (vérifié le 01/12/2026), décret n° 2026-222, Caf IT 2026-080 ; CRDS : ordonnance n° 96-50, art. 14, II, 9°, et suivi législatif de la Cnaf (S650)

- Montant forfaitaire 638,28 € × coefficient : 1 (seul, sans enfant) ; couple 1,5 ; + 0,3 pour chacun des deux premiers enfants ; + 0,4 par enfant à partir du troisième. (Contrôle : 957,42 ; 1 148,90 ; 1 340,39 ; + 255,31.)
- Revenus d'activité mensuels du foyer : salaires nets ; indépendants : revenu imposable / 12.
- Bonification individuelle, pour chaque actif de revenu mensuel r : 0 si r ≤ 59 × SMIC horaire ; 240,63 € si r ≥ 138 × SMIC horaire ; linéaire entre les deux. Avec le SMIC horaire de 12,51 € (1er décembre 2026) : 738,09 € et 1 726,38 €. (Au 1er juin 2026, avec 12,31 € : 726,29 € et 1 698,78 € ; au 1er avril 2026, avec 12,02 € : 709,18 € et 1 658,76 €.)
- Ressources = revenus d'activité + allocations familiales mensuelles **avant CRDS** (montant net du § 6, après complément dégressif et après toute mesure du candidat sur ces allocations, divisé par 1 − 0,5 %). Pensions de retraite non concernées (pas de prime pour les retraités). (Registre A-2026-12-26-26 ; jusqu'au 26/12/2026, les allocations y entraient nettes de CRDS.)
- Prime avant CRDS = forfait + 59,85 % × revenus d'activité + bonifications − max(forfait, ressources) ; 0 si ce résultat, **avant CRDS**, est inférieur à 15 €.
- **Prime versée = prime avant CRDS × (1 − 0,5 %)**, sans arrondi. C'est la prime versée qui entre dans le revenu disponible (§ 8) et dans toutes les mesures du § 10. (Registre A-2026-12-26-14 ; jusqu'au 26/12/2026, la CRDS n'était pas retirée.)
- Prestation nouvelle annoncée par un candidat (revenu familial, revenu d'incitation à l'activité) : pas de CRDS quand il n'en annonce pas ; elle est versée au montant annoncé et, si elle compte dans les ressources de la prime, elle y entre à ce même montant, sans division. (Registre A-2026-12-26-27.)
- Hypothèse : pas de forfait logement (locataire sans aide au logement ou accédant à la propriété).

## 8. Revenu disponible

dispo = salaires nets + pensions nettes + revenu disponible des indépendants + prime d'activité versée + allocations familiales − impôt sur le revenu (tout en annuel, prime et allocations × 12 ; prime et allocations nettes de CRDS).

## 9. Énergie

- Accise sur les carburants (2026) : gazole 0,6075 €/L ; SP95-E10 0,6702 €/L [O] circulaire des douanes du 30/09/2026 (60,75 et 67,02 €/hl).
- **Prix moyen TTC 2026 (v4)** : gazole 2,06 €/L ; SP95-E10 1,94 €/L [S] prix-carburant.eu, moyenne depuis le 1er janvier 2026 (provisoire). Prix hors TVA = prix TTC / 1,2.
- Dépense moyenne d'un ménage (SDES 2024, S157) : carburants 1 409 € hors TVA dont 610 € de taxes ; électricité et gaz 1 872 × (1 549 / 1 851) € hors TVA.
- Litres moyens implicites L0 = 610 / accise du carburant choisi (volumes 2024).
- Facture annuelle d'électricité et de gaz saisie TTC ; hors TVA = facture / 1,2 (TVA à 20 %).
- Valeurs préremplies : L0 arrondi au litre ; facture = 1 872 × 1 549 / 1 851 × 1,2 arrondie à l'euro (1 880 €).
- Accise sur l'électricité, catégorie « ménages et assimilés » : T = 30,62 €/MWh, tarif du 1er août 2026 au 31 janvier 2027 (guide 2026 de la fiscalité des énergies, ministère de la Transition écologique, S549).
- Part de l'État dans l'accise brute sur l'électricité : s = 5,3 / 10,3 (prévision pour 2027 : part de l'État brute 5,3 Md€, accise brute 10,3 Md€ ; PLF 2027, « Voies et moyens », tome I, p. 38, S356), sans arrondi.
- Consommation moyenne d'électricité d'un site résidentiel : C = 144,6 TWh / 35 035 000 sites, en MWh par an, sans arrondi (CRE, observatoire des marchés de détail du 2e trimestre 2026, p. 13, S548).

## 10. Mesures des candidats (effet = revenu disponible après mesure − revenu disponible de base, recalcul complet : prime d'activité, allocations, impôt, CSG des retraités)

Niveaux : P = paramètres publiés ; L = hypothèse de lecture (calculer chaque lecture, afficher min et max) ; I = illustration.

| Candidat | Mesure | Calcul | Niveau |
|---|---|---|---|
| melenchon | SMIC à 1 700 € net | tout salarié dont N < 1 700 passe à N = 1 700 | P |
| melenchon | Allocations familiales + 10 % | AF × 1,1 | P |
| melenchon | Cantine gratuite | gain direct = (enfants − 1 si la case « moins de 3 ans » est cochée, sinon enfants) × 144 jours × 3,80 € | P |
| melenchon | Carburant bloqué à 1,70 € le litre (S83 ; registre A-2026-12-22-02) | gain direct = litres × max(0 ; prix moyen TTC 2026 du carburant choisi (§ 9) − 1,70), plafond supposé appliqué toute l'année ; une seule lecture | P |
| dupont-aignan | Carburants : « baisser de 40 centimes » (S466 ; registre A-2026-12-22-04) | gain direct, deux lectures : calcul de l'auteur sur la seule TVA de l'accise = 20 % × accise du carburant choisi (§ 9) × litres ; chiffre du candidat = 0,40 € × litres. Afficher min et max. Remplace l'ancienne lecture à 0,13 € par litre | L |
| dupont-aignan | Électricité à moitié prix, gaz 20 % moins cher (S466 ; registre A-2026-12-22-05) | gain direct, deux lectures sur la facture TTC saisie (électricité et gaz ensemble) : 20 % × facture (facture tout en gaz) ; 50 % × facture (facture tout en électricité). Afficher min et max | L |
| melenchon | Pensions + 10 % | lectures : pensions × 1,1, ou pensions inchangées | L |
| ruffin | SMIC à 1 600 € net | tout salarié dont N < 1 600 passe à N = 1 600 (rectification du 22/12/2026 : la ligne disait encore 1 700 €, le calcul applique 1 600 €) | P |
| glucksmann | SMIC à 2 040,65 € brut par mois et baisse de la CSG sur les salaires (simulateur du candidat, code de la page lu le 28/11/2026) | salariés : brut mensuel B porté au moins à 2 040,65 € ; si le net avant mesure est d'au plus 4 000 € par mois, la part de 6,8 % de la CSG est remplacée par un barème par tranches d'assiette mensuelle : 2,6 % ; 8,1 % ; 9,1 % ; 9,1 % ; 9,3 % ; 9,3 %, aux seuils k × 0,9825 × 22 404,2 / 12 pour k = 1,4 ; 1,6 ; 2 ; 2,2 ; 2,6 ; 3 (9,3 % au-delà) ; la baisse ne peut pas être négative ; au-dessus de 4 000 € net, pas de baisse de CSG ; la part qui remplace les 6,8 % reste déductible. Le SMIC horaire du candidat déplace les seuils de la bonification de la prime pour tous les foyers | P |
| zemmour | Suppression de la CSG sur les revenus d'activité | salariés : net + 9,2 % × S, imposable + 6,8 % × S ; indépendants : disponible + 9,2 % × A, imposable + 6,8 % × A (donc revenu de prime d'activité aussi) | P |
| zemmour | Carburants : baisse de 40 centimes par litre | gain direct = 0,40 € × litres, une seule lecture (remplace la baisse d'un tiers des accises) | P |
| le-pen | TVA à 5,5 % sur les carburants | gain direct = 14,5 % × litres × prix moyen 2026 hors TVA du carburant choisi (§ 9) | P |
| le-pen | TVA à 5,5 % sur l'électricité et le gaz | gain direct = 14,5 % × facture / 1,2, une seule valeur (depuis le 05/12/2026, registre A-2026-12-05-49 ; rectification du 21/12/2026 : cette ligne décrivait encore deux lectures, dont 0, alors que le calcul n'en applique qu'une) | P |
| attal | « Droit au brut » : CSG supprimée jusqu'à 3 000 € bruts par mois (brochure du 02/12/2026 ; registre A-2026-12-22-25) | salariés seulement : CSG supprimée sur la part du salaire brut mensuel inférieure à 3 000 €, y compris pour les salaires plus élevés, une seule lecture | P |
| attal | Année blanche 2028 : prime d'activité | prime versée(revenus d'activité × 1,018, paramètres inchangés, seuil de 15 € avant CRDS) − 1,018 × prime versée de base | P |
| attal | Année blanche : allocations familiales | − 1,8 % × AF annuelles | P |
| attal | Année blanche : pensions | lectures : dispo(pensions) − dispo(pensions × 1,018), ou 0 (petite retraite épargnée) | L |
| retailleau | Revenu familial (livret Famille, S204) | montant mensuel M = 240 € × enfants ; avec 3 enfants ou plus, seconde lecture à 1 000 € si ce montant est plus élevé ; quotient familial supprimé (parts sans enfant) dans toutes les lectures. M remplace les allocations familiales (non imposable, compté dans les ressources de la prime à son montant annoncé, sans division : § 7) ; 0 sans enfant | L |
| retailleau | Baisse des cotisations salariales | salariés seulement : net augmenté de k × N, avec k = (500 / 12) / 2 238 (500 € par an pour un salaire net médian de 2 238 €), imposable augmenté de la même somme | L |
| retailleau | Revenu d'incitation à l'activité, à la place de la prime d'activité (livret Travail, S203, p. 23 et 24) | pour chaque revenu d'activité mensuel x : max(0 ; 0,30 × (1 833 − x)) ; seconde lecture : + 300 € par mois pour l'adulte sans revenu d'activité d'un foyer d'actifs (RIA Socle) | L |
| le-pen | Exonération d'impôt sur le revenu jusqu'à 30 ans, dans la limite de quatre fois le SMIC (LCP, 06/10/2026) | ne concerne que les salariés et indépendants de moins de 30 ans (entrées moins30). Pour chacun : revenu net imposable personnel r (salaire imposable après abattement de 10 %, ou revenu imposable d'indépendant). La source (LCP, 06/10/2026) dit seulement « jusqu'à quatre fois le Smic », sans préciser brut ou net ni ce qui se passe au-delà ; les deux lectures encadrent ces choix. Lecture « limite » (la plus favorable) : montant exonéré min(r, Cb) avec Cb = 4 × SMIC brut annuel = 4 × 1 897,35 × 12 = 91 072,80 €. Lecture « condition » (la plus restrictive) : montant exonéré r si r ≤ Cn, sinon 0, avec Cn = 4 × SMIC net annuel = 4 × 1 501,94 × 12 = 72 093,12 € (rectification du 21/12/2026 : la ligne citait encore le SMIC du 1er juin 2026, alors que le calcul applique celui du 1er décembre). Plafond apprécié par personne (hypothèse). L'impôt est calculé sur RNI − montants exonérés ; les ressources des allocations familiales et la prime d'activité ne changent pas | L |
| le-pen | Part fiscale pleine dès le deuxième enfant (LCP, 06/10/2026) | à partir de 2 enfants, + 0,5 part (le 2e enfant compte pour 1 part) ; plafonnement inchangé (1 807 € par demi-part au-delà de la base) ; ces parts servent aussi aux seuils de CSG des retraités | P |
| philippe | Réduction d'impôt de 3 000 € pendant les trois premières années de l'enfant, exonération totale si l'impôt est inférieur (article de son site du 08/10/2026, S626 ; registre A-2026-12-26-31) | si la case « moins de 3 ans » est cochée : gain = min(impôt du foyer ; 3 000 €), une seule lecture ; sinon 0. Dans le total joint, l'impôt pris est celui après les autres mesures du candidat. Jusqu'au 26/12/2026, deux lectures, 2 500 et 3 000 € (« 2 500 à 3 000 euros », à l'oral) | P |
| dupont-aignan | SMIC à 1 600 € net par une baisse des cotisations salariales (registre du 10/12/2026, H1) | tout salarié dont N < 1 600 reçoit 1 600 − N, à brut inchangé, imposable augmenté de la même somme ; les seuils de la prime ne bougent pas | P |
| dupont-aignan | Quotient familial et allocations familiales « au niveau de 2012 » (registre du 10/12/2026, H3) | foyers avec enfants : allocations familiales sans modulation selon les ressources ; plafond du quotient familial par demi-part, deux lectures : 2 336 € (niveau de 2012) ou 3 000 € (page « Famille ») | L |
| villepin | Hausse des salaires nets (programme du 20/11/2026, proposition 106) | salariés seulement, en proportion du net, deux lectures : k = 100 / 1 501,94 (100 € au SMIC) ou k = 200 / 2 797 (200 € au salaire moyen) ; imposable augmenté de la même somme | L |
| tondelier (hors du dossier depuis le 13/12/2026, calcul conservé) | SMIC à 2 000 € brut par mois | tout salarié dont N est inférieur au net N0 d'un non-cadre pour 2 000 € brut passe à N0 ; le SMIC horaire de la candidate déplace les seuils de la bonification de la prime | P |
| tondelier (hors du dossier depuis le 13/12/2026, calcul conservé) | Abattement de 10 % supprimé sur les pensions | retraités seulement : abattement mis à 0 ; seconde lecture : taux de CSG du foyer gardé à l'état bas quand le nouveau revenu fait hésiter entre deux taux | L |
| lisnard | Hausse du salaire net par baisse des cotisations (« 250 € nets par mois sur un revenu médian de 2 500 € », et jusqu'à « près de 400 euros » selon les interventions, S84) | salariés seulement : lectures, net N × 1,10 ou N × 1,16 pour chaque actif (+10 % ou +16 % du net), imposable augmenté de la même somme. Rectification du 17/12/2026 : cette ligne décrivait encore une version antérieure (+ 250 ou + 400 € par mois, niveau I) ; le calcul appliqué est celui-ci depuis la règle du 15/11/2026 (gain annoncé pour un seul salaire de référence, appliqué en proportion du net) | L |
| lisnard | Suppression de la part de l'État dans l'accise sur l'électricité (discours de Lyon du 13/12/2026, S518) | tous les foyers, quelle que soit la situation : gain direct, le même pour tous, en deux lectures : calcul de l'auteur = consommation moyenne C × tarif de l'accise des ménages T × part de l'État dans l'accise brute s × 1,2 (TVA), avec C, T et s du § 9 ; chiffre du candidat = 300 € par an (« 300 € d'économie annuelle moyenne »). Afficher min et max. Le simulateur ne demande pas la consommation d'électricité du foyer : la facture saisie n'entre pas dans ce calcul | L |
| roussel | SMIC à 2 200 € brut par mois (page de la mesure, S559 ; registre A-2026-12-21-07) | tout salarié (cadre ou non) dont le net mensuel N est inférieur à N0 passe à N = N0, où N0 est le net d'un non-cadre pour un brut mensuel de 2 200 € (§ 2) ; comme pour les autres SMIC annoncés en brut, le SMIC horaire du candidat (12,51 € × 2 200 / 1 897,35) déplace les seuils de la bonification de la prime d'activité pour tous les foyers | P |
| roussel | TVA sur le gaz et l'électricité ramenée de 20 % à 5,5 %, et objectif de « 30 % » de baisse des prix du gaz et de l'électricité (S563, S559 ; registre A-2026-12-21-08 et 09) | gain direct, deux lectures : calcul de l'auteur sur la TVA seule = 14,5 % × facture / 1,2 (comme le-pen) ; chiffre du candidat = 30 % × facture (facture TTC saisie). Afficher min et max. Les carburants ne sont pas comptés dans cette mesure | L |
| roussel | Carburant plafonné à 1,60 € le litre (S559 ; registre A-2026-12-21-10) | gain direct = litres × max(0 ; prix moyen TTC 2026 du carburant choisi (§ 9) − 1,60), plafond supposé appliqué toute l'année ; une seule lecture | P |
| polony | Salaire net + 250 € par mois « jusqu'à 4 500 € brut » (« 15 mesures pour changer la France », 11/12/2026, S508, p. 4), par une bascule de cotisations vers une CSG à assiette élargie | salariés seulement (cadres ou non) : pour chaque actif dont le brut mensuel B, déduit de son net N (§ 2), est inférieur ou égal à 4 500 €, net N + 250 € par mois à brut inchangé, imposable augmenté de 250 € par mois ; au-dessus de 4 500 € de brut, rien. Une seule lecture (min = max). Indépendants et retraités : rien. La hausse de CSG qui finance la mesure n'a pas de barème publié : elle n'est pas chiffrée pour les foyers. Jusqu'au 17/12/2026, la mesure n'était pas chiffrée (déclaration d'octobre 2026 : hausse de 20 à 30 % du salaire net, modalités non publiées) | P |

Effet total d'un candidat : toutes ses mesures appliquées **ensemble** ; min et max sur toutes les combinaisons de lectures (ou somme des composantes pour attal : prime + AF + pensions). Les gains directs (cantine, énergie) s'ajoutent sans effet sur la prime ni l'impôt.

## 11. Transmission (bloc séparé) : patrimoine P transmis à n enfants (1 à 4) par un parent, hors assurance-vie

Barème en ligne directe [O] CGI art. 777 : 5 % jusqu'à 8 072 ; 10 % jusqu'à 12 109 ; 15 % jusqu'à 15 932 ; 20 % jusqu'à 552 324 ; 30 % jusqu'à 902 838 ; 40 % jusqu'à 1 805 677 ; 45 % au-delà. Abattement 100 000 € par enfant (art. 779). Don familial de sommes d'argent 31 865 € (art. 790 G). s = P / n.

- Droits de succession de base = n × barème(max(s − 100 000, 0)).
- knafo (P) : gain = droits de base.
- philippe (P) : donation de min(s, 200 000) par enfant, abattement doublé : gain = n × barème(max(min(s, 200 000) − 100 000, 0)).
- retailleau (L) : lecture « remplace » n × barème(max(min(s, 150 000) − 131 865, 0)) ; lecture « s'ajoute » n × barème(min(max(s − 100 000, 0), 150 000)).
