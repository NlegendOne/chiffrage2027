<script setup lang="ts">
import type { Segment, Nombre } from '~/utils/grille'

// Cascade de l'écart entre annoncé et vérifié : une ligne par étape, lue de haut en bas. La barre d'un poste part d'où
// s'arrête la précédente ; les montants sont ceux de la liste placée dessous. Affichage seul (choix de l'auteur du 16/12/2026).
const props = defineProps<{ etapes: { libelle: string, valeur: Segment, de: number, a: number, type: 'annonce' | 'poste' | 'verifie' }[] }>()
const bornes = computed(() => {
  const v = props.etapes.flatMap(e => [e.de, e.a]).concat(0)
  const lo = Math.min(...v), hi = Math.max(...v)
  return { lo, hi: hi === lo ? lo + 1 : hi }
})
const x = (v: number) => (v - bornes.value.lo) / (bornes.value.hi - bornes.value.lo) * 100
const barre = (e: { de: number, a: number }) => ({ left: x(Math.min(e.de, e.a)) + '%', width: 'max(2px, ' + Math.abs(x(e.a) - x(e.de)) + '%)' })
const estNombre = (s: Segment): s is Nombre => typeof s === 'object' && 'n' in s
</script>

<template>
  <figure class="cascade mb-4 max-w-xl" data-cascade>
    <figcaption class="mb-2 text-sm leading-relaxed text-muted">Du total annoncé au solde vérifié, poste par poste.</figcaption>
    <ol class="space-y-2.5">
      <li v-for="(e, i) in etapes" :key="i" :class="e.type === 'poste' ? '' : 'font-medium text-highlighted'">
        <p class="flex items-baseline justify-between gap-3 text-sm leading-snug">
          <span>{{ typo(e.libelle) }}</span>
          <span class="chiffre shrink-0 whitespace-nowrap"><N v-if="estNombre(e.valeur)" :v="e.valeur" /></span>
        </p>
        <div class="piste" aria-hidden="true">
          <i class="zero" :style="{ left: x(0) + '%' }" />
          <i class="barre" :class="[e.type, e.type === 'poste' && e.a > e.de ? 'hausse' : '']" :style="barre(e)" />
        </div>
      </li>
    </ol>
  </figure>
</template>

<style scoped>
.piste { position: relative; height: .625rem; margin-top: .25rem; border-radius: 2px; background: var(--piste); }
.piste > i { position: absolute; top: 0; bottom: 0; display: block; }
.zero { width: 0; top: -2px; bottom: -2px; border-left: 1px solid var(--ui-text-dimmed); }
.barre { border-radius: 2px; }
.barre.annonce { background: var(--annonce); }
.barre.verifie { background: var(--donnee); }
.barre.poste { background: var(--contexte); }
.barre.poste.hausse { background: transparent; border: 2px solid var(--contexte); box-sizing: border-box; }
</style>
