// Ordre des candidats tiré au hasard à chaque visite, le même sur toutes les pages pendant la visite.
// La page servie les donne dans l'ordre reçu ; le tirage se fait à l'affichage.
const rangs = new Map<string, number>()

function rang(id: string): number {
  if (!rangs.has(id)) rangs.set(id, Math.random())
  return rangs.get(id)!
}

export function useOrdre() {
  const pret = ref(false)
  onMounted(() => { pret.value = true })
  function trier<T extends { id: string }>(liste: T[]): T[] {
    return pret.value ? [...liste].sort((a, b) => rang(a.id) - rang(b.id)) : liste
  }
  return { pret, trier }
}
