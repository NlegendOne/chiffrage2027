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
const toutOuvrir = () => document.querySelectorAll<HTMLDetailsElement>('.rapport details').forEach(d => { d.open = true })
onMounted(() => { versAncre(); addEventListener('hashchange', versAncre); addEventListener('beforeprint', toutOuvrir) })
onBeforeUnmount(() => { removeEventListener('hashchange', versAncre); removeEventListener('beforeprint', toutOuvrir) })
</script>

<template>
  <!-- eslint-disable-next-line vue/no-v-html -->
  <div :id="id" class="rapport" v-html="html" />
</template>
