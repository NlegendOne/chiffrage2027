#!/bin/sh
# Chaîne complète du dossier chiffrage2027.fr : des tables (donnees/) aux sorties (sorties/) et au site (site/).
# Se lance depuis n'importe où ; aucun chemin en dur. Elle s'arrête au premier contrôle en échec (architecture.md, § 3).
# Usage : sh chaine.sh            toute la chaîne, site compris
#         sh chaine.sh --sans-site    tout sauf l'écriture de site/ (relecture avant publication)
set -e
cd "$(dirname "$0")"
S=sorties; J=$S/presidentielle2027_simulateur.json; R=$S/rapport/rapport.md; G=$S/rapport/grand_public.md
mkdir -p $S/controles $S/pages_base $S/pages_gabarit $S/pages $S/captures
echo "== 1. Contrôles des tables (schéma, sources, repères, barèmes)"
python3 controle/registre.py
python3 controle/tables.py
python3 controle/controle_css.py gabarits/css gabarits/site
echo "== 2. Calcul (moteur) puis second calcul, écrit sans voir le premier"
python3 moteur/calculer.py > $S/controles/calcul.txt
python3 controle/second_calcul.py $S/second_calcul.json > $S/controles/second_calcul.txt 2>&1
python3 controle/rapprocher_calculs.py
python3 generation/axe_deficit.py
python3 controle/controle_axe_deficit.py $S/axe_deficit.json $S/grille.json
echo "== 3. Ménages : cas-types, puis trois calculateurs à 1 euro près sur la grille de situations"
python3 simulateur/valid_castypes.py $J
python3 simulateur/valid/officiels.py
python3 simulateur/valid/grille.py > $S/controles/menages_grille.txt || { head -45 $S/controles/menages_grille.txt; exit 1; }; tail -3 $S/controles/menages_grille.txt
echo "== 4. Pages « Le budget » et « Et pour moi ? »"
python3 generation/pages/build_budget.py $J gabarits/pages_config.json $S/pages_base/le-budget.html > /dev/null
python3 generation/pages/build_pour_moi.py $J gabarits/pages_config.json $S/pages_base/et-pour-moi.html > /dev/null
python3 generation/pages/build_pages_v2.py $S/pages_base/le-budget.html $S/pages_base/et-pour-moi.html $S/pages_gabarit > /dev/null
python3 generation/pages/build_pages_v3.py $S/pages_gabarit $S/pages > /dev/null
python3 generation/pages/axe_pages.py $S/axe_deficit.json $S/pages/le-budget.html > /dev/null
python3 generation/pages/statique_budget.py $J $S/pages/le-budget.html
python3 controle/pages/controle_statique.py $J $S/pages/le-budget.html
python3 controle/pages/verif_budget_v3.py $J $S/pages/le-budget.html $S/captures > $S/controles/page_budget.txt || { head -45 $S/controles/page_budget.txt; exit 1; }; tail -2 $S/controles/page_budget.txt
python3 controle/pages/test_pour_moi_v3.py $S/pages/et-pour-moi.html $S/captures $J > $S/controles/page_pour_moi.txt || { head -45 $S/controles/page_pour_moi.txt; exit 1; }; tail -2 $S/controles/page_pour_moi.txt
python3 controle/pages/controle_design.py $S/controles/design.txt > /dev/null || { tail -20 $S/controles/design.txt; exit 1; }; tail -1 $S/controles/design.txt
echo "== 5. Rapport et version grand public"
python3 generation/rapport.py > /dev/null
python3 controle/controle_rapport_v2.py $R $J $G > $S/controles/rapport_v2.txt || { grep -E '^[1-4]\.|ECART' $S/controles/rapport_v2.txt; exit 1; }; grep '^[134]\.' $S/controles/rapport_v2.txt
python3 controle/controle_tableaux.py $R $G
python3 controle/controle_bibliographie.py $R
python3 controle/controle_textes_travail.py $R $G $S/pages
python3 controle/controle_statuts_sources.py $R $G $S/pages $J
python3 controle/controle_phrases.py $R $J $S/grille.json controle/reference/grille_v612.json controle/reference/controle_phrases_admis.json
python3 controle/controle_historique.py $R controle/reference/controle_historique_ref.json
python3 generation/fiche_mesures.py
python3 controle/controle_fiche_mesures.py $S/fiche_mesures.json $S/grille.json $J
echo "== 6. Relevé des changements depuis la dernière version publiée"
python3 controle/releve_changements.py
python3 controle/controle_seuil_resultats.py
echo "== 6 bis. Données ouvertes : contrôles ; avant l'étape du site, /donnees/ est retiré de site/ (l'étape 8 le réécrit)"
python3 generation/donnees_ouvertes.py
[ "$1" = "--sans-site" ] || python3 generation/donnees_ouvertes.py --retirer site
if [ "$1" = "--sans-site" ]; then echo "== site non écrit (--sans-site)"; exit 0; fi
echo "== 7. Site et adresse datée"
# Adresse datée : copie de la version du jour, présentation du générateur. Pages courantes : présentation Nuxt (web/), construite
# sur les mêmes sorties et rejouée contre elles (web/LISEZ-MOI.md) ; dépendances installées une fois : cd web && npm ci.
[ -d web/node_modules ] || { echo "dépendances du site absentes : cd web && npm ci"; exit 1; }
python3 generation/site/publier.py site --datee-seule
python3 generation/site/construire_site.py web/.v1 > /dev/null
(cd web && npm run --silent generate && npm run --silent controle -- ../site)
python3 controle/pages/controle_statique.py $J site/le-budget/index.html
echo "== 8. Données ouvertes (/donnees/) et contrôle de llms.txt"
python3 generation/donnees_ouvertes.py --publier site
python3 controle/controle_llms.py site/llms.txt $R
