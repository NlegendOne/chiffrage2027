// Texte du rapport repris tel quel du générateur. Il est écrit dans la page à la génération ; le navigateur le relit
// dans la page servie, ou le demande au serveur quand on arrive par un lien interne. Il n'est jamais envoyé deux fois.
export async function useFragment(nom: string) {
  const id = 'fragment-' + nom.replace(/\./g, '-')
  const html = shallowRef('')
  if (import.meta.server) {
    const { readFile } = await import('node:fs/promises')
    const { resolve } = await import('node:path')
    html.value = await readFile(resolve(process.cwd(), '.donnees/fragments', nom + '.html'), 'utf8')
  } else {
    const servi = useNuxtApp().isHydrating ? document.getElementById(id) : null
    html.value = servi ? servi.innerHTML : await $fetch<string>('/_contenu/' + nom + '.html', { responseType: 'text' })
  }
  return { id, html }
}
