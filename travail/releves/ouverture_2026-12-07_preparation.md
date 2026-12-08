# Préparation de l'ouverture : relevé du 07/12/2026 (16 h 31, horloge du système)

Statut : préparation et audit, sur la branche `preparation-ouverture-2026-12-07`. Rien n'est retiré, renommé ni créé : ces opérations sont de niveau 3 et attendent l'accord de Nicolas. Ce relevé ne contient aucun résultat. Les deux comparateurs de programmes qui servent d'outils de détection ne sont pas nommés ici.

## 1. Point de départ

- Deux clones neufs : dépôt principal au commit c469c68 (1 267 fichiers suivis), dépôt privé des sources au commit 5db8503 (409 fichiers).
- `sh chaine.sh --sans-site` rejouée avant toute modification : tous les contrôles passent, aucun fichier suivi ne change.

## 2. Ce que la chaîne lit encore sous `travail/`

Mesuré, pas déduit : chaîne complète (`sh chaine.sh`) rejouée sur une copie avec la trace des fichiers ouverts (`strace`). Sous `travail/`, elle n'ouvre que :

- `travail/polices2/` (polices des captures de contrôle) ;
- `travail/registre_arbitrages.md` (`controle/registre.py`, table `decisions`) ;
- `travail/sources/archives/empreintes.csv` (`controle/tables.py`).

`travail/outils/archiver_copies.py` ne fait pas partie de la chaîne mais sert à chaque mise à jour de données ; il n'importe aucun autre fichier de `travail/outils/`. Ses deux chemins sont écrits en dur (`/home/claude/...`).

Essai de retrait sur une copie jetable : les 627 fichiers de la liste ci-dessous retirés (ancienne chaîne et `travail/work/` en entier), chaîne complète rejouée deux fois : tous les contrôles passent, `sorties/` et `site/` sont identiques à l'octet à ceux de `main` (aucun fichier suivi modifié hors des retraits).

## 3. Ancienne chaîne : ce qui serait retiré (436 fichiers, liste complète en annexe A)

