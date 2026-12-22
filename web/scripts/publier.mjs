// Publication : écrit le plan du site dans la sortie de Nuxt (.output/public), puis remplace le contenu de site/,
// le dossier servi par Cloudflare (wrangler.jsonc), par cette sortie. Les versions datées (site/versions/, écrites par
// generation/site/publier.py) et les données ouvertes (site/donnees/, retirées par l'étape 6 bis de la chaîne et réécrites par
// l'étape 8) ne sont jamais touchées, et aucune adresse déjà publiée ne disparaît (contrôle 8).
import { cpSync, existsSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from 'node:fs'
import { dirname, join, relative, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const web = fileURLToPath(new URL('..', import.meta.url))
const sortie = join(web, '.output', 'public')
const site = join(web, '..', 'site')
const ORIGINE = 'https://chiffrage2027.fr'

const arret = (message) => { console.error('publier : ' + message); process.exit(1) }
if (!existsSync(join(sortie, 'index.html'))) arret('sortie absente (' + relative(web, sortie) + '), lancer nuxt generate d\'abord.')

// Repli pour les applications sans rendu serveur : ici, chaque page est écrite et 404.html répond au reste.
rmSync(join(sortie, '200.html'), { force: true })

const pages = []
;(function lister(dossier) {
  for (const nom of readdirSync(dossier)) {
    const chemin = join(dossier, nom)
    if (statSync(chemin).isDirectory()) lister(chemin)
    else if (nom === 'index.html') pages.push('/' + relative(sortie, dossier).split('\\').join('/'))
  }
})(sortie)
const adresses = pages.filter(p => !p.startsWith('/_')).map(p => p === '/' ? p : p + '/').sort()
const { date_generation: date } = JSON.parse(readFileSync(join(web, '.donnees', 'site.json'), 'utf8'))

// Date de chaque adresse du plan : celle du dernier changement de son texte visible (16/12/2026), et non le jour de la publication.
// Le code d'une page change à chaque construction (noms de fichiers à empreinte) sans qu'un mot change : on compare donc une
// empreinte du texte de <main>, du titre et de la description. Texte inchangé : la date de l'ancien plan est gardée ; texte changé
// ou adresse nouvelle : date de la publication. Les dates viennent de l'ancien plan, jamais de l'horloge : la chaîne rejouée sans
// rien changer réécrit le même plan.
const texteVisible = (html) => {
  const principal = (html.match(/<main[\s\S]*<\/main>/) || [''])[0]
  const titre = (html.match(/<title>([\s\S]*?)<\/title>/) || ['', ''])[1]
  const description = (html.match(/<meta name="description" content="([^"]*)"/) || ['', ''])[1]
  return (titre + ' | ' + description + ' | ' + principal.replace(/<(script|style|template)[\s\S]*?<\/\1>/g, ' ').replace(/<!--[\s\S]*?-->/g, ' ').replace(/<[^>]+>/g, ' '))
    .replace(/&nbsp;|&#160;|\u00a0|\u202f/g, ' ').replace(/\s+/g, ' ').trim()
}
const ancienPlan = existsSync(join(site, 'sitemap.xml')) ? readFileSync(join(site, 'sitemap.xml'), 'utf8') : ''
const anciennes = new Map([...ancienPlan.matchAll(/<loc>([^<]+)<\/loc><lastmod>([^<]+)<\/lastmod>/g)].map(m => [m[1], m[2]]))
let gardees = 0
const dates = new Map(adresses.map((a) => {
  const fichier = a.slice(1) + 'index.html'
  const avant = join(site, fichier), ancienne = anciennes.get(ORIGINE + a)
  const meme = ancienne && existsSync(avant) && texteVisible(readFileSync(avant, 'utf8')) === texteVisible(readFileSync(join(sortie, fichier), 'utf8'))
  if (meme) gardees++
  return [a, meme ? ancienne : date]
}))
for (const [a, d] of dates) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(d)) arret('plan du site : date illisible pour ' + a + ' : ' + d)
  if (d > date) arret('plan du site : date postérieure à la publication pour ' + a + ' : ' + d + ' > ' + date)
}
writeFileSync(join(sortie, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + adresses.map(a => '  <url><loc>' + ORIGINE + a + '</loc><lastmod>' + dates.get(a) + '</lastmod></url>\n').join('') + '</urlset>\n')
console.log('publier : plan du site, ' + adresses.length + ' adresses, ' + gardees + ' dont le texte visible n\'a pas changé gardent leur date')

// Heure du rendu remplacée par la date des données : deux générations des mêmes entrées donnent les mêmes fichiers.
const rendu = Date.parse(date + 'T00:00:00Z')
const HEURE = /("prerenderedAt":1[^}]*\},)\d{13}(?=,)/
if (!rendu) arret('date de génération illisible dans .donnees/site.json : ' + date)
;(function dater(dossier) {
  for (const nom of readdirSync(dossier)) {
    const chemin = join(dossier, nom)
    if (statSync(chemin).isDirectory()) dater(chemin)
    else if (nom.endsWith('.html')) {
      const html = readFileSync(chemin, 'utf8')
      if (!html.includes('"prerenderedAt"')) continue
      if (!HEURE.test(html)) arret('heure du rendu introuvable dans ' + relative(sortie, chemin))
      writeFileSync(chemin, html.replace(HEURE, '$1' + rendu))
    }
  }
})(sortie)
const builds = join(sortie, '_code', 'builds')
for (const f of [join(builds, 'latest.json'), ...readdirSync(join(builds, 'meta')).map(n => join(builds, 'meta', n))]) {
  writeFileSync(f, JSON.stringify({ ...JSON.parse(readFileSync(f, 'utf8')), timestamp: rendu }))
}

