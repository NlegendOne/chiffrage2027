# Ouverture du dépôt public : relevé du 08/12/2026

Écrit à 12 h 55 (horloge du système), sur la branche `ouverture-2026-12-08`, avant le commit unique. Suite de `ouverture_2026-12-07_preparation.md` (§ 10). Aucun résultat ici.

## 1. Ce qui change depuis l'audit du 07/12/2026 à 23 h 09

Seize fichiers écrits à la main ou par un script nouveau (hors `sorties/` et `site/`, générés) : README.md, CLAUDE.md, CONTRIBUTING.md, `chaine.sh`, trois scripts nouveaux (`generation/donnees_ouvertes.py`, `controle/controle_tableaux.py`, `controle/controle_llms.py`), deux générateurs retouchés, trois lignes de la table `corrections`, la date de publication, deux références de contrôle, le journal, le registre. Dans `site/` : les pages courantes régénérées, l'adresse datée `/versions/2026-12-08/` et `/donnees/` (37 fichiers, copies de fichiers du dépôt, plus l'index et le mode d'emploi). Les adresses datées des 05, 06 et 07/12/2026 sont inchangées à l'octet.

## 2. Audit rejoué sur l'arbre final (716 fichiers suivis)

| Point | Résultat |
| --- | --- |
| Copies de sources (empreintes SHA-256 complètes de `travail/sources/archives/empreintes.csv`, 394 copies) | Aucun fichier identique à une copie. |
| Recouvrement de texte avec les sources | Non rejoué contre les copies du dépôt privé (il n'est pas dans cette session). Établi sur la différence avec l'arbre audité le 07/12 : tout texte nouveau est écrit par la production (corrections, registre, journal, scripts, documentation) ou généré depuis des fichiers déjà audités ; aucune source n'a été lue ni citée aujourd'hui. |
| Noms des deux comparateurs servis au contrôle de complétude | Aucune occurrence (textes et noms de fichiers). |
| Autres comparateurs cités dans les documents de travail de l'auteur | Aucune occurrence. |
| Adresses de session, de conversation ou d'artefact de l'assistant (dont les motifs ajoutés ce jour) | Aucune. Quatre fichiers nomment ces motifs pour les interdire ou les décrire : CLAUDE.md (règle des commits), `generation/donnees_ouvertes.py` et `generation/site/construire_site.py` (contrôles), le relevé du 07/12. |
| Secrets (clés, jetons, mots de passe) | Aucun ; le mot n'apparaît que dans le journal et le relevé du 07/12, pour dire qu'il n'y en a pas. |
| Données personnelles | Courriels : `contact@chiffrage2027.fr` et deux adresses techniques sans personne (`noreply`). Aucune adresse postale, aucun téléphone (les suites de dix chiffres trouvées sont des morceaux d'empreintes et d'identifiants d'adresses). |
| Chemins de l'espace de travail (`/home/claude/…`) | Dix-sept fichiers en portent (scripts et notes de contrôle datés, passations, dette de `archiver_copies.py` dite dans CLAUDE.md). Le relevé du 07/12 n'en citait qu'un. Sans risque : un chemin de machine de travail, sans identifiant de compte. Laissés tels quels. |
| Données ouvertes | Chaque fichier de `/donnees/` est la copie d'un fichier du dépôt ; l'index et le mode d'emploi ne portent que noms, descriptions, tailles, empreintes et dates. |

## 3. Non vérifié

Recouvrement de texte rejoué contre les copies (voir plus haut) ; polices non ouvertes ; pages des versions datées non relues ; « résultat non publié » : cherché par construction (rien n'est fabriqué pour les données ouvertes), pas nombre par nombre.

## 4. Coordination avec la refonte de la présentation

Le diff de la branche de refonte (`chaine.sh`, `generation/site/publier.py`, README.md, CLAUDE.md) s'applique sans conflit sur cet arbre (fusion à trois voies essayée, non appliquée). À prévoir à sa fusion : son contrôle des adresses doit connaître `/donnees/`, que l'étape 6 bis retire avant l'étape du site et que l'étape 8 réécrit.

## 5. Quatre sorties intermédiaires sorties du suivi

`sorties/pages_base/` et `sorties/pages_gabarit/` (deux pages chacun) étaient suivis par git alors que `.gitignore` les exclut comme sorties intermédiaires, régénérées à chaque passage de la chaîne. Ils sortent du suivi avant le commit unique : sinon un dépôt neuf, qui respecte `.gitignore`, n'aurait pas le même arbre que `main`. La chaîne les réécrit à l'étape 4 avant de les lire ; rien d'autre ne les lit.
