# Relevé avant publication (24/11/2026, mis à jour le 26/11/2026)

État de la branche `maj-2026-11` après la mise à jour de novembre, la présentation à deux soldes et les points T4 à T7. Rien n'est publié : les artefacts claude.ai (rapport, « Le budget », « Et pour moi ? ») sont encore en version 6.12 du 16/11/2026. Ce relevé sert à la lecture de Nicolas (T8) avant son accord.

## 1. Ce qui est prêt

- **Jeu de données et pages.** Ils sont dans `out_maj_2026-11/` et la chaîne complète passe : 944 contrôles conformes (26/11). Les trois calculateurs des ménages concordent à 1 € près. Les contrastes et la navigation au clavier sont conformes.
- **Rapport.** Copie de travail : `rapport_maj/rapport_2026-11-23.md`. Le contrôle des résultats donne 184 comparaisons conformes et 0 écart, sans aucune mention interdite.
- **Méthode.** Le § 2 compte deux ajouts (le solde strict et la règle 12 sur la capitalisation), le § 9 la règle 14 (deux soldes). Le dépôt et le projet sont à jour.

## 2. Ce qui bouge par rapport à la version publiée (6.12)

Aucune lettre « Ça tient » ne change. Sur « Chiffres fiables ? », deux programmes changent de case.

| Candidat | Solde 6.12 | Solde au 24/11 | Ça tient | Chiffres fiables ? | Cause principale |
| --- | --- | --- | --- | --- | --- |
| Attal | -32,8 | -84,7 | D | trop peu de chiffres → très enjolivés | Suppression de la CSG sur les salaires : 91 Md€ (repère), il annonce « autour de 50 » |
| Glucksmann | -48,6 | -75,3 | D | inchangé | SMIC à 1 700 € ; 62 ans, enseignants, service civique |
| Le Pen | -66,4 | -68,8 | D | trop peu de chiffres → plutôt fiables | Dossier du 6 octobre lu ligne à ligne ; retraites du 17 novembre ; fonds de capitalisation |
| Lisnard | -210,0 | -210,1 | D | inchangé | — |
| Mélenchon | -169,6 | -168,0 | D | inchangé | Lignes revues pendant la mise à jour (relevé du 23/11), dont le jour de carence (IGF-IGAS) |
| Philippe | -25,5 | -30,5 | D | inchangé | Service national ; fonds d'adaptation compté net des fonds actuels |
| Retailleau | +50,3 | +47,7 | B | inchangé | Absentéisme confronté à l'IGF-IGAS |
| Roussel | -272,0 | -272,0 | D | inchangé | — |
| Tondelier | -14,1 | -35,5 | D | inchangé | Créations de postes, AESH |
| Villepin | -2,4 | -7,9 | D | inchangé | Programme du 20 novembre relu en entier |
| Zemmour | -57,5 | -61,6 | D | inchangé | Étudiants étrangers non chiffrables ; agences régionales de santé |
| Ruffin | -13,7 | retiré | — | — | Candidature retirée le 21/11 : il sort de la grille et des pages ; sa fiche reste dans le rapport |

**Nouveau à l'écran**

- **Les deux soldes.** Chaque fiche montre ce que le programme annonce, puis ce que nous avons pu vérifier (avec la lettre), puis d'où vient l'écart, en cinq postes. Le titre et la phrase-réponse de « Le budget » sont réécrits.
- **Les bilans des candidats.** Quand un programme publie lui-même un bilan, il est affiché avec l'écart et sa cause. C'est le cas pour Attal, Le Pen, Philippe, Retailleau et Zemmour.
- **Le solde strict.** Il retire ce qui ne repose que sur le chiffre du candidat. Il est affiché sans lettre.
- **La « facture ».** Elle est définie dès le haut du simulateur. Elle n'est plus présentée comme une somme à retrancher du gain du ménage.
- **L'auteur.** Une présentation de l'auteur, de l'assistance par l'IA et des contrôles est ajoutée au rapport et en pied des deux pages.

## 3. Points tranchés depuis le 24/11 (mis à jour le 26/11/2026)

1. **Texte « Qui a fait ce travail, et comment ».** Phrase sur l'absence de relecture extérieure retirée ; aucune mention de l'enregistrement comme conseiller financier (Nicolas, 26/11).
2. **Notes de suggestions JDD-Selectra et iFRAP.** Arbitrées par délégation (R25) : impôts de production de Zemmour ajoutés en ligne floue, non chiffrée ; carburants et agences déjà traités ; l'iFRAP ne sert jamais de source d'un chiffre, son contrôle de complétude est reporté en v1.1 pour tous. Aucun solde ni aucune lettre ne change.
3. **S105 (Selectra).** Titre actuel de l'article, titre d'origine entre parenthèses.
4. **IFI.** Chiffre de 2025 retenu (2,3 Md€) : l'autre bout de l'ISF rétabli passe de 2,0 à 1,9 Md€ chez Tondelier et Villepin.
5. **Les 38 liens.** Ouverts au navigateur le 26/11 : 32 conformes, 4 existants mais bloqués par des protections anti-robots (S60, S101, S160, S326), 1 site en panne (S324, chiffre confirmé par Nicolas), 1 mort (S128, fusionnée dans S248). S206 fusionnée dans S196 ; adresses de S77 et S321 mises à jour. Reste S68 (QZ ou TF1 Info), qui n'appuie aucun chiffre : à Nicolas.
6. **Test sur iPhone (T9), en émulation.** Les deux pages ont été ouvertes avec le moteur de Safari (WebKit 26.6), au format d'un iPhone 13 Pro Max, en clair et en sombre : aucune erreur, aucun défilement horizontal, aucun élément qui déborde de l'écran, simulateur fonctionnel (résultats affichés), sommaire qui se referme après un lien. Ce n'est pas un vrai téléphone : le geste, le clavier et la barre d'adresse de Safari ne sont pas testés.
7. **Reste : l'accord de publication.** La publication remplace les trois artefacts, avec les mêmes adresses. Les anciennes pages archivées sont à renommer par Nicolas (T10), puis la branche à fusionner.

## 4. Limites connues de cette version

- **Rédaction du rapport.** Les sections rédigées à la main ont été relues candidat par candidat, mais pas toutes réécrites. Les limites de l'annexe C citent encore des montants du 15/11, datés comme tels.
- **Ancres du sommaire.** Elles pointent vers l'ancien rapport. Elles se recalculent à la publication de l'artefact.
- **Fonds Barnier et Fonds vert.** La loi de finances pour 2026 et le PLF 2027 n'ont pas été trouvés. Les montants retenus sont ceux du PLF 2026.
