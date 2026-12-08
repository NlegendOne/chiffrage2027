// Exécute le script des deux pages d'origine hors navigateur, sur un faux document qui retient ce que la page écrit.
// Sert de référence au contrôle : la nouvelle présentation doit afficher les mêmes textes et les mêmes montants.
import vm from 'node:vm'

function fauxDocument(blocs) {
  const elements = new Map()
  function element(id) {
    const cible = { id, textContent: '', hidden: false, value: '', dataset: {}, open: false, checked: false, inert: false, min: '0', max: '0', ecouteurs: {}, historique: [] }
    let html = ''
    const muet = new Set(['setAttribute', 'removeAttribute', 'focus', 'scrollIntoView', 'appendChild', 'click', 'select', 'replaceWith', 'before', 'append', 'prepend'])
    return new Proxy(cible, {
      get(t, p) {
        if (p === 'innerHTML') return html
        if (p in t) return t[p]
        if (p === 'addEventListener') return (type, fn) => { (t.ecouteurs[type] ||= []).push(fn) }
        // Élément inséré après celui-ci (note des candidats retirés du simulateur) : gardé pour la comparaison.
        if (p === 'after') return (x) => { t.apres = x }
        if (p === 'querySelectorAll') return () => []
        if (p === 'querySelector' || p === 'closest' || p === 'getAttribute') return () => null
        if (muet.has(p)) return () => {}
        return undefined
      },
      set(t, p, v) {
        if (p === 'innerHTML') { html = String(v); t.historique.push(html) } else t[p] = v
        return true
      }
    })
  }
  const parId = (id) => {
    if (!elements.has(id)) elements.set(id, element(id))
    return elements.get(id)
  }
  const document = {
    getElementById: id => id in blocs ? { textContent: blocs[id] } : parId(id),
    querySelector: sel => parId('sel:' + sel),
    querySelectorAll: () => [],
    addEventListener() {},
    createElement: () => element('tmp'),
    activeElement: null,
    title: ''
  }
  return { document, parId }
}

function bloc(html, id) {
  const debut = '<script type="application/json" id="' + id + '">'
  const i = html.indexOf(debut)
  return html.slice(i + debut.length, html.indexOf('</script>', i))
}

function scriptPrincipal(html) {
  const debut = '<script>\n(function(){\n"use strict";\nconst D = JSON.parse('
  const i = html.indexOf(debut)
  if (i < 0) throw new Error('script principal de la page d\'origine introuvable')
  return html.slice(i + '<script>'.length, html.indexOf('</script>', i))
}

function contexte(document, hash) {
  const ctx = vm.createContext({ document, location: { hash: hash || '', href: 'https://chiffrage2027.fr/' }, navigator: {}, URL, console, setTimeout, clearTimeout })
  // Ordre « tiré au hasard » rendu fixe : la comparaison se fait candidat par candidat.
  vm.runInContext('var window = this; Math.random = () => 0.999999;', ctx)
  return ctx
}

function remplacerUneFois(source, avant, apres) {
  if (source.split(avant).length !== 2) throw new Error('motif attendu une fois dans la page d\'origine : ' + avant)
  return source.replace(avant, apres)
}

export function executerBudget(html) {
  const blocs = { donnees: bloc(html, 'donnees'), config: bloc(html, 'config'), axe: bloc(html, 'axe') }
  const { document, parId } = fauxDocument(blocs)
  // Toutes les lignes vérifiées d'un coup, au lieu de dix par dix.
  const source = remplacerUneFois(scriptPrincipal(html), 'const STEP = 10,', 'const STEP = 100000,')
  vm.runInContext(source, contexte(document))
  return {
    html: id => parId(id).innerHTML,
    comparer(a, b) {
      parId('cmp1').value = a
      parId('cmp2').value = b
      parId('cmp1').ecouteurs.change[0]()
      return parId('cmpOut').innerHTML
    },
    filtrer(candidat) {
      parId('fCand').value = candidat
      parId('fCand').ecouteurs.change[0]()
      return { cartes: parId('cards').innerHTML, compte: parId('cardCount').textContent, verdicts: parId('fVerd').innerHTML }
    },
    // Bouton « Afficher toutes les lignes » : bascule entre les lignes confrontées à un repère et toutes les lignes.
    basculer() {
      parId('cardTout').ecouteurs.click[0]()
      return { cartes: parId('cards').innerHTML, compte: parId('cardCount').textContent, bouton: parId('cardTout').textContent }
    }
  }
}

export function executerPourMoi(html, hash) {
  const blocs = Object.fromEntries(['donnees', 'mesures', 'tsrc', 'config', 'bsrc'].map(id => [id, bloc(html, id)]))
  const { document, parId } = fauxDocument(blocs)
  const ctx = contexte(document, hash)
  const moteur = html.slice(html.indexOf('<script>/* Moteur du simulateur') + '<script>'.length)
  vm.runInContext(moteur.slice(0, moteur.indexOf('</script>')), ctx)
  vm.runInContext(scriptPrincipal(html), ctx)
  const lire = () => ({
    res: parId('res').innerHTML, base: parId('baseLine').innerHTML, avert: parId('avertLog').innerHTML, tri: parId('tri').innerHTML,
    partage: parId('shareUrl').value, energie: parId('enSum').textContent
  })
  return {
    html: id => parId(id).innerHTML,
    apres: sel => parId('sel:' + sel).apres?.textContent ?? null,
    profil(id) {
      parId('synTabs').ecouteurs.click[0]({ target: { closest: () => ({ dataset: { syn: id } }) } })
      return parId('synBox').innerHTML
    },
    resultats: lire,
    trier() { parId('triBtn').onclick(); return lire() },
    aideLogement(coche) { parId('form').ecouteurs.change[0]({ target: { id: 'aideLog', checked: coche } }); return lire() },
    transmission(indicePalier, enfants) {
      parId('formT').ecouteurs.click[0]({ target: { closest: () => ({ dataset: { v: String(enfants) } }) } })
      parId('tp').value = String(indicePalier)
      parId('tp').ecouteurs.input.at(-1)()
      return parId('resT').innerHTML
    }
  }
}

// Texte d'un fragment HTML, comme le lirait un visiteur : sans les gabarits repliés ni les balises.
export function texte(html) {
  return html.replace(/<template[^>]*>[\s\S]*?<\/template>/g, '').replace(/<[^>]+>/g, '')
    .replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&amp;/g, '&')
}
export const compact = s => s.replace(/[\s  ]+/g, '')