| Dossier | Fichiers | Dans la décision du 07/12/2026 (11 h 41 et 12 h 13) ? |
|---|---|---|
| travail/ (fichiers à la racine : scripts .py de l'ancienne chaîne, construire.sh, trois .json) | 74 | non nommé : à confirmer |
| `travail/design/` | 25 | oui |
| `travail/out/` | 99 | oui |
| `travail/out_maj_2026-11-27/` | 4 | oui |
| `travail/out_maj_2026-11-28/` | 4 | oui |
| `travail/out_maj_2026-11-29/` | 3 | oui |
| `travail/out_maj_2026-11/` | 4 | oui |
| `travail/out_maj_2026-12-05/` | 3 | oui |
| `travail/outils/` | 78 | oui |
| `travail/pages_v2/` | 2 | oui |
| `travail/rapport_maj/` | 16 | oui |
| `travail/rapport_ops/` | 25 | oui |
| `travail/simulateur/` | 8 | non nommé : à confirmer |
| `travail/site_gen/` | 9 | oui |
| `travail/synthese/` | 81 | oui |
| `travail/v5/` | 1 | non nommé : à confirmer |

Restent, de l'ancienne chaîne : `travail/polices2/` (lu par la chaîne) et `travail/outils/archiver_copies.py`.

Non nommés par la décision et proposés au retrait, parce qu'ils sont de l'ancienne chaîne et que rien ne les lit : les 74 fichiers à la racine de `travail/` (hors `methode.md`, `journal_projet.md`, `registre_arbitrages.md`), `travail/simulateur/` (copie d'avant la migration ; le simulateur vivant est `simulateur/`) et `travail/v5/`.

Effet de bord à connaître : `controle/controle_phrases.py` garde des chemins par défaut vers `synthese/` (jamais utilisés, la chaîne passe tous ses arguments) ; les outils de `migration/` lisaient l'ancienne chaîne et ne se rejouent plus sans l'archive privée ; le journal, le registre et les relevés citent des fichiers qui ne seront plus dans le dépôt.

## 4. `travail/work/` fichier par fichier (191 fichiers)

Méthode : chaque fichier est comparé aux 409 copies du dépôt privé (empreinte SHA-256, puis plus long passage commun, par suites de 8 mots, avec le texte extrait de chaque copie) ; recherche des adresses de session et d'artefact, des identifiants de compte, des courriels, des noms des deux comparateurs, des chemins en dur et du vocabulaire de l'ancienne méthode (note sur 100, classement) ; lecture du début de chaque note et de chaque type de fichier. Les 28 images n'ont pas été regardées une par une.

Constats : aucune copie de source, aucun passage commun de 30 mots ou plus avec une copie de source ; un identifiant de compte claude.ai dans un export (`relecture/doc/vue_complete.xml`) ; l'essentiel du dossier est fait de sauvegardes d'états jamais publiés (avant le 16/11/2026), dont l'ancienne méthode de note sur 100 et son classement.

Proposition : 15 fichiers publiés (ceux que le journal, `CLAUDE.md` ou une règle en vigueur citent), 176 laissés dans l'archive privée.

| Fichier | Octets | Décision proposée | Motif | Signaux relevés |
|---|---|---|---|---|
| `work/A_REPRENDRE_avant_10a.md` | 32760 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) |
| `work/A_REPRENDRE_avant_8a.md` | 24119 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) |
| `work/A_REPRENDRE_avant_8b.md` | 28874 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) |
| `work/A_REPRENDRE_v1.md` | 13589 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) |
| `work/A_REPRENDRE_v61_suspendu.md` | 23353 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) |
| `work/METHODE_V61_suspendue.md` | 5055 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) |
| `work/budget_js_entete.js` | 1839 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/budget_js_suite.js` | 14637 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/build_budget_v55.py` | 41063 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | ancienne méthode (note, classement) |
| `work/build_pour_moi_v55.py` | 49348 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | chemin en dur |
| `work/captures_pm/pm-mobile-h-hors.png` | 69803 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm/pm-mobile-h-sim.png` | 623562 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm/pm-mobile-h-syn.png` | 172479 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm/pm-mobile-h-trans.png` | 126617 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm/pm-ordinateur-h-hors.png` | 75206 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm/pm-ordinateur-h-sim.png` | 666796 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm/pm-ordinateur-h-syn.png` | 186299 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm/pm-ordinateur-h-trans.png` | 138286 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm61/pm-mobile-h-hors.png` | 69802 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm61/pm-mobile-h-sim.png` | 653909 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm61/pm-mobile-h-syn.png` | 224290 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm61/pm-mobile-h-trans.png` | 139320 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm61/pm-ordinateur-h-hors.png` | 75232 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm61/pm-ordinateur-h-sim.png` | 699706 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm61/pm-ordinateur-h-syn.png` | 241876 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_pm61/pm-ordinateur-h-trans.png` | 152425 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/mobile-annonce.png` | 447919 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/mobile-haut.png` | 112074 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/mobile-pied.png` | 153977 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/mobile-qualite.png` | 1292484 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/mobile-situation.png` | 124338 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/mobile-vrai.png` | 136724 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/ordinateur-annonce.png` | 415255 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/ordinateur-haut.png` | 203852 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/ordinateur-pied.png` | 157090 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/ordinateur-qualite.png` | 1266993 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/ordinateur-situation.png` | 123075 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/captures_v6/ordinateur-vrai.png` | 5591316 | archive | captures d'écran de versions des pages jamais publiées (avant le 16/11/2026) | binaire, non lu (image) |
| `work/et-pour-moi-v6.html` | 382540 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/et-pour-moi-v61.html` | 399047 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/grille_finale_avant_variantes.json` | 131876 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/journal_modifications_donnees.json` | 19177 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | ancienne méthode (note, classement) |
| `work/kw.py` | 634 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | chemin en dur |
| `work/le-budget-v6.html` | 354661 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/maj_2026-11-18_temps1.md` | 33193 | public | note de veille et choix C1 à C17, citée par CLAUDE.md et le journal | ancienne méthode (note, classement) |
| `work/maj_2026-11-23_arbitrage.md` | 34872 | public | note d'arbitrage (règle des agences, section 7), citée par CLAUDE.md, le journal et la règle A | plus long passage commun avec une copie de source : 25 mots |
| `work/moteur_v60.js` | 15596 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/moteur_v60.py` | 17025 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/newsources.py` | 9210 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/presidentielle2027_simulateur_v55.json` | 342240 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/projet/journal_avant.md` | 50231 | archive | anciennes copies des documents du projet claude.ai (journal, méthode) | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/projet/methode_avant.md` | 20959 | archive | anciennes copies des documents du projet claude.ai (journal, méthode) | ancienne méthode (note, classement) |
| `work/projet/methode_avant_612.md` | 22134 | archive | anciennes copies des documents du projet claude.ai (journal, méthode) | ancienne méthode (note, classement) |
| `work/py_vs_js.py` | 1347 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | chemin en dur |
| `work/rapport_live/rapport_complet_612.md` | 422102 | archive | copies du rapport des 15 et 16/11/2026 (états intermédiaires et version publiée sur les artefacts) | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/rapport_live/rapport_complet_apres.md` | 421397 | archive | copies du rapport des 15 et 16/11/2026 (états intermédiaires et version publiée sur les artefacts) | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/rapport_live/rapport_complet_rev113.md` | 419990 | archive | copies du rapport des 15 et 16/11/2026 (états intermédiaires et version publiée sur les artefacts) | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/reco_2026-11-24_comparateur_ifrap.md` | 23731 | archive | note sur un comparateur de programmes tiers et sur le dépôt d'un autre comparateur : hors de ce qui est public | comparateur nommé |
| `work/refonte/budget_src/index.html` | 440989 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/refonte/doc/budget_main.js` | 43783 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/doc/budget_static.html` | 7047 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/doc/et-pour-moi.css` | 14307 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/doc/le-budget.css` | 22126 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/doc/passation.md` | 69145 | archive | export brut d'un document de travail claude.ai (structure interne, résultats d'avant publication) | adresse d'artefact ; ancienne méthode (note, classement) ; chemin en dur |
| `work/refonte/doc/passation.txt` | 255312 | archive | export brut d'un document de travail claude.ai (structure interne, résultats d'avant publication) | adresse d'artefact ; ancienne méthode (note, classement) ; chemin en dur |
| `work/refonte/doc/passation_complet.md` | 130659 | archive | export brut d'un document de travail claude.ai (structure interne, résultats d'avant publication) | adresse d'artefact ; ancienne méthode (note, classement) ; chemin en dur |
| `work/refonte/doc/pourmoi_main.js` | 43501 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/doc/pourmoi_static.html` | 4774 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/doc/principal.md` | 59595 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/refonte/jeu_v69.json` | 443976 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | plus long passage commun avec une copie de source : 29 mots |
| `work/refonte/pourmoi_src/index.html` | 450194 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/refonte/rapport/rapport_complet.md` | 419274 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/refonte/rapport/rapport_complet_avant_v69.md` | 415795 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/refonte/scripts/blocs.py` | 444 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/scripts/champs.py` | 1632 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/scripts/ctx.py` | 326 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/scripts/decode_export.py` | 432 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/scripts/diff_jeu.py` | 1567 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/scripts/extraire.py` | 662 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/refonte/scripts/nombres_rapport.py` | 2293 | archive | refonte éditoriale des 15 et 16/11/2026 : copies de travail du rapport, des pages et du jeu d'alors | aucun |
| `work/relecture/build_pour_moi_avant_v69.py` | 52967 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | chemin en dur |
| `work/relecture/construire_avant_v69.sh` | 906 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | chemin en dur |
| `work/relecture/doc/blocs.tsv` | 94178 | archive | export brut d'un document de travail claude.ai (structure interne, résultats d'avant publication) | ancienne méthode (note, classement) |
| `work/relecture/doc/paragraphes.tsv` | 260410 | archive | export brut d'un document de travail claude.ai (structure interne, résultats d'avant publication) | ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 22 mots |
| `work/relecture/doc/vue_complete.xml` | 252920 | archive, à retirer avant toute publication | export d'un document claude.ai : identifiant de compte de l'auteur, adresses d'artefacts, résultats d'avant le 16/11/2026 | identifiant de compte ; adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 23 mots |
| `work/relecture/doc/vue_depuis225.xml` | 204366 | archive | export brut d'un document de travail claude.ai (structure interne, résultats d'avant publication) | plus long passage commun avec une copie de source : 25 mots |
| `work/relecture/doc/vue_p2.xml` | 253941 | archive | export brut d'un document de travail claude.ai (structure interne, résultats d'avant publication) | plus long passage commun avec une copie de source : 25 mots |
| `work/relecture/doc/vue_p3.xml` | 180643 | archive | export brut d'un document de travail claude.ai (structure interne, résultats d'avant publication) | ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/relecture/et-pour-moi_avant_R5.html` | 396263 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/relecture/fiches_avant_R5/attal.json` | 13497 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/fiches_avant_R5/glucksmann.json` | 12563 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/fiches_avant_R5/le-pen.json` | 23539 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/fiches_avant_R5/lisnard.json` | 20087 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/fiches_avant_R5/melenchon.json` | 38684 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/fiches_avant_R5/philippe.json` | 14646 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/fiches_avant_R5/retailleau.json` | 39583 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/fiches_avant_R5/roussel.json` | 10854 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) |
| `work/relecture/fiches_avant_R5/ruffin.json` | 33915 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) |
| `work/relecture/fiches_avant_R5/tondelier.json` | 8584 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/fiches_avant_R5/zemmour.json` | 37766 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/fiches_r5.py` | 16615 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | chemin en dur |
| `work/relecture/grille_finale_avant_R10.json` | 183391 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/grille_finale_avant_R5.json` | 132141 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/grille_finale_avant_R6.json` | 139163 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/grille_finale_avant_R7.json` | 175149 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/grille_finale_avant_v68.json` | 185027 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/grille_finale_avant_v68.py` | 10840 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | chemin en dur |
| `work/relecture/grille_finale_avant_v69.json` | 190621 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/grille_finale_avant_v69.py` | 11095 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | chemin en dur |
| `work/relecture/jeu_v68.json` | 458276 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/relecture/jeu_v69_avant_reperes.json` | 443976 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | plus long passage commun avec une copie de source : 29 mots |
| `work/relecture/journal_avant_v63.md` | 15002 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/relecture/journal_avant_v64.md` | 17837 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/relecture/journal_avant_v65.md` | 19855 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/relecture/journal_avant_v66.md` | 20917 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/relecture/journal_avant_v67.md` | 21999 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/relecture/journal_avant_v68.md` | 24838 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/relecture/journal_avant_v69.md` | 27433 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/relecture/journal_avant_v7.md` | 23714 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) |
| `work/relecture/le-budget_avant_R5.html` | 366133 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact ; ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/relecture/lisnard_fiche_avant_R10.json` | 20609 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/melenchon_fiche_avant_R7.json` | 39645 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/methode_avant_v65.md` | 9062 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) |
| `work/relecture/methode_avant_v67.md` | 11042 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) |
| `work/relecture/methode_avant_v68.md` | 15222 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) |
| `work/relecture/methode_avant_v69.md` | 16275 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) |
| `work/relecture/rapport_v7_avant_v68/call1.json` | 9003 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) |
| `work/relecture/rapport_v7_avant_v68/call2.json` | 13516 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/call3.json` | 12113 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/call4.json` | 7161 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/call5.json` | 27884 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/call_gp.json` | 6309 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/grand_public.md` | 5872 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/limites_methode.md` | 2732 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/notes.md` | 1601 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) |
| `work/relecture/rapport_v7_avant_v68/resume_familles.md` | 1053 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/resume_grille.md` | 935 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/resume_menages.md` | 826 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/resume_methode.md` | 351 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/resume_surveiller.md` | 441 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/resume_tete.md` | 213 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/resume_transp.md` | 504 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/resume_vrai.md` | 511 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/s4_facture.md` | 1287 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/s4_table.md` | 7160 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/rapport_v7_avant_v68/s5.md` | 10213 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/registre.md` | 25735 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | adresse d'artefact |
| `work/relecture/retailleau_fiche_avant_R10.json` | 40196 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/retailleau_inventaire_avant_R10.json` | 7326 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | plus long passage commun avec une copie de source : 24 mots |
| `work/relecture/simulateur_avant_R5.json` | 397461 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/relecture/tondelier_r6_premier_calcul.py` | 16877 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | aucun |
| `work/relecture/v6_jeu_avant_v67.py` | 78166 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) ; chemin en dur |
| `work/relecture/v6_jeu_avant_v68.py` | 81555 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) ; chemin en dur |
| `work/relecture/v6_jeu_avant_v69.py` | 86256 | archive | sauvegardes « avant » de la relecture du 15/11/2026 : grilles, fiches, journaux et méthodes d'états jamais publiés | ancienne méthode (note, classement) ; chemin en dur |
| `work/reperes/a/lignes.json` | 53255 | public | relevés à l'aveugle des valeurs de repère du 16/11/2026 (règle citée par le journal) | aucun |
| `work/reperes/a/regle.md` | 1927 | public | relevés à l'aveugle des valeurs de repère du 16/11/2026 (règle citée par le journal) | aucun |
| `work/reperes/a/releve.json` | 13019 | public | relevés à l'aveugle des valeurs de repère du 16/11/2026 (règle citée par le journal) | aucun |
| `work/reperes/b/lignes.json` | 53255 | public | relevés à l'aveugle des valeurs de repère du 16/11/2026 (règle citée par le journal) | aucun |
| `work/reperes/b/regle.md` | 1927 | public | relevés à l'aveugle des valeurs de repère du 16/11/2026 (règle citée par le journal) | aucun |
| `work/reperes/b/releve.json` | 20042 | public | relevés à l'aveugle des valeurs de repère du 16/11/2026 (règle citée par le journal) | aucun |
| `work/reperes/nov2026/cles_attendues.json` | 3378 | public | relevés à l'aveugle des repères de novembre et leur rapprochement, cités par le journal | aucun |
| `work/reperes/nov2026/entree.json` | 23423 | public | relevés à l'aveugle des repères de novembre et leur rapprochement, cités par le journal | plus long passage commun avec une copie de source : 20 mots |
| `work/reperes/nov2026/rapprochement.md` | 1522 | public | relevés à l'aveugle des repères de novembre et leur rapprochement, cités par le journal | aucun |
| `work/reperes/nov2026/releve_1.json` | 7799 | public | relevés à l'aveugle des repères de novembre et leur rapprochement, cités par le journal | aucun |
| `work/reperes/nov2026/releve_2.json` | 13633 | public | relevés à l'aveugle des repères de novembre et leur rapprochement, cités par le journal | aucun |
| `work/reperes/regle.md` | 1927 | public | règle du relevé des valeurs de repère, citée par le journal | aucun |
| `work/roussel_build_v6.py.bak` | 10560 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) |
| `work/roussel_build_v61_suspendu.py` | 10885 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) |
| `work/rows.json` | 27371 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/rows_v4.json` | 8955 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/rows_v41.json` | 5482 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/scratch_a_reprendre.md` | 3919 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) |
| `work/simulateur_v55/baremes_2026.md` | 15508 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/simulateur_v55/calc2/calc2.py` | 21385 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | chemin en dur |
| `work/simulateur_v55/moteur.js` | 15620 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/simulateur_v55/moteur.py` | 17051 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | aucun |
| `work/simulateur_v55/valid/coherence.py` | 5547 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | chemin en dur |
| `work/simulateur_v55/valid/grille.py` | 4503 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | chemin en dur |
| `work/simulateur_v55/valid/officiels.py` | 4401 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | chemin en dur |
| `work/simulateur_v55/valid_castypes.py` | 6142 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | chemin en dur |
| `work/spec_castypes_v61.md` | 4432 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | aucun |
| `work/suggestions_2026-11-24_jdd_selectra.md` | 8999 | archive (ou public après retrait d'une phrase) | cite un comparateur de programmes par son nom (une phrase) ; s'appuie sur deux pages non archivées au dépôt privé | comparateur nommé |
| `work/suggestions_2026-11-26_liens.md` | 8658 | public | contrôle des liens de la bibliographie, cité par le journal | aucun |
| `work/test_pour_moi_v55.py` | 10006 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | chemin en dur |
| `work/v61_castypes_block.py` | 15025 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | aucun |
| `work/v61_resumes_block.py` | 11759 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | aucun |
| `work/v61_test.json` | 396657 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/v6_test.json` | 386641 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | ancienne méthode (note, classement) ; plus long passage commun avec une copie de source : 29 mots |
| `work/verif_budget_v55.py` | 8328 | archive | ancienne chaîne : scripts, jeux et pages des versions 5.5 à 6.1, jamais publiés tels quels | ancienne méthode (note, classement) |
| `work/villepin_build_v6.py.bak` | 15411 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | aucun |
| `work/villepin_build_v61_suspendu.py` | 16033 | archive | notes et scripts de l'ancienne méthode (note sur 100, classement), abandonnée le 15/11/2026 : résultats jamais publiés | aucun |

