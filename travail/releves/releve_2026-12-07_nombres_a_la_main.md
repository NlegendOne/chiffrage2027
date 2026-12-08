# Relevé du 07/12/2026 : nombres écrits à la main dans « L'essentiel » et le résumé grand public

Écrit à 15 h 31 (horloge du système). Registre : A-2026-12-07-54 (niveau 1, accord de Nicolas, 15 h 23). Suggestion : `claude/suggestion-nombres-ecrits-a-la-main.md`.

## Ce qui est fait (ordre du § 3)

1. Registre écrit et commité avant l'application (puis sa suite, avant la correction des messages clés).
2. Générés depuis la grille (`generation/rapport.py`, blocs `[[essentiel]]` et `[[grand-public-point:sous-trois|chemin|enjolives]]`) : la phrase de « L'essentiel » du rapport (nombres en lettres compris) ; les points 5, 6 et 8 du résumé grand public (nombres, noms attachés aux taux). Mention « programmes publiés au 28/11/2026 » retirée. Texte identique au mot près, hors nombres corrigés et mention retirée.
3. Contrôles étendus (`controle/controle_rapport_v2.py`), et désormais bloquants dans la chaîne (l'appel passait par un tube qui masquait l'échec, et sans le résumé grand public, dont les contrôles de tableau étaient restés sur l'ancien format à quatre colonnes : remis à cinq colonnes) :
   - nombres en lettres ou en chiffres des phrases de synthèse comparés aux décomptes de la grille (programmes sous 3 % annoncés et vérifiés, moitié du chemin, déficit creusé, premier poste de l'écart, programmes sans assez de chiffres vérifiables), dans le rapport et le résumé ;
   - pourcentage ou montant suivi d'un nom de candidat entre parenthèses : doit être un nombre de la grille de ce candidat ;
   - section 2 (non bloquante) : nombres en lettres de deux à vingt devant « programme(s) », « candidat(s) », « mesure(s) » lus comme les nombres en chiffres.
   Vérifié en échec sur l'état d'avant (`main` au commit 53e092b) :
       1. Résultats : 197 comparaisons conformes, 3 écarts
          ECART rapport : programmes sous 3 % sur leurs propres chiffres : « cinq programmes ramèneraient le déficit sous 3 % » ([5] au lieu de [4])
          ECART grand public : programmes sous 3 % sur leurs propres chiffres : « cinq programmes ramèneraient le déficit sous 3 % » ([5] au lieu de [4])
          ECART grand public : « 18,2 % (Marine Le Pen) » n'est pas un nombre de la grille de ce candidat
   puis en succès après : 200 comparaisons conformes, 0 écart.
4. Relecture des phrases à la main de « L'essentiel » (dont « Six messages clés ») face à la grille : deux erreurs publiées de plus, corrigées (message 3 : « trois » candidats au solde strict différent, cinq ; message 5 : valeurs de Le Pen, Mélenchon et Retailleau, et « plutôt fiable » au lieu d'« enjolivé » pour Retailleau). Le reste de « L'essentiel » concorde avec la grille au commit de ce relevé.
5. Page Corrections : quatre entrées datées (1.1 avec sa reprise et la date retirée ; 1.3 ; message 3 ; message 5). Adresses datées non réécrites.

## Phrases qui restent écrites à la main avec des nombres

- Rapport, « L'essentiel » : ligne de lecture de la grille (« Ligne A vide », « Ligne C vide », Zemmour avec les fragiles) ; « Six messages clés », messages 1 à 6 (valeurs relues le 07/12/2026, corrigées ci-dessus) ; liste à part « au 28/11/2026 » (constats datés, à revérifier, § 1.4 de la suggestion).
- Résumé grand public : points 2, 3, 4 et 10 (contexte et ménages, hors grille), paragraphe « Hors de la grille ».
- Rapport, annexes A et fiches : 1 326 lignes à la main portent un chiffre ; leurs montants sont contrôlés par `controle_phrases.py` (existence dans les données du candidat), pas leurs décomptes en lettres ; les décomptes en lettres de ces sections (« douze des dix-sept lignes », « onze lignes », « sept mesures », etc.) n'ont pas été relus un par un : à faire.

## Limites

- Les dates de première publication des valeurs de Le Pen (message 5) et de Mélenchon (message 5) sont données au jour (lots du 07/12/2026), pas au commit.
- Le contrôle des nombres suivis d'un nom ne lit que la forme « nombre % (Prénom Nom) » ou « nombre Md€ (Prénom Nom) » avec le nom complet ; « (Villepin) » ou « (Lisnard) » seuls ne sont pas lus.
