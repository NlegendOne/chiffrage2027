// Contrôle « résultats inchangés » : compare le nouveau site aux deux pages d'origine (sorties du générateur Python, dossier .v1).
// 0. entrées : les données, le moteur et le rapport lus dans .v1 sont ceux que la chaîne de calcul a sortis (dossier sorties/) ;
// 1. logique : chaque texte de résultat produit par app/utils est comparé à celui de la page d'origine, rejouée sans navigateur ;
// 2. textes fixes : chaque texte de app/utils/textes.ts figure tel quel dans une page d'origine ;
// 3. site généré : chaque nombre affiché, relu par sa clé, vaut la donnée ; textes du rapport repris tels quels ; liens, ancres,
//    plan du site, document complet, typographie, icônes embarquées, aucun appel extérieur.
// Un écart arrête tout : node scripts/controle.mjs [dossier du site généré, .output/public par défaut]
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs'
import { join, relative } from 'node:path'
import { fileURLToPath } from 'node:url'
import { executerBudget, executerPourMoi, texte } from './origine.mjs'
import { sansInsecables, typo } from '../app/utils/typo.mjs'
import { fmt, lire } from '../app/utils/format.ts'
import { lireGrille, texteSegments } from '../app/utils/grille.ts'
import { creerSimulateur, montant, NIVEAUX, PALIERS_TRANSMISSION, STATUT_MENAGES } from '../app/utils/simulateur.ts'
import { T_BUDGET, T_MENAGES, T_SITE } from '../app/utils/textes.ts'

const web = fileURLToPath(new URL('..', import.meta.url))
const sortie = join(web, process.argv[2] || '.output/public')
const json = f => JSON.parse(readFileSync(join(web, '.donnees', f), 'utf8'))
const lit = f => readFileSync(join(web, f), 'utf8')
const D = json('jeu.json')
const AXE = json('axe.json')
const pages = json('pages.json')
const Moteur = (await import('../.donnees/moteur.mjs')).default

