// Prépare les entrées du site Nuxt à partir de la sortie du générateur Python (generation/site/construire_site.py).
// Rien n'est recalculé ni réécrit : les données, le moteur et les textes sont repris tels quels de cette sortie,
// qui reste la seule source contrôlée. Usage : node scripts/preparer.mjs [dossier de la sortie, par défaut .v1]
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { typo, typoProfond } from '../app/utils/typo.mjs'

const WEB = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const V1 = resolve(WEB, process.argv[2] || '.v1')
const SORTIE = join(WEB, '.donnees')
const PUBLIC = join(WEB, 'public')
const MOTEUR_REF = resolve(WEB, '../simulateur/moteur.js')

function arret(message) {
  console.error('preparer : ' + message)
  process.exit(1)
}
if (!existsSync(join(V1, 'le-budget', 'index.html'))) {
  arret('sortie du générateur introuvable dans ' + V1 + '.\n  Depuis la racine du dépôt : python3 -I generation/site/construire_site.py web/.v1')
}

const lire = chemin => readFileSync(join(V1, chemin), 'utf8')
const page = chemin => lire(join(chemin, 'index.html'))

function bloc(html, id) {
  const debut = '<script type="application/json" id="' + id + '">'
  const i = html.indexOf(debut)
  if (i < 0 || html.indexOf(debut, i + 1) >= 0) arret('bloc « ' + id + ' » absent ou en double')
  return html.slice(i + debut.length, html.indexOf('</script>', i))
}
function entre(html, debut, fin, quoi) {
  const i = html.indexOf(debut)
  const j = i < 0 ? -1 : html.indexOf(fin, i + debut.length)
  if (i < 0 || j < 0) arret('repère introuvable : ' + quoi)
  return html.slice(i + debut.length, j)
}
const sansBalises = h => h.replace(/<[^>]+>/g, '')
const decoder = s => s.replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')
const serre = h => decoder(sansBalises(h)).replace(/[\s\u00a0\u202f]+/g, '')

// ---- données : le bloc de la page « Le budget » et celui de « Et pour moi ? » doivent être le même
const budget = page('le-budget')
const pourMoi = page('et-pour-moi')
const brut = bloc(budget, 'donnees')
if (brut !== bloc(pourMoi, 'donnees')) arret('les deux pages ne portent pas le même jeu de données')
const jeu = JSON.parse(brut)
// Textes de l'axe « Et le déficit ? » (sorties/axe_deficit.json), lus tels quels par la page « Le budget ».
const axe = JSON.parse(bloc(budget, 'axe'))
const config = JSON.parse(bloc(budget, 'config'))

// ---- moteur du simulateur : celui de la page, identique à simulateur/moteur.js
const moteur = entre(pourMoi, '<script>/* Moteur du simulateur', '</script>', 'moteur du simulateur')
const sourceMoteur = '/* Moteur du simulateur' + moteur
if (existsSync(MOTEUR_REF) && readFileSync(MOTEUR_REF, 'utf8').trim() !== sourceMoteur.trim()) {
  arret('le moteur de la page diffère de simulateur/moteur.js')
}

// ---- textes fixes repris des deux pages
const auteur = entre(budget, '<p class="auteur">', '</p>', 'paragraphe « Qui a fait ce travail »')
if (auteur !== entre(pourMoi, '<p class="auteur">', '</p>', 'paragraphe « Qui a fait ce travail »')) arret('le paragraphe d\'auteur diffère entre les deux pages')

