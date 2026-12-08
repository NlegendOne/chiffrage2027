# Relecture indépendante de chiffrage2027.fr : état au 7 décembre 2026

Relecture en lecture seule du dépôt `/home/claude/presidentielle-2027` (branche extraite le 7 décembre 2026). Aucun fichier du dépôt n'a été modifié ; seules des commandes git de lecture (`status`, `diff`) ont été lancées.

**Fichiers lus.** `sorties/rapport/rapport.md` (L'essentiel, glossaire, les quinze fiches candidats et les quatre fiches de contexte en entier ; annexes A à G survolées, avec une lecture ciblée des sections 2, 3, 4 et 6 de l'annexe A, des tableaux de synthèse et des annexes B, C, D et E) ; `sorties/rapport/grand_public.md` ; `site/index.html` ; `site/en-bref/index.html` (même texte que `grand_public.md`) ; en-tête et section « La fiche » des quinze pages `site/<nom>/index.html`. Contrôle des chiffres sur `sorties/grille.json` et `sorties/presidentielle2027_simulateur.json`.

**Lecture des renvois.** Les fiches courtes du rapport sont reprises telles quelles dans « La fiche » de chaque page candidat, et l'annexe A dans « Le détail des calculs ». Un point signalé dans une fiche du rapport vaut donc aussi pour la page du candidat, sauf mention contraire. Les citations sont délimitées par “ ” ; les guillemets « » qu'elles contiennent sont ceux du texte publié. Les points marqués **(incertain)** sont à confirmer par la production.

**Dépôt modifié pendant la relecture.** Entre 19 h 57 et 19 h 59 (heure de Paris), la production a régénéré `sorties/rapport/rapport.md` et les pages `site/rapport` et `site/corrections` (section « Corrections » réécrite, non commitée). Tous les points ci-dessous ont été revérifiés à 20 h 00 sur l'état courant des fichiers : ils y sont toujours. La nouvelle section « Corrections » n'a pas été relue.

---

## A. Asymétries de ton ou de qualification

### A1. « Chiffres fiables ? » : une autre lecture n'est annoncée en tête de fiche que pour Gabriel Attal

- **Fichiers et sections.** `rapport.md`, fiches Attal, Mélenchon et Zemmour (« En une phrase », « Ce que nous en tirons », « À savoir ») ; même « En une phrase » dans `grand_public.md` (tableau), `site/en-bref/index.html` et les trois pages candidats.
- **Citations.**
  - Attal, En une phrase : “selon une autre lecture publiée du texte du candidat, ses chiffres seraient « fiables ».”
  - Zemmour, À savoir : “trois choix de calcul sur la politique de la ville le feraient passer à « plutôt fiables »” (rien dans « En une phrase »).
  - Mélenchon, Ce que nous en tirons : “Deux choix feraient passer la lettre « Chiffres fiables ? » à D” (rien dans « En une phrase »).
- **Problème.** Même situation (un choix publié change le niveau de « Chiffres fiables ? »), annoncée en tête pour un seul candidat, dans le sens qui lui est favorable ; le changement favorable de Zemmour et le changement défavorable de Mélenchon restent au fond de la fiche.
- **Proposition.** Soit ajouter la même incise aux deux autres : Zemmour “ ; selon d'autres choix de calcul publiés, ses chiffres seraient « plutôt fiables »” ; Mélenchon “ ; selon d'autres choix de calcul publiés, ses chiffres seraient « très enjolivés »”. Soit retirer l'incise de la tête d'Attal et la laisser dans son « À savoir ». Nuance : chez Attal il s'agit d'une lecture du texte du candidat, chez les deux autres de choix de calcul ; si le générateur distingue volontairement les deux cas, il faut l'écrire dans la méthode, sinon le lecteur ne voit qu'une asymétrie.

### A2. « Selon le calcul de l'auteur » n'accompagne que les soldes de Philippe et de Villepin

- **Fichiers et sections.** `site/index.html` (cartes « Dans la grille ») ; en-têtes de `site/edouard-philippe` et `site/dominique-de-villepin` ; « En une phrase » des deux fiches (`rapport.md`, `grand_public.md`, `site/en-bref`).
- **Citations.** Carte Philippe : “déficit creusé de 25,9 Md€, selon le calcul de l'auteur” ; carte Villepin : “déficit creusé de 12,6 Md€, selon le calcul de l'auteur”. Les huit autres : “Après vérification, ses mesures creuseraient le déficit de…”. Fiche Tondelier, À savoir : “Le solde repose sur les chiffrages de l'auteur.”
- **Problème.** Tous les soldes vérifiés sont des calculs de l'auteur (la colonne « Résultat (calcul de l'auteur) » de chaque fiche le dit). Réservée à deux candidats, la mention laisse entendre que leur solde est moins sûr que celui des autres, alors que ceux de Tondelier et de Glucksmann reposent davantage encore sur des chiffrages de l'auteur.
- **Proposition.** Une seule formule pour tous, par exemple “Après vérification (calcul de l'auteur), ses mesures creuseraient…” dans chaque « En une phrase », et sur les cartes un intitulé commun “Ce que nous avons pu vérifier (calcul de l'auteur)”. Le cas « aucun montant confronté » est déjà signalé par « trop peu de chiffres vérifiables ».

### A3. Étiquettes d'orientation données à certains groupes de réflexion seulement

- **Fichiers et sections.** `rapport.md` : annexe B « Le fact-check : verdicts et repères » ; annexe A · Édouard Philippe, § 2 « Origine des chiffres » ; annexe E « Accès aux documents des candidats » ; annexe G, paragraphe d'en-tête.
- **Citations.**
  - Annexe B : “Institut Montaigne (think tank financé par plus de 200 entreprises adhérentes, souvent qualifié de libéral par la presse)”
  - Annexe A Philippe : “Olivier Redoulès (Rexecode, institut proche des entreprises)”
  - Annexe E : “La Fondation iFRAP (orientation libérale) publie un comparateur des programmes”
  - Annexe G : “Fondation iFRAP, libérale, favorable à la baisse de la dépense publique ; Institut Montaigne, libéral, financé par des entreprises”
- **Problème.** La règle 2 demande nom, nature et année, sans étiquette partisane. Les étiquettes visent surtout des organismes présentés comme libéraux ; Terra Nova (repère de Marine Le Pen et de Raphaël Glucksmann), la Fondation Jean-Jaurès (François Ruffin), l'Institut Avant-garde (ISF chez Tondelier, Villepin, Le Pen, Mélenchon) et Transport et Environnement (Mélenchon, Tondelier) n'en reçoivent aucune. Le lecteur peut en conclure que les repères de l'Institut Montaigne, très utilisés pour Le Pen, Mélenchon et Lisnard, sont à prendre avec réserve et pas les autres.
- **Proposition.** Retirer les orientations : “Institut Montaigne (groupe de réflexion), 2024”, “Rexecode (institut d'études économiques)”, “la Fondation iFRAP (groupe de réflexion) publie un comparateur”. En annexe G, remplacer la phrase par : “Groupes de réflexion cités : Fondation iFRAP, Fondation Jean-Jaurès, Institut Avant-garde, Institut Montaigne, Rexecode, Terra Nova ; organismes publics ou académiques : CAE, IPP, OFCE ; Fipeco, site de F. Ecalle.” Si l'auteur tient à signaler un financement ou une orientation, le faire pour tous, avec une source pour chacun.

### A4. Avis qualitatifs de tiers en tête des repères chez deux candidats seulement

- **Fichiers et sections.** `rapport.md`, fiches Mélenchon et Zemmour, « Ce que disent les repères » ; annexe E, tableau « Accès aux documents », ligne Knafo.
- **Citations.** Mélenchon : “Quatre économistes cités par l'AFP jugent les recettes optimistes, sans chiffre alternatif.” Zemmour : “Seule évaluation trouvée : une tribune critique (Économie Matin).” Les huit autres fiches : “Aucun tiers n'a chiffré le programme.” (ou le plan, le livret, le dossier). Annexe E, même source sans adjectif : “chiffres connus par une tribune d'Économie Matin, S103”.
- **Problème.** Ces deux fiches s'ouvrent sur un jugement défavorable sans chiffre, alors que les autres s'ouvrent sur un constat neutre ; « critique » qualifie la source (règle 2) et l'année manque dans les deux cas (S41 : octobre 2026 ; S103 : 2026).
- **Proposition.** Mélenchon : “Aucun tiers n'a chiffré le programme. Quatre économistes cités par l'AFP (octobre 2026) jugent ses recettes « optimistes », sans chiffre alternatif.” Zemmour : “Aucun tiers n'a chiffré le programme. Seul commentaire trouvé : une tribune publiée par Économie Matin (2026), sans chiffrage d'ensemble.” Si des avis qualitatifs datés existent pour d'autres programmes (le dossier du RN a été commenté par la presse en octobre, S31), même traitement **(incertain : je n'ai pas cherché ces avis)**.