const ecarts = []
const comptes = {}
function verifier(famille, ok, detail) {
  comptes[famille] = (comptes[famille] || 0) + 1
  if (!ok) ecarts.push('[' + famille + '] ' + detail)
}
// Même texte à l'espace près : la typographie (insécables) ne compte pas.
const plat = s => texte(String(s)).replace(/&#x27;|&#39;/g, '\'').replace(/[\s  ]+/g, ' ').trim()
const serre = s => plat(s).replace(/ /g, '')
const pareil = (famille, a, b, ou) => verifier(famille, serre(a) === serre(b), ou + '\n   attendu : ' + plat(b).slice(0, 300) + '\n   obtenu  : ' + plat(a).slice(0, 300))
const contient = (famille, tout, partie, ou) => verifier(famille, serre(tout).includes(serre(partie)), ou + '\n   absent : ' + plat(partie).slice(0, 300))

// ---------- 0. Les entrées : sorties contrôlées de la chaîne de calcul ----------
// Ce que le site lit dans .v1 doit être ce que la chaîne a sorti et contrôlé : mêmes blocs de données que ses deux pages,
// même jeu de données, même moteur, et un rapport qui porte les nombres de sa source dans le même ordre.
{
  const racine = join(web, '..')
  const chaine = join(racine, 'sorties')
  const blocDe = (page, id) => (page.split('<script type="application/json" id="' + id + '">')[1] || '').split('</script>')[0]
  if (!existsSync(chaine)) verifier('entrées, blocs de données', false, 'sorties de la chaîne introuvables : sorties/')
  else {
    for (const [nom, ids] of [['le-budget', ['donnees', 'axe']], ['et-pour-moi', ['donnees', 'mesures', 'tsrc', 'bsrc']]]) {
      const sortie = readFileSync(join(chaine, 'pages', nom + '.html'), 'utf8')
      const lue = lit('.v1/' + nom + '/index.html')
      for (const id of ids) verifier('entrées, blocs de données', blocDe(sortie, id) !== '' && blocDe(sortie, id) === blocDe(lue, id), nom + ' : bloc « ' + id + ' » différent de celui de sorties/pages')
    }
    const bloc = JSON.parse(blocDe(lit('.v1/le-budget/index.html'), 'donnees'))
    // Les pages retirent des textes les codes de règles internes en fin de clause (« ; R93 ») : generation/pages/build_budget.py.
    const publie = JSON.stringify(JSON.parse(readFileSync(join(chaine, 'presidentielle2027_simulateur.json'), 'utf8'))).replace(/ ; R\d{1,3}(?:, R\d{1,3})*(?= ;|")/g, '')
    verifier('entrées, jeu de données', JSON.stringify(bloc) === publie, 'le bloc de données diffère du jeu publié par la chaîne')
    verifier('entrées, jeu de données', sansInsecables(JSON.stringify(D)) === sansInsecables(JSON.stringify(bloc)), '.donnees/jeu.json diffère du bloc de données')
    const axe = JSON.parse(blocDe(lit('.v1/le-budget/index.html'), 'axe'))
    verifier('entrées, axe « Et le déficit ? »', JSON.stringify(axe) === JSON.stringify(JSON.parse(readFileSync(join(chaine, 'axe_deficit.json'), 'utf8'))), 'le bloc de l\'axe diffère de sorties/axe_deficit.json')
    verifier('entrées, axe « Et le déficit ? »', sansInsecables(JSON.stringify(AXE)) === sansInsecables(JSON.stringify(axe)), '.donnees/axe.json diffère du bloc de l\'axe')
  }
  verifier('entrées, moteur', lit('.donnees/moteur.mjs').includes(readFileSync(join(racine, 'simulateur', 'moteur.js'), 'utf8').trim()), 'le moteur diffère de simulateur/moteur.js')
  const source = join(chaine, 'rapport', 'rapport.md')
  if (!existsSync(source)) verifier('entrées, nombres du rapport', false, 'source du rapport introuvable : sorties/rapport/rapport.md')
  else {
    // Adresses des liens, numéros de liste et filets de tableau ne sont pas du texte ; la signature datée est ajoutée par le générateur.
    // Le titre du rapport est sorti du texte par preparer.mjs pour l'en-tête de la page : il compte ici avec lui. Les lignes des parties
    // repliées (titre et résumé d'une correction, phrase de présentation d'une partie) sont ajoutées par le générateur : elles ne comptent pas.
    const nombres = t => plat(t).match(/\d+(?:[.,]\d+)?/g) || []
    const a = nombres(readFileSync(source, 'utf8').replace(/\]\([^)]*\)/g, ']').replace(/^\s*\d+\.\s/gm, ' ').replace(/^\s*\|?[\s:|-]+\|[\s:|-]*$/gm, ' '))
    const b = nombres(pages.rapport.h1 + ' ' + lit('.donnees/fragments/rapport.html').replace(/<span class="(?:corr-titre|corr-resume|partie-desc)">[^<]*<\/span>/g, ''))
    const i = a.findIndex((n, k) => n !== b[k])
    verifier('entrées, nombres du rapport', a.length === b.length && i < 0, a.length + ' nombres dans la source, ' + b.length + ' dans la page ; premier écart au rang ' + i + ' : ' + a[i] + ' / ' + b[i])
    comptes['entrées, nombres du rapport'] = a.length
  }
}

// ---------- 1. Le budget : logique face à la page d'origine ----------
const pageBudget = lit('.v1/le-budget/index.html')
const budget = executerBudget(pageBudget)
const g = lireGrille(D, AXE)
pareil('budget, phrase-réponse', texteSegments(g.reponse()), budget.html('answer'), 'réponse')

const fiches = budget.html('gCards')
for (const c of g.tous) contient('budget, « en une phrase »', fiches, 'En une phrase. ' + texteSegments(g.phrase(c)), c.id)

const lignesComparees = [...g.lignesFiche.map(l => l[1]), g.transparence, g.listeFragiles, c => g.choix(c).flatMap((s, i) => i ? [' ; ', ...s] : s)]
g.tous.forEach((a, i) => {
  const b = g.tous[(i + 1) % g.tous.length]
  const rangs = budget.comparer(a.id, b.id).split('<div class="cmp-row">').slice(2)
  verifier('budget, comparaison', rangs.length === lignesComparees.length, a.id + ' : ' + rangs.length + ' lignes')
  rangs.forEach((rang, k) => {
    const cellules = rang.split('<div class="cmp-c">').slice(1).map(x => x.replace(/^<span class="cn">.*?<\/span>/, ''))
    ;[a, b].forEach((c, n) => pareil('budget, comparaison', texteSegments(lignesComparees[k](c)), cellules[n], c.id + ', ligne ' + (k + 1)))
  })
})

const anciens = new Map()
const formules = new Map()
function releverCles(html) {
  for (const m of html.matchAll(/<(?:button|span)[^>]*data-k="([^"]+)"[^>]*data-calc="([^"]*)"/g)) formules.set(m[1], m[2])
  for (const m of html.matchAll(/<(?:button|span)[^>]*data-k="([^"]+)"(?: data-d="(\d+)" data-s="(\d)")?[^>]*>([^<]*)</g)) anciens.set(m[1] + '|' + (m[2] || '0') + '|' + (m[3] || '0'), m[4])
}
;['answer', 'gApart', 'gExplain', 'gCounts', 'gCards', 'chartAnnonce', 'needTxt', 'convGen', 'tiles'].forEach(id => releverCles(budget.html(id)))
for (const c of g.tous) {
  const n = (c.lignes_verifiees || []).length
  if (!n) continue
  const confrontees = c.lignes_verifiees.filter(m => m.compte_pour_il_dit_vrai)
  const d = budget.filtrer(c.id)
  pareil('budget, lignes vérifiées', g.compteLignes(confrontees.length, false, 100000, true, n - confrontees.length), d.compte, c.id + ', lignes confrontées seules')
  const cartesD = d.cartes.split('<article class="card vcard').slice(1)
  verifier('budget, lignes vérifiées', cartesD.length === confrontees.length && confrontees.every((m, i) => serre(cartesD[i]).includes(serre(m.mesure))), c.id + ' : lignes confrontées seules')
  const f = budget.basculer()
  pareil('budget, lignes vérifiées', T_BUDGET.confronteesSeules, f.bouton, c.id + ', bouton')
  releverCles(f.cartes)
  pareil('budget, lignes vérifiées', g.compteLignes(n, false, 100000), f.compte, c.id)
  pareil('budget, lignes vérifiées', T_BUDGET.toutesLesLignes, budget.basculer().bouton, c.id + ', bouton')
  const cartes = f.cartes.split('<article class="card vcard').slice(1)
  verifier('budget, lignes vérifiées', cartes.length === n, c.id + ' : ' + cartes.length + ' cartes pour ' + n + ' lignes')
  c.lignes_verifiees.forEach((m, i) => {
    const carte = cartes[i] || ''
    contient('budget, lignes vérifiées', carte, m.mesure, c.id + ' ' + i)
    const b = g.barres(m)
    const rb = /data-rb="([^"]*)"/.exec(carte)
    verifier('budget, piste du repère', b ? !!rb && rb[1] === [b.ch, b.lo, b.hi].join('|') : !rb, c.id + ' ' + i)
  })
}

