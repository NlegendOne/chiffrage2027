# Dettes connues

Ce qui reste à résorber dans le dépôt, sans urgence. À tenir à jour : une dette soldée se retire.

- Règle 9 de `donnees/LISEZ-MOI.md` : le milieu d'une ligne confrontée y est écrit avec le bout favorable ; à récrire avec le montant compté quand le second calcul sera repris à l'aveugle.
- Cinq retouches de l'annexe A (`gabarits/rapport/retouches.csv`) : aligner le texte des tables, puis vider le fichier.
- « Autre bout » reste dans les remarques de calcul du rapport et dans la table `remarques` : à remplacer par « autre hypothèse », comme dans les textes de détail.
- `sources`, `montants_annonces` et `candidats` : des colonnes (type, date et mode de lecture, page, statut) ne sont remplies que là où l'état d'avant la migration les donnait. À compléter au fil des mises à jour, jamais par estimation.
- Les gabarits écrivent les liens entre pages en adresses complètes ; le générateur du site les ramène à des adresses relatives (`ARTEFACTS`, nom hérité).
- `controle/controle_phrases.py` garde des chemins par défaut vers l'ancienne chaîne ; ils ne servent pas.
- `llms.txt` : y écrire un résultat demanderait d'étendre `controle/controle_llms.py` aux données du candidat.
- Données ouvertes : pas de copie à l'adresse datée, pas de page HTML d'index.
- Les listes de candidats des formulaires de signalement (`.github/ISSUE_TEMPLATE/`) sont écrites à la main : à générer depuis la table `candidats`.
- Simulateur des ménages : les allocations familiales s'arrêtent au barème de trois enfants (`alloc_fam`, `min(enfants, 3)`, dans `simulateur/moteur.py` et `moteur.js`) ; le montant par enfant supplémentaire n'est pas compté. Toute modification passe par un second calcul à l'aveugle.
- `simulateur/baremes_2026.md`, § 10 : la table des mesures est en retard sur les calculateurs (relevé du second calculateur, 26/12/2026) : cotisations et revenu d'incitation de Retailleau, lectures de son revenu familial, droit au brut d'Attal, SMIC et quotient familial de Dupont-Aignan, Villepin et Tondelier sans ligne ; carburants de Zemmour et SMIC de Glucksmann décrits dans une lecture remplacée. Les trois calculateurs concordent.