## 5. Audit de l'arbre final (640 fichiers sans `travail/work/`, 655 avec les 15 fichiers proposés)

| Contrôle | Méthode | Constat |
|---|---|---|
| Copies de sources | Empreinte de chaque fichier comparée aux 394 empreintes connues (fichiers du dépôt privé et `empreintes.csv`) | Aucune copie identique |
| Extraits de sources | Plus long passage commun avec le texte des copies (PDF, HTML, texte, classeurs) | Aucun passage de 60 mots ou plus. Un fichier recopie beaucoup de courts passages d'un programme : `travail/controle/r35/second_releve_brochure_attal.md` (un quart de son texte, passages de 59 mots au plus) |
| Secrets et jetons | Motifs de jetons (GitHub, Anthropic, AWS, Cloudflare, clés privées), mots « mot de passe », « api key » | Rien. `wrangler.jsonc` ne porte que le nom du projet et le dossier `site/` |
| Adresses de session | `claude.ai/code`, `session_…`, `Claude-Session` | Aucune dans les fichiers. Les messages de commit en portent : ils disparaissent avec le commit unique, dont le message ne doit pas en porter |
| Adresses d'artefacts claude.ai | `claude.ai/artifact` | Présentes dans l'en-tête des gabarits du rapport et des pages, `gabarits/pages_config.json`, `generation/site/construire_site.py` (qui les remplace sur le site) et le journal : pages publiques archivées, dette déjà connue |
| Données personnelles | Courriels, téléphones, adresses postales, noms de proches et de contacts, identifiants de compte, chemins `/Users/` | Courriels : `contact@chiffrage2027.fr`, `noreply@github.com`, `noreply@anthropic.com`. Nom de l'auteur et sa présentation publiée (« Qui a fait ce travail »). Rien d'autre |
| Comparateurs nommés | Les deux noms, avec et sans accent, dans le texte et dans les noms de fichiers | **Échec** : 73 lignes dans 20 fichiers, et 10 noms de fichiers (détail au § 6) |
| Résultats non publiés | Vocabulaire de l'ancienne méthode ; lecture des fichiers de `travail/sources/` | `travail/sources/METHODE_V6.md`, `A_REPRENDRE.md`, `PLAN_MISE_A_JOUR.md` et des champs des fiches de lecture décrivent la note sur 100 et le classement abandonnés le 15/11/2026, avec des valeurs d'alors. À décider (§ 7) |
| Licences | Présence et empreinte | `LICENSE` (MIT), `LICENSE-CC-BY-4.0.txt` (empreinte attendue d557539d…, conforme), fichiers OFL à côté de chaque jeu de polices (`site/polices/`, les trois versions datées, `gabarits/site/polices/`, `travail/polices2/`) |
| Binaires | Liste par dossier | Seulement des polices (140 .ttf, 15 .woff2). Non lues au-delà de leur type |
| `llms.txt` | Lecture de `generation/site/construire_site.py` et des contrôles | Ni le contrôle 7, ni le contrôle des tirets, ni le contrôle des phrases ne lisent `llms.txt` (ils ne lisent que les pages .html et les .md). Il ne porte aujourd'hui que des pages et des dates |

