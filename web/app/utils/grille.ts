// Lecture de la grille « Le budget » : reprise, fonction par fonction, de la page d'origine (gabarit le-budget.html).
// Chaque fonction rend une suite de segments (texte, nombre, mot, source) que les composants affichent sans rien calculer.
// Les textes de l'axe « Et le déficit ? » sont lus tels quels dans sorties/axe_deficit.json, jamais recomposés.
// Le script de contrôle compare le texte de ces segments à celui de la page d'origine.
import { fmt, lire, ptu, tronq } from './format.ts'

export interface Nombre { n: number, d: number, s?: boolean, u?: string, k: string, calc?: string, src?: string[], oppose?: boolean, tronque?: boolean }
export type Segment =
  | string
  | Nombre
  | { lettre: string }
  | { mot: string }
  | { ax: string, cle: string }
  | { nul: string }
  | { src: string[], label: string }
  | { txt: string, liens?: boolean }
  | { br: true }

export const STATUT: Record<string, string> = {
  declare: 'Candidature déclarée', primaire: 'Candidature conditionnelle', potentiel: 'Candidature non confirmée'
}
export const MOTS: Record<string, string> = { A: 'fiables', B: 'plutôt fiables', C: 'enjolivés', D: 'très enjolivés' }
// Niveaux de l'axe « Et le déficit ? », dans l'ordre de la grille ; « inchangé » n'a sa ligne que s'il compte un programme.
export const NIV: [string, string][] = [['sous 3 %', 'Ramène le déficit sous 3 %'], ['réduit', 'Réduit le déficit'], ['inchangé', 'Laisse le déficit inchangé'], ['creuse', 'Creuse le déficit']]
export const RIEN = 'rien à vérifier'
export const TROP_PEU = 'trop peu de chiffres vérifiables'
const NUL: Record<string, string> = { nc: 'Non chiffré par le candidat', calc: 'Non calculable', verif: 'Non vérifiable', pub: 'Aucune cible publiée' }
export const SANS = 'Sans objet : liste à part (signe du solde non établi)'

// Verdicts : libellé, symbole, famille de couleur (correspondance inchangée).
export const VERDICTS: [string, string, 'ok' | 'ecart' | 'risque' | 'nv'][] = [
  ['cohérent', '✓', 'ok'], ['favorable au solde', '+', 'ok'], ['surestimé', '▲', 'ecart'],
  ['sous-estimé', '▼', 'ecart'], ['à risque', '!', 'risque'], ['non vérifiable', '?', 'nv']
]

export const court = (c: any): string => c.nom.replace(/^\S+\s/, '')
export const fiables = (g: any): string => g.il_dit_vrai.rien_a_verifier ? RIEN : g.il_dit_vrai.lettre
const pluriel = (n: number) => n > 1 ? 's' : ''

// Une ligne du résultat : sa valeur, puis son commentaire (séparés par un saut de ligne dans la page d'origine).
export function parBlocs(parts: Segment[]): Segment[][] {
  const blocs: Segment[][] = [[]]
  for (const s of parts) { if (typeof s === 'object' && 'br' in s) blocs.push([]); else blocs[blocs.length - 1]!.push(s) }
  return blocs.filter(b => b.length)
}
// Une mesure fragile par élément de liste ; la page d'origine les séparait par un point-virgule.
export function parMesures(parts: Segment[]): Segment[][] {
  const l: Segment[][] = [[]]
  for (const s of parts) { if (s === ' ; ') l.push([]); else l[l.length - 1]!.push(s) }
  return l
}
// Une ligne de résultat se lit en deux temps : sa tête (pastille, puis premier montant), et sa suite. La ponctuation qui les
// liait dans la page d'origine (« : », espace) ne s'affiche plus ; quand la suite détaille des postes (« : a ; b »), ils
// viennent en liste. Les fonctions de texte, elles, ne changent pas : le contrôle les compare toujours à la page d'origine.
export function teteEtSuite(parts: Segment[]): { pastille?: { lettre: string } | { mot: string } | { ax: string, cle: string }, valeur?: Nombre, suite: Segment[], postes: Segment[][] } {
  let i = 0
  const p = parts[0]
  const pastille = typeof p === 'object' && ('lettre' in p || 'mot' in p || 'ax' in p) ? p : undefined
  if (pastille) i = parts[1] === ' : ' ? 2 : 1
  const v = parts[i]
  const valeur = typeof v === 'object' && 'n' in v && v.u ? v : undefined
  if (valeur) i++
  let suite = parts.slice(i)
  if ((pastille || valeur) && typeof suite[0] === 'string') suite = [suite[0].replace(/^[\s  ]*(:[\s  ]*)?/, ''), ...suite.slice(1)]
  const j = suite.indexOf(' : ')
  const postes = j > 0 && suite.includes(' ; ') ? parMesures(suite.slice(j + 1)) : []
  return { pastille, valeur, suite: postes.length ? suite.slice(0, j) : suite, postes }
}