function fichiers(dossier, base = dossier, liste = []) {
  if (!existsSync(dossier)) return liste
  for (const nom of readdirSync(dossier)) {
    const chemin = join(dossier, nom)
    if (statSync(chemin).isDirectory()) fichiers(chemin, base, liste)
    else liste.push(relative(base, chemin).split('\\').join('/'))
  }
  return liste
}

// Licences du code tiers servi au navigateur : les paquets sont lus dans les cartes de sources de la construction (nuxt.config.ts),
// qui ne sont pas publiées. Les icônes Lucide sont écrites dans les pages et dans le code servi.
const nuxt = join(sortie, '_code')
const cartes = fichiers(nuxt).filter(f => f.endsWith('.map'))
if (!cartes.length) arret('cartes de sources absentes de la construction : la liste des licences ne peut pas être écrite')
const paquets = new Map([[join(web, 'node_modules', '@iconify-json', 'lucide'), '@iconify-json/lucide']])
for (const f of cartes) {
  for (const source of JSON.parse(readFileSync(join(nuxt, f), 'utf8')).sources || []) {
    const absolu = resolve(dirname(join(nuxt, f)), source)
    const i = absolu.lastIndexOf('/node_modules/')
    if (i < 0) continue
    const morceaux = absolu.slice(i + 14).split('/')
    const nom = morceaux[0].startsWith('@') ? morceaux[0] + '/' + morceaux[1] : morceaux[0]
    paquets.set(absolu.slice(0, i + 14) + nom, nom)
  }
  rmSync(join(nuxt, f))
}
const licences = [...paquets].sort((a, b) => a[1].localeCompare(b[1]) || a[0].localeCompare(b[0])).map(([dossier, nom]) => {
  const { version, license } = JSON.parse(readFileSync(join(dossier, 'package.json'), 'utf8'))
  const fichier = readdirSync(dossier).find(n => /^(licen[cs]e|copying)/i.test(n))
  return nom + ' ' + version + ', licence ' + (license || 'non déclarée') + '\n\n' + (fichier ? readFileSync(join(dossier, fichier), 'utf8').trim() : '(texte de licence absent du paquet)')
})
writeFileSync(join(sortie, 'licences-tiers.txt'), 'Code tiers servi au navigateur par chiffrage2027.fr (fichiers de /_code/ et icônes des pages), paquet par paquet, '
  + 'avec le texte de sa licence. Liste tirée de la construction du site (web/scripts/publier.mjs) : ' + licences.length + ' paquets.\n\n'
  + licences.join('\n\n' + '='.repeat(72) + '\n\n') + '\n')
// Fichiers de Nuxt nommés par leur empreinte : remplacés à chaque construction, ce ne sont pas des adresses publiées.
const GARDES = ['versions', 'donnees']
const courant = f => !GARDES.some(d => f.startsWith(d + '/')) && !/^_(code|nuxt)\//.test(f)   // /_nuxt/ : nom du même dossier jusqu'au 22/12/2026
const avant = fichiers(site).filter(courant)
// Morceaux de page qui cessent d'exister avec leur contenu : ce ne sont pas des adresses du plan du site. À nommer un par un, avec la date et la raison.
const MORCEAUX_RETIRES = [
  '_contenu/marine-tondelier.mesures.html' // 16/12/2026 : candidature retirée, fiche figée en texte, sans liste des mesures une par une
]
const disparues = avant.filter(f => !existsSync(join(sortie, f)) && !MORCEAUX_RETIRES.includes(f))
if (disparues.length) arret('contrôle 8 : adresses publiées qui disparaîtraient : ' + disparues.slice(0, 10).join(', '))
for (const d of GARDES) if (existsSync(join(sortie, d))) arret('la sortie de Nuxt ne doit rien écrire sous ' + d + '/')
for (const nom of existsSync(site) ? readdirSync(site) : []) if (!GARDES.includes(nom)) rmSync(join(site, nom), { recursive: true, force: true })
cpSync(sortie, site, { recursive: true })
console.log('publier : ' + adresses.length + ' pages au plan du site, sortie copiée dans ' + relative(web, site) + ' ; versions datées et données ouvertes gardées ; contrôle 8 : aucune adresse ne disparaît')
