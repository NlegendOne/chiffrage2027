<script setup lang="ts">
import type { Segment } from '~/utils/grille'

// Le bilan que publie le programme : sa phrase et sa source, puis l'écart avec notre total, puis ce qui l'explique.
const props = defineProps<{ bloc: Segment[], etiquette?: boolean }>()
const x = computed(() => bilanEnDeux(props.bloc))
</script>

<template>
  <div v-if="x">
    <p v-if="etiquette" class="mb-1.5 text-sm font-semibold text-highlighted">{{ BILAN }}</p>
    <p class="max-w-xl leading-relaxed text-default"><Segments :parts="x.cite" /></p>
    <p v-if="x.retrouve" class="mt-2 flex items-center gap-1.5 text-sm text-muted"><UIcon name="i-lucide-check" class="size-4 shrink-0" />{{ x.retrouve }}</p>
    <template v-else-if="x.ecart">
      <p class="mt-3 flex flex-wrap items-baseline gap-x-2.5 text-sm text-muted">{{ ECART_BILAN }}<span class="chiffre text-xl text-highlighted"><N :v="x.ecart" /></span></p>
      <ul v-if="x.raisons.length > 1" class="mt-2 max-w-xl list-disc space-y-1 pl-5 text-sm leading-relaxed text-muted marker:text-dimmed">
        <li v-for="(r, i) in x.raisons" :key="i" class="first-letter:uppercase">{{ r }}</li>
      </ul>
      <p v-else-if="x.raisons.length" class="mt-1.5 max-w-xl text-sm leading-relaxed text-muted first-letter:uppercase">{{ x.raisons[0] }}</p>
    </template>
  </div>
</template>
