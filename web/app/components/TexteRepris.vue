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
// Page des corrections : les boutons du filtre par candidat (écrits par le générateur) masquent les corrections qui ne nomment pas le candidat choisi,
// ouvrent les corrections plus anciennes et masquent les jours restés vides.
function filtrer(ev: Event) {
  const b = (ev.target as HTMLElement).closest<HTMLElement>('[data-cand]')
  const racine = b?.closest<HTMLElement>('.rapport')
  if (!b || !racine) return
  const c = b.dataset.cand || ''
  racine.querySelectorAll('[data-cand]').forEach(x => x.setAttribute('aria-pressed', String(x === b)))
  racine.querySelectorAll<HTMLDetailsElement>('details.corr').forEach((d) => { d.hidden = !!c && !(' ' + (d.dataset.cands || '') + ' ').includes(' ' + c + ' ') })
  racine.querySelectorAll<HTMLElement>('details.corr').forEach((d) => {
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
}
const toutOuvrir = () => document.querySelectorAll<HTMLDetailsElement>('.rapport details').forEach(d => { d.open = true })
onMounted(() => { document.getElementById(id)?.addEventListener('click', filtrer); versAncre(); addEventListener('hashchange', versAncre); addEventListener('beforeprint', toutOuvrir) })
onBeforeUnmount(() => { removeEventListener('hashchange', versAncre); removeEventListener('beforeprint', toutOuvrir) })
</script>

<template>
  <!-- eslint-disable-next-line vue/no-v-html -->
  <div :id="id" class="rapport" v-html="html" />
</template>
