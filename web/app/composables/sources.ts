import type { InjectionKey } from 'vue'

export interface Source { id: string, titre: string, auteur: string, date: string, url: string }

const CLE: InjectionKey<Record<string, Source>> = Symbol('sources')

// Chaque page fournit les sources de son jeu de données ; un seul panneau les affiche.
export function fournirSources(liste: Source[]): Record<string, Source> {
  const parId = Object.fromEntries(liste.map(s => [s.id, s]))
  provide(CLE, parId)
  return parId
}

export function useSources() {
  const parId = inject(CLE, {})
  const panneau = useState('panneau-sources', () => ({ ouvert: false, calc: '', sources: [] as Source[] }))
  function ouvrir(ids: string[] = [], calc = '') {
    panneau.value = { ouvert: true, calc, sources: ids.map(id => parId[id]).filter((s): s is Source => !!s) }
  }
  return { parId, panneau, ouvrir }
}