## 6. Les deux comparateurs sont nommés dans des fichiers à publier

Règle : outils de détection seulement, jamais cités comme source, rien dans ce qui est public, notes de travail comprises. Le site et `sorties/` ne les nomment pas. Les fichiers suivants les nomment (lignes) :

- `donnees/decisions.csv` : 4
- `travail/journal_projet.md` : 22
- `travail/methode.md` : 1
- `travail/registre_arbitrages.md` : 12
- `travail/releves/annonces_modifiees.md` : 1
- `travail/releves/releve_2026-11-27.md` : 2
- `travail/releves/releve_2026-12-05.md` : 6
- `travail/releves/releve_2026-12-07_benchmark.md` : 1
- les dix relevés `travail/releves/releve_2026-12-07_<nom du comparateur>_p1.md` à `_p10.md` : 1 chacun
- `travail/sources/archives/2026-12-06/INDEX.md` : 13
- `travail/veille/2026-12-05.md` : 1

Dix relevés du 07/12/2026 portent en plus le nom de l'un d'eux dans leur nom de fichier, et le journal cite des noms de branches qui le contiennent. `donnees/decisions.csv` est une recopie du registre : cette table ferait partie des données ouvertes.

Options, sans rien appliquer : (a) dans la copie publique, remplacer les deux noms par « un comparateur de programmes tiers », renommer les dix relevés, régénérer `decisions`, et le dire dans une entrée datée du journal ; l'archive privée garde les textes d'origine ; (b) laisser hors du dépôt public les fichiers concernés, ce qui revient sur la publication du journal et du registre ; (c) accepter les noms dans les notes de travail, ce qui change la règle. Recommandation de la production : (a).

