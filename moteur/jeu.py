# -*- coding: utf-8 -*-
"""Assemble le jeu de données publié (sorties/presidentielle2027_simulateur.json) à partir des tables et des sorties du moteur.

Le jeu JSON est une sortie : rien n'y est saisi. Les nombres calculés viennent de moteur/grille.py et de moteur/menages.py,
les textes rédigés et les données collectées viennent des tables, le cadre (textes de méthode) de gabarits/jeu_cadre.json."""
import json, os

from . import grille as GR, menages as MN, tables as TB

RACINE = TB.RACINE
DEFINITION_ANNONCE = "total des annonces chiffrées du candidat, au niveau de 2032, sans correction par un repère (calcul de l'auteur)"
PERIM = (("depenses_nouvelles", "dépenses nouvelles"), ("economies", "économies"), ("recettes_nouvelles", "recettes nouvelles"), ("solde_net", "solde net"))


def _par(lignes, cle="candidat_id", tri="ordre"):
    d = {}
    for l in lignes:
        d.setdefault(l[cle], []).append(l)
    if tri:
        for v in d.values():
            v.sort(key=lambda x: x[tri])
    return d


def _resoudre(o, P):
    if isinstance(o, dict):
        if set(o) == {"$param"}:
            return P[o["$param"]]
        return {k: _resoudre(v, P) for k, v in o.items()}
    if isinstance(o, list):
        return [_resoudre(v, P) for v in o]
    return o


def fiabilite_autre_lecture(lf, g, P):
    """Autre lecture publiée de « Chiffres fiables ? » : la ligne nommée est confrontée à un autre chiffre de comparaison."""
    k = next(k for k in g["composantes"] if k["mesure_id"] == lf["mesure_id"])
    conf = k["montant_confronte"] if k["montant_confronte"] is not None else abs(k["montant_candidat"])
    s = GR.SENS[k["sens"]]
    e = max(0.0, conf - lf["valeur_max"]) if s >= 0 else max(0.0, lf["valeur_min"] - conf)
    v = g["il_dit_vrai"]
    ecarts = GR.arrondi(v["ecarts_min"] - k["ecart_min"] + e, 3)
    taux = GR.arrondi(ecarts / v["montant_confronte"], 5)
    return {"texte": lf["texte"], "cout_md": lf["valeur_min"], "ecarts_md": ecarts, "taux": taux, "lettre": GR.lettre_fiabilite(ecarts / v["montant_confronte"], P)}


def bloc_grille(c, g, T, P):
    cid = c["candidat_id"]
    docs = [d["source_id"] for d in T["documents_lus"].get(cid, [])]
    cr = T["transparence"].get(cid)
    t = None if cr is None else {"oui": sum(1 for x in cr if x["valeur"]), "sur": len(cr),
                                 "criteres": [{"critere": x["critere"], "oui": x["valeur"], "justification": x["justification"]} for x in cr]}
    rem = [r["texte"] for r in T["remarques"].get(cid, [])]
    st = c["grille_statut"]
    if st == "hors grille":
        return {"liste_a_part": None, "motif": c["grille_motif"]}
    if st == "retiré":
        return {"liste_a_part": None, "retire": True, "motif": c["grille_motif"], "documents_lus": docs, "remarques": rem}
    if st == "liste à part":
        return {"liste_a_part": True, "motif": c["grille_motif"], "transparence": t, "documents_lus": docs}
    v = g["il_dit_vrai"]
    rien = v["lettre"] == "rien à vérifier"
    vr = {"lettre": None if rien else v["lettre"], "rien_a_verifier": rien, "lignes_confrontees": v["lignes_confrontees"], "mention": v.get("mention")}
    if not rien:
        q = int(v["ecarts_min"] / v["montant_confronte"] * 1000 + 0.5) / 10      # arrondi sur le quotient, pas sur le taux déjà arrondi
        vr.update(montant_confronte_md=v["montant_confronte"], ecarts_md=v["ecarts_min"], taux=v["taux"],
                  calcul=f"{v['ecarts_min']} ÷ {v['montant_confronte']} = {q:.1f} %".replace(".", ","))
        lf = T["lectures_fiabilite"].get(cid)
        if lf:
            vr["autre_lecture"] = fiabilite_autre_lecture(lf[0], g, P)
    sa = g["solde_annonce"]
    strict = next((x for x in g["variantes"] if x["variante"].startswith("solde strict")), None)
    tot = {x["perimetre"]: x for x in T["totaux_annonces"].get(cid, [])}
    bilan = tot.get("bilan du candidat")
    glob = tot.get("annonce globale sans ligne")
    ct = {"lettre": g["ca_tient"], "lettre_avec_fragiles": g["ca_tient_avec_fragiles"], "solde_2032_md": g["solde_2032"],
          "solde_2032_points": g["solde_2032_points"], "solde_avec_fragiles_md": g["solde_avec_fragiles"],
          "solde_avec_fragiles_points": g["solde_avec_fragiles_points"],
          "part_du_chemin": GR.arrondi(g["solde_2032"] / P["chemin_md"], 3) if g["solde_2032"] > 0 else None,
          "mesures_fragiles": [{"mesure": k["libelle"], "montant_md": k["retenu"]} for k in g["composantes"] if k["fragile"]],
          "variantes_qui_changent_la_lettre": [{"variante": x["variante"], "solde_md": x["solde"], "lettre": x["lettre"],
                                                "solde_avec_fragiles_md": x["solde_avec_fragiles"], "lettre_avec_fragiles": x["lettre_avec_fragiles"]}
                                               for x in g["variantes"] if x["change_la_lettre"] or x["change_la_lettre_avec_fragiles"]],
          "annonce": {"solde_md": sa["solde_md"], "solde_points": GR.arrondi(sa["solde_md"] / P["point_pib_md"], 2) if sa["solde_md"] is not None else None,
                      "annonces_chiffrees": sa["annonces_chiffrees"], "mention": sa["mention"], "ecart_md": sa["ecart_md"],
                      "postes": [{"poste": k, "montant_md": x} for k, x in (sa["postes"] or {}).items() if abs(x) >= 0.05],
                      "definition": DEFINITION_ANNONCE,
                      "annonce_globale": {"montant_md": glob["valeur_md"], "texte": glob["texte"]} if glob else None,
                      "bilan_candidat": ({"montant_md": bilan["valeur_md"], "texte": bilan["texte"], "source": bilan["sources"][0],
                                          "ecart_md": GR.arrondi(sa["solde_md"] - bilan["valeur_md"], 2), "pourquoi": bilan["pourquoi"]}
                                         if bilan and sa["solde_md"] is not None else None)}}
    ct["solde_strict_md"] = strict["solde"] if strict else g["solde_2032"]
    ct["credite_au_seul_chiffre_md"] = GR.arrondi(g["solde_2032"] - ct["solde_strict_md"], 2)
    return {"liste_a_part": False, "ca_tient": ct, "il_dit_vrai": vr, "transparence": t, "remarques": rem, "documents_lus": docs}


