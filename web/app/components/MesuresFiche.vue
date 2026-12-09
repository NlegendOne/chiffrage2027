<script setup lang="ts">
// « Les mesures, une par une » : la liste écrite par le générateur (texte, montants, façons de compter), reprise telle quelle.
// Ce composant n'y ajoute que les filtres : par façon de compter et, quand les libellés en portent, par thème.
const props = defineProps<{ nom: string }>()
const { id, html } = await useFragment(props.nom)
const racine = ref<HTMLElement>()
function filtrer(ev: Event) {
  const bouton = (ev.target as HTMLElement).closest<HTMLButtonElement>('.filtres button')
  const r = racine.value
  if (!bouton || !r) return
  for (const b of bouton.parentElement!.querySelectorAll('button')) b.setAttribute('aria-pressed', String(b === bouton))
  const choix = (nom: string) => r.querySelector<HTMLElement>('.filtres[data-filtre="' + nom + '"] button[aria-pressed="true"]')?.dataset.v || ''
  const [facon, theme] = [choix('facon'), choix('theme')]
  for (const li of r.querySelectorAll<HTMLElement>('.mesures > li')) li.hidden = !!((facon && li.dataset.facon !== facon) || (theme && li.dataset.theme !== theme))
  const liste = r.querySelector<HTMLDetailsElement>('details.toutes')
  if (liste) liste.open = true
}
const toutOuvrir = () => racine.value?.querySelectorAll('details').forEach((d) => { d.open = true })
onMounted(() => addEventListener('beforeprint', toutOuvrir))
onBeforeUnmount(() => removeEventListener('beforeprint', toutOuvrir))
</script>

<template>
  <!-- eslint-disable-next-line vue/no-v-html -->
  <div :id="id" ref="racine" class="mesures-fiche" @click="filtrer" v-html="html" />
</template>