## 7. Autres points à décider ou à savoir

1. Anciens résultats dans `travail/sources/` (note sur 100, classement) : les publier comme historique, ou les laisser dans l'archive privée avec les 22 scripts `.py` de ce dossier, qui sont de l'ancienne chaîne.
2. `travail/sources/archives/2026-11-24/ifrap/` : deux scripts qui extraient la page d'un comparateur tiers. À laisser dans l'archive privée.
3. `travail/controle/r35/second_releve_brochure_attal.md` : le publier tel quel (citations courtes à l'appui d'un contrôle), ou le laisser dans l'archive privée.
4. Auteur et message du commit unique : nom et adresse de l'auteur (`contact@chiffrage2027.fr`), message sans adresse de session.
5. Adresses d'artefacts claude.ai : les laisser (pages publiques archivées) ou les retirer des gabarits avant l'ouverture, ce qui est un changement de texte à tracer.
6. `travail/outils/archiver_copies.py` : chemins en dur à remplacer par des chemins relatifs (dette).
7. `CLAUDE.md`, le journal et le registre renvoient à des documents du projet claude.ai (`claude/…`) qui ne sont pas publics : le dire dans le README.

## 8. Non vérifié

- Une copie reformulée ou traduite d'une source échappe à la comparaison par suites de mots ; une source lue sans copie au dépôt privé ne peut pas être comparée.
- Images de `travail/work/` et polices : non ouvertes.
- « Résultat non publié » est cherché par vocabulaire et par lecture des notes, pas en comparant chaque nombre du dépôt aux nombres du site.
- Les pages des versions datées (`site/versions/`) sont celles déjà en ligne : elles passent les recherches ci-dessus, elles n'ont pas été relues.

## 9. Suite : décisions de Nicolas (16 h 46) et application (16 h 52, horloge du système)

Décisions au registre (07/12/2026, 16 h 46). Appliqué sur la branche : retrait de l'ancienne chaîne (436 fichiers), de 176 fichiers de `travail/work/`, des anciens résultats et des scripts de `travail/sources/` (25 fichiers) et du second relevé de la brochure d'Attal ; noms des comparateurs remplacés et onze relevés renommés ; adresses d'artefacts remplacées par celles du site dans les gabarits ; textes de `CLAUDE.md`, du README et de LISEZ-MOI ; contrôle de `llms.txt`.

Audit refait sur l'arbre obtenu (630 fichiers) : aucune copie de source, aucun nom de comparateur dans les textes ni dans les noms de fichiers, aucune adresse de session ni d'artefact (hors les contrôles qui les cherchent), aucun identifiant de compte ; chaîne complète rejouée deux fois, `site/` identique à l'octet.

## Annexe A. Fichiers de l'ancienne chaîne proposés au retrait