// Formules fixes du bilan que publie le candidat, partagées entre son texte (bilan, plus bas) et sa mise en forme.
export const BILAN = 'Bilan publié dans le programme'
export const ECART_BILAN = 'Écart avec notre total'
const RETROUVE = 'Notre total retrouve ce chiffre.'
// Ce bilan se lit lui aussi en deux temps : la phrase du programme et sa source, puis l'écart avec notre total et ses raisons,
// une par élément de liste là où la page d'origine les séparait par un point-virgule.
export function bilanEnDeux(bloc: Segment[]): { cite: Segment[], retrouve?: string, ecart?: Nombre, raisons: string[] } | null {
  if (typeof bloc[0] !== 'string' || !bloc[0].startsWith(BILAN)) return null
  const k = bloc.findIndex(s => s === RETROUVE || s === ECART_BILAN + ' : ')
  const suite = k < 0 ? [] : bloc.slice(k)
  const ecart = suite.find((s): s is Nombre => typeof s === 'object' && 'n' in s)
  const pourquoi = suite.find((s): s is { txt: string } => typeof s === 'object' && 'txt' in s)
  return {
    cite: bloc.slice(1, k < 0 ? bloc.length : k).filter(s => s !== '. ').map(s => typeof s === 'object' && 'src' in s ? { ...s, label: 'Source ' + s.label } : s),
    retrouve: suite[0] === RETROUVE ? RETROUVE : undefined, ecart,
    raisons: pourquoi ? pourquoi.txt.split(/[\s\u00a0\u202f]; /) : []
  }
}

export function texteSegments(segments: Segment[]): string {
  return segments.map((s) => {
    if (typeof s === 'string') return s
    if ('n' in s) return fmt(s.tronque ? tronq(s.n, s.d) : (s.oppose ? -s.n : s.n), s.d, s.s) + (s.u ? ' ' + s.u : '')
    if ('lettre' in s) return s.lettre === RIEN ? TROP_PEU : s.lettre
    if ('mot' in s) return s.mot === RIEN ? TROP_PEU : (MOTS[s.mot] || s.mot)
    if ('ax' in s) return s.ax
    if ('nul' in s) return s.nul
    if ('src' in s) return s.label
    if ('txt' in s) return s.txt
    return ''
  }).join('')
}

