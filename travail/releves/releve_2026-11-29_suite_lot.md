# Relevé de la suite du lot correctif (R32, 29/11/2026)

Décision de Nicolas du 29/11/2026, 0 h 40 (« Oui ») : le reste du lot correctif (relevé du 28/11/2026, § 6) passe avant la migration en tables. Branche `lot-correctif-suite-2026-11-29`, partie de `main` (656b7f9). Rien n'est fusionné ni publié : la publication attend le feu vert de Nicolas.

Ce relevé ne tranche rien de ce qu'aucune règle écrite ne couvre : ces cas sont au § 4, avec leurs options, sans leur effet sur les lettres.

## 1. Ce qui change dans les chiffres

Trois lignes existantes corrigées sur leur source primaire, lue sur le document et archivée le 29/11/2026. Aucune ligne nouvelle. **Aucune lettre ne change.**

| Programme | Ligne | Avant | Après | Règle appliquée | Effet |
|---|---|---|---|---|---|
| Éric Zemmour | Suppression des ARS (L11) | repère 0,627 Md€ (subvention de l'État au PLF 2026, connue par un amendement) | repère 0,809 Md€ : subvention de l'État votée pour 2026 (625,9 M€, note de présentation du PLF 2027 de la commission des finances du Sénat, p. 47) et contribution de l'assurance maladie pour 2026 (183,2 M€, arrêté du 19/01/2026) | repère au périmètre de la mesure (règle des agences du 23/11/2026, bloc « fonctionnement ») : le PAP 2026 (p. 238) dit que ces deux financements couvrent le fonctionnement des agences ; valeur votée plutôt que projet (règle 14) | solde -17,54 devient -17,35 (affiché -17,5 devient -17,4), D inchangé ; avec les fragiles +2,96 devient +3,15, C inchangé ; « Chiffres fiables ? » 26,2 % devient 25,9 %, C inchangé |
| Bruno Retailleau | Absentéisme (F3-6) | autre bout « État seul » 0,179 Md€ | 0,144 Md€ (0,112 de jours de carence de l'État et 0,032 d'autorisations d'absence de l'État) | correction de fait : 0,179 ajoutait la carence de l'État aux autorisations d'absence des trois versants | solde inchangé (0,356 retenu) ; écart maximal de la ligne 2,821 devient 2,856 ; taux maximal 23,79 % devient 23,84 %, B inchangé |
| Jean-Luc Mélenchon | « 100 % Sécu » | autre bout -22,4 (presse) | -22,5 (rapport du HCAAM, p. 79 et 80) | sources primaires avant la presse (règle de fond n° 3) | solde principal inchangé ; variante « chiffrages de l'auteur à l'autre bout » -255,28 devient -255,38 (non affichée) |

Texte seulement : impôts de production de Zemmour (le comparateur de la Fondation iFRAP n'est plus cité, même pour dire ce qui n'est pas compté).

**Second calcul**, écrit sans voir le premier (`controle/r32/second_calcul_r32.md`, script `controle/r32/calcul_r32.py`) : il retrouve les trois valeurs (0,809 ; 0,144 ; 22,5), le solde de Zemmour (-17,35), les taux (25,934 % ; 23,841 %) et l'absence d'effet sur les lettres. Une différence de traitement, pas de calcul : il met à 0 l'autre bout de la ligne des franchises de Mélenchon, la production l'a laissé à 2,5 et pose la question (§ 4, cas 2).

## 2. Sources (règle A1 du 28/11/2026 : agrégateurs sortis, statuts écrits)

- **Retirés de la bibliographie et des fiches** : S58 et S69 (France-Vote), S59 et S105 (Selectra), S94 et S201 (Votons), S96 (comparateur de la Fondation iFRAP), S68 (QZ, sans chiffre, statut dépassé : clôt la question 11 du journal). Les sondages S11 (France-Vote) et S12 (PrésiTracker) restent, comme contexte.
- **Remplacements** : Lisnard, pages de Nouvelle Énergie (S84 à S86, mises à jour le 27/11, relues le 29/11, chiffres inchangés ; âge de départ, S352) ; Polony, LCP du 14/10/2026 (S351) ; Villepin, programme du 20/11 (S329) et chronique d'août (S205) ; Roussel, livre-programme de 2022 (S353, adresse complète retrouvée, copie archivée) ; Ruffin, cahier du site de campagne pour la retraite à 60 ans (la durée de 40 annuités, connue seulement par un agrégateur, n'est plus attribuée au candidat).
- **Documents lus et archivés le 29/11/2026** (11 copies, `sources/archives/2026-11-29/INDEX.md`) : arrêté du 19/01/2026 ; note du Sénat sur le PLF 2027 ; loi de programmation militaire du 16/08/2026 (copie du JO hébergée par la FHF, Légifrance refusant l'outil) ; trois comptes rendus de la conférence du RN du 06/10 (Public Sénat, LCP, AFP par Sud Radio) ; trois pages de Nouvelle Énergie ; entretien de Polony sur Sud Radio (lu pour retrouver une source, non trouvée) ; livre-programme de 2022 de Roussel. Relus sur leur copie déjà archivée : PAP 2026, revue IGF-IGAS, rapport du HCAAM, page de LCP sur Polony, page de Nouvelle Énergie sur la retraite.
- **Statut « cherché, non lu »** écrit là où il manquait : « L'acte I » de Place publique (fichier introuvable le 28 et le 29/11) ; livre de Sarah Knafo (« non lu directement ») ; vidéo de la conférence du RN (« vidéo non regardée », connue par trois comptes rendus).
- **Phrase retirée** : Polony, « en partie par une baisse des cotisations (entretien d'août 2026) » : aucune source identifiée. La citation « toutes les aides aux entreprises » devient la formulation de LCP.
- **Textes communs** : annexe B (« Application »), annexe C (« Sources secondaires », « Accès aux sources officielles »), annexe E (tableau « Accès aux documents » : Le Pen, Glucksmann, Attal, Lisnard, Villepin, Polony, Knafo ; Arthaud), section « Corrections » du 29/11, historique des versions.
- **Contrôle automatique des statuts de source** (`controle_statuts_sources.py`), branché dans la chaîne (`outils/lot_2026-11-29_rejouer.sh`) et, pour les adresses, dans le générateur du site : il refuse un renvoi vers un agrégateur ou un comparateur, et une source dite non ouverte sans statut. À son premier passage, il a trouvé quatre écarts que la relecture avait manqués (Ruffin et Zemmour en annexe A, lien du comparateur en annexe E, une phrase de l'annexe B), corrigés.

## 3. Correction d'une mention publiée le 29/11/2026

La mention de version des données affichée sur les deux pages et le site (« lot correctif du 28/11/2026 : [...] aucun solde ni lettre modifié ») était inexacte : les soldes d'Attal et de Glucksmann avaient changé et Roussel était sorti de la grille. Elle est réécrite et vérifiée contre le jeu du 27/11 : soldes modifiés pour Attal, Glucksmann et Zemmour, Roussel sur la liste à part, aucune autre lettre modifiée. La correction est datée dans la section « Corrections ».

## 4. Cas qu'aucune règle écrite ne couvre (à trancher par Nicolas)

Valeurs laissées en l'état en attendant la réponse.

1. **Autorisations d'absence de Retailleau (67 M€).** La revue IGF-IGAS les présente comme un « gain d'efficience » de 1 400 ETP chiffré en coût salarial, hors de son tableau des économies budgétaires ; son annexe IV écrit que les gains d'efficience se font sans économie budgétaire. Options : (a) les garder au solde (état actuel, chiffre de la revue) ; (b) les retirer du solde et les garder comme repère de « Chiffres fiables ? » ; (c) les compter au seul bout favorable.
2. **Fin des franchises de Mélenchon, autre bout.** Le chiffrage du HCAAM retenu pour le « 100 % Sécu » comprend la fin des franchises et participations forfaitaires en ville (1,4 Md€ en 2017). L'autre bout de la ligne des franchises compte 2,5 Md€ (Cour des comptes, 2025), qui recouvrent en partie le même champ. Options : (a) 2,5 (état actuel) ; (b) 0, comme le fait le second calcul (aucun double compte) ; (c) la part non couverte par le HCAAM, faute d'un chiffre de même année (ce qui mêlerait 2017 et 2025).
3. **« 100 % Sécu » de Mélenchon, montant retenu.** Le HCAAM publie 18,8 Md€ (dépense de l'assurance maladie obligatoire) et 22,5 Md€ (coût pour les finances publiques, pertes de taxe sur les contrats et de contributions comprises). La règle 11 compte une dépense sans ses effets sur d'autres assiettes, « sauf chiffrage d'un tiers qui les inclut, repris tel quel » ; la règle 6 retient la valeur sourcée la plus favorable. Options : (a) 18,8 retenu, 22,5 à l'autre bout (état actuel) ; (b) 22,5 retenu.
4. **CSG de Zemmour, bout favorable à 87,5 Md€.** Ce chiffre est attribué au livre de Sarah Knafo par une tribune seulement. La règle A6 dit qu'un chiffre attribué à un livre « ne fonde une ligne » qu'avec deux sources ou une reprise par le candidat ; elle ne dit rien d'un bout de fourchette ni d'une variante. Options : (a) garder le bout et la variante, avec la mention « une seule source » (état actuel) ; (b) les retirer ; (c) garder la variante seule.
5. **Repère des ARS.** Le PAP cite aussi des subventions d'autres programmes et une contribution de la CNSA, sans montant (non trouvés) : le repère est donc un minimum. Et la subvention de l'État pour 2027 (630,4 M€ au PLF 2027) est plus récente que celle de 2026, mais la contribution de l'assurance maladie pour 2027 n'est pas publiée. Options : (a) 2026 pour les deux parts (appliqué) ; (b) État 2027 et assurance maladie 2026.
6. **ÉlyséeScope (S314).** Cité au 15/11 pour le statut de Villepin (« pas encore candidat »), statut dépassé depuis sa déclaration du 20/11. C'est un site de suivi de campagne qui résume la presse. Options : (a) le garder ; (b) le retirer comme un agrégateur.

Couvert par une règle écrite, pour mémoire : le second calcul note que les jours de carence sont chiffrés par la revue avant le passage de l'indemnisation à 90 % ; la limite 11 de la méthode (« un repère antérieur à une réforme qui en réduit l'assiette est gardé comme valeur sourcée la plus favorable ») s'applique, rien ne change.

## 5. Contrôles

- Chaîne : 856 contrôles conformes, 0 erreur ; trois calculateurs, 0 écart ; contrastes et clavier conformes.
- Rapport : 177 comparaisons conformes, 0 écart ; contrôle 7 : aucune formule de travail ; statuts de source : aucun agrégateur, aucune source non ouverte sans statut.
- Rapport régénéré (`rapport_2026-11-29.md`) : seules changent les lignes visées ci-dessus (diff relu ligne à ligne). Grand public : la ligne de Zemmour et la date.
- Jeu : `releves/diff_jeu_2026-11-29.md` (52 nombres, 46 textes ; Zemmour, Retailleau, Mélenchon, sources de Lisnard, Polony, Villepin, Roussel).
- Site régénéré sur la branche (version 2026-11-29) ; non publié.

## 6. Ce qui reste

Le lot correctif de `prochaine-version.md`, étape 2, est fait en entier si Nicolas donne son feu vert. Restent hors du lot : les cas du § 4, la question 30 du journal (liste à part d'un candidat sans programme), les livres et émissions toujours non lus (statut écrit), le Monde du 14/10 sur Polony (adresse non trouvée, non cité).

Publication, sur le feu vert de Nicolas : fusion sur `main` (déploie chiffrage2027.fr), puis « Le budget » et « Et pour moi ? » depuis `out_maj_2026-11-29/pages_v3/`, puis les deux onglets du rapport.