```
travail/affichage_v612.py
travail/build_budget.py
travail/build_json.bak.py
travail/build_json.py
travail/build_pages_v2.py
travail/build_pages_v3.py
travail/build_pour_moi.py
travail/castypes.py
travail/castypes_v4.py
travail/classement.py
travail/classement_donnees.py
travail/construire.sh
travail/controle_historique.py
travail/controle_historique_ref.json
travail/controle_phrases.py
travail/controle_phrases_admis.json
travail/controle_rapport_v2.py
travail/controle_statuts_sources.py
travail/controle_textes_travail.py
travail/corrections_v69.py
travail/design/apercu/apercu.html
travail/design/apercu/apercu.png
travail/design/apercu/contrastes.json
travail/design/apercu/hauteurs.json
travail/design/captures.py
travail/design/captures_et-pour-moi.png
travail/design/captures_le-budget.png
travail/design/controle_design.py
travail/design/controle_design.txt
travail/design/css/commun.css
travail/design/css/et-pour-moi.css
travail/design/css/le-budget.css
travail/design/css/tokens.css
travail/design/daltonisme/recherche_palette.py
travail/design/daltonisme/resultat.txt
travail/design/daltonisme/test_palette.py
travail/design/export_visuels.py
travail/design/gen_maquettes.py
travail/design/maquettes/project/Main.dc.html
travail/design/maquettes/project/Planche-clair.dc.html
travail/design/maquettes/project/Planche-sombre.dc.html
travail/design/maquettes/project/Registre-sombre.dc.html
travail/design/maquettes/project/Signal-clair.dc.html
travail/design/maquettes/project/Signal-sombre.dc.html
travail/design/maquettes/project/canvas.json
travail/factcheck_sources.py
travail/factcheck_v3.py
travail/maj_jeu_r100.py
travail/maj_jeu_r101.py
travail/maj_jeu_r32.py
travail/maj_jeu_r33.py
travail/maj_jeu_r34.py
travail/maj_jeu_r35.py
travail/maj_jeu_r44.py
travail/maj_jeu_r54.py
travail/maj_jeu_r57.py
travail/maj_jeu_r60.py
travail/maj_jeu_r61.py
travail/maj_jeu_r62.py
travail/maj_jeu_r63.py
travail/maj_jeu_r64.py
travail/maj_jeu_r65.py
travail/maj_jeu_r67.py
travail/maj_jeu_r69.py
travail/maj_jeu_r70.py
travail/maj_jeu_r74.py
travail/maj_jeu_r75.py
travail/maj_jeu_r76.py
travail/maj_jeu_r78.py
travail/maj_jeu_r80.py
travail/maj_jeu_r82.py
travail/maj_jeu_r85.py
travail/maj_jeu_r86.py
travail/maj_jeu_r88.py
travail/maj_jeu_r89.py
travail/maj_jeu_r90.py
travail/maj_jeu_r91.py
travail/maj_jeu_r93.py
travail/maj_jeu_r95.py
travail/maj_jeu_r97.py
travail/maj_jeu_r98.py
travail/maj_jeu_r99.py
travail/out/build_budget.py
travail/out/build_json.py
travail/out/build_pour_moi.py
travail/out/captures_reelles/et-pour-moi-1280-clair.png
travail/out/captures_reelles/et-pour-moi-1280-sombre.png
travail/out/captures_reelles/et-pour-moi-390-clair.png
travail/out/captures_reelles/et-pour-moi-390-sombre.png
travail/out/captures_reelles/le-budget-1280-clair.png
travail/out/captures_reelles/le-budget-1280-sombre.png
travail/out/captures_reelles/le-budget-390-clair.png
travail/out/captures_reelles/le-budget-390-sombre.png
travail/out/captures_v2/v2-budget-mobile-haut.png
travail/out/captures_v2/v2-budget-ordinateur-haut.png
travail/out/captures_v2/v2-pm-mobile-haut.png
travail/out/captures_v2/v2-pm-mobile-situation.png
travail/out/captures_v2/v2-pm-ordinateur-haut.png
travail/out/captures_v2/v2-pm-ordinateur-situation.png
travail/out/captures_v3/v2-budget-mobile-haut.png
travail/out/captures_v3/v2-budget-ordinateur-haut.png
travail/out/captures_v3/v2-pm-mobile-haut.png
travail/out/captures_v3/v2-pm-mobile-situation.png
travail/out/captures_v3/v2-pm-ordinateur-haut.png
travail/out/captures_v3/v2-pm-ordinateur-situation.png
travail/out/castypes.py
travail/out/castypes_resultats.json
travail/out/castypes_v4.py
travail/out/classement.py
travail/out/classement_donnees.py
travail/out/classement_resultats.json
travail/out/construire.sh
travail/out/controle_design.txt
travail/out/factcheck_lignes_a.py
travail/out/factcheck_v3.py
travail/out/journal.md
travail/out/methode.md
travail/out/pages/et-pour-moi.html
travail/out/pages/le-budget.html
travail/out/pages_v2/et-pour-moi.html
travail/out/pages_v2/le-budget.html
travail/out/pages_v3/et-pour-moi.html
travail/out/pages_v3/le-budget.html
travail/out/presidentielle2027_simulateur.json
travail/out/rapport_v2/rapport_complet_2026-11-16.md
travail/out/relecture_captures/et-pour-moi-1280-sombre-01.png
travail/out/relecture_captures/et-pour-moi-1280-sombre-02.png
travail/out/relecture_captures/et-pour-moi-1280-sombre-03.png
travail/out/relecture_captures/et-pour-moi-390-clair-01.png
travail/out/relecture_captures/et-pour-moi-390-clair-02.png
travail/out/relecture_captures/et-pour-moi-390-clair-03.png
travail/out/relecture_captures/et-pour-moi-390-clair-04.png
travail/out/relecture_captures/le-budget-1280-clair-01.png
travail/out/relecture_captures/le-budget-1280-clair-02.png
travail/out/relecture_captures/le-budget-1280-clair-03.png
travail/out/relecture_captures/le-budget-1280-clair-04.png
travail/out/relecture_captures/le-budget-1280-clair-05.png
travail/out/relecture_captures/le-budget-1280-clair-06.png
travail/out/relecture_captures/le-budget-1280-clair-07.png
travail/out/relecture_captures/le-budget-1280-clair-08.png
travail/out/relecture_captures/le-budget-390-clair-01.png
travail/out/relecture_captures/le-budget-390-clair-02.png
travail/out/relecture_captures/le-budget-390-clair-03.png
travail/out/relecture_captures/le-budget-390-clair-04.png
travail/out/relecture_captures/le-budget-390-clair-05.png
travail/out/relecture_captures/le-budget-390-clair-06.png
travail/out/relecture_captures/le-budget-390-clair-07.png
travail/out/relecture_captures/le-budget-390-clair-08.png
travail/out/relecture_captures/le-budget-390-clair-09.png
travail/out/relecture_captures/le-budget-390-clair-10.png
travail/out/relecture_captures/le-budget-390-sombre-01.png
travail/out/relecture_captures/le-budget-390-sombre-02.png
travail/out/relecture_v42.py
travail/out/restructure_v5.py
travail/out/simulateur/baremes_2026.md
travail/out/simulateur/calc2.py
travail/out/simulateur/calc2/calc2.py
travail/out/simulateur/coherence.py
travail/out/simulateur/grille.py
travail/out/simulateur/moteur.js
travail/out/simulateur/moteur.py
travail/out/simulateur/officiels.py
travail/out/simulateur/valid/coherence.py
travail/out/simulateur/valid/grille.py
travail/out/simulateur/valid/officiels.py
travail/out/simulateur/valid_castypes.py
travail/out/spec_castypes_v61.md
travail/out/style_commun.py
travail/out/test_pour_moi.py
travail/out/v6_jeu.py
travail/out/variantes_classement.py
travail/out/variantes_v6.py
travail/out/verif_budget.py
travail/out/visuels_reels/et-pour-moi_profil-type_clair.png
travail/out/visuels_reels/et-pour-moi_profil-type_sombre.png
travail/out/visuels_reels/le-budget_ce-qui-tient_clair.png
travail/out/visuels_reels/le-budget_ce-qui-tient_sombre.png
travail/out/visuels_reels/le-budget_d-ou-l-on-part_clair.png
travail/out/visuels_reels/le-budget_d-ou-l-on-part_sombre.png
travail/out/visuels_reels/le-budget_grille_clair.png
travail/out/visuels_reels/le-budget_grille_sombre.png
travail/out_maj_2026-11-27/LISEZ-MOI.md
travail/out_maj_2026-11-27/pages_v3/et-pour-moi.html
travail/out_maj_2026-11-27/pages_v3/le-budget.html
travail/out_maj_2026-11-27/presidentielle2027_simulateur.json
travail/out_maj_2026-11-28/LISEZ-MOI.md
travail/out_maj_2026-11-28/pages_v3/et-pour-moi.html
travail/out_maj_2026-11-28/pages_v3/le-budget.html
travail/out_maj_2026-11-28/presidentielle2027_simulateur.json
travail/out_maj_2026-11-29/pages_v3/et-pour-moi.html
travail/out_maj_2026-11-29/pages_v3/le-budget.html
travail/out_maj_2026-11-29/presidentielle2027_simulateur.json
travail/out_maj_2026-11/LISEZ-MOI.md
travail/out_maj_2026-11/pages_v3/et-pour-moi.html
travail/out_maj_2026-11/pages_v3/le-budget.html
travail/out_maj_2026-11/presidentielle2027_simulateur.json
travail/out_maj_2026-12-05/pages_v3/et-pour-moi.html
travail/out_maj_2026-12-05/pages_v3/le-budget.html
travail/out_maj_2026-12-05/presidentielle2027_simulateur.json
travail/outils/compare_grilles.py
travail/outils/compare_jeux.py
travail/outils/deux_soldes_sans_marqueurs.py
travail/outils/diff_jeux_complet.py
travail/outils/lot_2026-11-28_r30_grand_public.py
travail/outils/lot_2026-11-28_r30_rapport.py
travail/outils/lot_2026-11-28_r31_grand_public.py
travail/outils/lot_2026-11-28_r31_rapport.py
travail/outils/lot_2026-11-28_rapport.py
travail/outils/lot_2026-11-28_rejouer.sh
travail/outils/lot_2026-11-29_r32_rapport.py
travail/outils/lot_2026-11-29_rejouer.sh
travail/outils/lot_2026-12-05_r100_rapport.py
travail/outils/lot_2026-12-05_r101_rapport.py
travail/outils/lot_2026-12-05_r102_rapport.py
travail/outils/lot_2026-12-05_r33_rapport.py
travail/outils/lot_2026-12-05_r34_rapport.py
travail/outils/lot_2026-12-05_r35_rapport.py
travail/outils/lot_2026-12-05_r37_rapport.py
travail/outils/lot_2026-12-05_r39_rapport.py
travail/outils/lot_2026-12-05_r40_rapport.py
travail/outils/lot_2026-12-05_r41_rapport.py
travail/outils/lot_2026-12-05_r42_rapport.py
travail/outils/lot_2026-12-05_r43_rapport.py
travail/outils/lot_2026-12-05_r44_rapport.py
travail/outils/lot_2026-12-05_r45_rapport.py
travail/outils/lot_2026-12-05_r46_rapport.py
travail/outils/lot_2026-12-05_r47_rapport.py
travail/outils/lot_2026-12-05_r48_rapport.py
travail/outils/lot_2026-12-05_r49_rapport.py
travail/outils/lot_2026-12-05_r50_rapport.py
travail/outils/lot_2026-12-05_r51_rapport.py
travail/outils/lot_2026-12-05_r52_rapport.py
travail/outils/lot_2026-12-05_r53_rapport.py
travail/outils/lot_2026-12-05_r54_rapport.py
travail/outils/lot_2026-12-05_r55_rapport.py
travail/outils/lot_2026-12-05_r56_rapport.py
travail/outils/lot_2026-12-05_r57_rapport.py
travail/outils/lot_2026-12-05_r58_rapport.py
travail/outils/lot_2026-12-05_r59_rapport.py
travail/outils/lot_2026-12-05_r60_rapport.py
travail/outils/lot_2026-12-05_r61_rapport.py
travail/outils/lot_2026-12-05_r62_rapport.py
travail/outils/lot_2026-12-05_r63_rapport.py
travail/outils/lot_2026-12-05_r64_rapport.py
travail/outils/lot_2026-12-05_r65_rapport.py
travail/outils/lot_2026-12-05_r66_rapport.py
travail/outils/lot_2026-12-05_r67_rapport.py
travail/outils/lot_2026-12-05_r68_rapport.py
travail/outils/lot_2026-12-05_r69_rapport.py
travail/outils/lot_2026-12-05_r70_rapport.py
travail/outils/lot_2026-12-05_r71_rapport.py
travail/outils/lot_2026-12-05_r74_rapport.py
travail/outils/lot_2026-12-05_r75_rapport.py
travail/outils/lot_2026-12-05_r76_rapport.py
travail/outils/lot_2026-12-05_r77_rapport.py
travail/outils/lot_2026-12-05_r78_rapport.py
travail/outils/lot_2026-12-05_r79_rapport.py
travail/outils/lot_2026-12-05_r80_rapport.py
travail/outils/lot_2026-12-05_r81_rapport.py
travail/outils/lot_2026-12-05_r82_rapport.py
travail/outils/lot_2026-12-05_r83_rapport.py
travail/outils/lot_2026-12-05_r85_rapport.py
travail/outils/lot_2026-12-05_r86_rapport.py
travail/outils/lot_2026-12-05_r88_rapport.py
travail/outils/lot_2026-12-05_r89_rapport.py
travail/outils/lot_2026-12-05_r90_rapport.py
travail/outils/lot_2026-12-05_r91_rapport.py
travail/outils/lot_2026-12-05_r92_rapport.py
travail/outils/lot_2026-12-05_r93_rapport.py
travail/outils/lot_2026-12-05_r94_rapport.py
travail/outils/lot_2026-12-05_r95_rapport.py
travail/outils/lot_2026-12-05_r96_rapport.py
travail/outils/lot_2026-12-05_r97_rapport.py
travail/outils/lot_2026-12-05_r98_rapport.py
travail/outils/lot_2026-12-05_r99_rapport.py
travail/outils/lot_2026-12-05_rejouer.sh
travail/outils/r27_rapport_textes.py
travail/outils_correction_textes.py
travail/pages_config.json
travail/pages_v2/gabarits/et-pour-moi.html
travail/pages_v2/gabarits/le-budget.html
travail/rapport_maj/PLAN.md
travail/rapport_maj/ecarts_au_2026-11-23.txt
travail/rapport_maj/grand_public_2026-11-26.md
travail/rapport_maj/grand_public_2026-11-27.md
travail/rapport_maj/grand_public_2026-11-28.md
travail/rapport_maj/grand_public_2026-11-29.md
travail/rapport_maj/grand_public_2026-12-05.md
travail/rapport_maj/maj_annexe_a.py
travail/rapport_maj/maj_deux_soldes.py
travail/rapport_maj/maj_resultats.py
travail/rapport_maj/rapport_2026-11-23.md
travail/rapport_maj/rapport_2026-11-26.md
travail/rapport_maj/rapport_2026-11-27.md
travail/rapport_maj/rapport_2026-11-28.md
travail/rapport_maj/rapport_2026-11-29.md
travail/rapport_maj/rapport_2026-12-05.md
travail/rapport_ops/call1.json
travail/rapport_ops/call2.json
travail/rapport_ops/call3.json
travail/rapport_ops/v7/call1.json
travail/rapport_ops/v7/call2.json
travail/rapport_ops/v7/call3.json
travail/rapport_ops/v7/call4.json
travail/rapport_ops/v7/call5.json
travail/rapport_ops/v7/call_gp.json
travail/rapport_ops/v7/grand_public.md
travail/rapport_ops/v7/limites_methode.md
travail/rapport_ops/v7/notes.md
travail/rapport_ops/v7/resume_familles.md
travail/rapport_ops/v7/resume_grille.md
travail/rapport_ops/v7/resume_menages.md
travail/rapport_ops/v7/resume_methode.md
travail/rapport_ops/v7/resume_surveiller.md
travail/rapport_ops/v7/resume_tete.md
travail/rapport_ops/v7/resume_transp.md
travail/rapport_ops/v7/resume_vrai.md
travail/rapport_ops/v7/s4_facture.md
travail/rapport_ops/v7/s4_table.md
travail/rapport_ops/v7/s5.md
travail/rapport_ops/v7_contenu.py
travail/rapport_ops/v7_ops.py
travail/relecture_v42.py
travail/reperes_numeriques.py
travail/restructure_v5.py
travail/simulateur/baremes_2026.md
travail/simulateur/calc2/calc2.py
travail/simulateur/moteur.js
travail/simulateur/moteur.py
travail/simulateur/valid/coherence.py
travail/simulateur/valid/grille.py
travail/simulateur/valid/officiels.py
travail/simulateur/valid_castypes.py
travail/site_gen/LISEZ-MOI.md
travail/site_gen/construire_site.py
travail/site_gen/mentions_legales.html
travail/site_gen/polices/OFL-Archivo.txt
travail/site_gen/polices/OFL-Libre-Franklin.txt
travail/site_gen/polices/archivo.woff2
travail/site_gen/polices/libre-franklin-italique.woff2
travail/site_gen/polices/libre-franklin.woff2
travail/site_gen/site.css
travail/style_commun.py
travail/synthese/agences_r16.py
travail/synthese/annonce_r23.py
travail/synthese/arbitrage_r25.py
travail/synthese/arbitrages_r18.py
travail/synthese/arbitrages_r31.py
travail/synthese/arbitrages_r33.py
travail/synthese/attal_r35.py
travail/synthese/audit_r15.py
travail/synthese/calcul_r30_csg_glucksmann.py
travail/synthese/calcul_r35_csg_attal.py
travail/synthese/corrections_r22.py
travail/synthese/csg_plafonnee.py
travail/synthese/decisions_r10.py
travail/synthese/decisions_r11.py
travail/synthese/decisions_r12.py
travail/synthese/exactitude_r101.py
travail/synthese/exactitude_r34.py
travail/synthese/exactitude_r37.py
travail/synthese/exactitude_r40.py
travail/synthese/exactitude_r41.py
travail/synthese/exactitude_r42.py
travail/synthese/exactitude_r44.py
travail/synthese/exactitude_r47.py
travail/synthese/exactitude_r51.py
travail/synthese/exactitude_r52.py
travail/synthese/exactitude_r54.py
travail/synthese/exactitude_r55.py
travail/synthese/exactitude_r56.py
travail/synthese/exactitude_r58.py
travail/synthese/exactitude_r60.py
travail/synthese/exactitude_r62.py
travail/synthese/exactitude_r66.py
travail/synthese/exactitude_r67.py
travail/synthese/exactitude_r68.py
travail/synthese/exactitude_r70.py
travail/synthese/exactitude_r71.py
travail/synthese/exactitude_r74.py
travail/synthese/exactitude_r75.py
travail/synthese/exactitude_r76.py
travail/synthese/exactitude_r78.py
travail/synthese/exactitude_r79.py
travail/synthese/exactitude_r80.py
travail/synthese/exactitude_r81.py
travail/synthese/exactitude_r82.py
travail/synthese/exactitude_r83.py
travail/synthese/exactitude_r85.py
travail/synthese/exactitude_r86.py
travail/synthese/exactitude_r88.py
travail/synthese/exactitude_r89.py
travail/synthese/exactitude_r90.py
travail/synthese/exactitude_r91.py
travail/synthese/exactitude_r92.py
travail/synthese/exactitude_r93.py
travail/synthese/exactitude_r95.py
travail/synthese/exactitude_r97.py
travail/synthese/exactitude_r98.py
travail/synthese/glucksmann_r20.py
travail/synthese/grille.json
travail/synthese/grille.py
travail/synthese/grille_etape9.md
travail/synthese/grille_finale.json
travail/synthese/grille_finale.py
travail/synthese/grille_v612.json
travail/synthese/lepen_r14.py
travail/synthese/lot_r29.py
travail/synthese/maj_r13.py
travail/synthese/maj_r26.py
travail/synthese/maj_r27.py
travail/synthese/maj_r28.py
travail/synthese/melenchon_r7.py
travail/synthese/methode_r19.py
travail/synthese/methode_r38.py
travail/synthese/methode_r45.py
travail/synthese/point_indice_r8.py
travail/synthese/relecture_r5.py
travail/synthese/sources_r24.py
travail/synthese/sources_r30.py
travail/synthese/sources_r32.py
travail/synthese/tondelier_r6.py
travail/synthese/v3v4_r21.py
travail/synthese/villepin_r17.py
travail/test_pour_moi.py
travail/test_pour_moi_v2.py
travail/test_pour_moi_v3.py
travail/textes_nov2026.py
travail/v5/factcheck_lignes_a.py
travail/v6_jeu.py
travail/variantes_classement.py
travail/variantes_v6.py
travail/verif_budget.py
travail/verif_budget_v2.py
travail/verif_budget_v3.py
travail/vocabulaire_v611.py
```

