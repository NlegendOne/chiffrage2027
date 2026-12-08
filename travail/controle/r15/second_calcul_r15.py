#!/usr/bin/env python3
"""Second calcul de contrôle R15, écrit sans voir le premier (audit_r15.py, grille_finale.json, relevés, journal non lus).
Départ : /tmp/grille_r14.json. Md€ ; coût négatif, économie ou recette positive."""
import json, sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/grille_r14.json'
ICI = os.path.dirname(os.path.abspath(__file__))
g = json.load(open(SRC, encoding='utf-8'))['candidats']
SEUIL_A, SEUIL_B = 72.48, 36.24

def ca_tient(s):
    return 'A' if s >= SEUIL_A else 'B' if s >= SEUIL_B else 'C' if s >= 0 else 'D'
def idv_lettre(t):
    return 'A' if t < 0.10 else 'B' if t <= 0.25 else 'C' if t <= 0.50 else 'D'

# changements : (id ou None pour une ligne nouvelle, retenu, autre bout)
CH = {
 'tondelier': [('T-AESH', -4.0, -4.4), ('T-chercheurs', -1.01, -1.53), ('T-classes', 0.0, -1.398),
               (None, -0.024, -0.100), (None, -0.170, -0.179)],
 'lisnard': [(None, -0.113, -0.113)],
 'melenchon': [(None, -0.745, -0.892), ('R-gafam', 3.53, 3.14), (None, -1.034, -1.034)],
 'philippe': [(None, -0.375, -0.414), (None, 0.289, 0.112), (None, -0.771, -1.212), (None, -3.5, -5.0)],
 'le-pen': [('RN25-13', -0.170, -0.170)],
 'retailleau': [('F3-6', 0.356, 0.179)],
}
# lignes qui entrent dans « Il dit vrai » : id, montant, écart min, écart max
F36_MONTANT, F36_FAV, F36_DEFAV = 3.0, 0.356, 0.179
IDV = {
 'melenchon': [('R-gafam', 3.9, 0.37, 0.76)],
 'le-pen': [('RN25-13', 0.19, 0.0, 0.0)],
 'retailleau': [('F3-6', F36_MONTANT, round(F36_MONTANT - F36_FAV, 6), round(F36_MONTANT - F36_DEFAV, 6))],
}
out = {'meta': {'objet': 'second calcul de contrôle R15, écrit sans voir le premier', 'date': '2026-11-23',
                'depart': SRC, 'seuils_ca_tient': {'A': SEUIL_A, 'B': SEUIL_B, 'C': 0},
                'conventions': 'Md€ ; coût négatif ; soldes arrondis à 2 décimales après somme non arrondie ; taux arrondis à 5 décimales'},
       'candidats': {}}
for cand, chs in CH.items():
    c = g[cand]
    comp = {x['id']: dict(x) for x in c['composantes']}
    ordre = [x['id'] for x in c['composantes']]
    def soldes():
        s = sum(x['retenu'] for x in comp.values() if x['retenu'] is not None and not x['fragile'])
        sf = sum(x['retenu'] for x in comp.values() if x['retenu'] is not None)
        return s, sf
    s0, sf0 = soldes()
    assert round(s0, 2) == c['solde_2032'] and round(sf0, 2) == c['solde_avec_fragiles'], cand
    detail = []
    for n, (i, ret, autre) in enumerate(chs, 1):
        if i is None:
            i = f'NOUVELLE-{n}'
            assert i not in comp
            comp[i] = {'id': i, 'retenu': None, 'fragile': False}
        else:
            assert i in comp, (cand, i)
            assert not comp[i]['fragile'], (cand, i)
        avant = comp[i]['retenu']
        comp[i]['retenu'] = ret; comp[i]['autre_bout'] = autre
        detail.append({'id': i, 'retenu_avant': avant, 'retenu': ret, 'autre_bout': autre,
                       'effet_solde': round(ret - (avant or 0), 6)})
    s, sf = soldes()
    r = {'solde_2032_avant': c['solde_2032'], 'solde_2032': round(s, 2), 'solde_2032_non_arrondi': round(s, 6),
         'variation_solde': round(s - s0, 6),
         'solde_avec_fragiles_avant': c['solde_avec_fragiles'], 'solde_avec_fragiles': round(sf, 2),
         'solde_avec_fragiles_non_arrondi': round(sf, 6),
         'ca_tient_avant': c['ca_tient'], 'ca_tient': ca_tient(s),
         'ca_tient_avec_fragiles_avant': c['ca_tient_avec_fragiles'], 'ca_tient_avec_fragiles': ca_tient(sf),
         'changements': detail}
    lignes = [dict(l) for l in c['il_dit_vrai'].get('lignes', [])]
    ids = {l['id'] for l in lignes}
    for (i, m, emin, emax) in IDV.get(cand, []):
        assert i not in ids, (cand, i)
        lignes.append({'id': i, 'montant': m, 'ecart_min': emin, 'ecart_max': emax, 'nouvelle': True})
    av = c['il_dit_vrai']
    idv = {'lignes_confrontees': len(lignes), 'lettre_avant': av.get('lettre'), 'taux_avant': av.get('taux')}
    if len(lignes) < 3:
        idv.update({'lettre': 'rien à vérifier', 'taux': None, 'taux_milieu': None, 'taux_max': None,
                    'lettre_milieu': None, 'lettre_max': None})
    else:
        M = sum(l['montant'] for l in lignes)
        emin = sum(l['ecart_min'] for l in lignes); emax = sum(l['ecart_max'] for l in lignes)
        emil = sum((l['ecart_min'] + l['ecart_max']) / 2 for l in lignes)
        t, tm, tx = emin / M, emil / M, emax / M
        idv.update({'montant_confronte': round(M, 4), 'ecarts_min': round(emin, 4), 'ecarts_milieu': round(emil, 4),
                    'ecarts_max': round(emax, 4), 'taux': round(t, 5), 'lettre': idv_lettre(t),
                    'taux_milieu': round(tm, 5), 'lettre_milieu': idv_lettre(tm),
                    'taux_max': round(tx, 5), 'lettre_max': idv_lettre(tx)})
    idv['lignes_ajoutees'] = [l for l in lignes if l.get('nouvelle')]
    r['il_dit_vrai'] = idv
    out['candidats'][cand] = r
json.dump(out, open(os.path.join(ICI, 'second_calcul_r15.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, r in out['candidats'].items():
    i = r['il_dit_vrai']
    print(k, r['solde_2032_avant'], '->', r['solde_2032'], '|', r['solde_avec_fragiles_avant'], '->', r['solde_avec_fragiles'],
          r['ca_tient'], r['ca_tient_avec_fragiles'], '| IDV', i['lignes_confrontees'], i.get('montant_confronte'), i.get('ecarts_min'), i.get('ecarts_milieu'), i.get('ecarts_max'),
          i['taux'], i['taux_milieu'], i['taux_max'], i['lettre'], i['lettre_milieu'], i['lettre_max'], '(avant', i['taux_avant'], i['lettre_avant'], ')')