// ---- pages de texte : contenu repris tel quel, découpé pour la nouvelle mise en page
function meta(html) {
  return {
    titre: decoder(entre(html, '<title>', '</title>', 'titre')),
    description: decoder(entre(html, '<meta name="description" content="', '">', 'description')),
    titreCourt: decoder(entre(html, '<meta property="og:title" content="', '">', 'titre de partage')),
    // balisage schema.org écrit par le générateur dans l'en-tête de la page, repris tel quel (16/12/2026) ; absent sur la plupart des pages
    ...(html.includes('<script type="application/ld+json">') ? { jsonld: entre(html, '<script type="application/ld+json">', '</script>', 'balisage schema.org') } : {})
  }
}
// Le rapport finit par un script qui ouvre la partie repliée visée par une ancre : PageTexte.vue le fait elle-même.
const SCRIPT_ANCRE = /<script>\(function\(\)\{function o\(\)\{var h=decodeURIComponent\(location\.hash[\s\S]*?<\/script>\s*$/
function prose(html) {
  const debut = '<div class="wrap prose">'
  const i = html.indexOf(debut)
  const j = html.indexOf('</main>')
  if (i < 0 || j < 0) arret('contenu de page introuvable')
  const corps = html.slice(i + debut.length, j).replace(SCRIPT_ANCRE, '').trimEnd()
  if (!corps.endsWith('</div>') || corps.includes('<script')) arret('fin de contenu inattendue')
  return corps.slice(0, -'</div>'.length)
}
function tete(html, nom) {
  const t = entre(html, '<header class="site-tete wrap">', '</header>', 'en-tête de ' + nom)
  const chapo = t.match(/<p class="chapo">(.*?)<\/p>/s)
  const fil = t.match(/<\/h1>.*?<p class="fil">(.*?)<\/p>/s)
  return { h1: decoder(sansBalises(entre(t, '<h1>', '</h1>', 'titre de ' + nom))), chapo: chapo ? chapo[1] : null, fil: fil ? fil[1] : null }
}
function sommaire(html, niveaux) {
  const titres = []
  for (const m of html.matchAll(/<h([2-4]) id="([^"]+)"[^>]*>(.*?)<\/h\1>/gs)) {
    if (niveaux.includes(+m[1])) titres.push({ niveau: +m[1], id: m[2], texte: decoder(sansBalises(m[3])) })
  }
  return titres
}

const fragments = {}
const pages = {}
function verser(nom, chemin, extra = {}) {
  const html = page(chemin)
  pages[nom] = { chemin: '/' + chemin + '/', ...meta(html), ...extra }
  return html
}

{
  const html = verser('rapport', 'rapport')
  // Le rapport ouvre sur son titre et sa signature : ils vont dans l'en-tête de la page, comme le titre des autres pages de texte.
  const p = prose(html)
  const tete = p.match(/^\s*<h1[^>]*>(.*?)<\/h1>\s*<p>(.*?)<\/p>\s*/s)
  if (!tete) arret('titre du rapport introuvable')
  fragments.rapport = p.slice(tete[0].length)
  pages.rapport.h1 = decoder(sansBalises(tete[1]))
  pages.rapport.chapo = tete[2]
  pages.rapport.sommaire = sommaire(fragments.rapport, [2])
}
for (const nom of ['methode', 'corrections', 'annonces-modifiees', 'mentions-legales', 'en-bref', 'incoherences', 'signaler', 'qui-sommes-nous', 'donnees-et-code']) {
  const html = verser(nom, nom)
  fragments[nom] = prose(html)
  // Sections de niveau 2 dans le rapport, devenues des pages : leurs sous-titres montent d'un niveau, sans saut sous le titre de page.
  if (['corrections', 'incoherences'].includes(nom)) fragments[nom] = fragments[nom].replace(/<(\/?)h3\b/g, '<$1h2').replace(/<(\/?)h4\b/g, '<$1h3')
  Object.assign(pages[nom], tete(html, nom))
  pages[nom].sommaire = sommaire(fragments[nom], [2, 3]).filter(t => nom !== 'annonces-modifiees' || t.niveau === 3)
}
{
  const html = page('')
  const p = prose(html)
  const marque = '<h2 id="qui-est-candidat">Qui est candidat</h2>'
  if (!p.startsWith(marque)) arret('fiche « Qui est candidat » introuvable sur l\'accueil')
  fragments['qui-est-candidat'] = p.slice(marque.length)
  pages.accueil = { chemin: '/', ...meta(html), ...tete(html, 'accueil') }
  for (const nom of ['le-budget', 'et-pour-moi']) pages[nom] = { chemin: '/' + nom + '/', ...meta(lire(nom + '/index.html')) }
  // Grille lisible sans JavaScript (generation/pages/statique_budget.py), reprise telle quelle : relue par controle/pages/controle_statique.py.
  pages['le-budget'].statique = entre(lire('le-budget/index.html'), '<!--grille-statique-->', '<!--/grille-statique-->', 'grille statique de « Le budget »').trim()
}

// ---- glossaire des infobulles : définitions du rapport et verdicts de la méthode, repris tels quels
const glossaire = { termes: {}, verdicts: {} }
{
  const table = entre(fragments.rapport, '<h2 id="glossaire">', '</table>', 'glossaire du rapport')
  for (const m of table.matchAll(/<tr>\s*<td[^>]*>(.*?)<\/td>\s*<td[^>]*>(.*?)<\/td>\s*<\/tr>/gs)) glossaire.termes[decoder(sansBalises(m[1]))] = decoder(sansBalises(m[2]))
  if (Object.keys(glossaire.termes).length < 10) arret('glossaire du rapport incomplet')
  const methode = decoder(sansBalises(fragments.methode))
  const motifs = {
    'cohérent': /cohérent \(([^)]*)\)/, 'surestimé': /surestimé ou sous-estimé \(([^)]*)\)/, 'sous-estimé': /surestimé ou sous-estimé \(([^)]*)\)/,
    'à risque': /juridiquement fragile \(([^)]*)\)/, 'non vérifiable': /non vérifiable \(([^)]*)\)/,
    'favorable au solde': /«\sfavorable au solde\s» \(([^)]*)\)/, 'enveloppe': /«\senveloppe\s» \(([^)]*)\)/
  }
  for (const [verdict, motif] of Object.entries(motifs)) {
    const m = methode.match(motif)
    if (!m) arret('définition du verdict « ' + verdict + ' » introuvable dans la méthode')
    glossaire.verdicts[verdict] = m[1]
  }
}

