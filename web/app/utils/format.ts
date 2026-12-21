// Mise en forme des nombres et des dates : mêmes règles d'arrondi que les deux pages d'origine (aucun calcul sur les montants).
export const FINE = ' '
export const INSECABLE = ' '

export function grp(i: number | string): string {
  return String(i).replace(/\B(?=(\d{3})+(?!\d))/g, FINE)
}

export function fmt(v: number, dec = 0, sign = false): string {
  const p = Math.pow(10, dec)
  const r = Math.floor(Math.abs(v) * p + 0.5) / p
  const parts = r.toFixed(dec).split('.')
  const s = grp(parts[0]!) + (parts[1] ? ',' + parts[1] : '')
  if (r === 0) return s
  if (v < 0) return '-' + s
  return (sign ? '+' : '') + s
}

// Taux de « Chiffres fiables ? » : une décimale tronquée, jamais arrondie (règle d'affichage du 21/12/2026). v est en pour cent, à trois décimales au plus.
export function tronq(v: number, dec = 1): number {
  const q = Math.pow(10, dec)
  return Math.floor(Math.round(v * 1000) / (1000 / q)) / q
}

// Dizaine du montant arrondi à l'euro, symétrique (règle du 16/11/2026).
export function d10(v: number): number {
  const e = Math.floor(Math.abs(v) + 0.5)
  return (v < 0 ? -1 : 1) * Math.floor(e / 10 + 0.5)
}

export function eur10(v: number): string {
  const r = d10(v) * 10
  return r === 0 ? '0' : (r > 0 ? '+' : '-') + grp(Math.abs(r))
}

export function plage(lo: number, hi: number): string {
  const a = d10(lo) * 10
  const b = d10(hi) * 10
  return a === b ? grp(a) : (a === 0 ? '0' : grp(a)) + ' à ' + grp(b)
}

export function dfr(iso?: string | null): string {
  const m = /^(\d{4})-(\d{2})(?:-(\d{2}))?$/.exec(iso || '')
  return m ? (m[3] ? m[3] + '/' + m[2] + '/' + m[1] : m[2] + '/' + m[1]) : (iso || '')
}

const MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']

export function dLong(iso?: string | null): string {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '')
  if (!m) return dfr(iso)
  const j = parseInt(m[3]!, 10)
  return (j === 1 ? '1er' : String(j)) + ' ' + MOIS[parseInt(m[2]!, 10) - 1] + ' ' + m[1]
}

export function domaine(u: string): string {
  try {
    return new URL(u).hostname.replace(/^www\./, '')
  } catch {
    return ''
  }
}

export const ptu = (v: number) => Math.abs(v) >= 1.95 ? 'points de PIB' : 'point de PIB'

export function lire(o: any, chemin: string): any {
  return chemin.split('.').reduce((a, k) => (a === null || a === undefined) ? a : a[k], o)
}