## 10. Audit refait le 07/12/2026 à 23 h 09, sur l'arbre de `main` du soir

Mêmes outils et mêmes seuils qu'au § 1 à 8, sur les 642 fichiers suivis (après la fenêtre de présentation, ses suites, les incohérences, les organismes et les archives de Philippe).

| Point | Résultat |
| --- | --- |
| Copies de sources (empreintes SHA-256 des 412 copies du dépôt privé) | Aucun fichier identique à une copie. |
| Recouvrement de texte (suites de 8 mots, plus long passage commun) | Seuls passages nouveaux au-delà de 25 mots : les citations de la table `incoherences` (30 mots au plus, mot pour mot, avec leur source), reprises dans la section et la page `/incoherences/`. Conforme à la règle des citations courtes. |
| Noms des comparateurs | Aucune occurrence. |
| Adresses de session et d'artefacts | Aucune, hors les assertions du générateur qui les interdisent et le présent relevé qui les décrit. |
| Secrets (clés, jetons, mots de passe) | Aucun ; seuls « tokens » de la feuille de style. |
| Données personnelles | Aucune hors des mentions légales. |
| Chemins de l'espace de travail | Un seul, dans l'en-tête de `travail/controle/relecture_fenetre_2026-12-07.md` (dossier lu par la relecture) : sans risque, laissé tel quel. |
| Résultats non publiés | Aucun solde ni lettre hors du site. Les notes de rapprochement des incohérences décrivent des cas écartés, avec leur raison : c'est la trace de la règle appliquée. |
