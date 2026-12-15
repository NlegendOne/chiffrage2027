<script setup lang="ts">
// Affiche un texte du rapport, repris tel quel du générateur.
const props = defineProps<{ nom: string }>()
const { id, html } = await useFragment(props.nom)
// Parties repliées du rapport et des corrections : une ancre qui vise l'intérieur d'une partie l'ouvre avant le défilement,
// et l'impression les ouvre toutes, comme dans la page d'origine.
function versAncre() {
  const cible = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)))
  if (!cible) return
  let ouverte = false
  for (let x: HTMLElement | null = cible; x; x = x.parentElement) if (x instanceof HTMLDetailsElement && !x.open) { x.open = true; ouverte = true }
  if (ouverte) nextTick(() => cible.scrollIntoView())
}
// Page des corrections : le filtre par candidat (boutons et liste déroulante écrits par le générateur) masque les corrections qui ne nomment pas
// le candidat choisi, ouvre les corrections plus anciennes, masque les jours et les rubriques restés vides et annonce le nombre affiché.
function appliquer(racine: HTMLElement, c: string) {
  racine.querySelectorAll('.corr-puce').forEach(x => x.setAttribute('aria-pressed', String((x as HTMLElement).dataset.cand === c)))
  const liste = racine.querySelector<HTMLSelectElement>('.corr-choix')
  if (liste) liste.value = c
  const corrs = [...racine.querySelectorAll<HTMLDetailsElement>('details.corr:not(.corr-anciennes)')]
  corrs.forEach((d) => { d.hidden = !!c && (c === '_aucun' ? !!d.dataset.cands : !(' ' + (d.dataset.cands || '') + ' ').includes(' ' + c + ' ')) })
  corrs.forEach((d) => {
    const t = d.previousElementSibling as HTMLElement | null
    if (!t || t.matches('details.corr')) return
    let vide = true
    for (let x: Element | null = d; x && x.matches('details.corr'); x = x.nextElementSibling) if (!(x as HTMLElement).hidden) vide = false
    t.hidden = vide
  })
  racine.querySelectorAll<HTMLDetailsElement>('details.corr-anciennes').forEach((d) => {
    d.hidden = !!c && !d.querySelector('details.corr:not([hidden])')
    if (c) d.open = true
  })
  const premiere = racine.querySelector('.corr-filtre')?.nextElementSibling
  for (let r = premiere as HTMLElement | null; r; r = r.nextElementSibling as HTMLElement | null) {
    if (r.tagName !== premiere!.tagName) continue
    let vide = true
    for (let x = r.nextElementSibling as HTMLElement | null; x && x.tagName !== r.tagName; x = x.nextElementSibling as HTMLElement | null)
      if (!x.hidden && (x.matches('details.corr:not(.corr-anciennes)') || x.querySelector('details.corr:not([hidden])'))) vide = false
    r.hidden = vide
  }
  const compte = racine.querySelector<HTMLElement>('.corr-compte')
  const n = corrs.filter(d => !d.hidden).length
  if (compte) compte.textContent = c ? n + ' ' + (n > 1 ? compte.dataset.plusieurs : compte.dataset.un) : ''
}
function filtrer(ev: Event) {
  const cible = ev.target as HTMLElement
  const racine = cible.closest<HTMLElement>('.rapport')
  if (!racine) return
  if (ev.type === 'change' && cible.matches('.corr-choix')) appliquer(racine, (cible as HTMLSelectElement).value)
  const b = ev.type === 'click' ? cible.closest<HTMLElement>('.corr-puce') : null
  if (b) appliquer(racine, b.dataset.cand || '')
}
// Le nombre de corrections de chaque choix vient d'un attribut écrit par le générateur.
const nombres = () => document.querySelectorAll<HTMLOptionElement>('.corr-choix option[data-nb]').forEach((o) => { if (!o.dataset.fait) { o.textContent += ' (' + o.dataset.nb + ')'; o.dataset.fait = '1' } })
const toutOuvrir = () => document.querySelectorAll<HTMLDetailsElement>('.rapport details').forEach(d => { d.open = true })
onMounted(() => { const r = document.getElementById(id); r?.addEventListener('click', filtrer); r?.addEventListener('change', filtrer); nombres(); versAncre(); addEventListener('hashchange', versAncre); addEventListener('beforeprint', toutOuvrir) })
onBeforeUnmount(() => { removeEventListener('hashchange', versAncre); removeEventListener('beforeprint', toutOuvrir) })
</script>

<template>
  <!-- eslint-disable-next-line vue/no-v-html -->
  <div :id="id" class="rapport" v-html="html" />
</template>
