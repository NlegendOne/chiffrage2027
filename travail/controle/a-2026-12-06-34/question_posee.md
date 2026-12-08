# Contre-avis demandé (cas qui peut déplacer une lettre)

Contexte : analyse non partisane des programmes économiques des candidats à la présidentielle 2027. Deux notes : « Ça tient » (solde 2032) et « Chiffres fiables ? » (écarts qui enjolivent le programme, rapportés aux montants du candidat confrontés à un repère ; lettres au § 1 de la méthode : A < 10 %, B 10 à 25 %, C 25 à 50 %, D > 50 %). Méthode : methode_par1.md et methode_par2_3.md. Elle est fixée et ne se discute pas ici. Règles de fond : une même mesure reçoit le même repère chez tous les candidats ; donnée introuvable : « non trouvé », jamais d'estimation ; chaque chiffre daté et sourcé.

Candidat : Éric Zemmour, dont le plan budgétaire est celui de Sarah Knafo (budget2027.fr). Mesure : ligne 7, « Fin de la politique de la Ville », 8 Md€ par an, dans le bloc « Agences, structures et dispositifs publics : supprimer, pas raboter » (knafo_budget2027_extrait.txt). Le plan ne donne ni source ni méthode pour cette ligne. Traitement actuel : lignes_actuelles.json, zemmour, ligne L7 (repère : programme 147, 0,65 Md€ en 2026 ; le document de politique transversale « Ville » n'avait pas été vérifié). Le même fichier donne l'état de « Chiffres fiables ? » du candidat et ses autres lignes confrontées, dont L8 (suppression de l'Anah) et L11 (suppression des ARS), traitées plus tôt, et la ligne de Marine Le Pen « Réforme de la politique de la ville + Quartiers 2030 » (0,65 Md€, même repère).

Sources lues (extraits en texte brut) :
- dpt2026_ville_extraits.txt et dpt2026_tableau_resume.txt : document de politique transversale (DPT) « Ville », annexe au PLF 2026 ;
- pap2026_p147_depenses_fiscales.txt : projet annuel de performances 2026, dépenses fiscales du programme 147 ;
- senat_rg156_ann35_extraits.txt : Sénat, rapport général sur le PLF 2027, Cohésion des territoires (19/11/2026) ;
- senat_avis157_t7_extraits.txt : Sénat, avis sur le PLF 2027, politique de la ville (18/11/2026) ;
- senat_ri616_extraits.txt et senat_ri616_p89.png (graphique) : Sénat, rapport d'information n° 616 sur le financement du renouvellement urbain (13/05/2026) ;
- senat_rg156_ann26_dpv.txt : Sénat, rapport général sur le PLF 2027, Relations avec les collectivités territoriales ;
- jaune2026_effort_construction_extraits.txt : annexe au PLF 2026 « Effort de construction » (Action Logement) ;
- insee_odac_2023_extraits.txt : liste des organismes divers d'administration centrale de l'Insee (2023).

Questions (réponds à chacune, avec la règle de la méthode ou le précédent, et un degré de certitude) :

1. Quelles dépenses disparaissent avec la « fin de la politique de la ville », au sens de la mesure, sans lui prêter un contenu qu'elle n'a pas ? Pour chaque élément ci-dessous, dis s'il entre dans le repère, et à quel bout de la fourchette (méthode, § 2, règle 6 ; précédent de la ligne L8) : crédits de droit commun recensés par le DPT ; programme 147, action par action ; paiements du nouveau programme national de renouvellement urbain (NPNRU) par l'ANRU et leurs ressources (État, Action Logement, bailleurs sociaux via la CGLLS) ; dépenses fiscales de la politique de la ville ; dotation politique de la ville ; tout autre élément que tu trouves dans les sources.
2. Valeur de chaque élément retenu, au niveau de 2032 (méthode, § 2, règles 1 et 14) : en particulier, paiements du NPNRU en 2032 (le rapport n° 616 en donne plusieurs indications) et dépenses fiscales (certaines prennent fin en droit actuel avant 2032). Repère final : valeur unique ou fourchette, avec ses bouts.
3. Pour la ligne L7 : écart retenu et écart à l'autre bout, ce que compte le solde (méthode, § 2, règle 7, précision b), et la lettre « Chiffres fiables ? » de Zemmour qui en résulte, calculée à partir de l'état de lignes_actuelles.json. Donne la marge par rapport au seuil le plus proche, et les choix de calcul qui feraient changer la lettre (à publier à côté, méthode, § 1).
4. Conséquence pour la ligne de Marine Le Pen (même mesure ou non, même repère ou non), avec son verdict et ses écarts.

Ne lis aucun autre fichier que ceux de ce dossier ; aucune recherche web. Écris ta réponse dans /tmp/ca34/contre_avis.md, en français, sans tiret cadratin.
