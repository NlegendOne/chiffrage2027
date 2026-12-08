# Second calcul R28 : consignes (27/11/2026, nuit)

Point de départ : `grille_r27.json` (grille R27, avant R28). Ne pas ouvrir `synthese/maj_r28.py`, `synthese/grille_finale.json`, `out_maj_2026-11-27/`, `rapport_maj/`, `releves/releve_2026-11-27_r28.md` ni `controle/r28/rapprochement*`.

Copies de sources autorisées : `sources/archives/2026-11-27/` (notamment `publicsenat_unedic_12mois.html`, `unedic_durees_indemnisation_2025-06.pdf`, `depp_dt_2026_e08_projections.pdf`, `philippe_justice.html`), `methode.md` (§ 2, § 4).

Réponses de Nicolas (27/11/2026, 23 h 04) à appliquer :

1. Philippe, assurance chômage « douze mois d'indemnisation au plus avant 50 ans » (mesure précise, non chiffrée par le candidat) : chiffrage de l'auteur à partir du scénario de l'Unédic de mai 2024 rapporté par Public Sénat (durée ramenée de 18 à 12 mois pour les moins de 53 ans, « près de 6 milliards » de dépenses en moins), ramené aux moins de 50 ans grâce à la répartition par âge des allocataires sortant de droit publiée par l'Unédic (juin 2025, graphique 1). Choisir et justifier la façon de ramener ; donner un bout favorable et un autre bout. Ce total « près de 150 Md€ » du candidat (ligne P-total, non rattachée, crédité seulement en variante) : dire s'il faut en retirer cette économie pour ne pas la compter deux fois dans la variante, et de combien.
2. Philippe, 250 000 postes en moins (P-postes) : plus d'autre bout (12,1 retiré), comme les autres lignes de postes chiffrées par l'auteur ; retirer la variante « Postes à l'échelle de la fiche (12,1) ».
3. Mélenchon, classes de 19 « partout » au second degré public (ligne D-classes) : passer du taux de baisse national au secteur public seul, en prenant la part du public dans la baisse de 2025 à 2035 (tableau 1 du document de travail de la DEPP) appliquée aux baisses annuelles 2026-2032 du texte. Coût par poste 59 700 € ; 10 000 postes déjà comptés à déduire.
4. Lisnard, peines planchers (L-planchers) : source primaire trouvée (page « Sécurité » de Nouvelle Énergie), montant inchangé.
5. Rien d'autre ne change (crèches, chômage de Zemmour, droits de mutation de Lisnard, peines planchers de Philippe et double compte : inchangés).

Rendre : soldes 2032 (avec et sans fragiles, strict), lettres, « Il dit vrai » et variantes qui changent la lettre pour Philippe et Mélenchon ; valeurs des lignes P-chomage, P-postes, P-total (favorable), D-classes ; écrire dans `controle/r28/second/` (`second_calcul_r28.md`, `.json`, script). Ne rien commiter.