// ---------- 2. Le simulateur : logique face à la page d'origine ----------
const pageMenages = lit('.v1/et-pour-moi/index.html')
const M = json('menages.json')
const sim = creerSimulateur(M, json('simulateur.json'), Moteur)
const ordre = sim.candidats.map(c => c.id)
const ids = (html, motif) => [...html.matchAll(motif)].map(m => m[1])
const valeurs = (html, attribut) => [...html.matchAll(new RegExp(attribut + '="(-?\\d+)"', 'g'))].map(m => +m[1])
const articles = html => html.split('<article class="crow" data-cid="').slice(1)

function comparerResultats(ancien, st, ou) {
  const r = sim.calculer(st, ordre)
  if (r.nonCalcule) { contient('simulateur, aide au logement', ancien.avert, T_MENAGES.aideLogement, ou); return }
  const partie = ancien.res.split('<div class="card none">')
  pareil('simulateur, ordre', r.lignes.map(l => l.id).join(' '), ids(partie[0], /<article class="crow" data-cid="([^"]+)"/g).join(' '), ou)
  pareil('simulateur, sans effet', r.sans.map(l => l.id).join(' '), ids(partie[1] || '', /<details data-nid="([^"]+)"/g).join(' '), ou)
  articles(partie[0]).forEach((art, i) => {
    const l = r.lignes[i]
    if (!l) return
    contient('simulateur, bloc du financement', partie[0].split('class="card fin"')[1] || '', l.nom + ' ' + l.financement, ou + ' ' + l.id)
    const o = ou + ' ' + l.id
    const bornes = montant(l.min, l.max)
    pareil('simulateur, montants', (bornes.length > 1 ? [l.min, l.max] : [l.min]).map(Math.round).join(' '), valeurs(art.split('<div class="cr-detail"')[0], 'data-g').join(' '), o)
    for (const t of [l.nom + ' ' + NIVEAUX[l.niveau], bornes.join(' à ') + ' €', l.factureCourte.avant + (l.factureCourte.montant || '') + (l.factureCourte.apres || ''), l.ver.texte, l.facture.texte,
      ...(l.facture.calcul || '').split(' ; '), l.facture.garde || '', l.mention || '', ...l.pastilles.map(x => 'Annoncé, non chiffrable : ' + x),
      ...l.mesures.map(m => m.lab + ' ' + NIVEAUX[m.niveau] + m.valeur)]) contient('simulateur, textes', art, t, o)
    verifier('simulateur, total joint', l.joint === art.includes('data-joint="1"'), o)
  })
  const sans = (partie[1] || '').split('<details data-nid="').slice(1)
  r.sans.forEach((x, i) => { for (const t of [x.nom, x.ver.texte, x.ver.mention || '', x.texte, ...x.pastilles]) contient('simulateur, sans effet', sans[i] || '', t, ou + ' ' + x.id) })
  const b = r.base
  contient('simulateur, situation de départ', ancien.base, 'revenu disponible ' + b.dispo + ' € = revenus nets ' + b.net + ' € + prime d\'activité ' + b.pa + ' € + allocations familiales ' + b.af + ' € - impôt sur le revenu ' + b.ir + ' €', ou)
  verifier('simulateur, lien de partage', ancien.partage.endsWith('#' + sim.code(st)), ou + ' : ' + ancien.partage + ' / ' + sim.code(st))
  pareil('simulateur, énergie', sim.resumeEnergie(st) + '. Modifier', ancien.energie, ou)
}

const codes = ['']
for (const [s, revenus] of [['snc', [1500, 2250, 4000]], ['sc', [3500, 6000]], ['re', [800, 1600, 3200]], ['in', [15000, 60000, 150000]]]) {
  revenus.forEach((a, i) => {
    codes.push('#c-' + s + '-s-e0-m0-a' + a + '-b0-g' + (i % 2) + '-go-l1000-f1900-y' + (i % 2) + '0')
    codes.push('#c-' + s + '-k-e' + (i + 1) + '-m' + (i % 2) + '-a' + a + '-b' + revenus[0] + '-g1-e10-l' + (i * 1500) + '-f' + (i * 2500) + '-y0' + (i % 2))
    codes.push('#c-' + s + '-k-e0-m0-a' + a + '-b0-g0-go-l50-f5000-y11')
  })
}
for (const code of codes) {
  const ancien = executerPourMoi(pageMenages, code)
  const st = sim.etatInitial()
  if (code) verifier('simulateur, lecture du lien', sim.lireCode(code, st), code)
  sim.normaliser(st)
  comparerResultats(ancien.resultats(), st, code || 'départ')
  st.tri = true
  comparerResultats(ancien.trier(), st, (code || 'départ') + ' trié')
  st.aideLog = true
  comparerResultats(ancien.aideLogement(true), st, (code || 'départ') + ' aide au logement')
}

