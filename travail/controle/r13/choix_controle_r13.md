# Second calcul de contrôle R13 : choix d'interprétation (23/11/2026)

Calcul écrit sans voir le premier. Fichiers lus : `methode.md`, `synthese/grille_v612.json`, `work/maj_2026-11-18_temps1.md`, `work/maj_2026-11-23_arbitrage.md`, `sources/villepin/releve_2026-11-23_reussir_a_nouveau.md`. Trois vérifications ponctuelles dans les notes de lecture de la version 6.12 (`sources/attal`, `sources/zemmour`, `sources/retailleau`, `sources/glucksmann`) pour retrouver l'origine d'un chiffre ; rien d'autre. Aucun accès au web, aucun fichier du premier calcul.

Script : `controle_r13.py`. Sortie : `controle_r13.json`.

Contrôle de départ : la règle « solde = somme des retenus non fragiles » redonne tous les soldes et toutes les lettres de la grille 6.12, sans écart.

## Résultats

| Candidat | Solde 2032 | Avec fragiles | Ça tient | Avec fragiles | Il dit vrai | Solde 6.12 |
|---|---|---|---|---|---|---|
| Villepin | 13,68 | 13,68 | C | C | rien à vérifier (1 ligne) | -2,40 |
| Le Pen | -44,96 | -16,96 | D | D | rien à vérifier (2 lignes) | -66,36 |
| Attal | -32,99 | -32,99 | D | D | rien à vérifier (2 lignes) | -32,84 |
| Glucksmann | -57,59 | -37,59 | D | D | rien à vérifier (2 lignes) | -48,60 |
| Zemmour | -57,49 | -36,99 | D | D | C (25,1 %) | -57,49 |
| Retailleau | 50,30 | 53,90 | B | B | B (19,9 %) | 50,30 |

Ruffin : retiré, non calculé.

## A. Choix les plus incertains (ils déplacent un solde ou une lettre)

### A1. Villepin, niches (prop. 47) : ligne précise ou floue
Les documents ne tranchent pas : le relevé écrit « reste à qualifier la ligne (règles 2 et 3) ».
- Retenu : précise, 175 / 3 = 58,33 au solde. Motifs : le levier est nommé (toutes les niches fiscales et sociales), le rythme est donné (35 Md€ par an, cinq ans), et la grille 6.12 classait déjà la ligne M3 du même candidat « non vérifiable précise ».
- Autre lecture : floue, comme les niches de Mélenchon (R-niches, « sans liste »), donc 0. Solde -44,65, lettre D.
- Palier unique de 35 Md€ (écarté par V1) : solde -32,98, lettre D.
C'est le choix qui fait la lettre de Villepin.

### A2. Villepin, les deux autres tiers des niches et les dépenses du programme
Le tiers « politiques publiques » (58,33) peut financer les dépenses chiffrées du programme (4,5 ; 3 ; 15 ; 5 ; 1,5 ; 2). Le texte ne le dit pas.
- Retenu : les dépenses s'ajoutent, comptées en entier (règle 5 ; même traitement que la 6.12, où les coûts s'ajoutaient à la part « déficit »).
- Autre lecture : dépenses comprises dans ce tiers. Les 31 Md€ de dépenses chiffrées par le candidat ne pèseraient plus : solde 44,68, lettre B.
De même, le tiers « compensation » pourrait couvrir la suppression des impôts de production (9,1) : non retenu.

### A3. Villepin, capitalisation publique de 15 Md€ par an (prop. 162)
- Retenu : dépense sans financement dit, -15 (règle 5).
- Autre lecture : versement à un fonds public, transfert interne, 0, comme le flux de capitalisation de Le Pen (C3). Solde 28,68, lettre C inchangée.
Point de cohérence à trancher : deux fonds de capitalisation, deux traitements. Différence retenue ici : Le Pen réaffecte des prélèvements existants, Villepin annonce un versement nouveau.

### A4. Villepin, mesures précises non comptées faute de repère
La défense à 3,5 % du PIB (prop. 50) et la dépense par élève +20 % à dix ans (prop. 188) sont de loin les plus lourdes. Aucun repère dans les fichiers lus : « non comptée, repère non trouvé ». Le solde de 13,68 est donc un majorant. Liste complète dans `controle_r13.json` (`villepin.non_comptees`).

