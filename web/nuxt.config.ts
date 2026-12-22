import { createHash } from 'node:crypto'
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { join, relative } from 'node:path'
import { fileURLToPath } from 'node:url'
import { typo } from './app/utils/typo.mjs'

// Identifiant de build tiré des entrées (données préparées, gabarits, dépendances) et non du hasard :
// deux générations des mêmes entrées donnent un site identique à l'octet près.
function empreinteDesEntrees() {
  const racine = fileURLToPath(new URL('./', import.meta.url))
  const empreinte = createHash('sha256')
  for (const entree of ['.donnees', 'app', 'public', 'nuxt.config.ts', 'package-lock.json'].map(e => join(racine, e)).filter(existsSync)) {
    const fichiers = statSync(entree).isDirectory()
      ? readdirSync(entree, { recursive: true, withFileTypes: true }).filter(f => f.isFile()).map(f => join(f.parentPath, f.name)).sort()
      : [entree]
    for (const f of fichiers) empreinte.update(relative(racine, f)).update(readFileSync(f))
  }
  return empreinte.digest('hex').slice(0, 16)
}

// Espaces insécables posées à la compilation dans le texte des gabarits, avec les règles du générateur Python :
// le texte entre les balises et la valeur des attributs entre guillemets, jamais la balise elle-même.
// Chaque interpolation passe par $typo (app/plugins/typo.ts) : un texte venu des données reçoit la même règle.
function typoGabarits() {
  const balise = /(<(?:"[^"]*"|'[^']*'|[^'">])*>)/
  return {
    name: 'typo-gabarits',
    enforce: 'pre' as const,
    transform(code: string, id: string) {
      if (!id.endsWith('.vue') || id.includes('node_modules')) return
      const debut = code.indexOf('<template>')
      const fin = code.lastIndexOf('</template>')
      if (debut < 0 || fin < 0) return
      const gabarit = code.slice(debut, fin).replace(/\{\{([\s\S]+?)\}\}/g, (_, expression) => '{{ $typo(' + expression.trim() + ') }}').split(balise)
        .map((morceau, i) => i % 2 ? morceau.replace(/"([^"]*)"/g, (_, valeur) => '"' + typo(valeur) + '"') : typo(morceau))
        .join('')
      return { code: code.slice(0, debut) + gabarit + code.slice(fin), map: null }
    }
  }
}

export default defineNuxtConfig({
  compatibilityDate: '2026-11-27',
  buildId: empreinteDesEntrees(),
  modules: ['@nuxt/ui'],
  css: ['~/assets/css/main.css'],
  telemetry: false,
  devtools: { enabled: false },
  // Cartes de sources du code servi, lues par scripts/publier.mjs pour la liste des licences, puis retirées : jamais publiées.
  sourcemap: { client: 'hidden', server: false },

  // Polices servies par le site, icônes embarquées : aucun appel à un service extérieur.
  ui: { fonts: false },
  // Le mode suit le réglage de l'appareil ; le choix fait au bouton n'est gardé dans le navigateur qu'une fois fait.
  colorMode: { preference: 'system', fallback: 'light', persistOnLoad: false },
  icon: {
    provider: { server: 'server', client: 'none' },
    fallbackToApi: false,
    serverBundle: { collections: ['lucide'] },
    // Les icônes des menus sont nommées dans des fichiers .ts : sans eux, elles manquent après une navigation interne.
    clientBundle: { scan: { globInclude: ['**/*.{vue,ts}'] } }
  },

  app: {
    // Dossier du code servi, renommé le 22/12/2026 : des navigateurs avaient gardé pour un an des réponses 404 sur des adresses de /_nuxt/
    // (règle de cache qui valait aussi pour les 404, reçues pendant une mise en ligne). De nouvelles adresses les débloquent.
    buildAssetsDir: '/_code/',
    head: {
      htmlAttrs: { lang: 'fr' },
      title: 'chiffrage2027.fr',
      meta: [
        { property: 'og:type', content: 'website' }, { property: 'og:locale', content: 'fr_FR' }, { property: 'og:site_name', content: 'chiffrage2027.fr' },
        // Image de partage sans chiffre (generation/site/image_partage.py) : un aperçu gardé en cache par un réseau ne se périme pas.
        // Le paramètre v change quand l'image change : LinkedIn et Facebook gardent une image par adresse.
        { property: 'og:image', content: 'https://chiffrage2027.fr/partage.png?v=2' }, { property: 'og:image:width', content: '2400' },
        { property: 'og:image:height', content: '1260' }, { property: 'og:image:type', content: 'image/png' },
        { property: 'og:image:alt', content: 'chiffrage2027.fr : les programmes des candidats à la présidentielle 2027, chiffrés et vérifiés' },
        { name: 'twitter:card', content: 'summary_large_image' }
      ],
      link: [
        { rel: 'icon', href: '/favicon.svg', type: 'image/svg+xml' },
        { rel: 'preload', href: '/polices/archivo.woff2', as: 'font', type: 'font/woff2', crossorigin: '' },
        { rel: 'preload', href: '/polices/libre-franklin.woff2', as: 'font', type: 'font/woff2', crossorigin: '' }
      ],
      // Les listes de candidats sont mélangées à chaque visite : elles restent masquées jusqu'au tirage, sauf sans script.
      script: [{ innerHTML: 'document.documentElement.classList.add("js")', tagPosition: 'head' }]
    }
  },

  experimental: {
    defaults: { nuxtLink: { trailingSlash: 'append' } },
    payloadExtraction: false
  },

  nitro: {
    // Une page, un seul rendu : la route sans barre finale écrirait le même fichier que la route avec barre,
    // en même temps, et le fichier pouvait garder la fin de l'autre rendu.
    prerender: { crawlLinks: true, routes: ['/', '/404.html'], ignore: [/^\/[^.]*[^/.]$/], failOnError: true }
  },

  vite: { plugins: [typoGabarits()] }
})