def lignes_verifiees(cid, g, T, P):
    if g is None:
        return []
    K = {k["mesure_id"]: k for k in g["composantes"]}
    out = []
    for f in T["fiches_lignes"].get(cid, []):
        k = K[f["mesure_id"]]
        mc = k["montant_candidat"]
        b = GR.bornes_repere(k, T["reperes"].get(k["repere_id"]) if k["repere_id"] else None, P)
        compte = k["compte_chiffres_fiables"]
        chiffre = (k["montant_confronte"] if k["montant_confronte"] is not None else abs(mc)) if compte else (mc if isinstance(mc, (int, float)) else None)
        l = {"id": k["ligne_id"], "mesure": f["libelle_affiche"], "nature": f["nature_affichee"], "chiffre_candidat_md": chiffre,
             "categorie": k["categorie_verdict"], "verdict": f["verdict_libelle"], "repere": f["repere_texte"],
             "origine_comparaison": f["origine_comparaison"], "annee_comparaison": f["annee_comparaison"],
             "traitement_solde_2032": f["traitement_texte"], "fragile": k["fragile"], "compte_pour_il_dit_vrai": compte}
        if compte:
            l["ecart_min_md"], l["ecart_max_md"] = k["ecart_min"], k["ecart_max"]
        l["repere_min_md"], l["repere_max_md"] = (b[0] if b else (None, None))
        out.append(l)
    return out