const ancienMenages = executerPourMoi(pageMenages, '')
// Candidats retirés : absents du simulateur, nommés sous l'en-tête de la page.
pareil('simulateur, candidats retirés', '', ancienMenages.apres('.def-fac') || '', 'aucune note des candidats retirés en tête du simulateur')
// Le profil de transmission (C6) n'est plus un profil type : il se lit dans le bloc « Transmission », contrôlé plus bas.
for (const ct of M.cas_types.filter(x => x.id !== 'C6')) {
  const html = ancienMenages.profil(ct.id)
  const p = sim.profil(ct.id, ordre)
  const arts = articles(html)
  pareil('profils, ordre', p.lignes.map(l => l.id).join(' '), ids(html, /<article class="crow" data-cid="([^"]+)"/g).join(' '), ct.id)
  for (const t of [p.libelle, p.description, p.unite, T_MENAGES.profilsNote, p.sans.length ? 'Aucun effet chiffrable pour ce profil : ' + p.sans.join(', ') + '.' : '',
    p.nuls.length ? 'Ne change rien pour ce profil (moins de 5 € par an) : ' + p.nuls.join(', ') + '.' : '']) contient('profils, textes', html, t, ct.id)
  p.lignes.forEach((l, i) => {
    const art = arts[i] || ''
    const bornes = montant(l.min, l.max)
    pareil('profils, montants', (bornes.length > 1 ? [l.min, l.max] : [l.min]).map(Math.round).join(' '), valeurs(art, 'data-sg').join(' '), ct.id + ' ' + l.id)
    for (const t of [l.nom + ' ' + NIVEAUX[l.niveau], bornes.join(' à ') + ' €', l.factureCourte.avant + (l.factureCourte.montant || '') + (l.factureCourte.apres || ''), l.mention || '', l.confiance, l.hypotheses]) contient('profils, textes', art, t, ct.id + ' ' + l.id)
    verifier('profils, plus de barre du déficit', !art.includes('cr-ftrack'), ct.id + ' ' + l.id)
    contient('profils, bloc du financement', html.split('class="card fin"')[1] || '', l.nom + ' ' + l.financement, ct.id + ' ' + l.id)
  })
}

for (const [i, n] of [[0, 1], [10, 3], [28, 2], [36, 2], [40, 1], [50, 4], [PALIERS_TRANSMISSION.length - 1, 2], [37, 4]]) {
  const html = ancienMenages.transmission(i, n)
  const t = sim.transmission(PALIERS_TRANSMISSION[i], n, ordre)
  const ou = PALIERS_TRANSMISSION[i] + ' € à ' + n
  const arts = html.split('<article class="card cand" data-cid="').slice(1)
  pareil('transmission, ordre', t.lignes.map(l => l.id).join(' '), ids(html, /<article class="card cand" data-cid="([^"]+)"/g).join(' '), ou)
  contient('transmission, droits', html, 'Droits de succession aujourd\'hui : ' + t.droits + ' € au total pour ' + n + ' enfant' + (n > 1 ? 's' : '') + ' ' + T_MENAGES.transmissionBase, ou)
  t.lignes.forEach((l, k) => {
    pareil('transmission, montants', (l.valeurs.length > 1 ? [l.min, l.max] : [l.min]).join(' '), valeurs(arts[k] || '', 'data-tg').join(' '), ou + ' ' + l.id)
    for (const x of [l.nom, l.texte + ' ' + NIVEAUX[l.niveau], (l.valeurs.length > 1 ? 'de ' + l.valeurs.join(' à ') : l.valeurs[0]) + ' € de droits en moins']) contient('transmission, textes', arts[k] || '', x, ou + ' ' + l.id)
  })
  verifier('transmission, Villepin', !!t.villepinNonChiffrable === html.includes(T_MENAGES.villepinNonChiffrable.slice(0, 40)), ou)
  contient('transmission, textes', html, T_MENAGES.transmissionNote, ou)
}

// ---------- 3. Textes fixes : présents tels quels dans une page d'origine ----------
const origine = serre([pageBudget, pageMenages, lit('.v1/index.html')].join(' ').replace(/\\'/g, '\'').replace(/&amp;/g, '&').replace(/&quot;/g, '"'))
;(function parcourir(v, chemin) {
  if (typeof v === 'string') verifier('textes fixes', origine.includes(serre(v)), chemin + ' : « ' + v.slice(0, 120) + ' »')
  else if (v && typeof v === 'object') Object.entries(v).forEach(([k, x]) => parcourir(x, chemin + '.' + k))
})({ T_BUDGET, T_MENAGES, T_SITE }, 'textes')

