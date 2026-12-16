// Logique d'affichage du simulateur « Et pour moi ? » : reprise, fonction par fonction, de la page d'origine
// (gabarit et-pour-moi.html). Les montants viennent du moteur, inchangé ; ici, aucun calcul sur eux hors arrondi d'affichage.
// Le script de contrôle compare ces sorties à celles de la page d'origine pour une série de situations.
import { d10, dfr, dLong, eur10, fmt, grp, plage } from './format.ts'
import { T_MENAGES } from './textes.ts'

export interface Etat {
  situation: string, couple: boolean, enfants: number, moins3: boolean, y1: boolean, y2: boolean
  revenu1: number, revenu2: number, conjointRevenu: boolean, age65: boolean
  carburant: string, litres: number, facture: number, aideLog: boolean, tri: boolean
}
export interface Barre { gauche: number, largeur: number, genre: 'pos' | 'neg' | 'fac', clair: boolean }
export type Niveau = 'P' | 'L' | 'I'

export const NIVEAUX: Record<Niveau, string> = { P: 'Paramètres publiés', L: 'Hypothèse de lecture', I: 'Illustration' }
export const NIV: Record<string, Niveau> = { 'paramètres publiés': 'P', 'hypothèse de lecture': 'L', 'illustration': 'I' }
export const STATUT_MENAGES: Record<string, string> = {
  declare: 'Candidature déclarée', primaire: 'Candidature conditionnelle', potentiel: 'Candidature non confirmée', retire: 'Candidature retirée'
}

// Note des candidats retirés, sous l'en-tête de la page : nom et date de retrait lus dans les données (16/12/2026).
export function noteRetires(candidats: any[]): string {
  const r = candidats.filter(c => c.statut === 'retire').sort((a, b) => String(a.statut_date).localeCompare(String(b.statut_date)))
  if (!r.length) return ''
  return r.map(c => c.nom + ' (' + STATUT_MENAGES.retire!.toLowerCase() + ' le ' + dLong(c.statut_date) + ')').join(', ') + ' : ' + (r.length > 1 ? T_MENAGES.retires : T_MENAGES.retire)
}
export const SITUATIONS: [string, string][] = [
  ['salarie_non_cadre', 'Salarié non cadre'], ['salarie_cadre', 'Salarié cadre'], ['retraite', 'Retraité'], ['independant', 'Indépendant au réel']
]
export const PROFILS_COURTS: Record<string, string> = {
  C1: 'Seul au SMIC', C2: 'Couple, 2 enfants', C3: 'Cadre, 80 000 € brut', C4: 'Retraité, 1 600 €', C5: 'Indépendant, 75 000 €', C6: 'Patrimoine de 2 M€'
}
export const REVENU_PAR_DEFAUT: Record<string, number> = { salarie_non_cadre: 2238, salarie_cadre: 3500, retraite: 1600, independant: 60000 }

// Paliers du patrimoine transmis.
export const PALIERS_TRANSMISSION: number[] = []
for (let v = 100000; v <= 1000000; v += 25000) PALIERS_TRANSMISSION.push(v)
for (let v = 1100000; v <= 5000000; v += 100000) PALIERS_TRANSMISSION.push(v)

export function montant(mn: number, mx: number): string[] {
  return d10(mn) === d10(mx) ? [eur10(mn)] : [eur10(mn), eur10(mx)]
}

// Les deux moitiés de la phrase de la facture d'un programme, dans la page d'origine : ce qu'elle mesure, et son unité.
export const GARDE = {
  creuse: 'Ce n\'est pas la part de votre foyer : ce chiffre ne dit pas qui paiera ce déficit (impôts, économies ou dette), et il ne se retranche pas de votre gain.',
  reduit: 'Ce n\'est pas un gain pour votre foyer : ce chiffre ne dit pas à qui profitera cette réduction, et il ne s\'ajoute pas à votre gain.',
  entre: 'Ce n\'est ni la part ni le gain de votre foyer : ce chiffre ne se combine pas avec votre gain.'
}