def construire(tables=None, sorties_grille=None):
    tables = tables or TB.tout()
    P = GR.parametres(tables["parametres_methode"])
    G = sorties_grille if sorties_grille is not None else GR.calculer(tables)
    T = {t: _par(tables[t]) for t in ("documents_lus", "transparence", "remarques", "chiffres_cles", "trajectoires", "mesures_cles",
                                      "menages_parametres", "menages_non_chiffrables")}
    T["totaux_annonces"] = _par(tables["totaux_annonces"], tri=None)
    T["lectures_fiabilite"] = _par(tables["lectures_fiabilite"], tri=None)
    T["reperes"] = {r["repere_id"]: r for r in tables["reperes"]}
    mes = {m["mesure_id"]: m for m in tables["mesures"]}
    fl = {}
    for f in sorted(tables["fiches_lignes"], key=lambda f: f["ordre"]):
        fl.setdefault(mes[f["mesure_id"]]["candidat_id"], []).append(f)
    T["fiches_lignes"] = fl
    cadre = json.load(open(os.path.join(RACINE, "gabarits", "jeu_cadre.json"), encoding="utf-8"))
    meta = _resoudre(cadre["meta"], P)
    # situation de départ
    sd_rows = sorted(tables["situation_depart"], key=lambda x: x["ordre"])
    sd = {x["cle"]: x["valeur"] for x in sd_rows if x["en_tete"]}
    sd = {k: sd[k] for k in ("deficit_pct_pib", "dette_pct_pib", "charge_dette_mds", "taux_oat10")}
    sd["precisions"] = {x["cle"]: {k: v for k, v in (("valeur", x["valeur"]), ("periode", x["periode"]), ("source", x["source_id"])) if v is not None}
                        for x in sd_rows}
    sd["trajectoire_politique_inchangee"] = [{"annee": x["annee"], "deficit_pct_pib": x["deficit_pct_pib"], "dette_pct_pib": x["dette_pct_pib"],
                                              "convention": x["convention"], "source": x["source_id"]} for x in tables["trajectoire_reference"]]
    sd["sources"] = cadre["situation_depart_sources"]
    profils = sorted(tables["menages_profils"], key=lambda p: p["ordre"])
    cas_types = [{"id": p["profil_id"], "libelle": p["libelle"], "description": p["description"]} for p in profils if p["affiche"]]
    R = MN.simuler(profils, P)
    eff = _par(tables["menages_effets"], tri=None)
    cands = []
    for c in sorted(tables["candidats"], key=lambda c: c["ordre"]):
        cid = c["candidat_id"]
        g = G.get(cid)
        o = {"id": cid, "nom": c["nom"], "parti": c["formation"], "statut": c["statut"],
             "date_version_programme": {"date": c["programme_date"], "libelle": c["programme_libelle"]}, "resume_neutre": c["resume_neutre"],
             "chiffres_cles": [{"libelle": x["libelle"], "valeur": x["valeur"], "source": x["source"]} for x in T["chiffres_cles"].get(cid, [])]}
        if c["statut"] == "retire":   # date du retrait, lue par la note des candidats retirés du simulateur (16/12/2026)
            o["statut_date"] = str(c["statut_date"])
        tot = {x["perimetre"]: x for x in T["totaux_annonces"].get(cid, [])}
        bud = {}
        for cle, per in PERIM:
            x = tot.get(per)
            a = None if x is None else ({"min": x["valeur_min_md"], "max": x["valeur_max_md"]} if x["valeur_min_md"] is not None else x["valeur_md"])
            bud[cle] = {"annonce": a, "sources": (x["sources"] or []) if x else []}
        o["budget"] = bud
        if c["notes_budget"] is not None:
            o["notes_budget"] = c["notes_budget"]
        o["trajectoire"] = []
        for x in T["trajectoires"].get(cid, []):
            t = {"annee": x["annee"], "deficit_pct_pib": x["deficit_pct_pib"], "comparateur": x["comparateur"], "dette_pct_pib": x["dette_pct_pib"], "source": x["source"]}
            if x["note"] is not None:
                t["note"] = x["note"]
            o["trajectoire"].append(t)
        o["mesures"] = []
        for x in T["mesures_cles"].get(cid, []):
            m = {"theme": x["theme"], "intitule": x["intitule"], "cout_annonce": x["cout_annonce"], "origine_chiffrage": x["origine_chiffrage"], "sources": x["sources"] or []}
            for k in x["cles"] or []:
                m[k] = x[k]
            o["mesures"].append(m)
        o["impact_cas_types"] = [{"cas_type": e["profil_id"], "min": MN.lire_montant(e["min_calcul"], cid, R), "max": MN.lire_montant(e["max_calcul"], cid, R),
                                  "hypotheses": e["hypotheses"], "source": e["source"], "niveau_confiance": e["niveau_confiance"],
                                  "niveau_confiance_detail": e["niveau_confiance_detail"]} for e in eff.get(cid, [])]
        o["impact_deciles"] = [{"decile": d, "effet_pct_niveau_de_vie": None, "source": None} for d in range(1, 11)]
        o["parametres_menages"] = [{k: x[k] for k in ("mesure", "parametre", "valeur_proposee", "valeur_actuelle", "unite", "assiette", "seuil", "date_effet",
                                                      "statut", "source", "note")} for x in T["menages_parametres"].get(cid, [])]
        o["mesures_menages_non_chiffrables"] = [x["texte"] for x in T["menages_non_chiffrables"].get(cid, [])]
        if c["mention_programme"] is not None:
            o["mention_programme"] = c["mention_programme"]
        o["grille"] = bloc_grille(c, g, T, P)
        o["lignes_verifiees"] = lignes_verifiees(cid, g, T, P)
        cands.append(o)
    src = [{"id": s["source_id"], "titre": s["titre"], "auteur": s["organisme"], "date": s["date_publication"], "url": s["url"]}
           for s in sorted(tables["sources"], key=lambda s: s["ordre"])]
    return {"meta": meta, "situation_depart": sd, "cas_types": cas_types, "candidats": cands, "sources": src}


def ecrire(jeu, chemin):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(jeu, f, ensure_ascii=False, indent=2)