// ---------- 4. Le site généré ----------
if (!existsSync(sortie)) {
  console.log('Site généré absent (' + relative(web, sortie) + ') : contrôles de logique seuls.')
} else {
  // Les copies datées (versions/) sont les pages publiées à leur date, dans leur présentation d'alors : elles ne se contrôlent pas ici
  // (scripts/publier.mjs vérifie qu'aucune ne disparaît).
  const fichiers = []
  ;(function lister(d) { for (const f of readdirSync(d)) { const p = join(d, f); if (p === join(sortie, 'versions')) continue; if (statSync(p).isDirectory()) lister(p); else fichiers.push(p) } })(sortie)
  const html = Object.fromEntries(fichiers.filter(f => f.endsWith('index.html') || f.endsWith('404.html')).map(f => ['/' + relative(sortie, f).replace(/index\.html$/, ''), readFileSync(f, 'utf8')]))
  const chemins = Object.keys(html)

  // Le plan du site liste chaque page, et rien d'autre.
  const plan = existsSync(join(sortie, 'sitemap.xml')) ? [...readFileSync(join(sortie, 'sitemap.xml'), 'utf8').matchAll(/<loc>https:\/\/chiffrage2027\.fr([^<]*)<\/loc>/g)].map(m => m[1]) : null
  if (plan) {
    const attendues = chemins.filter(c => c !== '/404.html' && !c.startsWith('/_'))
    verifier('plan du site', plan.length === attendues.length && attendues.every(c => plan.includes(c)), 'pages : ' + attendues.filter(c => !plan.includes(c)).join(', ') + ' ; plan : ' + plan.filter(c => !attendues.includes(c)).join(', '))
  }

  // Chaque page de l'ancien site existe encore, avec son titre.
  ;(function anciennes(d) {
    for (const f of readdirSync(d)) {
      const p = join(d, f)
      if (statSync(p).isDirectory()) anciennes(p)
      else if (f === 'index.html') {
        const chemin = '/' + relative(join(web, '.v1'), p).replace(/index\.html$/, '')
        verifier('pages gardées', chemin in html, chemin + ' manque')
        const titre = t => plat((/<title>([^<]*)<\/title>/.exec(t) || [])[1] || '')
        if (chemin in html) verifier('pages gardées', titre(html[chemin]) === titre(readFileSync(p, 'utf8')), chemin + ' : titre changé')
      }
    }
  })(join(web, '.v1'))

  // Les cartes de l'accueil d'origine : « Ce que le programme annonce » et « Et le déficit ? » sont sur /candidats/, mot pour mot ;
  // la mention du calcul de l'auteur est dans la tuile « Ce que nous avons pu vérifier » de la fiche si, et seulement si, la carte la porte.
  for (const m of lit('.v1/index.html').matchAll(/<li><a href="(\/[^"]+\/)"><span class="nom">([\s\S]*?)<\/a><\/li>/g)) {
    const donnees = [...m[2].matchAll(/<span class="donnee"><b>(.*?)<\/b>\s*([^<]*)<\/span>/g)].filter(d => serre(d[1]) !== serre('Chiffres fiables ?'))
    for (const d of donnees) contient('cartes des candidats', html['/candidats/'] || '', d[2], m[1] + ' ' + d[1])
    const deficit = donnees.find(d => serre(d[1]) === serre('Et le déficit ?'))
    if (deficit) {
      const tuile = (plat((html[m[1]] || '').replace(/<script[\s\S]*?<\/script>/g, '')).split('Ce que nous avons pu vérifier')[1] || '').split('Chiffres fiables ?')[0]
      verifier('cartes des candidats', !!tuile && serre(deficit[2]).includes(serre(T_SITE.calculAuteur)) === serre(tuile).includes(serre(T_SITE.calculAuteur)), m[1] + ' : mention du calcul de l\'auteur')
    }
  }

  // Le taux de « Chiffres fiables ? » à l'autre bout des fourchettes, écrit en tête de fiche par le générateur, est sur la fiche.
  for (const chemin of Object.keys(html).filter(c => existsSync(join(web, '.v1', c, 'index.html')))) {
    const bout = plat(lit(join('.v1', chemin, 'index.html')).replace(/<script[\s\S]*?<\/script>/g, '')).match(/\(([^()]*à l'autre bout de nos fourchettes)\)/)
    if (bout) contient('fiches, autre bout', html[chemin].replace(/<script[\s\S]*?<\/script>/g, ''), bout[1], chemin)
  }

  // Chaque nombre affiché porte la clé de sa donnée : il doit valoir la donnée, arrondie comme dans la page d'origine.
  const parId = Object.fromEntries(D.candidats.map(c => [c.id, c]))
  const cnt = { 'total': g.comptes.total, 'grille': g.comptes.grille, 'apart': g.comptes.apart, 'conf': g.comptes.conf, 'frag': g.comptes.frag, 'annonce_a': g.comptes.annoncentA }
  function donnee(cle) {
    const [genre, a, ...reste] = cle.split(':')
    const b = reste.join(':')
    if (genre === 'g') return lire(parId[a].grille, b)
    if (genre === 'gpc') return lire(parId[a].grille, b) * 100
    if (genre === 'r') return lire(D, a)
    if (genre === 'cnt') return a === 'axe' ? D.candidats.filter(c => c.grille && c.grille.liste_a_part === false && AXE.candidats[c.id].niveau === b).length : cnt[a]
    if (genre === 'lv') return parId[a].lignes_verifiees[+reste[0]][reste[1]]
    if (genre === 'need') return g.CHEMIN / g.PT
  }
  let memes = 0
  const formulesVues = new Set()
  for (const [chemin, page] of Object.entries(html)) {
    for (const m of page.matchAll(/<(?:span|button)([^>]*data-k="[^"]+"[^>]*)>([^<]*)</g)) {
      const attr = nom => (new RegExp(nom + '="([^"]*)"').exec(m[1]) || [])[1]
      const [k, d, s] = [attr('data-k'), +attr('data-d'), attr('data-s') === '1']
      const v = donnee(k)
      // Cascade de l'écart : un poste s'affiche par son effet sur le solde, soit le nombre du jeu au signe opposé.
      const oppose = attr('data-oppose') === '1'
      // Taux de « Chiffres fiables ? » : une décimale tronquée (règle d'affichage du 21/12/2026) ; ce taux doit porter la marque, et lui seul.
      const tronque = attr('data-tronque') === '1'
      verifier('nombres affichés', tronque === /:il_dit_vrai\.taux/.test(k), chemin + ' ' + k + ' : marque de troncature ' + (tronque ? 'en trop' : 'absente'))
      const q = Math.pow(10, d)
      const attendu = typeof v === 'number' ? fmt(tronque ? Math.floor(Math.round(v * 1000) / (1000 / q)) / q : (oppose ? -v : v), d, s) : null
      verifier('nombres affichés', attendu !== null && serre(m[2]) === serre(attendu), chemin + ' ' + k + ' : affiché « ' + m[2] + ' », donnée ' + v)
      const ancien = anciens.get(k + '|' + d + '|' + (s ? 1 : 0))
      // La formule d'un nombre est celle de la page d'origine, et aucun nombre n'en reçoit une nouvelle.
      const calcul = attr('data-calc')
      if (formules.has(k) || calcul !== undefined) {
        formulesVues.add(k)
        verifier('formules identiques à la page d\'origine', calcul !== undefined && formules.has(k) && serre(calcul) === serre(formules.get(k)), chemin + ' ' + k + ' : « ' + calcul + ' » au lieu de « ' + formules.get(k) + ' »')
      }
      if (ancien !== undefined) { memes++; verifier('nombres identiques à la page d\'origine', serre(ancien) === serre(m[2]), chemin + ' ' + k + ' : « ' + m[2] + ' » au lieu de « ' + ancien + ' »') }
    }
  }
  verifier('nombres identiques à la page d\'origine', memes > 100, 'seulement ' + memes + ' nombres rapprochés')
  for (const k of formules.keys()) verifier('formules de la page d\'origine gardées', formulesVues.has(k), k + ' : formule absente du site')

  // Textes du rapport repris tels quels.
  const fragments = { 'rapport': '/rapport/', 'methode': '/methode/', 'corrections': '/corrections/', 'annonces-modifiees': '/annonces-modifiees/', 'mentions-legales': '/mentions-legales/', 'qui-est-candidat': '/candidats/' }
  for (const c of json('site.json').candidats) { fragments[c.slug + '.fiche'] = c.chemin; fragments[c.slug + '.detail'] = c.chemin }
  // « Les mesures, une par une » : tout candidat de la grille l'a, aucun autre ; son texte est celui du générateur.
  for (const c of json('site.json').candidats) {
    const a = existsSync(join(web, '.donnees/fragments/' + c.slug + '.mesures.html'))
    verifier('mesures une par une', a === (c.groupe === 'grille'), c.slug + ' : liste ' + (a ? 'présente hors grille' : 'absente'))
    if (a) fragments[c.slug + '.mesures'] = c.chemin
  }
  for (const [nom, chemin] of Object.entries(fragments)) verifier('textes du rapport', (html[chemin] || '').includes(lit('.donnees/fragments/' + nom + '.html').trim()), nom + ' absent ou modifié dans ' + chemin)
  // Le titre et la signature du rapport s'affichent dans l'en-tête de sa page, avant le texte.
  {
    const page = html['/rapport/'] || ''
    const i = page.indexOf('>' + pages.rapport.h1 + '</h1>')
    const j = page.indexOf('>' + pages.rapport.chapo + '</p>')
    verifier('textes du rapport', i > 0 && j > i && page.indexOf(lit('.donnees/fragments/rapport.html').trim()) > j, 'titre ou signature du rapport absents de /rapport/, ou après le texte')
  }

  // Fiche d'un candidat : le tableau de résultats du rapport (et, pour la liste à part, la phrase « En une phrase ») reste dans la
  // page mais est masqué à l'écran quand la page l'affiche déjà plus haut (main.css). Candidat de la grille : le tableau, deuxième
  // élément de la fiche depuis que la phrase n'y est plus (.sans-resultat), dont chaque ligne est dans les chiffres clefs ou
  // « Le résultat en détail ». Liste à part : le tableau (.sans-tableau), dont « En bref » donne les lignes, et la phrase aussi quand
  // elle est mot pour mot celle d'« En bref » (.sans-rappel) : deuxième et troisième éléments. Candidature retirée : rien n'est masqué.
  {
    const regles = [
      '.sans-resultat .rapport > p:first-child + .tableau { display: none; }',
      '.sans-rappel .rapport > p:nth-child(2), .sans-rappel .rapport > p:nth-child(2) + .tableau { display: none; }',
      '.sans-tableau .rapport > p:nth-child(2) + .tableau { display: none; }'
    ]
    for (const regle of regles) verifier('fiches, rappel masqué', lit('app/assets/css/main.css').includes(regle), 'règle de masquage absente ou changée dans main.css : ' + regle)
    const parLibelle = Object.fromEntries(g.lignesFiche)
    const visibles = [
      ['Ce que le programme annonce', parLibelle['Ce que le programme annonce']], ['Et le déficit ?', parLibelle['Et le déficit ? Ce que nous avons pu vérifier']],
      ['Avec les mesures juridiquement fragiles', parLibelle['Avec les mesures juridiquement fragiles']], ['Solde strict', parLibelle['Solde strict']],
      ['Chiffres fiables ?', parLibelle['Chiffres fiables ?']], ['Transparence', g.transparence]
    ]
    const nombres = t => plat(t).match(/\d+(?:[.,]\d+)?/g) || []
    for (const f of json('site.json').candidats) {
      const c = D.candidats.find(x => x.id === f.id)
      const resultat = /class="[^"]*\bsans-resultat\b/.test(html[f.chemin] || '')
      const tout = /class="[^"]*\bsans-rappel\b/.test(html[f.chemin] || '')
      const tableau = /class="[^"]*\bsans-tableau\b/.test(html[f.chemin] || '')
      const dansGrille = !!c.grille && c.grille.liste_a_part === false
      const aPart = !!c.grille && c.grille.liste_a_part === true
      const masques = [resultat, tout, tableau].filter(Boolean).length
      verifier('fiches, rappel masqué', dansGrille ? resultat && masques === 1 : aPart ? (tout || tableau) && masques === 1 : !masques, f.slug + ' : masquage inattendu (' + (resultat ? 'tableau de résultats' : tout ? 'phrase et tableau' : tableau ? 'tableau' : 'aucun') + ')')
      if (!masques) continue
      // Liste à part : les trois lignes « Sans objet » du tableau masqué ne sont plus redites dans « En bref » ; l'étiquette de statut,
      // en tête de page, doit les porter.
      if (aPart) verifier('fiches, rappel masqué', /Liste à part\s*:\s*signe du solde non établi/.test(sansInsecables(plat(html[f.chemin] || ''))), f.slug + ' : étiquette « Liste à part : signe du solde non établi » absente')
      // Liste à part, depuis le 09/12/2026 : la fiche de la page est rangée en trois rubriques par le générateur, sans la phrase
      // « En une phrase » ni le tableau des résultats ; il n'y a plus rien à masquer, donc plus rien à rapprocher.
      if (aPart) {
        const fiche = lit('.donnees/fragments/' + f.slug + '.fiche.html')
        verifier('fiches, rappel masqué', fiche.trim().startsWith('<p><strong>') && !fiche.includes('<table') && !/En une phrase/.test(fiche) && /Ce qu'(il|elle) propose/.test(fiche) && fiche.includes('Pourquoi nous ne pouvons pas chiffrer') && fiche.includes('Ce que nous avons vérifié'), f.slug + ' : fiche de la liste à part de forme inattendue')
        continue
      }
      const elements = lit('.donnees/fragments/' + f.slug + '.fiche.html').trim().split(/\n(?=<(?:p|div|ul|ol|h[1-6]|blockquote|hr)\b)/)
      if (tout) pareil('fiches, rappel masqué', elements[1] || '', 'En une phrase. ' + texteSegments(g.phrase(c)), f.slug + ' : deuxième élément de la fiche')
      const masque = elements[resultat ? 1 : 2] || ''
      const rangs = [...masque.matchAll(/<tr>\s*<td[^>]*>(.*?)<\/td>\s*<td[^>]*>(.*?)<\/td>\s*<\/tr>/gs)]
      verifier('fiches, rappel masqué', (elements[0] || '').startsWith('<p>') && masque.startsWith('<div class="tableau">'), f.slug + ' : ' + (resultat ? 'deuxième' : 'troisième') + ' élément')
      // Liste à part : le tableau du rapport n'a ni l'annonce ni le solde strict ; chaque ligne se lit à son libellé.
      verifier('fiches, rappel masqué', rangs.length === (aPart ? 4 : visibles.length), f.slug + ' : troisième élément, ' + rangs.length + ' lignes')
      rangs.forEach(r => {
        const [libelle, ligne] = visibles.find(v => v[0] === plat(r[1])) || ['', () => []]
        const segments = ligne(c)
        const affiche = texteSegments(segments)
        const tete = typeof segments[0] === 'object' && ('lettre' in segments[0] || 'mot' in segments[0] || 'ax' in segments[0]) ? texteSegments([segments[0]]) : ''
        const manque = nombres(r[2]).filter(n => !nombres(affiche).includes(n))
        // Liste à part : la ligne masquée est, mot pour mot, celle qu'affiche « En bref ».
        const ok = aPart ? serre(r[2]) === serre(affiche) : !manque.length && serre(r[2]).toLowerCase().startsWith(serre(tete).toLowerCase())
        verifier('fiches, rappel masqué', plat(r[1]) === libelle && ok, f.slug + ', « ' + plat(r[1]) + ' » : ' + plat(r[2]) + ' / affiché : ' + plat(affiche).slice(0, 200))
      })
    }
  }

  // Cache : une règle de _headers vaut aussi pour une réponse 404, reçue pendant une mise en ligne ; une durée longue bloquerait un visiteur.
  const entetes = readFileSync(join(sortie, '_headers'), 'utf8')
  const durees = [...entetes.matchAll(/max-age=(\d+)/g)].map(m => Number(m[1]))
  verifier('cache sans durée longue', !/immutable/.test(entetes) && durees.every(d => d <= 86400), 'durées lues : ' + durees.join(', '))
  verifier('cache, code du site toujours revalidé', !/\/_code/.test(entetes), '_headers')

  // Icônes : chacune de celles que nomment les gabarits est dans le paquet servi au navigateur, sans quoi elle manque après une navigation interne.
  const sources = (function lister(dossier) {
    return readdirSync(dossier, { withFileTypes: true }).flatMap(f => f.isDirectory() ? lister(join(dossier, f.name)) : /\.(vue|ts)$/.test(f.name) ? [join(dossier, f.name)] : [])
  })(join(web, 'app'))
  const paquet = readdirSync(join(sortie, '_code')).filter(f => f.endsWith('.js')).map(f => readFileSync(join(sortie, '_code', f), 'utf8')).join('\n')
  for (const nom of new Set(sources.flatMap(f => [...readFileSync(f, 'utf8').matchAll(/i-lucide-([a-z0-9-]+)/g)].map(m => m[1])))) {
    verifier('icônes dans le paquet client', paquet.includes('"' + nom + '":{'), 'i-lucide-' + nom)
  }

  // Liens internes et ancres.
  const idsDe = Object.fromEntries(chemins.map(c => [c, new Set([...html[c].matchAll(/\sid="([^"]+)"/g)].map(m => m[1]))]))
  for (const [chemin, page] of Object.entries(html)) {
    for (const m of page.matchAll(/<a\s[^>]*href="([^"]+)"/g)) {
      const lien = m[1].replace(/&amp;/g, '&')
      if (/^(https?:|mailto:)/.test(lien)) continue
      const [avant, ancre] = lien.split('#')
      const cible = avant ? avant.split('?')[0] : chemin
      verifier('liens internes', cible in html || existsSync(join(sortie, cible)), chemin + ' → ' + lien)
      if (ancre && cible in html) verifier('ancres', idsDe[cible].has(decodeURIComponent(ancre)), chemin + ' → ' + lien)
    }
    // Typographie, forme et appels extérieurs.
    // La grille sans JavaScript de « Le budget » (<noscript>) est relue caractère pour caractère par controle/pages/controle_statique.py,
    // qui veut ses espaces ordinaires : elle n'entre pas dans le contrôle des espaces insécables.
    const visible = page.slice(page.indexOf('<body')).replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, ' ').replace(/<[^>]*>/g, '\u0001')
    const visibleTypo = page.slice(page.indexOf('<body')).replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>|<noscript>[\s\S]*?<\/noscript>/g, ' ').replace(/<[^>]*>/g, '\u0001')
    verifier('document complet', page.endsWith('</body></html>') && page.indexOf('</html>') === page.length - 7, chemin + ' : fin de document inattendue « ' + page.slice(-24) + ' »')
    verifier('aucun tiret cadratin', !visible.includes('—'), chemin)
    const fautes = visibleTypo.split('\u0001').filter(t => t !== typo(t))
    verifier('espaces insécables', !fautes.length, chemin + ' : « ' + (fautes[0] || '').slice(0, 80) + ' »')
    verifier('aucun appel extérieur', !/<(script|link|img|iframe)[^>]+(src|href)="https?:\/\/(?!chiffrage2027\.fr)/.test(page) && !/api\.iconify|fonts\.googleapis|fonts\.gstatic/.test(page), chemin)
    verifier('aucun lien d\'agrégateur ni d\'artefact', !/votons-2027\.fr|france-vote\.fr\/candidats|selectra\.info|ifrap\.org\/comparateurs|claude\.ai\/artifact/.test(page), chemin)
    verifier('aucun texte de travail', !/\b(TODO|FIXME|lorem ipsum)\b|\bv\d+\.\d+\b/i.test(visible), chemin)
  }
}

Object.entries(comptes).forEach(([famille, n]) => console.log(String(n).padStart(6) + '  ' + famille))
if (ecarts.length) {
  console.error('\n' + ecarts.length + ' écart(s) :\n' + ecarts.slice(0, 40).join('\n'))
  process.exit(1)
}
console.log('\nContrôle conforme : ' + Object.values(comptes).reduce((a, b) => a + b, 0) + ' vérifications, 0 écart.')