// ---- candidats : adresse fixée par le générateur (bloc config), groupe lu dans le jeu de données
const parId = Object.fromEntries(jeu.candidats.map(c => [c.id, c]))
const adresses = config.fiches
const candidats = []
for (const [id, chemin] of Object.entries(adresses)) {
  const c = parId[id]
  if (!c) arret('candidat inconnu du jeu de données : ' + id)
  const slug = chemin.replace(/\//g, '')
  const html = page(slug)
  const p = prose(html)
  const mFiche = '<h2 id="fiche">La fiche</h2>'
  const mDetail = p.match(/<h2 id="detail">Le détail des calculs<\/h2><p class="fil">(.*?)<\/p>/s)
  if (!p.startsWith(mFiche) || !mDetail) arret('page candidat de forme inattendue : ' + slug)
  // « Les mesures, une par une » (candidat de la grille) : entre la fiche et le détail, écrite par le générateur.
  const mMesures = '<h2 id="mesures">Les mesures, une par une</h2>'
  const iMesures = p.indexOf(mMesures)
  if (iMesures > mDetail.index) arret('« Les mesures, une par une » après le détail : ' + slug)
  fragments[slug + '.fiche'] = p.slice(mFiche.length, iMesures < 0 ? mDetail.index : iMesures)
  if (iMesures >= 0) fragments[slug + '.mesures'] = p.slice(iMesures + mMesures.length, mDetail.index)
  fragments[slug + '.detail'] = p.slice(mDetail.index + mDetail[0].length)
  const g = c.grille || {}
  const groupe = g.retire ? 'retire' : g.liste_a_part === true ? 'a_part' : g.liste_a_part === false ? 'grille' : null
  // Taux de « Chiffres fiables ? » à l'autre bout des fourchettes : absent du jeu publié, repris tel quel de la tête de fiche du générateur.
  const verdicts = (html.match(/<div class="verdicts" id="verdicts">([\s\S]*?)<\/div>/) || [])[1] || ''
  const fiables = verdicts.split('<p>').find(x => serre(sansBalises(x)).startsWith(serre('Chiffres fiables ?'))) || ''
  const autreBout = decoder(sansBalises(fiables)).match(/\(([^()]*à l'autre bout de nos fourchettes)\)/)
  if (!groupe) arret('groupe indéterminé : ' + id)
  pages[slug] = {
    chemin, ...meta(html), candidat: id, filDetail: mDetail[1], filTete: tete(html, slug).fil,
    h1: decoder(entre(html, '</p><h1>', '</h1>', 'titre de ' + slug)),
    statutPage: decoder(sansBalises(entre(html, '<span class="statut">', '</span>', 'statut de ' + slug))),
    sommaireDetail: sommaire(fragments[slug + '.detail'], [3]),
    mesures: iMesures >= 0,
    autreBoutFiables: autreBout ? typo(autreBout[1]) : null,
    // Annexe de quelques paragraphes (candidat sans programme chiffré) : la page l'affiche en entier, sans repli.
    detailCourt: sansBalises(fragments[slug + '.detail']).length < 6000,
    // Liste à part : la phrase « En une phrase » de la fiche est parfois, mot pour mot, le motif déjà écrit dans « En bref ».
    phraseReprise: groupe === 'a_part' && serre(fragments[slug + '.fiche'].trim().split(/\n(?=<)/)[1] || '') === serre('En une phrase. Liste à part : ' + g.motif + '.')
  }
  candidats.push({ id, slug, chemin, groupe })
}
// Cartes de l'accueil du générateur : « Ce que le programme annonce » et « Et le déficit ? » (mention du calcul de l'auteur et
// réserves comprises) sont repris tels quels sur /candidats/.
{
  const accueil = page('')
  for (const c of candidats.filter(x => x.groupe === 'grille')) {
    const li = entre(accueil, '<li><a href="' + c.chemin + '"><span class="nom">', '</a></li>', 'carte de ' + c.slug + ' sur l\'accueil')
    const donnees = [...li.matchAll(/<span class="donnee"><b>(.*?)<\/b>\s*([^<]*)<\/span>/g)]
    const donnee = libelle => {
      const d = donnees.find(x => serre(x[1]) === serre(libelle))
      if (!d) arret('« ' + libelle + ' » absent de la carte de ' + c.slug + ' sur l\'accueil')
      return typo(decoder(d[2]))
    }
    c.carte = { annonce: donnee('Ce que le programme annonce'), deficit: donnee('Et le déficit ?') }
  }
}

// ---- jeux réduits : chaque page ne charge que ce qu'elle affiche
function sourcesDe(objet) {
  const ids = new Set(JSON.stringify(objet).match(/\bS\d{1,3}\b/g) || [])
  return jeu.sources.filter(s => ids.has(s.id))
}
const garder = (o, cles) => Object.fromEntries(cles.filter(k => k in o).map(k => [k, o[k]]))
const metaCommune = garder(jeu.meta, ['date_recherche', 'reference_pib', 'nombre_menages', 'engagement_europeen', 'niveaux_confiance_cas_types', 'grille'])

function syntheseCandidat(c) {
  const g = c.grille
  const r = garder(c, ['id', 'nom', 'parti', 'statut', 'date_version_programme', 'mention_programme'])
  if (!g) return { ...r, grille: null }
  r.grille = garder(g, ['liste_a_part', 'retire', 'motif', 'indicatif', 'documents_lus', 'transparence'])
  if (r.grille.transparence) r.grille.transparence = garder(g.transparence, ['oui', 'sur'])
  if (g.ca_tient) r.grille.ca_tient = g.ca_tient
  if (g.il_dit_vrai) r.grille.il_dit_vrai = g.il_dit_vrai
  return r
}
const synthese = { meta: metaCommune, situation_depart: { precisions: jeu.situation_depart.precisions }, candidats: jeu.candidats.map(syntheseCandidat) }
synthese.sources = sourcesDe(synthese)

function menagesCandidat(c) {
  const r = garder(c, ['id', 'nom', 'parti', 'statut', 'statut_date', 'date_version_programme', 'mention_programme', 'impact_cas_types', 'mesures_menages_non_chiffrables'])
  const g = c.grille
  r.grille = g ? { ...garder(g, ['liste_a_part', 'retire']), ...(g.ca_tient ? { ca_tient: garder(g.ca_tient, ['solde_2032_md', 'solde_avec_fragiles_md']) } : {}) } : null
  return r
}
const simulateur = { mesures: JSON.parse(bloc(pourMoi, 'mesures')), tsrc: JSON.parse(bloc(pourMoi, 'tsrc')), bsrc: JSON.parse(bloc(pourMoi, 'bsrc')) }
const menages = { meta: metaCommune, cas_types: jeu.cas_types, candidats: jeu.candidats.map(menagesCandidat) }
menages.sources = sourcesDe([menages, simulateur, 'S160 S87 S100'])

// ---- écriture
rmSync(SORTIE, { recursive: true, force: true })
mkdirSync(join(SORTIE, 'fragments'), { recursive: true })
rmSync(join(PUBLIC, '_contenu'), { recursive: true, force: true })
mkdirSync(join(PUBLIC, '_contenu'), { recursive: true })
const ecrire = (nom, objet) => writeFileSync(join(SORTIE, nom), JSON.stringify(objet))

// Les espaces insécables suivent les règles du générateur (typo), posées une fois ici sur les textes du jeu de données.
ecrire('jeu.json', typoProfond(jeu))
ecrire('synthese.json', typoProfond(synthese))
ecrire('axe.json', typoProfond(axe))
ecrire('menages.json', typoProfond(menages))
ecrire('simulateur.json', typoProfond(simulateur))
ecrire('textes.json', { auteur: typo(auteur) })
ecrire('glossaire.json', typoProfond(glossaire))
ecrire('pages.json', pages)
ecrire('site.json', { date_generation: config.date_generation, date_recherche: jeu.meta.date_recherche, candidats })
writeFileSync(join(SORTIE, 'moteur.mjs'), 'const module = { exports: {} };\n' + sourceMoteur.trim() + '\nexport default module.exports;\n')
// Le générateur pose sur chaque cellule l'intitulé de sa colonne (data-label) : sur petit écran, un tableau s'affiche en fiches,
// l'intitulé devant chaque valeur.
for (const [nom, html] of Object.entries(fragments)) if (/<td(?![^>]*data-label=)[\s>]/.test(html)) arret('cellule sans intitulé de colonne dans ' + nom)
for (const [nom, html] of Object.entries(fragments)) {
  writeFileSync(join(SORTIE, 'fragments', nom + '.html'), html)
  writeFileSync(join(PUBLIC, '_contenu', nom + '.html'), html)
}

rmSync(join(PUBLIC, 'polices'), { recursive: true, force: true })
cpSync(join(V1, 'polices'), join(PUBLIC, 'polices'), { recursive: true })
// site.css n'est plus lue par les pages, mais son adresse reste servie : aucune adresse publiée ne disparaît (contrôle 8).
for (const f of ['favicon.svg', 'robots.txt', 'llms.txt', 'site.css', 'partage.png']) cpSync(join(V1, f), join(PUBLIC, f))
// Fichiers de Nuxt nommés par leur empreinte ; textes du rapport chargés par les pages, à ne pas indexer seuls.
writeFileSync(join(PUBLIC, '_headers'), lire('_headers').trimEnd() + '\n\n/_nuxt/*\n  Cache-Control: public, max-age=31536000, immutable\n\n/_contenu/*\n  X-Robots-Tag: noindex\n')

console.log('preparer : état au %s, %d candidats dont %d avec une page, %d fragments, %d sources',
  jeu.meta.date_recherche, jeu.candidats.length, candidats.length, Object.keys(fragments).length, jeu.sources.length)
console.log('  polices : ' + readdirSync(join(PUBLIC, 'polices')).join(', '))
