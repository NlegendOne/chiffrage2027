# -*- coding: utf-8 -*-
"""Effets sur les ménages : appelle le simulateur de référence (simulateur/moteur.py, inchangé) sur les profils de la table
menages_profils et lit chaque montant publié selon la colonne min_calcul ou max_calcul de la table menages_effets.

Forme d'un calcul : « total:<profil>:<min|max> » (effet total du programme sur le profil), « mesure:<profil>:<clé>:<min|max> »
(une seule mesure), « transmission:<profil>:<clé> » (droits de mutation à titre gratuit). Vide : mesure non chiffrable, null."""
import importlib.util, os

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def simulateur():
    spec = importlib.util.spec_from_file_location("simulateur_moteur", os.path.join(RACINE, "simulateur", "moteur.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def baremes_du_moteur(M):
    """Barèmes du moteur, mis sous une forme écrivable en JSON (l'infini devient « inf », les n-uplets des listes)."""
    def conv(v):
        if isinstance(v, float) and v == float("inf"):
            return "inf"
        if isinstance(v, (list, tuple)):
            return [conv(x) for x in v]
        if isinstance(v, dict):
            return {str(k): conv(x) for k, x in v.items()}
        return v
    return {k: conv(v) for k, v in M.P.items()}


def simuler(profils, P):
    """profils : lignes de menages_profils ; P : paramètres de méthode. Renvoie {profil_id: sortie du simulateur}."""
    M = simulateur()
    pf = {}
    out = {}
    for p in profils:
        s = dict(p["simulation"])
        if "transmission" in s:
            out[p["profil_id"]] = {"transmission": M.transmission(*s["transmission"])}
            continue
        carb = s.get("carburant")
        if carb:
            if carb not in pf:
                pf[carb] = M.prefill(carb)
            s["litres"], s["facture"] = pf[carb]["litres"], pf[carb]["facture"]
        s["smic_h_bonif"] = P["smic_horaire"]
        brut = s.pop("revenu1_de_brut_annuel", None)
        if brut is not None:
            s["revenu1"] = M.sal_net_de_brut(brut / 12, s["situation"] == "salarie_cadre")[0]
        out[p["profil_id"]] = M.simulate(s)
    return out


def lire_montant(calcul, cid, R):
    if calcul is None:
        return None
    t = calcul.split(":")
    if t[0] == "total":
        v = R[t[1]]["candidats"][cid][t[2]]
    elif t[0] == "mesure":
        v = R[t[1]]["mesures"][cid][t[2]][t[3]]
    elif t[0] == "transmission":
        v = R[t[1]]["transmission"][t[2]]
    else:
        raise ValueError(f"calcul inconnu : {calcul}")
    return int(round(v))
