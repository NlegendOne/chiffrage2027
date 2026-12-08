# -*- coding: utf-8 -*-
"""Définition du schéma des tables (écrit donnees/schema.json). Notation d'une colonne : nom:type, suivi de « ! » si elle est
requise, de « >table » pour une référence, de « =a|b|c » pour les valeurs permises d'un choix.
Types : id, texte, entier, nombre, booleen, date, choix, liste, json."""
import json, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGLES = ("non vérifiable précise|coût du candidat|enveloppe|enveloppe ou coût du candidat|à risque|ajustement|chiffrage du candidat hors total|"
          "lecture du candidat|autofinancement non crédité|non vérifiable floue|non rattaché|retour mécanique non crédité|non créditée (mécanisme)|"
          "neutre|ponctuelle|croissance|hors programme|non chiffrée|non trouvé|chiffrage de l'auteur|calcul de l'auteur|chiffrage d'un tiers|"
          "confrontée|incluse dans une autre ligne")
T = {
 "parametres_methode": ("cle", "Paramètres de méthode : valeurs de référence communes à tous les candidats (methode.md), chacune avec sa source et sa date.",
    "cle:id! valeur:nombre! unite:texte! libelle:texte! paragraphe_methode:texte! source:texte! source_id:id>sources date_valeur:texte date_decision:date"),
 "candidats": ("candidat_id", "Candidats du périmètre, dans l'ordre du jeu publié. Le statut de grille (grille, liste à part, retiré, hors grille) suit les règles du § 1 de la méthode.",
    "candidat_id:id! ordre:entier! nom:texte! formation:texte! slug:id! titre_fiche:texte statut:choix!=declare|primaire|retire|non_candidate statut_date:date statut_source_id:id>sources "
    "profondeur:choix=fiche complète|fiche courte programme:choix=officiel|non officialisé|ancien programme_date:date programme_libelle:texte! mention_programme:texte "
    "resume_neutre:texte! notes_budget:texte grille_statut:choix!=grille|liste à part|retiré|hors grille grille_motif:texte mention_fiabilite:texte"),
 "sources": ("source_id", "Sources citées. Un identifiant n'est jamais réattribué. archive et empreinte : copie dans le dépôt privé presidentielle-2027-sources.",
    "source_id:id! ordre:entier! candidat_id:id>candidats type:choix=programme|déclaration|tiers|donnée officielle|promoteur|presse organisme:texte! titre:texte! url:texte "
    "date_publication:texte date_consultation:date archive:texte empreinte:texte mode_lecture:texte limites_lecture:texte"),
 "mesures_types": ("mesure_type_id", "Catalogue commun des mesures types : un repère appartient à une mesure type, pas à un candidat.",
    "mesure_type_id:id! libelle:texte! theme:texte! nature:choix!=dépense|recette|économie|baisse de prélèvement parametre:texte"),
 "reperes": ("repere_id", "Chiffres de comparaison. valeur_min et valeur_max en Md€ (grandeur de la mesure, sans signe), ou repère unitaire dont la valeur est un paramètre de méthode (parametre_methode x facteur, en € par unité).",
    "repere_id:id! mesure_type_id:id>mesures_types perimetre:texte valeur_min:nombre valeur_max:nombre unite:texte! parametre_methode:id>parametres_methode facteur:nombre "
    "euros_de:texte horizon:texte origine:choix=tiers|donnée officielle|promoteur|calcul de l'auteur origine_texte:texte annee_comparaison:texte formule:texte "
    "source_id:id>sources page:texte valable_du:date remplace_repere_id:id>reperes"),
 "mesures": ("mesure_id", "Une ligne par mesure d'un candidat (ligne de la grille). regle : règle de la méthode appliquée ; sens : effet sur le solde public.",
    "mesure_id:id! candidat_id:id!>candidats ligne_id:texte! ordre:entier! libelle:texte! nature:texte sens:choix!=améliore|dégrade|neutre "
    f"regle:choix!={REGLES} fragile:booleen! mesure_type_id:id>mesures_types repere_id:id>reperes parametre_min:nombre parametre_max:nombre parametre_texte:texte "
    "compte_chiffres_fiables:booleen! ordre_chiffres_fiables:entier montant_confronte:nombre poste_repere:booleen! active:booleen! active_depuis:date "
    "provenance:texte traitement:texte traitement_publie:texte"),
 "montants_annonces": ("annonce_id", "Montants annoncés par les candidats (table d'ajout seul : une annonce remplacée garde sa ligne, remplace_par nomme la suivante). niveau_2032_md : lecture au niveau de 2032 (méthode, § 2, règle 1), signée.",
    "annonce_id:id! mesure_id:id!>mesures valeur_min_md:nombre valeur_max_md:nombre retenu_dans_total_md:nombre montant_texte:texte niveau_2032_md:nombre exclue:booleen! "
    "horizon_annonce:texte source_id:id>sources page_ou_ancre:texte date_annonce:date remplace_par:id>montants_annonces note:texte"),
 "lectures": (None, "Lectures propres à une ligne : valeur publiée que les règles générales du moteur ne redonnent pas, avec son motif. nature : lecture documentée (règle ou décision écrite), ou asymétrie (à corriger par une correction datée).",
    "mesure_id:id!>mesures champ:choix!=retenu|favorable|defavorable|milieu|ecart_max_applique|strict_sortie|si_floues_creditees|ecart_min|ecart_max|categorie_verdict "
    "valeur:json valeur_regle_generale:json nature:texte! motif:texte"),
 "variantes": (None, "Variantes de calcul publiées à côté du solde. générique : même définition pour tous ; propre : substitutions de valeurs pour les lignes nommées (null = bout favorable de la ligne).",
    "candidat_id:id!>candidats ordre:entier! libelle:texte! type:choix!=générique|propre substitutions:json fragiles_comptees:liste"),
 "fiches_lignes": (None, "Textes rédigés des lignes affichées dans les fiches (verdict, chiffre de comparaison, traitement). Les nombres de ces textes sont contrôlés contre les sorties.",
    "mesure_id:id!>mesures ordre:entier! libelle_affiche:texte! nature_affichee:texte verdict_libelle:texte! repere_texte:texte origine_comparaison:texte "
    "annee_comparaison:texte traitement_texte:texte"),
}


def construire(extra=None):
    d = dict(T)
    d.update(extra or {})
    out = {}
    for t, (cle, doc, cols) in d.items():
        c = {}
        for spec in cols.split():
            pass
        # les valeurs d'un choix contiennent des espaces : découpe sur « nom:type »
        import re
        parts = re.split(r"\s+(?=[a-z_0-9]+:(?:id|texte|entier|nombre|booleen|date|choix|liste|json)\b)", cols.strip())
        for spec in parts:
            nom, reste = spec.split(":", 1)
            m = re.match(r"(id|texte|entier|nombre|booleen|date|choix|liste|json)(!?)(?:>([a-z_]+))?(?:=(.*))?$", reste, re.S)
            assert m, (t, spec)
            col = {"type": m.group(1)}
            if m.group(2):
                col["requis"] = True
            if m.group(3):
                col["ref"] = m.group(3)
            if m.group(4):
                col["valeurs"] = m.group(4).split("|")
            c[nom] = col
        out[t] = {"description": doc, "cle": [cle] if cle else None, "colonnes": c}
    return out


if __name__ == "__main__":
    try:
        from schema_def_suite import T2
    except ImportError:
        T2 = {}
    s = construire(T2)
    json.dump(s, open(os.path.join(RACINE, "donnees", "schema.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(s), "tables au schéma")