export function lireGrille(D: any, AXE: any) {
  const GM = D.meta.grille
  const CH = GM.ca_tient
  const PT: number = CH.point_de_pib_md
  const CHEMIN: number = CH.chemin_md

  const tous: any[] = D.candidats.filter((c: any) => c.grille && c.grille.liste_a_part !== null)
  const grille = tous.filter(c => c.grille.liste_a_part === false)
  const aPart = tous.filter(c => c.grille.liste_a_part === true)
  const hors: any[] = D.candidats.filter((c: any) => !c.grille || (c.grille.liste_a_part === null && !c.grille.retire))

  const AX = (id: string): any => AXE.candidats[id]
  const niveau = (c: any): string => AX(c.id).niveau
  const niveaux: Record<string, number> = Object.fromEntries(NIV.map(x => [x[0], grille.filter(c => niveau(c) === x[0]).length]))
  // Lignes de la grille : « inchangé » seulement s'il compte un programme.
  const lignesNiveaux = NIV.filter(x => x[0] !== 'inchangé' || niveaux['inchangé'])
  const annoncentA = grille.filter(c => c.grille.ca_tient.annonce.solde_md !== null && c.grille.ca_tient.annonce.solde_md >= CHEMIN).length
  const comptes = {
    total: tous.length, grille: grille.length, apart: aPart.length,
    conf: grille.reduce((a, c) => a + c.grille.il_dit_vrai.lignes_confrontees, 0),
    frag: grille.reduce((a, c) => a + c.grille.ca_tient.mesures_fragiles.length, 0),
    niveaux, annoncentA
  }

  function nombre(v: any, d: number, o: Omit<Nombre, 'n' | 'd'> & { nul?: string }): Segment {
    if (v === null || v === undefined || Number.isNaN(v)) return { nul: NUL[o.nul || 'nc']! }
    const { nul: _nul, ...reste } = o
    return { n: v, d, ...reste }
  }
  // Formule d'un nombre de la grille, mot pour mot celle de la page d'origine : la même partout où le nombre s'affiche.
  function formule(c: any, chemin: string): string | undefined {
    const ct = c.grille.ca_tient
    if (chemin === 'ca_tient.solde_2032_md') return 'somme des lignes de la fiche, mesures fragiles exclues (calcul de l\'auteur)'
    if (chemin === 'ca_tient.solde_2032_points') return fmt(ct.solde_2032_md, 2) + ' ÷ ' + fmt(PT, 1) + ' = ' + fmt(ct.solde_2032_points, 2)
    if (chemin === 'ca_tient.annonce.solde_md') return 'total des ' + ct.annonce.annonces_chiffrees + ' annonces chiffrées du candidat, au niveau de 2032, sans correction par un repère (calcul de l\'auteur)'
    if (chemin === 'ca_tient.annonce.bilan_candidat.ecart_md') return 'total des annonces chiffrées moins le bilan publié par le candidat (calcul de l\'auteur)'
  }
  const md = (c: any, chemin: string, d: number, o: Partial<Nombre> = {}) =>
    nombre(lire(c.grille, chemin), d, { k: 'g:' + c.id + ':' + chemin, calc: formule(c, chemin), ...o })
  // Texte de l'axe, tel qu'écrit dans sorties/axe_deficit.json ; vide s'il manque, comme dans la page d'origine.
  function ax(c: any, champ: string): Segment {
    const v = champ.split('.').reduce((o: any, k) => o === null || o === undefined ? o : o[k], AX(c.id))
    return v === null || v === undefined ? '' : { ax: v, cle: c.id + ':' + champ }
  }
  const reserves = (c: any): Segment[] => AX(c.id).reserves.flatMap((_: any, i: number) => [' ', ax(c, 'reserves.' + i + '.texte')])

  // La phrase-réponse du haut de page.
  function reponse(): Segment[] {
    const n = niveaux
    const k = (l: string): Segment => ({ n: n[l]!, d: 0, k: 'cnt:axe:' + l })
    const parts: Segment[][] = []
    if (n['réduit']) parts.push([k('réduit'), n['réduit'] > 1 ? ' le réduisent' : ' le réduit'])
    if (n['inchangé']) parts.push([k('inchangé'), n['inchangé'] > 1 ? ' le laissent inchangé' : ' le laisse inchangé'])
    if (n['creuse']) parts.push([k('creuse'), n['creuse'] > 1 ? ' le creusent' : ' le creuse'])
    const s: Segment[] = ['Sur leurs propres chiffres, ']
    if (annoncentA) s.push({ n: annoncentA, d: 0, k: 'cnt:annonce_a' }, annoncentA > 1 ? ' programmes ramèneraient' : ' programme ramènerait')
    else s.push('aucun programme ne ramènerait')
    s.push(' le déficit sous 3 % en 2032. Après vérification, ')
    if (n['sous 3 %']) s.push(k('sous 3 %'), n['sous 3 %'] > 1 ? ' programmes le ramènent' : ' programme le ramène')
    else s.push('aucun ne le ramène')
    s.push('.')
    if (parts.length) {
      s.push(' ')
      parts.forEach((p, i) => { if (i) s.push(', '); s.push(...p) })
      s.push('.')
    }
    return s
  }

  function caTient(c: any): Segment[] {
    const g = c.grille
    if (g.liste_a_part) return [SANS]
    const ct = g.ca_tient
    return [
      ax(c, 'libelle'), ' : ',
      md(c, 'ca_tient.solde_2032_md', 1, { s: true, u: 'Md€' }),
      ' en 2032, soit ',
      md(c, 'ca_tient.solde_2032_points', 1, { s: true, u: ptu(ct.solde_2032_points) }),
      '.', ...reserves(c)
    ]
  }

  function bilan(c: any, an: any): Segment[] {
    const b = an.bilan_candidat
    if (!b) return []
    const s: Segment[] = [{ br: true }, BILAN + ' : ', { txt: b.texte }, ' ', { src: [b.source], label: b.source }, '. ']
    if (Math.abs(b.ecart_md) < 0.05) s.push(RETROUVE)
    else {
      s.push(ECART_BILAN + ' : ',
        md(c, 'ca_tient.annonce.bilan_candidat.ecart_md', 1, { s: true, u: 'Md€' }))
      if (b.pourquoi) s.push(' : ', { txt: b.pourquoi })
      s.push('.')
    }
    return s
  }

  function annonce(c: any): Segment[] {
    const g = c.grille
    if (g.liste_a_part) return [SANS]
    const an = g.ca_tient.annonce
    if (an.solde_md === null || an.solde_md === undefined) {
      return [{ nul: an.mention || 'Trop peu d\'annonces chiffrées' }, ' (', md(c, 'ca_tient.annonce.annonces_chiffrees', 0),
        ' annonce' + pluriel(an.annonces_chiffrees) + ' chiffrée' + pluriel(an.annonces_chiffrees) + ')']
    }
    const s: Segment[] = [
      md(c, 'ca_tient.annonce.solde_md', 1, { s: true, u: 'Md€' }),
      ' en 2032, sur ses propres chiffres (', md(c, 'ca_tient.annonce.annonces_chiffrees', 0), ' annonces chiffrées additionnées'
    ]
    if (an.annonce_globale) s.push(', dont ', { txt: an.annonce_globale.texte })
    s.push(')', ...bilan(c, an))
    return s
  }

  // L'écart est une distance, affichée sans signe ; chaque poste s'affiche par son effet sur le solde, au signe opposé à celui du jeu
  // (choix de l'auteur du 16/12/2026), sur la fiche comme sur la page de comparaison.
  function ecart(c: any): Segment[] {
    const g = c.grille
    if (g.liste_a_part) return [SANS]
    const an = g.ca_tient.annonce
    if (an.ecart_md === null || an.ecart_md === undefined) return [{ nul: 'Sans objet : trop peu d\'annonces chiffrées' }]
    const s: Segment[] = [md(c, 'ca_tient.annonce.ecart_md', 1, { u: 'Md€' }), ' entre ce qu\'il annonce et ce que nous avons pu vérifier']
    if (an.postes.length) {
      s.push(' : ')
      an.postes.forEach((x: any, i: number) => {
        if (i) s.push(' ; ')
        s.push({ txt: x.poste }, ' ', md(c, 'ca_tient.annonce.postes.' + i + '.montant_md', 1, { s: true, u: 'Md€', oppose: true }))
      })
    }
    return s
  }

  // Cascade de l'écart : du total annoncé au solde vérifié, une étape par poste de l'écart, dans l'ordre de la liste.
  // Aucun calcul nouveau : chaque nombre est celui du jeu, avec sa clé ; un poste s'affiche par son effet sur le solde, donc au signe opposé
  // (choix de l'auteur du 16/12/2026) ; « de » et « a » ne servent qu'à placer les barres.
  function cascade(c: any): { libelle: string, valeur: Segment, de: number, a: number, type: 'annonce' | 'poste' | 'verifie' }[] | null {
    const g = c.grille
    if (g.liste_a_part) return null
    const an = g.ca_tient.annonce
    if (an.ecart_md === null || an.ecart_md === undefined || !an.postes.length) return null
    const E = [{ libelle: 'Ce que le programme annonce', valeur: md(c, 'ca_tient.annonce.solde_md', 1, { s: true, u: 'Md€' }), de: 0, a: an.solde_md as number, type: 'annonce' as const }]
    let cours: number = an.solde_md
    const etapes: ReturnType<typeof cascade> = [...E]
    an.postes.forEach((x: any, i: number) => {
      etapes!.push({ libelle: x.poste.charAt(0).toUpperCase() + x.poste.slice(1), valeur: md(c, 'ca_tient.annonce.postes.' + i + '.montant_md', 1, { s: true, u: 'Md€', oppose: true }), de: cours, a: cours - x.montant_md, type: 'poste' })
      cours -= x.montant_md
    })
    etapes!.push({ libelle: 'Ce que nous avons pu vérifier', valeur: md(c, 'ca_tient.solde_2032_md', 1, { s: true, u: 'Md€' }), de: 0, a: g.ca_tient.solde_2032_md, type: 'verifie' })
    return etapes
  }

  function strict(c: any): Segment[] {
    const g = c.grille
    if (g.liste_a_part) return [SANS]
    const ct = g.ca_tient
    if (!ct.credite_au_seul_chiffre_md) return ['Identique : aucune économie créditée au seul chiffre du candidat']
    return [md(c, 'ca_tient.solde_strict_md', 1, { s: true, u: 'Md€' }), ' : sans les ', md(c, 'ca_tient.credite_au_seul_chiffre_md', 1, { u: 'Md€' }),
      ' d\'économies et de recettes créditées au seul chiffre du candidat, faute de repère ou de calcul possible']
  }

  function avecFragiles(c: any): Segment[] {
    const g = c.grille
    if (g.liste_a_part) return [SANS]
    const ct = g.ca_tient
    if (!ct.mesures_fragiles.length) return ['Aucune mesure juridiquement fragile']
    return [ax(c, 'avec_fragiles.libelle'), ' : ', md(c, 'ca_tient.solde_avec_fragiles_md', 1, { s: true, u: 'Md€' }), ' en 2032']
  }

  function chiffresFiables(c: any): Segment[] {
    const g = c.grille
    if (g.liste_a_part) return [SANS]
    const vr = g.il_dit_vrai
    if (vr.rien_a_verifier) {
      return [{ lettre: RIEN }, ' : ', md(c, 'il_dit_vrai.lignes_confrontees', 0),
        ' montant' + pluriel(vr.lignes_confrontees) + ' confronté' + pluriel(vr.lignes_confrontees) + ' à un repère, moins de 3']
    }
    return [{ mot: vr.lettre }, ' : ', nombre(vr.taux * 100, 1, { k: 'gpc:' + c.id + ':il_dit_vrai.taux', u: '%', calc: vr.calcul, tronque: true }), ' : ',
      md(c, 'il_dit_vrai.ecarts_md', 2, { u: 'Md€' }), ' d\'écarts qui enjolivent le programme, sur ',
      md(c, 'il_dit_vrai.montant_confronte_md', 1, { u: 'Md€' }), ' confrontés (', md(c, 'il_dit_vrai.lignes_confrontees', 0), ' lignes)']
  }

  function transparence(c: any): Segment[] {
    const tr = c.grille.transparence
    if (!tr) return [{ nul: 'Non trouvé' }]
    return [{ n: tr.oui, d: 0, k: 'g:' + c.id + ':transparence.oui' }, ' critère' + pluriel(tr.oui) + ' sur ', { n: tr.sur, d: 0, k: 'g:' + c.id + ':transparence.sur' }]
  }

  function listeFragiles(c: any): Segment[] {
    const g = c.grille
    if (g.liste_a_part) return [SANS]
    const ct = g.ca_tient
    if (!ct.mesures_fragiles.length) return ['Aucune']
    const s: Segment[] = []
    ct.mesures_fragiles.forEach((f: any, i: number) => {
      if (i) s.push(' ; ')
      s.push({ txt: f.mesure }, ' (', md(c, 'ca_tient.mesures_fragiles.' + i + '.montant_md', 1, { u: 'Md€' }), ')')
    })
    return s
  }

  // Un choix par élément, pour l'affichage en liste ; la page d'origine les séparait par un point-virgule.
  function choix(c: any): Segment[][] {
    const g = c.grille
    if (g.liste_a_part) return [[SANS]]
    const ct = g.ca_tient
    if (!ct.variantes_qui_changent_la_lettre.length) return [['Aucun choix de calcul ne change le résultat « Et le déficit ? »']]
    return ct.variantes_qui_changent_la_lettre.map((v: any, i: number) => {
      const s: Segment[] = [{ txt: v.variante }, ' : ', ax(c, 'choix.' + i + '.libelle_en_phrase')]
      if (ct.mesures_fragiles.length) s.push(' (avec les mesures fragiles : ', ax(c, 'choix.' + i + '.avec_fragiles.libelle_en_phrase'), ')')
      return s
    })
  }

  function phrase(c: any): Segment[] {
    const g = c.grille
    if (g.liste_a_part) return ['Liste à part : ', { txt: g.motif || '', liens: true }, '.']
    const vr = g.il_dit_vrai
    return ['Après vérification, le programme ', ax(c, 'libelle_en_phrase'),
      vr.rien_a_verifier ? ' ; trop peu de chiffres pour être vérifiés.' : ' ; ' + fmt(tronq(vr.taux * 100, 1), 1) + ' % des montants vérifiés enjolivent le programme.', ...reserves(c)]
  }

  // Les trois montants confrontés les plus élevés d'un candidat.
  function reperes(c: any): { intro: string, lignes: { m: any, i: number }[] } {
    const L: { m: any, i: number }[] = (c.lignes_verifiees || []).map((m: any, i: number) => ({ m, i })).filter((o: any) => o.m.compte_pour_il_dit_vrai)
    const val = (o: any) => (o.m.chiffre_candidat_md === null || o.m.chiffre_candidat_md === undefined) ? -Infinity : o.m.chiffre_candidat_md
    L.sort((a, b) => (val(b) - val(a)) || (a.i - b.i))
    if (!L.length) return { intro: 'Aucun montant confronté à un repère.', lignes: [] }
    const intro = L.length >= 3 ? 'Ses trois montants confrontés les plus élevés :' : L.length === 2 ? 'Ses deux seuls montants confrontés :' : 'Son seul montant confronté :'
    return { intro, lignes: L.slice(0, 3) }
  }

  // Piste « chiffre du candidat face au repère » : tracée seulement pour les montants confrontés.
  function barres(m: any): { ch: number, lo: number, hi: number, max: number } | null {
    const ch = m.chiffre_candidat_md
    const lo = m.repere_min_md
    const hi = m.repere_max_md
    if (!m.compte_pour_il_dit_vrai) return null
    if (ch === null || ch === undefined || lo === null || lo === undefined || ch < 0) return null
    const max = Math.max(ch, hi)
    if (!(max > 0)) return null
    return { ch, lo, hi, max }
  }

  const lignesFiche: [string, (c: any) => Segment[]][] = [
    ['Ce que le programme annonce', annonce], ['Et le déficit ? Ce que nous avons pu vérifier', caTient], ['D\'où vient l\'écart', ecart],
    ['Solde strict', strict], ['Avec les mesures juridiquement fragiles', avecFragiles], ['Chiffres fiables ?', chiffresFiables]
  ]

  // Échelle commune du graphique des soldes, en points de PIB.
  function echelle(avecAnnonce = true) {
    const moitie = CHEMIN / 2 / PT
    const entier = CHEMIN / PT
    const vals = [entier]
    grille.forEach((c) => {
      const ct = c.grille.ca_tient
      vals.push(ct.solde_2032_points, ct.solde_avec_fragiles_points)
      if (avecAnnonce && ct.annonce.solde_points !== null) vals.push(ct.annonce.solde_points)
    })
    let lo = Math.floor(Math.min(0, ...vals))
    let hi = Math.ceil(Math.max(0, ...vals))
    if (hi - lo < 2) hi = lo + 2
    return { lo, hi, moitie, entier, x: (v: number) => (v - lo) / (hi - lo) * 100 }
  }

  // « Les chiffres, un par un » : une ligne par candidat à tour de rôle, dans l'ordre des candidats reçu ;
  // lignes d'un même candidat dans l'ordre du fichier.
  function toutesLignes(candidats: any[]): { c: any, m: any, i: number }[] {
    const par: Record<string, { c: any, m: any, i: number }[]> = {}
    candidats.forEach((c) => { par[c.id] = (c.lignes_verifiees || []).map((m: any, i: number) => ({ c, m, i })) })
    const items: { c: any, m: any, i: number }[] = []
    const maxN = Math.max(0, ...candidats.map(c => par[c.id]!.length))
    for (let r = 0; r < maxN; r++) candidats.forEach((c) => { if (par[c.id]![r]) items.push(par[c.id]![r]!) })
    return items
  }

  // Sans verdict choisi, seules les lignes confrontées à un repère sont montrées, les autres comptées comme masquées.
  function compteLignes(n: number, tousConfondus: boolean, affichees: number, confrontees = false, masquees = 0): string {
    return n + (n > 1 ? ' lignes' : ' ligne') + (confrontees ? (n > 1 ? ' confrontées à un repère' : ' confrontée à un repère') : '') +
      (tousConfondus ? ', tous candidats confondus' : '') + (n > affichees ? ' ; ' + affichees + ' affichées' : '') +
      (masquees > 0 ? ' ; ' + masquees + (masquees > 1 ? ' autres lignes masquées' : ' autre ligne masquée') : '') + '.'
  }

  // « D'où l'on part » : les quatre chiffres de la situation de départ.
  function tuiles() {
    const P = D.situation_depart.precisions
    const E = D.meta.engagement_europeen
    const per = (x: any): string => x && x.periode ? (/^\d{4}-\d{2}-\d{2}$/.test(x.periode) ? 'au ' + x.periode.slice(8) + '/' + x.periode.slice(5, 7) + '/' + x.periode.slice(0, 4) : x.periode) : ''
    const K = 'r:situation_depart.precisions.'
    const val = (cle: string, d: number, u?: string): Nombre => ({ n: P[cle].valeur, d, u, k: K + cle + '.valeur', src: [P[cle].source] })
    return [
      { lab: 'Déficit public', valeur: val('deficit_pct_pib', 1), unite: '% du PIB', periode: per(P.deficit_pct_pib), source: P.deficit_pct_pib.source as string,
        sous: ['Prévision 2026 : ', val('deficit_2026_prevision_pct_pib', 1, '%')] as Segment[],
        jauge: { v: P.deficit_pct_pib.valeur as number, max: 7, repere: E.deficit_cible_pct_pib as number,
          legende: ['Repère : ', { n: E.deficit_cible_pct_pib, d: 0, u: '%', k: 'r:meta.engagement_europeen.deficit_cible_pct_pib', src: E.sources }, ' (engagement européen)'] as Segment[] },
        exp: 'Ce que l\'État, la Sécurité sociale et les collectivités dépensent de plus qu\'ils ne perçoivent en un an, rapporté à la richesse produite.' },
      { lab: 'Dette publique', valeur: val('dette_pct_pib', 1), unite: '% du PIB', periode: per(P.dette_pct_pib), source: P.dette_pct_pib.source as string,
        sous: ['Soit ', val('dette_mds', 1, 'Md€')] as Segment[],
        jauge: { v: P.dette_pct_pib.valeur as number, max: 140, repere: P.dette_2027_prevision_pct_pib.valeur as number,
          legende: ['Prévision 2027 : ', val('dette_2027_prevision_pct_pib', 1, '%')] as Segment[] },
        exp: 'Le stock des déficits passés. Il baisse en proportion du PIB seulement si le déficit passe sous le niveau qui la stabilise.' },
      { lab: 'Charge de la dette', valeur: val('charge_dette_mds', 0), unite: 'Md€', periode: per(P.charge_dette_mds), source: P.charge_dette_mds.source as string,
        sous: ['Prévue en 2027 : ', val('charge_dette_2027_mds', 0, 'Md€')] as Segment[],
        paire: [['2026', val('charge_dette_mds', 0, 'Md€')], ['2027', val('charge_dette_2027_mds', 0, 'Md€')]] as [string, Nombre][],
        exp: 'Les intérêts versés chaque année aux prêteurs. Elle augmente quand la dette grossit ou quand les taux montent.' },
      { lab: 'Taux d\'emprunt à 10 ans (OAT)', valeur: val('taux_oat10', 2), unite: '%', periode: per(P.taux_oat10), source: P.taux_oat10.source as string,
        sous: ['Écart avec l\'Allemagne : ', val('ecart_oat_bund_pb', 1, 'points de base')] as Segment[],
        paire: [['France', val('taux_oat10', 2, '%')], ['Allemagne', val('taux_bund10', 2, '%')]] as [string, Nombre][],
        exp: 'Le taux auquel l\'État emprunte sur dix ans. Il fixe le coût des nouvelles dettes ; l\'écart avec l\'Allemagne sert de repère du risque perçu par les prêteurs.' }
    ]
  }

  // Ce que l'axe « Et le déficit ? » additionne, et ce qu'il n'est pas.
  const sensAxe: string = AXE.meta.phrase_de_sens

  return {
    GM, CH, PT, CHEMIN, tous, grille, aPart, hors, comptes, sensAxe, AX, niveau, lignesNiveaux, ax, reserves,
    reponse, caTient, annonce, ecart, strict, avecFragiles, chiffresFiables, transparence, listeFragiles, choix,
    phrase, reperes, barres, lignesFiche, echelle, toutesLignes, compteLignes, tuiles, formule, cascade
  }
}