### A5. Même constat sur la CVAE, trois formules différentes

- **Fichiers et sections.** `rapport.md`, annexe A, § 4 « Lignes vérifiées » de Retailleau, Le Pen et Lisnard (pages candidats, « Le détail des calculs »).
- **Citations.** Retailleau : “Erreur sans effet sur le déficit, mais elle gonfle de 4,3 Md€ l'affichage des baisses d'impôts « rendues » aux entreprises.” Le Pen : “Le coût de 3,7 Md€ inscrit au dossier gonfle l'affichage des baisses d'impôts, sans effet sur le déficit.” Lisnard : “coût réel en fin de mandat d'environ 5,4 Md€, donc coût annoncé surestimé, sans effet défavorable sur le solde.”
- **Problème.** La situation est identique (coût d'une CVAE déjà supprimée en 2030 par la loi), le verdict est le même (« Favorable au solde ») ; le mot « Erreur » n'est employé que pour Retailleau et « gonfle l'affichage » pour Retailleau et Le Pen, pas pour Lisnard.
- **Proposition.** Une formule commune : “La CVAE disparaît déjà au 1er janvier 2030 en droit actuel : le coût annoncé (x Md€) n'a pas d'effet sur le déficit de 2032 ; il augmente le total affiché des baisses d'impôts.”

### A6. Adverbes d'intensité réservés à David Lisnard

- **Fichiers et sections.** `rapport.md`, annexe A · Lisnard, § 2 « Philosophie » et § 3 « Faisabilité » ; annexe D « Effets indirects ».
- **Citations.** “réduire massivement la dépense publique pour baisser les cotisations sur le travail et les impôts de production” ; “Le non-remplacement massif des départs touche aussi les collectivités” ; “et les baisses massives de cotisations (Lisnard)”. À comparer : Retailleau “réduire fortement le périmètre de l'État et des prestations” ; Zemmour “réduire fortement la dépense publique”.
- **Problème.** Retailleau prévoit aussi 400 000 départs non remplacés et Zemmour 800 000, sans « massif » ; la suppression de la CSG des actifs (Zemmour, 107,1 Md€) et celle d'Attal (65,8 Md€) ne sont pas qualifiées de « massives » en annexe D. Le même ordre de grandeur reçoit trois mots différents.
- **Proposition.** “réduire fortement la dépense publique (200 Md€ par an en fin de quinquennat) pour baisser…” ; “Le non-remplacement de 400 000 agents touche aussi les collectivités” ; en annexe D : “et les baisses de cotisations ou de CSG de 65 à 120 Md€ (Attal, Lisnard, Zemmour)”, ou retirer l'adjectif.

### A7. « Baisse affichée du déficit » pour Jean-Luc Mélenchon seulement

- **Fichiers et sections.** `rapport.md`, annexe A · Mélenchon, § 2 « Philosophie » ; à comparer avec annexe A · Villepin, § 2.
- **Citations.** Mélenchon : “avec une baisse affichée du déficit dès 2027”. Villepin : “tout en ramenant le déficit sous 3 %”.
- **Problème.** Dans une « reformulation neutre », « affichée » suggère un doute que les autres reformulations n'expriment pas pour des objectifs eux aussi non vérifiés.
- **Proposition.** “avec une baisse du déficit annoncée dès 2027”.

### A8. « Soit le périmètre, soit le coût est faux » : formule plus dure que pour une ambiguïté comparable

- **Fichiers et sections.** `rapport.md`, annexe D « Hypothèses de lecture », ligne Mélenchon ; à comparer avec la fiche Attal, « Ce que disent les repères ».
- **Citations.** Mélenchon : “la lecture littérale coûterait environ cinq fois plus. Soit le périmètre, soit le coût est faux.” Attal : “Son texte se lit de deux façons.”
- **Problème.** Deux situations voisines (un texte et un coût annoncé qui ne concordent pas) ; l'une est décrite comme une double lecture, l'autre comme une erreur.
- **Proposition.** “Le périmètre écrit et le coût annoncé ne concordent pas : la lecture littérale, la moins favorable au solde, est retenue (méthode, § 2, règle 7).”

### A9. « Le candidat est pénalisé » : formule compatissante propre à Gabriel Attal

- **Fichiers et sections.** `rapport.md`, fiche Attal, « À savoir » ; glossaire « autre bout » ; fiche Le Pen, « À savoir ».
- **Citations.** Attal : “le candidat est pénalisé par l'imprécision de son annonce, et une précision de sa part changerait l'analyse.” Glossaire : “Notre incertitude profite au candidat ; son imprécision ne le protège pas.” Le Pen : “le prêt aux jeunes ménages, dont le dossier ne publie ni le montant ni la durée, y compte pour 4,4 Md€”.
- **Problème.** La règle commune est formulée du point de vue de la méthode ; chez Attal seulement, elle l'est du point de vue du candidat (« pénalisé »), ce qui adoucit le constat. Le même effet existe chez Le Pen sans formule équivalente.
- **Proposition.** “Comme pour tous les candidats, l'imprécision d'une annonce ne protège pas son auteur : une précision de sa part changerait l'analyse.”

### A10. Les contradictions internes d'un programme sont comptées et mises en avant pour Bruno Retailleau seulement

- **Fichiers et sections.** `rapport.md`, fiche Retailleau, « À savoir » ; annexe A · Attal, § 1 ; annexe A · Le Pen, § 3.
- **Citations.** Retailleau : “Dans le livret, 13 incohérences ont été relevées avec les pages de mesures et la FAQ.” Attal (annexe seulement) : “Elle donne des montants différents pour plusieurs mesures entre sa page 17 et son tableau”. Le Pen (annexe seulement) : “trois totaux qui ne concordent pas”.
- **Problème.** Situation de même nature ; seul Retailleau la voit chiffrée et placée dans sa fiche courte, avec le mot « incohérences ».
- **Proposition.** Même place et même mot pour tous : soit retirer la phrase de la fiche courte de Retailleau (elle reste en annexe), soit ajouter aux fiches courtes d'Attal et de Le Pen une phrase de même forme, par exemple “Les documents du candidat donnent des chiffres différents pour 13 mesures (détail en annexe A).”

### A11. Intitulés de campagne repris sans guillemets

- **Fichiers et sections.** `rapport.md`, fiche de contexte « Ce que disent les candidats », point « Ruptures » ; annexe A · Zemmour, § 5 et § 6 ; fiche Riner, « Ce que dit le programme » (et annexe A · Riner, § 2).
- **Citations.** “préférence nationale (Le Pen, Zemmour) et priorité à la production française dans la commande publique (Polony)” ; “Non chiffrées, paramètres manquants, comptées 0 : remigration et immigration négative” ; “Non chiffrées (0) : remigration, logement social réservé” ; Riner : “Il veut aussi augmenter le salaire net en allégeant les charges.”
- **Problème.** La règle 2 demande de reformuler ou de citer entre guillemets ; ailleurs, le rapport cite bien « préférence nationale » et « remigration » entre guillemets (annexe A · Zemmour, § 2 : “Immigration négative et « remigration »”). « Charges » est le mot d'un camp pour « cotisations ».
- **Proposition.** “prestations réservées aux Français (Le Pen, Zemmour), dite « préférence nationale »” ; “« remigration » et « immigration négative »” ; Riner : “en allégeant les « charges »” ou “en baissant les cotisations sociales”.

### A12. Fiche « Ce que disent les candidats » : candidats nommés ou omis de façon inégale

- **Fichiers et sections.** `rapport.md`, fiche de contexte « Ce que disent les candidats : stratégies, cibles, convergences et ruptures », points « Convergences » et « Ruptures » (reprise sur `site/rapport`).
- **Citations.**
  - “-800 000 non-remplacements (plan relayé par Reconquête)” : seul candidat désigné par son parti, alors que sa fiche dit qu'il a repris ce plan « à son compte ».
  - “Âge de départ : 60 ou 62 ans (Mélenchon, Le Pen ; Glucksmann, 62 ans « comme base »)” : Tondelier propose le « retour à 62 ans » (sa fiche).
  - “contre recrutements (Mélenchon)” : Tondelier annonce 250 000 à 350 000 créations de postes, comptées 20,9 Md€.
  - “Patrimoine : hausse forte (Mélenchon, Glucksmann, Villepin)” : Tondelier propose la taxe Zucman et un ISF climatique ; « forte » n'est pas chiffré.
  - “Transmission : hausse des droits de succession (Mélenchon, 20 Md€ la première année) contre baisse annoncée (Retailleau)” : Lisnard et Zemmour suppriment les droits en ligne directe (8,5 Md€ comptés chez chacun), Glucksmann taxe les successions de plus de 2 M€.
  - “un étage de capitalisation pour les retraites (Philippe, Le Pen, Retailleau, Lisnard, Zemmour)” : Villepin prévoit 15 Md€ par an de capitalisation.
- **Problème.** Marine Tondelier disparaît de trois oppositions où ses mesures la placent ; Zemmour est seul désigné par un intermédiaire ; des mesures chiffrées dans les fiches manquent. La comparaison paraît plus complète pour certains camps que pour d'autres.
- **Proposition.** “-800 000 non-remplacements (Zemmour)” ; “60 ou 62 ans (Le Pen, Mélenchon, Tondelier ; Glucksmann, 62 ans « comme base »)” ; “contre recrutements (Mélenchon, Tondelier)” ; “Patrimoine : hausse (Glucksmann, Mélenchon, Tondelier, Villepin)” ; “Transmission : hausse des droits de succession (Glucksmann, Mélenchon) contre suppression en ligne directe (Lisnard, Zemmour), baisse annoncée (Retailleau) ou donations facilitées (Philippe)” ; ajouter Villepin à la capitalisation.

### A13. Version courte : un seul candidat cité là où plusieurs sont dans la même situation

- **Fichiers et sections.** `grand_public.md` et `site/en-bref`, « Ce que la grille ne dit pas ».
- **Citations.** “Gabriel Attal passerait en B si les 150 Md€ de son tableau étaient comptés en entier chaque année.” ; “Sans elles, le solde de Bruno Retailleau passerait de +41,3 à -26,0 Md€.”
- **Problème.** L'autre lecture d'Attal est citée, pas celle de Villepin (D à C, citée dans le message 4 du rapport). Le solde strict s'écarte du solde chez cinq candidats (message 3 du rapport), un seul est nommé.
- **Proposition.** Ajouter : “Dominique de Villepin passerait de D à C si son budget climatique était lu comme un niveau annuel.” Et : “Sans elles, le solde baisse chez cinq candidats (Attal, Le Pen, Mélenchon, Retailleau, Zemmour) ; chez Bruno Retailleau, il passerait de +41,3 à -26,0 Md€.”

### A14. Version courte : liste sélective des programmes incomplets

- **Fichiers et sections.** `grand_public.md` et `site/en-bref`, « Ce qu'on ne sait pas encore », point « Qui sera candidat ».
- **Citation.** “programmes complets d'Éric Zemmour, de Teddy Riner et de Natacha Polony.”
- **Problème.** Raphaël Glucksmann (« Programme intégral chiffré : non trouvé »), Jean-Luc Mélenchon (« Chiffrage complet annoncé pour début 2027 »), Bernard Cazeneuve et Fabien Roussel sont dans la même situation ; la liste est en outre rangée sous « Qui sera candidat », qui n'a pas de rapport.
- **Proposition.** Sortir le point de « Qui sera candidat » et écrire : “**Les programmes complets** : attendus pour plusieurs candidats, dont Raphaël Glucksmann, Jean-Luc Mélenchon (chiffrage annoncé pour début 2027), Fabien Roussel, Natacha Polony, Teddy Riner et Éric Zemmour.”

### A15. En-têtes des pages : deux formules pour « trop peu de chiffres vérifiables » à zéro montant confronté

- **Fichiers et sections.** En-têtes de `site/edouard-philippe`, `site/raphael-glucksmann` et `site/dominique-de-villepin`.
- **Citations.** Philippe et Glucksmann : “Trop peu de chiffres vérifiables. moins de 3 montants confrontés.” Villepin : “aucun montant du programme du 20/11/2026 n'a pu être confronté à un repère de la même mesure.”
- **Problème.** Philippe et Villepin ont tous deux 0 montant confronté, avec deux formules ; minuscule après un point dans les deux cas.
- **Proposition.** Pour les trois : “Trop peu de chiffres vérifiables : moins de trois montants confrontés à un repère (n ici).”

### A16. Fiche Polony : défense de la mesure contre une étiquette appliquée ailleurs à d'autres candidats

- **Fichiers et sections.** `rapport.md`, fiche Polony « À savoir » et annexe A · Polony, § 3.
- **Citation.** “Une origine de production n'est pas une nationalité d'entreprise : la mesure ne doit pas être lue comme une « préférence nationale ».”
- **Problème.** Formule prescriptive (« ne doit pas être lue ») qui protège une candidate en l'opposant à une étiquette appliquée sans guillemets à Le Pen et Zemmour dans « Ruptures » (A11). La distinction est utile, le ton ne l'est pas.
- **Proposition.** “La mesure porte sur le lieu de production des biens, et non sur la nationalité des entreprises ou des personnes.”

### A17. « Ce qui flatte le solde » : précision donnée pour certains candidats seulement

- **Fichiers et sections.** `rapport.md`, annexe A, § 6 « Remarques de calcul » de Philippe, Retailleau, Attal (et Mélenchon, Tondelier).
- **Citations.** Philippe : “Mesures précises non chiffrées faute de donnée (comptées 0, ce qui flatte le solde)” ; Retailleau : “Mesures précises non chiffrées faute de donnée (0)” ; Attal : “Non chiffrées (0) : retraites, primes de départ, aide aux professionnels du véhicule.”
- **Problème.** Même situation, la précision n'apparaît que chez Philippe, Mélenchon et Tondelier.
- **Proposition.** Une formule commune pour tous, par exemple “Non chiffrées faute de donnée, comptées 0 (ce qui améliore le solde si elles coûtent) : …”.

### A18. Risques et faisabilité : quelques déséquilibres **(incertain : relève de l'appréciation)**

- **Fichiers et sections.** `rapport.md`, annexe A, § 3 « Analyse de l'auteur » de Mélenchon, Glucksmann, Tondelier, Le Pen et Attal.
- **Citations.** Mélenchon : “SMIC relevé de 13 % par rapport au 1er décembre 2026 (effet sur l'emploi peu qualifié non évalué)” ; Tondelier, Risques : “La candidature dépend du vote de décembre ; la candidate déclare que « personne ne gagnera seul »”.
- **Problème.** Le risque pour l'emploi d'une hausse du SMIC n'est écrit que chez Mélenchon, alors que Glucksmann (+7,6 % en brut) et Tondelier (+5,4 %) relèvent aussi le SMIC. La rubrique « Risques » de Tondelier ne porte que sur sa candidature, alors que l'incertitude sur la candidature de Le Pen (Cour de cassation) n'est pas dans ses risques. L'« effet récessif » est cité pour Lisnard, Philippe, Retailleau et Zemmour, pas pour Le Pen (140 Md€ d'économies nettes) ni Attal (150 Md€).
- **Proposition.** Ajouter “hausse du SMIC (effet sur l'emploi peu qualifié non évalué)” chez Glucksmann et Tondelier ; pour Tondelier, mettre en risques le rendement des recettes sur les patrimoines (comme chez Mélenchon et Glucksmann) et placer le vote des adhérents dans « Statut » ; ajouter « effet récessif de court terme » chez Le Pen et Attal, ou le retirer partout.

### A19. « Décision du <date> » au lieu de la formule commune « choix de l'auteur du <date> »

- **Fichiers et sections.** `rapport.md`, fiche Roussel « Ce que nous en tirons » ; annexe A (Attal § 6 et une dizaine d'autres lignes).
- **Citations.** Roussel : “faute de programme 2027 (décision du 28/11/2026)” ; Cazeneuve, même situation : “(choix daté, voir l'annexe C)”.
- **Problème.** Deux formules pour un même type de choix daté ; le garde-fou demande « choix de l'auteur du <date> ».
- **Proposition.** Remplacer partout “décision du” par “choix de l'auteur du”.

### A20. Ordre alphabétique non tenu dans plusieurs listes (règle 6)

- **Fichiers et sections.** `rapport.md` : L'essentiel, messages 3 et 5 ; annexe A, tableau « Candidat par candidat » ; annexe D, tableau « Facture des programmes » ; fiche de contexte « Convergences » ; annexe E « Candidats retenus pour l'analyse approfondie ».
- **Citations.** Message 3 : “Gabriel Attal (de -60,9 à -70,9 Md€), Jean-Luc Mélenchon (de -195,9 à -222,9 Md€), Marine Le Pen (de -83,8 à -111,1 Md€)” ; tableaux de l'annexe A et de l'annexe D : lignes David Lisnard, Jean-Luc Mélenchon, puis Marine Le Pen ; Convergences : “(Le Pen, Retailleau, Villepin, Attal, Philippe, Zemmour)” ; annexe E : “Au-dessus de 3 % de moyenne : Le Pen, Mélenchon, Philippe, Glucksmann, Lisnard, Attal, Retailleau, Zemmour, Tondelier”.
- **Problème.** Ordres arbitraires ou calqués sur les sondages, qui peuvent se lire comme un classement.
- **Proposition.** Ranger toutes ces listes par ordre alphabétique du nom (Attal, Glucksmann, Le Pen, Lisnard, Mélenchon, Philippe, Retailleau, Tondelier, Villepin, Zemmour), y compris les colonnes du tableau des sondages.

### A21. Qualification des sources incomplète dans la fiche Le Pen

- **Fichiers et sections.** `rapport.md`, fiche Le Pen, « Ce que disent les repères » ; à comparer avec la fiche Lisnard.
- **Citations.** Le Pen : “12 à 17 Md€ (Terra Nova, 2026 ; gouvernement)” ; “2,6 Md€ pour la même mesure, entre 0,6 et 3,0 (Institut Montaigne, 2024)”. Lisnard : “2,1 Md€ (1,6 à 2,7), chiffrage d'un tiers, 2022 (Institut Montaigne)”.
- **Problème.** La nature (« chiffrage d'un tiers », « donnée officielle ») manque chez Le Pen, et « gouvernement » n'a pas d'année (Bercy, 14/06/2024, selon l'annexe).
- **Proposition.** “12 à 17 Md€, chiffrage d'un tiers, 2026 (Terra Nova) ; 16,8 Md€, chiffrage du gouvernement, 2024” ; “2,6 Md€ (0,6 à 3,0), chiffrage d'un tiers, 2024 (Institut Montaigne)”.

---

## B. Erreurs de fond visibles

### B1. Fiche Villepin : deux chiffres périmés depuis le 6 décembre

- **Fichiers et sections.** `rapport.md` et `site/dominique-de-villepin`, fiche, « Ce que nous en tirons ».
- **Citations.** “impôts de production -9,1” ; “si le budget climatique se lit comme un niveau annuel de 4,5 Md€, le solde serait de +10,1 Md€ (lettre C)”.
- **Problème.** `grille.json` compte -13,745 Md€ pour les impôts de production (V-prod) et donne +5,45 Md€ (C) pour la variante ; l'annexe A de la même page écrit “-13,7” et “+5,5 Md€ (C)”, et précise “jusqu'au 6 décembre 2026, 9,1 étaient comptés”. Avec -9,1, la liste des postes de la fiche ne retombe pas sur le solde de -12,6 Md€. Le +10,1 de l'annexe C (ligne datée du 23/11) est, lui, une valeur historique à garder.
- **Proposition.** “impôts de production -13,7” et “le solde serait de +5,5 Md€ (lettre C)”.

### B2. Fiche Tondelier : la variante des postes de juillet est fausse

- **Fichiers et sections.** `rapport.md` et `site/marine-tondelier`, fiche, « Ce que nous en tirons ».
- **Citation.** “même en ne comptant que les 30 200 postes du programme de juillet, le solde avec la taxe Zucman resterait négatif (-3,4 Md€).”
- **Problème.** `grille.json` donne -19,84 Md€ (D) sans les fragiles et +0,16 Md€ (C) avec ; l'annexe A de la même page écrit “-19,8 Md€ (+0,2 avec les fragiles, C)” et range cette variante parmi les « choix qui changeraient la lettre ». La phrase dit l'inverse.
- **Proposition.** “Aucun choix de calcul ne changerait la lettre « Ça tient ? ». En ne comptant que les 30 200 postes du programme de juillet, le solde serait de -19,8 Md€ (D), et de +0,2 Md€ avec la taxe Zucman (lettre C avec les mesures fragiles).”

### B3. Fiche Le Pen : 16 montants confrontés au lieu de 22

- **Fichiers et sections.** `rapport.md` et `site/marine-le-pen`, fiche, « Ce que disent les repères » et « Pour vérifier ».
- **Citations.** “Seize montants sont confrontés à un repère.” ; “Les 16 lignes confrontées”.
- **Problème.** Le tableau de la même fiche, l'en-tête de la page, l'annexe A (§ 4 : « 22 lignes ») et `grille.json` (lignes_confrontees : 22) donnent 22. Le texte date d'avant le choix du 6 décembre (limite 13 de l'annexe C : lignes fragiles désormais confrontées).
- **Proposition.** “Vingt-deux montants sont confrontés à un repère.” ; “Les 22 lignes confrontées”.

### B4. Fiche Retailleau : 13 lignes confrontées au lieu de 14

- **Fichiers et sections.** `rapport.md` et `site/bruno-retailleau`, fiche, « Pour vérifier ».
- **Citation.** “Les 13 lignes confrontées, le détail du solde et les 7 critères”.
- **Problème.** Tableau de la fiche, en-tête de page, annexe A (« 14 lignes ») et `grille.json` : 14.
- **Proposition.** “Les 14 lignes confrontées”.

### B5. Zemmour : « la moitié des 280 Md€ » non rattachée, au lieu de 108,1 Md€

- **Fichiers et sections.** `rapport.md`, fiche Zemmour « Ce que nous en tirons » ; L'essentiel, message 2.
- **Citations.** Fiche : “La moitié des 280 Md€, rattachée à aucune mesure, n'est pas comptée.” Message 2 : “la moitié des 280 Md€ annoncés par Éric Zemmour à Toulon.”
- **Problème.** L'annexe A et `grille.json` (remarques) donnent 171,87 Md€ rattachés (plan, 141,87, et assurance chômage, 30) et 108,13 Md€ non rattachés, soit 39 % : la moitié était juste avant l'ajout de la réforme du 26 novembre.
- **Proposition.** Fiche : “108,1 des 280 Md€, rattachés à aucune mesure, ne sont pas comptés.” Message 2 : “108,1 des 280 Md€ annoncés par Éric Zemmour à Toulon.”

### B6. Zemmour : variante de la CSG à +2,7 dans la fiche, +2,6 dans l'annexe de la même page

- **Fichiers et sections.** `rapport.md` et `site/eric-zemmour`, fiche « Ce que nous en tirons » ; annexe A, § 6.
- **Citations.** Fiche : “avec la CSG au chiffre du livre (87,5 Md€), de +2,7 Md€ (lettre C)”. Annexe : “CSG au chiffre du livre (87,5) : +2,6 Md€ (C).”
- **Problème.** `grille.json` : 2,6.
- **Proposition.** “de +2,6 Md€ (lettre C)”.

### B7. Fiche Le Pen : la variante B est attribuée aux seuls totaux non détaillés

- **Fichiers et sections.** `rapport.md` et `site/marine-le-pen`, fiche, « Ce que nous en tirons ».
- **Citation.** “en créditant les lignes floues, le solde serait de +35,2 Md€ (lettre C) ; avec les totaux non détaillés, de +38,8 Md€ (B).”
- **Problème.** Les totaux non détaillés seuls donnent -80,2 Md€ (D) ; le +38,8 (B) suppose les lignes floues et les totaux (`grille.json` ; annexe A : « Floues et totaux non détaillés crédités : +38,8 Md€ (B) »).
- **Proposition.** “en créditant aussi les totaux non détaillés, de +38,8 Md€ (B).”

### B8. Fiche Mélenchon : lettres internes pour « Chiffres fiables ? », et seuil ambigu

- **Fichiers et sections.** `rapport.md` et `site/jean-luc-melenchon`, fiche, « Ce que nous en tirons » ; L'essentiel, message 5.
- **Citations.** “Deux choix feraient passer la lettre « Chiffres fiables ? » à D” ; “Les autres lectures gardent C” ; “(50,0 %)” ; message 5 : “et avec l'un des deux choix de calcul publiés dans sa fiche”.
- **Problème.** Partout ailleurs, « Chiffres fiables ? » s'exprime en mots ; A à D y sont les codes du jeu de données (annexe B), qu'un lecteur confondra avec les lettres de « Ça tient ? ». « 50,0 % » affiché pour un niveau défini comme « plus de 50 % » paraît contradictoire. Le message 5 laisse croire qu'un seul des deux choix change le niveau, la fiche dit que chacun le change.
- **Proposition.** “Deux choix feraient passer ses chiffres à « très enjolivés »” ; “Les autres lectures les laissent « enjolivés »” (si la lettre doit rester, l'accoler au mot, comme le fait la nouvelle table « Lettres qui ont bougé » : « D, très enjolivés ») ; afficher le taux avec deux décimales s'il dépasse 50 % de peu (valeur à reprendre des données) ; message 5 : “et avec chacun de deux choix de calcul publiés dans sa fiche”.

### B9. Retailleau : une lettre « D » tirée du solde strict, qui n'en porte pas

- **Fichiers et sections.** « En une phrase » de Retailleau (`rapport.md`, `grand_public.md`, `site/en-bref`, page candidat) ; annexe A, § 6 « Choix de calcul qui changeraient la lettre » de Retailleau et de Zemmour ; tableau « Candidat par candidat ».
- **Citations.** “selon d'autres lectures publiées, « Ça tient ? » serait A, C ou D.” ; annexe : “Solde strict : économies et recettes créditées au seul chiffre du candidat retirées : -26,0 Md€ (D).” ; glossaire : “Publié à côté du solde, sans lettre.”
- **Problème.** Le D vient du solde strict, que le glossaire, le message 3 et chaque fiche disent « sans lettre ». Le C vient des écarts confrontés au milieu et au maximum de nos fourchettes, que la fiche courte n'explique pas (elle ne cite que la variante A).
- **Proposition.** En une phrase : “selon d'autres lectures publiées, « Ça tient ? » serait A ou C”. Dans la fiche : “Aux autres points de nos fourchettes, le solde serait de +35,0 Md€ (milieu) ou +28,6 Md€ (maximum) : lettre C.” Dans les listes de l'annexe A, sortir le solde strict des « choix qui changeraient la lettre » et l'écrire à part, sans lettre.

### B10. « Ruptures » : 200 000 postes attribués à Marine Le Pen, que sa fiche n'ajoute pas

- **Fichiers et sections.** `rapport.md`, fiche de contexte « Ce que disent les candidats », point « Ruptures » ; fiche Le Pen, « À savoir ».
- **Citations.** Ruptures : “-200 000 postes (Le Pen)”. Fiche : “Les 200 000 postes en moins cités par la presse d'octobre ne figurent pas tels quels dans le dossier : non ajoutés.”
- **Problème.** Les deux textes se contredisent.
- **Proposition.** “-200 000 postes selon la presse d'octobre, absents tels quels du dossier (Le Pen)”, ou retirer Le Pen de cette liste.

### B11. « Trois familles » : le programme de 2022 de Fabien Roussel cité comme stratégie

- **Fichiers et sections.** `rapport.md`, fiche de contexte « Ce que disent les candidats », point « Trois familles ».
- **Citation.** “Marine Tondelier, Fabien Roussel (programme de 2022).”
- **Problème.** Le rapport dit ailleurs que ce programme « n'est plus compté » ; il réapparaît dans une comparaison des stratégies 2027.
- **Proposition.** Retirer “Fabien Roussel (programme de 2022)”, ou écrire “Fabien Roussel (Plan Jeunesse 2027-2032 seulement)”.

### B12. Accueil : renvoi à « la fiche suivante » qui n'existe pas sur la page

- **Fichiers et sections.** `site/index.html`, bloc « Qui est candidat », dernière phrase.
- **Citation.** “Ce que les programmes ont en commun et ce qui les oppose : stratégies, cibles, convergences et ruptures, dans la fiche suivante.”
- **Problème.** Texte repris du rapport ; sur l'accueil, il n'y a pas de fiche suivante (le lien mène au rapport).
- **Proposition.** “…: stratégies, cibles, convergences et ruptures, dans le rapport.”

### B13. Pied de page : « l'auteur a arbitré les choix », contredit par « Qui a fait ce travail »

- **Fichiers et sections.** Pied de page de `site/index.html`, `site/en-bref` et des pages candidats ; `rapport.md`, « Qui a fait ce travail, et comment ».
- **Citations.** Pied de page : “l'auteur a arbitré les choix et répond des chiffres et des verdicts.” Rapport : “Depuis le 5 décembre 2026, l'assistant tranche lui-même les cas courants”.
- **Problème.** Le pied de page ne dit plus exactement qui décide quoi.
- **Proposition.** “l'auteur a fixé la méthode, tranche ce qui engage son nom et répond des chiffres et des verdicts.”

### B14. Textes périmés au 7 décembre

- **Fichiers et sections.** Fiche Glucksmann « À savoir » ; « Qui est candidat » (`rapport.md` et `site/index.html`) ; annexe E « Échéances à surveiller » ; `grand_public.md` « Ce qu'on ne sait pas encore » ; annexe E « Accès aux documents », lignes Zemmour et Philippe.
- **Citations.** “Son meeting de lancement est annoncé pour le 6 décembre.” ; “Raphaël Glucksmann tient son meeting de lancement le 6 décembre 2026” ; “Le budget 2027 : au 29 novembre 2026, il n'est pas voté.” ; ligne Zemmour : “programme non officialisé par le candidat ; site de campagne sans montant ; programme complet annoncé pour le meeting du 21/11/2026” ; ligne Philippe : “Déficit à 2 % du PIB en fin de mandat ; […] aucun total d'économies”.
- **Problème.** Le meeting a eu lieu la veille de l'état publié ; la date du budget n'est pas l'« état au 7 décembre » ; Zemmour a repris le plan à Toulon le 21/11 (sa fiche) ; Philippe vise « sous 2,5 % » et « près de 150 milliards d'économies » depuis le 18/11 (sa fiche).
- **Proposition.** “Son meeting de lancement a eu lieu le 6 décembre ; aucun document nouveau n'a été lu à ce jour” (si c'est le cas) ; “au 7 décembre 2026, il n'est pas voté” ; ligne Zemmour : “plan repris à son compte par le candidat à Toulon le 21/11/2026 ; site de campagne sans montant” ; ligne Philippe : “Déficit sous 2,5 % du PIB en fin de mandat, « près de 150 milliards d'économies » (version du 18/11/2026)”.

### B15. « Déficit proche de 5 % » alors que le point de départ retenu est 5,4 %

- **Fichiers et sections.** `rapport.md`, fiche de contexte « D'où l'on part » ; annexe E « Situation budgétaire de départ ».
- **Citation.** “Le prochain président héritera d'un déficit proche de 5 % du PIB et d'une dette qui monte encore.”
- **Problème.** Le tableau qui suit et toute la grille partent de 5,4 % en 2026 (5,5 % selon l'OFCE) ; « proche de 5 % » minimise l'écart que la grille mesure.
- **Proposition.** “Le prochain président héritera d'un déficit d'environ 5,4 % du PIB en 2026 (prévision du Gouvernement) et d'une dette qui monte encore.”

### B16. Un calcul de l'iFRAP présenté sous « analyse de l'auteur » (règle 3)

- **Fichiers et sections.** `rapport.md`, fiche de contexte « D'où l'on part ».
- **Citation.** “**Lecture (analyse de l'auteur).** Dans tous les scénarios publiés, la dette dépasse 120 % du PIB avant 2030 ; la charge d'intérêts dépasserait 100 Md€ en 2029 (calcul de l'iFRAP sur les ratios du FMI).”
- **Problème.** Le chiffre vient d'un tiers, sans année, sous une étiquette « analyse de l'auteur ».
- **Proposition.** “**Ce que disent les projections publiées.** Dans tous les scénarios publiés, la dette dépasse 120 % du PIB avant 2030 ; la charge d'intérêts dépasserait 100 Md€ en 2029 (calcul de la Fondation iFRAP, <année>, sur les ratios du FMI).”

### B17. Codes de travail visibles à l'écran (règle 4)

- **Fichiers et sections.** `rapport.md`, annexe A, § 6 (tableaux du solde) ; mêmes textes dans « Le détail des calculs » des pages Attal, Le Pen, Lisnard, Mélenchon, Philippe, Retailleau, Tondelier.
- **Citations.** Attal : “d'une durée proche ; R97” ; Tondelier : “ne chiffre pas le congé : non vérifiable ; R85” ; Attal : “(registre des arbitrages, A-2026-12-05-11)”.
- **Problème.** Les renvois R81 à R101 ne sont définis nulle part sur le site ; pour le lecteur, ce sont des notes internes. Le numéro du registre est expliqué (« registre des arbitrages ») mais reste un identifiant de travail **(incertain : peut être voulu comme renvoi public)**.
- **Proposition.** Retirer les codes R du texte affiché (ou les remplacer par “voir le journal public, entrée du <date>”) ; garder ou non le numéro du registre selon la règle du contrôle 7.

### B18. Le Pen : 55 % ou 55,5 % à l'autre bout

- **Fichiers et sections.** `rapport.md`, fiche Le Pen « À savoir » et L'essentiel, message 5 ; à comparer avec « En une phrase » et l'en-tête de page.
- **Citations.** “À l'autre bout de nos fourchettes, 55 % des montants confrontés enjolivent le programme” ; message 5 : “« très enjolivée » à l'autre bout (55 %)” ; En une phrase : “(55,5 % au pire)”.
- **Problème.** `grille.json` : 55,49 %. Deux arrondis pour le même chiffre.
- **Proposition.** “55,5 %” partout.

### B19. Coquilles

- `rapport.md`, annexe A · Attal, § 6, ligne CSG : “coûte environ 40 Mds€ » (p, 17)” : lire “(p. 17)”.
- `rapport.md`, annexe A, tableau « Candidat par candidat », ligne Zemmour : “cSG au chiffre du livre (87,5) : +2,6 (C)” : lire “CSG”.

### B20. Fiche Philippe : la liste des postes comptés omet le troisième plus gros coût

- **Fichiers et sections.** `rapport.md` et `site/edouard-philippe`, fiche, « Ce que nous en tirons ».
- **Citation.** “Comptés aussi : 250 000 postes en moins (+14,9), assurance chômage limitée à douze mois avant 50 ans (+5,7, d'après un scénario de l'Unédic)”.
- **Problème.** La hausse de 20 % des enseignants (-6,67 Md€) et le fonds d'adaptation (-0,7) sont comptés (`grille.json`) mais absents de la liste ; un lecteur qui additionne ne retrouve pas -25,9 Md€. Même remarque, moins nette, pour Lisnard (impôt sur les sociétés à 20 %, -6,6 ; quotient familial, -4,9).
- **Proposition.** Ajouter “enseignants +20 % (-6,7, repère de l'Institut Montaigne, 2022), fonds d'adaptation (-0,7)”.

### B21. Points de fond à confirmer **(incertain)**

- « Trois familles » : “Éric Zemmour (280 Md€ par an, dont 140 pour le déficit et 140 pour des baisses d'impôts, discours de Toulon du 21/11/2026)”. La citation de Toulon reproduite dans la fiche ne dit pas « par an » ; la lecture annuelle est une règle de l'auteur (23/11/2026). Si le discours ne le dit pas, écrire “280 Md€ (lus comme un niveau annuel)”.
- Même point : “Marine Le Pen (140 Md€ nets d'économies d'ici 2032 et 30 Md€ de baisses d'impôts)” ; sa fiche dit “en 2031 par rapport à 2026” et “Au moins 30 Md€”. Aligner.
- Annexe A · Zemmour, § 7 : “soit 49 à 52 % des 280 Md€ annoncés” est calculé sur les 24 lignes du plan, alors que la fiche compte aussi la réforme de l'assurance chômage (30 Md€). Sans rien changer au critère, préciser dans la justification “sur les 24 lignes du plan, sans la réforme annoncée le 26/11/2026”.

---

## C. Lisibilité pour un lecteur non spécialiste

### C1. « X % des montants vérifiés sont enjolivés » ne dit pas ce que mesure le taux

- **Fichiers et sections.** « En une phrase » de toutes les fiches de la grille, en-têtes des pages candidats, `grand_public.md` (tableau et point 8).
- **Citation.** “49,7 % des montants vérifiés sont enjolivés (57,7 % au pire)”.
- **Problème.** Le taux rapporte les écarts aux montants confrontés (annexe B : « Les écarts qui enjolivent le programme […] sont rapportés aux montants confrontés »). La phrase fait croire que la moitié des montants d'Attal sont enjolivés, alors que l'essentiel vient d'une ligne.
- **Proposition.** “les écarts qui enjolivent le programme valent 49,7 % des montants vérifiés (57,7 % à l'autre bout de nos fourchettes)”.

### C2. L'essentiel, message 5 : les niveaux sont accordés aux personnes

- **Fichiers et sections.** `rapport.md`, L'essentiel, message 5.
- **Citations.** “Marine Le Pen est « plutôt fiable » au bas des nôtres (19,9 %) et « très enjolivée » à l'autre bout (55 %)” ; “Bruno Retailleau, lui, reste « enjolivé » d'un bout à l'autre (33,5 à 47,8 %)”.
- **Problème.** Le glossaire qualifie des chiffres ; accordé au candidat (« enjolivée », « enjolivé »), le mot devient un jugement sur la personne. « Lui » ajoute une emphase.
- **Proposition.** “les chiffres de Marine Le Pen sont « plutôt fiables » au bas de nos fourchettes (19,9 %) et « très enjolivés » à l'autre bout (55,5 %)” ; “ceux de Bruno Retailleau restent « enjolivés » d'un bout à l'autre (33,5 à 47,8 %)” ; même tournure pour Mélenchon, Tondelier, Zemmour et Lisnard.

### C3. L'essentiel, message 1 : « il le doit à sa parole »

- **Fichiers et sections.** `rapport.md`, L'essentiel, « Six messages clés », titre du message 1.
- **Citation.** “Un seul programme réduit nettement le déficit, et il le doit à sa parole.”
- **Problème.** Se lit comme un jugement sur le candidat (sa « parole ») plutôt que comme un constat sur des économies créditées à son seul chiffre.
- **Proposition.** “Un seul programme réduit le déficit, grâce en partie à des économies créditées à son seul chiffre.”

### C4. « Réduit nettement » laisse croire que d'autres le réduisent un peu

- **Fichiers et sections.** `rapport.md`, message 1 ; `grand_public.md` et `site/en-bref`, point 6.
- **Citation.** “Un seul programme réduit nettement le déficit : celui de Bruno Retailleau, qui fait 57 % du chemin. Les neuf autres le creusent.”
- **Problème.** Les neuf autres sont en D : aucun ne réduit le déficit, même un peu.
- **Proposition.** “Un seul programme réduit le déficit : celui de Bruno Retailleau, qui fait 57 % du chemin. Les neuf autres le creusent.”

### C5. Accueil : « ne dit pas qu'un candidat se trompe sur tout »

- **Fichiers et sections.** `site/index.html`, « Comment lire les cartes ».
- **Citation.** “L'écart entre les deux ne dit pas qu'un candidat se trompe sur tout”.
- **Problème.** La tournure suppose que le candidat se trompe sur une partie ; l'annexe A dit mieux : « l'écart ne dit pas qui a raison ».
- **Proposition.** “L'écart entre les deux ne dit pas qui a raison : il vient…”.

### C6. En-tête du tableau des fiches : « Repère » a un autre sens dans le glossaire

- **Fichiers et sections.** Tableau de chaque fiche (`rapport.md`, pages candidats).
- **Citation.** “| Repère | Résultat (calcul de l'auteur) |”
- **Problème.** Le glossaire définit « repère » comme le chiffre de comparaison d'un tiers ou officiel ; ici, la colonne contient « Ce que le programme annonce », « Ça tient ? », « Transparence ».
- **Proposition.** “| Indicateur | Résultat (calcul de l'auteur) |”.

### C7. « Au pire » au lieu du terme défini « autre bout »

- **Fichiers et sections.** « En une phrase » et en-têtes de page (Attal, Le Pen, Lisnard, Mélenchon, Retailleau, Tondelier, Zemmour).
- **Citation.** “(57,7 % au pire)”.
- **Problème.** Terme familier, non défini, qui peut se lire comme un jugement ; le glossaire définit « autre bout ».
- **Proposition.** “(57,7 % à l'autre bout de nos fourchettes)”.

### C8. « Selon d'autres lectures publiées » n'est défini nulle part dans la version courte

- **Fichiers et sections.** `grand_public.md` et `site/en-bref`, tableau ; fiche Attal, « En une phrase ».
- **Citation.** Attal : “selon une autre lecture publiée, « Ça tient ? » serait B ; selon une autre lecture publiée du texte du candidat, ses chiffres seraient « fiables ».”
- **Problème.** Le lecteur ne sait pas ce qu'est une « lecture publiée » ni où la trouver ; la double incise d'Attal est difficile à lire.
- **Proposition.** Ajouter à l'introduction du tableau : “« Autre lecture publiée » : un autre choix de calcul, publié dans la fiche, qui donnerait une autre lettre.” Pour Attal : “; autres lectures publiées : « Ça tient ? » B en lisant son tableau comme des montants annuels, chiffres « fiables » dans l'autre lecture de la CSG.”

### C9. Villepin : « y figure » ambigu, et phrase placée sous « Hors de la grille »

- **Fichiers et sections.** `rapport.md`, L'essentiel, paragraphe sous le tableau ; `grand_public.md` et `site/en-bref`, paragraphe sous la grille.
- **Citations.** Rapport : “Dominique de Villepin, déclaré le 20 novembre, y figure avec son programme « Réussir à nouveau ».” Version courte : “François Ruffin a retiré sa candidature le 21 novembre 2026. Dominique de Villepin est candidat depuis le 20 novembre.”
- **Problème.** Après « sa fiche reste en fin de section », « y » peut renvoyer à la fin de section ou à la liste à part ; dans la version courte, la phrase est dans le paragraphe « Hors de la grille ».
- **Proposition.** “Dominique de Villepin, déclaré le 20 novembre, est dans la grille avec son programme « Réussir à nouveau ».” Dans la version courte, retirer la phrase de ce paragraphe ou écrire “Dominique de Villepin, candidat depuis le 20 novembre, est dans la grille.”

### C10. Tondelier : « Candidate […] jusqu'au vote » se lit comme une fin de candidature

- **Fichiers et sections.** `rapport.md`, fiche Tondelier, ligne de statut ; annexe E, tableau des candidatures.
- **Citation.** “Candidate des Écologistes jusqu'au vote des adhérents du 10 au 13 décembre 2026, qui choisiront entre sa candidature et le ralliement à un autre candidat de gauche”.
- **Proposition.** “Candidate des Écologistes ; les adhérents votent du 10 au 13 décembre 2026 entre le maintien de sa candidature et le ralliement à un autre candidat de gauche (S62).”

### C11. Le Pen : « réservées aux étrangers » dit le contraire de la mesure

- **Fichiers et sections.** `rapport.md`, fiche Le Pen, « Ce que disent les repères ».
- **Citation.** “Prestations de solidarité réservées aux étrangers ayant cinq ans d'emploi : 12,2 Md€ annoncés”.
- **Problème.** Se lit comme des prestations réservées aux seuls étrangers ; la mesure ouvre ces prestations aux étrangers seulement après cinq ans d'emploi.
- **Proposition.** “Prestations de solidarité ouvertes aux étrangers seulement après cinq ans d'emploi : 12,2 Md€ annoncés”.

### C12. Lisnard : « enseignants compris » sans explication

- **Fichiers et sections.** `rapport.md` et `site/david-lisnard`, fiche, « Ce que nous en tirons ».
- **Citation.** “S'ils vont à la dette, le solde serait de -212,3 Md€, enseignants compris.”
- **Problème.** La fiche courte ne parle nulle part des enseignants ; l'explication n'est qu'en annexe.
- **Proposition.** “S'ils vont à la dette, le solde serait de -212,3 Md€ : la hausse de 20 % des enseignants, qu'ils financent sinon, est alors comptée à part (-6,7 Md€).”

### C13. Mélenchon : date de déclaration absente de la fiche

- **Fichiers et sections.** `rapport.md`, fiche Mélenchon, ligne de statut ; annexe E, tableau des candidatures.
- **Citations.** Fiche : “Candidat déclaré de La France insoumise.” Annexe E : “| Jean-Luc Mélenchon | La France insoumise | 3 mai 2026 |”.
- **Problème.** Toutes les autres fiches donnent la date ; celle-ci la connaît en annexe.
- **Proposition.** “Candidat de La France insoumise, déclaré le 3 mai 2026.”

### C14. Version courte, point 8 : phrase sans sujet, et seuls les extrêmes nommés

- **Fichiers et sections.** `grand_public.md` et `site/en-bref`, « Les 10 choses à retenir », point 8.
- **Citation.** “Les chiffres annoncés sont souvent enjolivés : sur ce que nous avons pu vérifier, de 18,7 % (Marine Tondelier) à 49,9 % (Jean-Luc Mélenchon), avec les estimations les plus favorables aux candidats.”
- **Problème.** On ne sait pas ce que valent ces pourcentages ; 18,7 % correspond au niveau « plutôt fiables », pas « enjolivés » ; Attal (49,7 %) est à 0,2 point de Mélenchon, qui seul est nommé en haut.
- **Proposition.** “Sur ce que nous avons pu vérifier, les écarts qui enjolivent les programmes vont de 18,7 % à 49,9 % des montants vérifiés selon les candidats, avec les estimations les plus favorables à chacun (détail dans la grille).”

### C15. Version courte, point 9 : jugement non signalé

- **Fichiers et sections.** `grand_public.md` et `site/en-bref`, point 9.
- **Citation.** “Les retraites divisent le plus : retour à 60 ou 62 ans pour les uns, 64 ou 65 ans pour les autres.”
- **Proposition.** “Les retraites opposent nettement les programmes : retour à 60 ou 62 ans pour les uns, 64 ou 65 ans pour les autres.”

### C16. Liste à part : « Programme non chiffrable » pour des candidats sans programme

- **Fichiers et sections.** `site/index.html`, « Liste à part » ; titres de `site/teddy-riner` et `site/fabien-roussel`.
- **Citations.** “Programme non chiffrable à ce jour” (quatre cartes) ; “Programme de Teddy Riner 2027 : ce qu'il propose, pourquoi il n'est pas chiffré” (fiche : “Programme analysé : aucun”).
- **Problème.** Pour Riner, Polony et Roussel, il n'existe pas de programme chiffré publié ; « non chiffrable » laisse croire que l'auteur n'a pas su le chiffrer.
- **Proposition.** Reprendre le motif de chaque fiche sur la carte : “Une seule mesure chiffrable” (Cazeneuve), “Aucun programme chiffré publié” (Polony, Riner), “Aucun programme 2027 publié” (Roussel) ; titre Riner : “Teddy Riner 2027 : ce qu'il annonce, pourquoi ce n'est pas chiffré”.

### C17. Version courte : « croyait les candidats sur parole »

- **Fichiers et sections.** `grand_public.md` et `site/en-bref`, « Ce que la grille ne dit pas ».
- **Citation.** “Si l'on croyait les candidats sur parole pour les économies qu'ils ne détaillent pas”.
- **Proposition.** “En créditant les économies que les candidats ne détaillent pas”.

### C18. L'essentiel : intitulés de postes techniques sans renvoi

- **Fichiers et sections.** `rapport.md`, L'essentiel, tableau « Ce que les programmes annoncent, ce que nous avons pu vérifier », colonne « Premier poste de l'écart ».
- **Citation.** “non détaillé ou non crédité +53,8”.
- **Problème.** Le lecteur ne sait pas ce que recouvrent « non détaillé ou non crédité » et « non chiffré par le candidat ».
- **Proposition.** Une phrase sous le tableau : “« Non détaillé ou non crédité » : économies et recettes annoncées sans les mesures qui les portent ; « non chiffré par le candidat » : mesures que l'auteur a dû chiffrer lui-même.”

### C19. Vu en passant, hors du périmètre demandé

- `site/le-budget/index.html`, version sans JavaScript : “le trait plein le chemin entier (lettre A), soit .” La valeur manque quand le script ne tourne pas ; écrire “soit 72,5 Md€” en dur.

---

## Vérifié sans problème

- **Grille de L'essentiel** (lettres « Ça tient ? », niveaux « Chiffres fiables ? », placement des dix noms, ordre alphabétique dans chaque case) : conforme à `grille.json`.
- **Tableau « Ce que les programmes annoncent, ce que nous avons pu vérifier »** : annoncé, vérifié, lettre, écart et premier poste concordent avec `solde_annonce` et `solde_2032` pour les dix candidats (arrondis compris : 84,3 et 215,7).
- **Comptes de l'essentiel** : quatre programmes au-dessus de 72,5 Md€ sur leurs propres chiffres (Le Pen, Philippe, Retailleau, Zemmour) ; six premiers postes « non détaillé ou non crédité » sur dix ; 57 % du chemin pour Retailleau (41,34 / 72,48) ; demi-chemin 36,2 Md€ ; point de PIB 30,2 Md€.
- **Soldes stricts** du message 3 (Attal, Le Pen, Mélenchon, Retailleau, Zemmour) et montants « crédités au seul chiffre du candidat » (10,0 ; 27,3 ; 27,0 ; 67,3 ; 39,5).
- **Pourcentages de « Chiffres fiables ? »** au bas, au milieu et à l'autre bout pour les sept programmes notés (fiches, en-têtes, message 5), sauf l'arrondi de Le Pen (B18) ; 59 M€ de marge de Zemmour sous le seuil.
- **Soldes avec les mesures fragiles** : sommes des lignes fragiles citées dans les fiches de Glucksmann, Le Pen, Lisnard, Mélenchon, Retailleau, Tondelier et Zemmour (à 0,1 Md€ près chez Zemmour, l'aide juridictionnelle de 0,1 n'étant pas citée).
- **Variantes qui changent la lettre** : Attal (B), Le Pen (C, et B avec floues et totaux), Philippe (A), Zemmour (A et C), Villepin (C, mais montant périmé : B1), Lisnard (aucune, -77,5 et -212,3 exacts), Glucksmann et Mélenchon (aucune).
- **Décomposition des soldes** d'Attal, de Glucksmann et de Philippe retrouvée composante par composante dans `grille.json`.
- **Ménages** : +1 134 € et +2 377 € au SMIC (Mélenchon) dans le simulateur ; facture par ménage (solde / 31,93 millions de résidences principales) exacte pour les dix lignes.
- **Transparence** : « 8 programmes sur 14 » remplissent le critère « plan chiffré publié en ligne » (décompte des annexes, hors Ruffin) ; Retailleau seul à 7 sur 7.
- **Mêmes repères pour une même mesure** : 59 700 € par poste (Attal, Lisnard, Philippe, Retailleau, Zemmour) ; service civique ou national (Attal, Glucksmann, Philippe, 3,5 Md€) ; retour à 62 ans (Glucksmann, Tondelier, 8,2 Md€) ; ISF (Le Pen, Tondelier, Villepin, Institut Avant-garde) ; taxe Zucman fragile chez tous ; règle des classes à moins de vingt élèves (Attal, Mélenchon, Tondelier) ; « promoteur » employé pour G. Zucman, la Fondation Jean-Jaurès, l'Assurance maladie et les gouvernements pour leurs propres réformes, de façon cohérente.
- **Règle 4** : aucun tiret cadratin dans `rapport.md`, `grand_public.md`, l'accueil, `en-bref` et les quinze pages candidats ; aucun « TODO », « à vérifier » (hors le libellé « rien à vérifier » défini en annexe B), numéro de lot ou « décision de Nicolas ».
- **Sources** : les identifiants S de l'accueil et des fiches sont des liens vers la bibliographie.
- **Version courte** : `grand_public.md` et `site/en-bref/index.html` portent le même texte ; leurs chiffres concordent avec le rapport.
- **Mentions générales** : « La grille juge le chiffrage, pas les mesures ni les candidats » et « Aucune recommandation de vote » présents dans le rapport, la version courte et l'accueil ; distinction « le candidat / repère / calcul de l'auteur » tenue dans la structure de toutes les fiches (sauf B16).
