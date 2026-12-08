"""Second calcul R32, écrit sans voir le premier. Lit la grille publiée (copie dans /tmp/r32_second),
applique les trois corrections et recalcule soldes, variantes génériques et « Il dit vrai »."""
import json, copy

G = json.load(open('/tmp/r32_second/grille_finale.json'))
PIB = 30.2

def lettre_ct(s):
    return 'A' if s >= 72.48 else 'B' if s >= 36.24 else 'C' if s >= 0 else 'D'

def lettre_idv(t):
    return 'A' if t < 0.10 else 'B' if t < 0.25 else 'C' if t < 0.50 else 'D'

def somme(comps, cle, avec_fragiles=False, remplace=None):
    """remplace : fonction (composante) -> valeur à utiliser à la place de c[cle], ou None."""
    t = 0.0
    for c in comps:
        if c.get('fragile') and not avec_fragiles:
            continue
        v = remplace(c) if remplace else None
        if v is None:
            v = c.get(cle)
        if v is None:
            continue
        t += v
    return t

def variantes_generiques(comps):
    def maxi(c):
        if c['categorie'] != 'confrontée': return None
        e = c.get('ecart_max_applique')
        return c['retenu'] if e is None else e
    def mil(c):
        if c['categorie'] != 'confrontée': return None
        return (c['retenu'] + maxi(c)) / 2
    auteur = lambda c: c.get('defavorable') if c['categorie'] in ("chiffrage de l'auteur", "calcul de l'auteur") else None
    out = {}
    for nom, f in [('base', None), ('écarts confrontés au milieu', mil),
                   ('écarts confrontés au maximum', maxi),
                   ("chiffrages de l'auteur à l'autre bout", auteur)]:
        out[nom] = (somme(comps, 'retenu', False, f), somme(comps, 'retenu', True, f))
    out['somme des defavorable'] = (somme(comps, 'defavorable', False), somme(comps, 'defavorable', True))
    return out

def idv(lignes):
    m = sum(l['montant'] for l in lignes)
    emin = sum(l['ecart_min'] for l in lignes)
    emax = sum(l['ecart_max'] for l in lignes)
    emil = (emin + emax) / 2
    return dict(montant_confronte=round(m, 3), ecarts_min=round(emin, 3), ecarts_max=round(emax, 3),
                ecarts_milieu=round(emil, 3), taux=round(emin / m, 5), lettre=lettre_idv(emin / m),
                taux_milieu=round(emil / m, 5), lettre_milieu=lettre_idv(emil / m),
                taux_max=round(emax / m, 5), lettre_max=lettre_idv(emax / m))

def rapport(cid, modifs, modifs_idv):
    z = G['candidats'][cid]
    avant = copy.deepcopy(z['composantes'])
    apres = copy.deepcopy(z['composantes'])
    for c in apres:
        if c['id'] in modifs:
            c.update(modifs[c['id']])
    va, vp = variantes_generiques(avant), variantes_generiques(apres)
    print(f'===== {cid}')
    print('publié : solde_2032', z['solde_2032'], 'avec fragiles', z['solde_avec_fragiles'],
          'lettres', z['ca_tient'], z['ca_tient_avec_fragiles'])
    for k in va:
        a, p = va[k], vp[k]
        print(f'  {k:45s} avant {a[0]:9.3f} / {a[1]:9.3f}   après {p[0]:9.3f} / {p[1]:9.3f}'
              f'   lettres {lettre_ct(a[0])}{lettre_ct(a[1])} -> {lettre_ct(p[0])}{lettre_ct(p[1])}'
              f'   écart {p[0]-a[0]:+.3f}')
    print('  points de PIB après :', round(vp['base'][0] / PIB, 2), round(vp['base'][1] / PIB, 2))
    # variantes publiées : décalage
    d0 = vp['base'][0] - va['base'][0]; d1 = vp['base'][1] - va['base'][1]
    print('  variantes publiées (décalage du solde retenu appliqué ; milieu et maximum recalculés ci-dessus) :')
    for v in z['variantes']:
        nom = v['variante']
        if nom in ('écarts confrontés au milieu', 'écarts confrontés au maximum', "chiffrages de l'auteur à l'autre bout"):
            p = vp[nom]
        else:
            p = (v['solde'] + d0, v['solde_avec_fragiles'] + d1)
        print(f'    {nom[:60]:60s} {v["solde"]:8.2f}/{v["solde_avec_fragiles"]:8.2f} -> {p[0]:8.3f}/{p[1]:8.3f}'
              f'  {v["lettre"]}{v["lettre_avec_fragiles"]} -> {lettre_ct(round(p[0],2))}{lettre_ct(round(p[1],2))}')
    lig = copy.deepcopy(z['il_dit_vrai']['lignes'])
    for l in lig:
        if l['id'] in modifs_idv:
            l.update(modifs_idv[l['id']])
    pub = {k: v for k, v in z['il_dit_vrai'].items() if k != 'lignes'}
    print('  Il dit vrai publié :', pub)
    print('  Il dit vrai recalculé (lignes publiées, sans modif) :', idv(z['il_dit_vrai']['lignes']))
    print('  Il dit vrai après :', idv(lig))
    return vp

# Point 1 : Zemmour, L11
etat_2026 = 625.9          # LFI 2026, Sénat, note de présentation PLF 2027, p. 47 (M€)
am_2026 = 183.157282       # arrêté du 19/01/2026, art. 1 (M€)
rep = round((etat_2026 + am_2026) / 1000, 3)
ec = round(1.0 - rep, 3)
print('Point 1 : repère', (etat_2026 + am_2026) / 1000, '->', rep, '; écart', ec)
rapport('zemmour', {'L11': dict(retenu=rep, favorable=rep, defavorable=rep, milieu=rep, ecart_max_applique=rep)},
        {'L11': dict(ecart_min=ec, ecart_max=ec)})

# Point 2 : Retailleau, F3-6
carence3_3v, carence3_fpe = 0.289, 0.112
asa_3v, asa_fpe = 0.067, 0.032
ret = round(carence3_3v + asa_3v, 3); etat = round(carence3_fpe + asa_fpe, 3)
print('\nPoint 2 : retenu', ret, '; État seul', etat, '; milieu', round((ret + etat) / 2, 3))
rapport('retailleau', {'F3-6': dict(defavorable=etat, milieu=round((ret + etat) / 2, 3), ecart_max_applique=etat)},
        {'F3-6': dict(ecart_max=round(3.0 - etat, 3))})

# Point 3 : Mélenchon, option A (HCAAM seul : coût complet 22,5, franchises comprises)
print('\nPoint 3, option A')
rapport('melenchon', {'T-« 100 % Sécu': dict(defavorable=-22.5), 'M-franchises': dict(defavorable=0.0)}, {})
print('\nPoint 3, option B (21,1 hors franchises + 2,5 de la grille)')
rapport('melenchon', {'T-« 100 % Sécu': dict(defavorable=-21.1), 'M-franchises': dict(defavorable=-2.5)}, {})
print('\nPoint 3, lecture règle 14 au retenu (17,4 + 2,5)')
rapport('melenchon', {'T-« 100 % Sécu': dict(retenu=-17.4, favorable=-17.4, milieu=-17.4, defavorable=-21.1),
                      'M-franchises': dict(retenu=-2.5, favorable=-2.5, milieu=-2.5, defavorable=-2.5)}, {})