### A5. Villepin, leasing social et certificats d'économies d'énergie
Consigne : même repère que Glucksmann et Tondelier, 0 (financement par les certificats), 2,6 à l'autre bout. Or le relevé indique que le programme supprime ces certificats (prop. 116, 236). Le 0 ne tient alors plus pour ce candidat. Retenu : 0, par application de la consigne ; à -2,6, solde 11,08, lettre C inchangée.

### A6. Villepin, impôts de production « intégrés » dans l'impôt sur les sociétés (prop. 237)
- Retenu : -9,1, repère de l'ancienne ligne V-prod, lecture la moins favorable (règle 7).
- Autre lecture : recette maintenue par l'impôt sur les sociétés, 0. Autre bout du repère : -23,8.

### A7. Le Pen, ce que le paquet du 17/11 remplace
- Retenu : LP-62 (-31,5, chiffrage de l'auteur) est remplacé par le coût brut de la candidate (-18,6), non confronté (C4 b). Décote (+2,7) et plancher (+5,8) entrent. Net : -10,1, qui est exactement le « coût net » annoncé ; cela confirme que le net ne contient que ces deux recettes.
- Supposé : décote et plancher sont rapportés par au moins deux titres (la note du 18/11 écrit « presse », sans compter les titres). Sinon elles n'entrent pas : solde -53,46.
- E3 (« corrections de mesures injustes », déjà non créditée) est retirée comme chiffrage du 6/10 remplacé ; sans effet sur le solde, mais le bout favorable de la ligne NR est à refaire.
- APA et Aspa (9,7) et majoration des pères (5) : une seule source, hors solde.

### A8. Zemmour, suppression des impôts de production (Toulon, 21/11)
Mesure nouvelle par rapport aux composantes de la 6.12, sans montant. Source : Capital, repris par Yahoo, soit une seule source indépendante.
- Retenu : n'entre pas (C13).
- Si elle entre, même repère que Villepin : -9,1 (jusqu'à -23,8). Solde -66,59. Lettre D dans tous les cas.
Aucune décision ne couvre ce point.

### A9. Agences (N1 et section 7) : aucune valeur changée
La règle fonctionnement / interventions est fixée, mais les relevés par structure sont « à faire » et aucun n'est dans les fichiers lus.
- Retailleau F3-3a : le chiffre du Sénat sort du repère (certain). Autre bout : 2,0 au lieu de 0,54 ; écart maximum 2,0 au lieu de 3,46. Retenu 3,0 gardé, sous réserve que le chiffre du gouvernement porte sur le même objet. Sinon : « non vérifiable », 4,0 crédité, solde 51,30, 10 lignes confrontées, taux 19,5 %, lettre B. Avec la règle de la section 7 et un fonctionnement « non trouvé » : 0 crédité, solde 47,30, lettre B.
- Zemmour L9 (Ademe) : laissée confrontée. Si elle devient « non vérifiable » : retenu inchangé (3,4), 7 lignes confrontées, taux 26,2 %, lettre C inchangée. Avec la section 7, L8 (Anah), L9, L11 (ARS) perdraient tout ou partie de leur crédit (jusqu'à -8,8) ; lettre D inchangée.
- Le Pen E6 : déjà non créditée, rien ne change.

### A10. Attal, 3 000 magistrats et greffiers
- Retenu : -0,15 (C8 a, 3 000 x 50 600 €), car une décision porte sur cette ligne.
- Réserve : franceinfo seul. Si le filtre C13 s'applique aussi ici, la ligne n'entre pas et le solde reste -32,84. Deux règles acceptées se contredisent sur ce point.

### A11. Attal, « les 7 Md€ »
Je n'ai trouvé dans les documents qu'un seul chiffre de 7 Md€ : celui des 100 000 postes (entretien de juillet, Public Sénat). Lecture retenue : la ligne A-postes reste créditée au coût par poste (5,06) et confrontée (7 annoncés), le surplus n'étant pas crédité. Si la décision vise un autre montant de 7 Md€, il n'est de toute façon pas crédité : le solde est le même. Si elle veut dire que les 7 Md€ ne sont plus le montant des postes, la ligne sort d'« Il dit vrai » (1 ligne au lieu de 2, toujours « rien à vérifier »).

## B. Autres choix

- **Villepin, prop. 8** : niveau annuel de 4,5 (V4) ; hausse cumulée à l'autre bout (22,5).
- **Villepin, prop. 39** : dotation initiale, ponctuelle, 0 en 2032 ; -1 à l'autre bout.
- **Villepin, Fonds France (prop. 186)** : opération financière, 0 ; -20 par an à l'autre bout.
- **Villepin, foncières (prop. 232)** : 10 / 5 = -2, durée de cinq ans supposée ; 0 si participation financée par le Fonds France. Les deux lignes Fonds France et foncières ne sont pas traitées de façon parfaitement symétrique : à arbitrer.
- **Villepin, ISF (prop. 10)** : repère de Tondelier (4,5 ; 2,0), pas celui de Mélenchon (ISF « renforcé ») ni de Roussel (triplé).
- **Villepin, aide au développement** : 0,7 % « du PIB » traité comme 0,7 % du RNB (repère T-APD).
- **Villepin, enseignants** : 3,3 pour +10 % ; « au moins » et « métiers pédagogiques » (périmètre plus large) non chiffrés.
- **Villepin, 1 000 fonctionnaires (prop. 66)** : -0,05, bien que les effectifs soient dits stabilisés (lecture la moins favorable).
- **Villepin, point d'indice réindexé** : 0 par convention de la grille ; 24,76 à l'autre bout.
- **Villepin, « Il dit vrai »** : une seule ligne confrontable (175 face à environ 176,5 Md€ de niches, repère connu par des reprises). « Rien à vérifier » quel que soit le sort de cette ligne.
- **Glucksmann, SMIC à 1 700 €** : 19,2 x 13,18 / 14,39 = 17,59, masse salariale publique comprise (chez Mélenchon elle est en partie couverte par le point d'indice, d'où 15,02). Avec le repère arrondi à 19 de l'ancienne ligne (limite 15) : 17,40. Autre bout 20,05.
- **Glucksmann, enseignants +10 à +25 %** : Public Sénat seul, n'entre pas (C13). Si elle entrait : -3,3 au moins ; lettre D inchangée.
- **Attal, C7** : sans effet sur le solde ; variante « totaux crédités » à 30 par an moins 12, soit 18.
- **Attal, classes de moins de 20 élèves et « 200 à 500 € »** : non comptées (une source, repère ou unité non trouvés).
- **Zemmour, 280 Md€** : ligne à 0, variante 280 - 141,87 = 138,13 ; la moitié du total financerait des baisses d'impôts, déjà comptées en coût (CSG, successions, carburants, IFI).
- **Zemmour, 40 000 surveillants** : compris dans le coût de fonctionnement des places (Z-prisons, 3,8), rien n'est ajouté. La note d'arbitrage dit ce fonctionnement « non trouvé » : elle date d'avant la relecture R5 qui l'a chiffré.
- **Le Pen, dossier du 6 octobre** : non intégré (consigne).

## C. Candidats réputés inchangés

- **Philippe, Lisnard, Roussel, Mélenchon** : rien ne change d'après ces documents (C11 b, C15 a ; annonces de Philippe sans paramètres). Réserve : la section 7 sur les agences cite Lisnard et Philippe, sans relevé à ce jour.
- **Tondelier : un point devrait être examiné.** L'annonce de 250 000 à 350 000 postes (T1, « presse ») est traitée par C10 (bout le moins favorable) et C12 (les 30 200 postes de T-postes y sont compris). Si elle est rapportée par deux titres, T-postes passe de -1,53 à -17,71 (350 000 x 50 600 €), -12,65 à l'autre bout. Solde -30,29 ; avec fragiles -10,29, la lettre avec fragiles passe de C à D (aussi à 250 000 postes). Les documents ne disent pas combien de titres la rapportent, ni l'horizon. Sans cette annonce, Tondelier ne change pas.