export function creerSimulateur(D: any, SIM: any, Moteur: any) {
  const MES: Record<string, Record<string, [string, Niveau, string[]]>> = SIM.mesures
  const TSRC: Record<string, string[]> = SIM.tsrc
  const BSRC: string[] = SIM.bsrc
  const CM: Record<string, any> = {}
  D.candidats.forEach((c: any) => { CM[c.id] = c })
  const pf = Moteur.prefill('gazole')
  const menages: number = D.meta.nombre_menages.valeur

  // [minimum, maximum, pas, libellé, unité]
  const PLAGES: Record<string, [number, number, number, string, string]> = {
    salarie_non_cadre: [Moteur.P.smic_net, 6000, 10, 'Salaire net mensuel', '€ par mois'],
    salarie_cadre: [Moteur.P.smic_net, 6000, 10, 'Salaire net mensuel', '€ par mois'],
    retraite: [800, 4000, 10, 'Pension brute mensuelle', '€ par mois'],
    independant: [15000, 150000, 500, 'Revenu professionnel annuel, avant cotisations', '€ par an']
  }
  const CAS: Record<string, Partial<Etat> | null> = {
    C1: { y1: false, y2: false, situation: 'salarie_non_cadre', couple: false, enfants: 0, moins3: false, revenu1: Moteur.P.smic_net, revenu2: 0, conjointRevenu: false },
    C2: { y1: false, y2: false, situation: 'salarie_non_cadre', couple: true, enfants: 2, moins3: false, revenu1: 2238, revenu2: 2238, conjointRevenu: true },
    C3: { y1: false, y2: false, situation: 'salarie_cadre', couple: false, enfants: 0, moins3: false, revenu1: Math.round(Moteur.sal_net_de_brut(80000 / 12, true, Moteur.P)[0] * 100) / 100, revenu2: 0, conjointRevenu: false },
    C4: { y1: false, y2: false, situation: 'retraite', couple: false, enfants: 0, moins3: false, revenu1: 1600, revenu2: 0, conjointRevenu: false, age65: true },
    C5: { y1: false, y2: false, situation: 'independant', couple: false, enfants: 0, moins3: false, revenu1: 75000, revenu2: 0, conjointRevenu: false },
    C6: null
  }

  const candidats: any[] = D.candidats.filter((c: any) => !c.grille || c.grille.liste_a_part !== null)
  const comptes = { chiffrables: Object.keys(MES).length, total: candidats.length }

  function etatInitial(): Etat {
    return { situation: 'salarie_non_cadre', couple: false, enfants: 0, moins3: false, y1: false, y2: false, revenu1: 2238, revenu2: 0,
      conjointRevenu: true, age65: true, carburant: 'gazole', litres: pf.litres, facture: pf.facture, aideLog: false, tri: false }
  }

  // Bornes des revenus, comme à chaque affichage du formulaire d'origine.
  function normaliser(st: Etat): Etat {
    const R = PLAGES[st.situation]!
    st.revenu1 = Math.min(Math.max(st.revenu1, R[0]), R[1])
    if (st.revenu2) st.revenu2 = Math.min(Math.max(st.revenu2, R[0]), R[1])
    else st.revenu2 = R[0]
    return st
  }

  function appliquerProfil(st: Etat, id: string): Etat {
    return normaliser(Object.assign(st, CAS[id], { aideLog: false, carburant: 'gazole', litres: pf.litres, facture: pf.facture }))
  }

  function entrees(st: Etat) {
    return {
      situation: st.situation, couple: st.couple, enfants: st.couple ? st.enfants : 0, moins3: st.couple && st.enfants > 0 && st.moins3,
      revenu1: st.revenu1, revenu2: st.couple && st.conjointRevenu ? st.revenu2 : 0, age65: st.age65, carburant: st.carburant, litres: st.litres, facture: st.facture,
      moins30_1: st.situation !== 'retraite' && st.y1, moins30_2: st.situation !== 'retraite' && st.couple && st.conjointRevenu && st.y2
    }
  }

  function domaineDe(vals: number[]): [number, number] {
    let lo = 0
    let hi = 0
    vals.forEach((v) => { lo = Math.min(lo, v); hi = Math.max(hi, v) })
    if (hi - lo < 1) hi = lo + 1
    return [lo, hi]
  }

  // Barre pleine jusqu'à la borne basse, partie claire entre les lectures possibles.
  function piste(mn: number, mx: number, dom: [number, number]): { barres: Barre[], zero: number } {
    const X = (v: number) => (v - dom[0]) / (dom[1] - dom[0]) * 100
    const barres: Barre[] = []
    const bar = (a: number, b: number, genre: Barre['genre'], clair: boolean) => {
      const gauche = Math.min(X(a), X(b))
      const largeur = Math.abs(X(b) - X(a))
      if (largeur > 0.05) barres.push({ gauche, largeur, genre, clair })
    }
    if (mn >= 0) { bar(0, mn, 'pos', false); bar(mn, mx, 'pos', true) }
    else if (mx <= 0) { bar(0, mx, 'neg', false); bar(mx, mn, 'neg', true) }
    else { bar(mn, 0, 'neg', true); bar(0, mx, 'pos', true) }
    return { barres, zero: X(0) }
  }

  function solde(c: any): [number, number] | null {
    const g = c.grille
    return g && g.liste_a_part === false ? [g.ca_tient.solde_avec_fragiles_md, g.ca_tient.solde_2032_md] : null
  }

  // Effet du programme sur le déficit en 2032, ramené à un ménage : lu dans les deux sens (choix de l'auteur du 14/12/2026).
  // creuse : [bas, haut] du déficit en plus ; reduit : [bas, haut] du déficit en moins ; entre : [déficit en plus, déficit en moins].
  function effetDeficit(c: any): { sens: 'creuse' | 'reduit' | 'entre', a: number, b: number } | null {
    const sv = solde(c)
    if (!sv) return null
    const mn = Math.min(sv[0], sv[1]) * 1e9 / menages
    const mx = Math.max(sv[0], sv[1]) * 1e9 / menages
    if (mx <= 0) return { sens: 'creuse', a: -mx, b: -mn }
    if (mn >= 0) return { sens: 'reduit', a: mn, b: mx }
    return { sens: 'entre', a: -mn, b: mx }
  }

  // Dans la ligne d'un programme : un rappel sans chiffre. Les montants sont dans le bloc « Ces gains sont-ils financés ? ».
  function factureCourte(c: any): { avant: string, montant?: string, apres?: string } {
    const f = effetDeficit(c)
    if (!f) return { avant: 'Déficit public : signe du solde non établi (liste à part)' }
    if (f.sens === 'creuse') return { avant: 'Déficit public : en hausse' }
    if (f.sens === 'reduit') return { avant: 'Déficit public : en baisse' }
    return { avant: 'Déficit public : en hausse ou en baisse, selon les mesures comptées' }
  }

  // Ligne du bloc « Ces gains sont-ils financés ? » : le montant par ménage, l'unité étant dite une fois dans le sous-titre du bloc.
  function financement(c: any): string {
    const f = effetDeficit(c)
    if (!f) return 'Signe du solde non établi (liste à part)'
    if (f.sens === 'creuse') return 'Déficit supplémentaire : ' + plage(f.a, f.b) + ' €'
    if (f.sens === 'reduit') return 'Déficit réduit : ' + plage(f.a, f.b) + ' €'
    return 'Entre un déficit supplémentaire et un déficit réduit : ' + plage(f.a, f.a) + ' € en plus à ' + plage(f.b, f.b) + ' € en moins'
  }

  // Détail : le calcul va en infobulle, la mise en garde reste à l'écran.
  function facture(c: any): { texte: string, calcul?: string, garde?: string, lien: boolean } {
    const f = effetDeficit(c)
    if (!f) return { texte: 'Signe du solde non établi (liste à part) : déficit par ménage non calculable.', lien: false }
    const calcul = 'solde des mesures en 2032 après vérification, avec et sans les mesures juridiquement fragiles, ÷ ' + fmt(menages / 1e6, 1) + ' millions de ménages ; calcul de l\'auteur'
    const fin = ' € par ménage et par an, en moyenne nationale'
    if (f.sens === 'creuse') return { texte: 'Déficit supplémentaire du programme en 2032 : ' + plage(f.a, f.b) + fin, calcul, garde: GARDE.creuse, lien: true }
    if (f.sens === 'reduit') return { texte: 'Déficit réduit par le programme en 2032 : ' + plage(f.a, f.b) + fin, calcul, garde: GARDE.reduit, lien: true }
    return { texte: 'Effet du programme sur le déficit en 2032 : entre ' + plage(f.a, f.a) + ' € en plus et ' + plage(f.b, f.b) + ' € en moins, par ménage et par an, en moyenne nationale', calcul, garde: GARDE.entre, lien: true }
  }

  function version(c: any): { texte: string, mention?: string } {
    const dv = c.date_version_programme || {}
    return { texte: (dv.date ? 'Programme du ' + dfr(dv.date) : 'Programme non daté') + ' · ' + (STATUT_MENAGES[c.statut] || c.statut), mention: c.mention_programme || undefined }
  }

  function calculer(st: Etat, ordre: string[]) {
    const x = entrees(st)
    if (st.aideLog) return { nonCalcule: true as const }
    const R = Moteur.simulate(x)
    const milieu = (id: string) => { const r = R.candidats[id]; return r ? (r.min + r.max) / 2 : -1e9 }
    const order = st.tri ? ordre.slice().sort((a, b) => milieu(b) - milieu(a)) : ordre
    const lignes: any[] = []
    const sans: any[] = []
    for (const id of order) {
      const c = CM[id]
      const ms = MES[id]
      const pastilles: string[] = c.mesures_menages_non_chiffrables || []
      const ver = version(c)
      if (!ms) { sans.push({ id, nom: c.nom, ver, texte: 'Aucune mesure chiffrable pour un ménage dans ce programme.', pastilles }); continue }
      let niveau: Niveau | null = null
      let any = false
      const mesures = Object.keys(ms).map((k) => {
        const v = R.mesures[id][k]
        const nz = Math.abs(v.min) > 0.5 || Math.abs(v.max) > 0.5
        const L = ms[k]![1]
        if (nz) { any = true; if (!niveau || 'PLI'.indexOf(L) > 'PLI'.indexOf(niveau)) niveau = L }
        return { k, min: v.min as number, max: v.max as number, nz, lab: ms[k]![0], niveau: L, src: ms[k]![2], valeur: nz ? montant(v.min, v.max).join(' à ') + ' €' : 'sans effet' }
      })
      if (!any) { sans.push({ id, nom: c.nom, ver, texte: 'Mesures chiffrables sans effet pour ce foyer : ' + mesures.map(it => it.lab).join(' ; ') + '.', pastilles }); continue }
      const tot = R.candidats[id]
      const sMin = mesures.reduce((s, it) => s + it.min, 0)
      const sMax = mesures.reduce((s, it) => s + it.max, 0)
      lignes.push({
        id, nom: c.nom, min: tot.min as number, max: tot.max as number, niveau: niveau as unknown as Niveau, ver, mesures, pastilles,
        joint: Math.abs(sMin - tot.min) > 10 || Math.abs(sMax - tot.max) > 10,
        signe: tot.max < -5 ? 'neg' : tot.min > 5 ? 'pos' : '', mention: c.mention_programme || undefined,
        factureCourte: factureCourte(c), facture: facture(c), financement: financement(c)
      })
    }
    const dom = domaineDe(lignes.reduce((a: number[], r) => a.concat([r.min, r.max]), []))
    lignes.forEach((r) => { r.piste = piste(r.min, r.max, dom) })
    const b = R.base
    return {
      nonCalcule: false as const, lignes, sans, dom, tri: st.tri,
      base: { dispo: grp(Math.round(b.dispo)), net: grp(Math.round(b.net)), pa: grp(Math.round(b.pa)), af: grp(Math.round(b.af)), ir: grp(Math.round(b.ir)) }
    }
  }

  // Ce qui reste vraiment d'une mesure après prime d'activité, allocations et impôt.
  function cascade(st: Etat, id: string, k: string): { lecture?: string, lignes: [string, string][], reste: string, net?: number }[] {
    const x = entrees(st)
    if (id === 'attal') {
      const v = Moteur.simulate(x).mesures.attal[k]
      const val = montant(v.min, v.max).join(' à ') + ' €'
      return [{ lignes: [['Effet de l\'inflation de 1,8 % non compensée', val]], reste: val }]
    }
    const n: number = Moteur.lectures(x, id, k)
    const blocs = []
    for (let i = 0; i < n; i++) {
      const c = Moteur.cascade(x, id, k, i)
      blocs.push({
        lecture: n > 1 ? 'Lecture ' + (i + 1) + ' sur ' + n : undefined,
        lignes: [['Effet brut annoncé', eur10(c.brut) + ' €'], ['Prime d\'activité', eur10(c.pa) + ' €'], ['Allocations familiales', eur10(c.af) + ' €'],
          ['Impôt sur le revenu (effet sur votre revenu)', eur10(c.ir) + ' €']] as [string, string][],
        reste: eur10(c.net) + ' €', net: Math.round(c.net)
      })
    }
    return blocs
  }

  // Un profil type du rapport : montants publiés dans le jeu de données.
  function profil(idProfil: string, ordre: string[]) {
    const ct = D.cas_types.find((c: any) => c.id === idProfil)
    const paires: [string, any][] = []
    const nuls: string[] = []
    const sans: string[] = []
    ordre.forEach((id) => {
      const e = (CM[id].impact_cas_types || []).find((x: any) => x.cas_type === idProfil)
      if (e && e.min !== null && e.max !== null && (Math.abs(e.min) >= 5 || Math.abs(e.max) >= 5)) paires.push([id, e])
      else if (e && e.min !== null && e.max !== null) nuls.push(id)
      else sans.push(id)
    })
    const transmission = idProfil === 'C6'
    const dom = domaineDe(paires.reduce((a: number[], r) => a.concat([r[1].min, r[1].max]), []))
    const lignes = paires.map(([id, e]) => {
      const c = CM[id]
      return {
        id, nom: c.nom as string, min: e.min as number, max: e.max as number, niveau: (NIV[e.niveau_confiance] || 'L') as Niveau,
        piste: piste(e.min, e.max, dom), factureCourte: factureCourte(c), financement: financement(c),
        mention: c.mention_programme || undefined, confiance: e.niveau_confiance_detail || '', hypotheses: e.hypotheses || '', source: e.source || null
      }
    })
    return {
      id: idProfil, libelle: ct.libelle as string, description: ct.description as string, transmission, lignes, dom,
      nuls: nuls.map(id => CM[id].nom as string),
      sans: sans.map(id => CM[id].nom as string),
      unite: transmission ? 'Droits de succession en moins pour les deux enfants, en euros.' : 'Variation du revenu disponible du foyer, en euros par an.'
    }
  }

  function transmission(P: number, n: number, ordre: string[]) {
    const T = Moteur.transmission(P, n)
    const base: [string, string, number, number, Niveau, string[]][] = [
      ['zemmour', 'Suppression des droits de succession', T.zemmour, T.zemmour, 'P', TSRC.zemmour!],
      ['lisnard', 'Suppression des droits de succession en ligne directe', T.zemmour, T.zemmour, 'P', TSRC.lisnard || TSRC.zemmour!],
      ['philippe', 'Abattement sur les donations doublé pendant trois ans (200 000 € par parent et par enfant), si le parent donne de son vivant', T.philippe, T.philippe, 'P', ['S87']],
      ['retailleau', 'Donations de 150 000 € par parent et par enfant de moins de 30 ans sans impôt pendant trois ans : remplace ou s\'ajoute aux abattements actuels', T.retailleau_min, T.retailleau_max, 'L', ['S100']]
    ]
    if (T.villepin !== null) {
      base.push(['villepin', 'Successions en ligne directe exonérées jusqu\'à 1 M€ par enfant (lecture de l\'auteur ; au-delà, barème non publié). Même montant que la suppression totale tant que chaque enfant reçoit 1 M€ ou moins', T.villepin, T.villepin, 'L', TSRC.villepin!])
    }
    const lignes = base.slice().sort((a, b) => ordre.indexOf(a[0]) - ordre.indexOf(b[0])).map(([id, texte, mn, mx, niveau, src]) => ({
      id, nom: CM[id].nom as string, texte, niveau, src, positif: mx > 5, valeurs: montant(mn, mx).map(v => v.replace(/^\+/, '')), min: Math.round(mn), max: Math.round(mx)
    }))
    return {
      droits: grp(Math.round(T.base_droits)), enfants: n, lignes,
      villepinNonChiffrable: T.villepin === null ? { nom: CM.villepin.nom as string, src: TSRC.villepin! } : null
    }
  }

  // Lien de partage : réglages arrondis, même format que la page d'origine.
  function code(st: Etat): string {
    const s = ({ salarie_non_cadre: 'snc', salarie_cadre: 'sc', retraite: 're', independant: 'in' } as Record<string, string>)[st.situation]
    const pas = st.situation === 'independant' ? 1000 : 50
    const r = (v: number) => Math.round(v / pas) * pas
    return 'c-' + s + '-' + (st.couple ? 'k' : 's') + '-e' + (st.couple ? st.enfants : 0) + '-m' + (st.moins3 ? 1 : 0) + '-a' + r(st.revenu1)
      + '-b' + (st.couple && st.conjointRevenu ? r(st.revenu2) : 0) + '-g' + (st.age65 ? 1 : 0) + '-' + (st.carburant === 'gazole' ? 'go' : 'e10')
      + '-l' + Math.round(st.litres / 50) * 50 + '-f' + Math.round(st.facture / 50) * 50 + '-y' + (st.y1 ? 1 : 0) + (st.y2 ? 1 : 0)
  }

  function lireCode(hash: string, st: Etat): boolean {
    const m = /^#c-(snc|sc|re|in)-(k|s)-e(\d)-m(\d)-a(\d+)-b(\d+)-g(\d)-(go|e10)-l(\d+)-f(\d+)(?:-y([01])([01]))?$/.exec(hash || '')
    if (!m) return false
    st.situation = ({ snc: 'salarie_non_cadre', sc: 'salarie_cadre', re: 'retraite', in: 'independant' } as Record<string, string>)[m[1]!]!
    st.couple = m[2] === 'k'
    st.enfants = st.couple ? Math.min(+m[3]!, 3) : 0
    st.moins3 = st.enfants > 0 && m[4] === '1'
    st.revenu1 = +m[5]!
    st.revenu2 = +m[6]!
    st.conjointRevenu = st.couple && +m[6]! > 0
    st.age65 = m[7] === '1'
    st.carburant = m[8] === 'go' ? 'gazole' : 'sp95e10'
    st.litres = Math.min(+m[9]!, 3000)
    st.facture = Math.min(+m[10]!, 5000)
    st.y1 = m[11] === '1'
    st.y2 = m[12] === '1'
    return true
  }

  function resumeEnergie(st: Etat): string {
    const p = Moteur.prefill(st.carburant)
    const moy = Math.round(st.litres) === Math.round(p.litres) && Math.round(st.facture) === Math.round(p.facture)
    return grp(Math.round(st.litres)) + ' L de ' + (st.carburant === 'gazole' ? 'gazole' : 'SP95-E10') + ' et ' + grp(Math.round(st.facture))
      + ' € d\'électricité et de gaz par an' + (moy ? ' (moyennes des ménages)' : '')
  }

  const moyennes = (carburant: string): { litres: number, facture: number } => Moteur.prefill(carburant)

  return {
    MES, BSRC, TSRC, CM, PLAGES, CAS, candidats, comptes, menages,
    etatInitial, normaliser, appliquerProfil, entrees, calculer, cascade, profil, transmission, code, lireCode, resumeEnergie, moyennes
  }
}
