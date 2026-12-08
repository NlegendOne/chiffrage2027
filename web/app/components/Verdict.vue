<script setup lang="ts">
const props = defineProps<{ categorie: string, libelle?: string, compact?: boolean }>()
const v = computed(() => VERDICTS.find(x => x[0] === props.categorie) || VERDICTS[5]!)
const contour = computed(() => props.categorie === 'favorable au solde')
const majuscule = (s: string) => s.charAt(0).toUpperCase() + s.slice(1)
</script>

<template>
  <span class="inline-flex items-center gap-2 font-semibold text-highlighted">
    <span class="inline-grid shrink-0 place-items-center rounded text-xs font-bold" :class="[compact ? 'size-5' : 'size-6', contour ? 'bg-default ring-2 ring-inset' : 'text-inverted']" :style="contour ? { color: 'var(--v-' + v[2] + ')' } : { background: 'var(--v-' + v[2] + ')' }" aria-hidden="true">{{ v[1] }}</span>
    <span :data-verdict="categorie">{{ majuscule(libelle || categorie) }}</span>
    <InfoBulle :titre="'Verdict : ' + (categorie === 'à risque' ? 'juridiquement fragile' : categorie)" :texte="definirVerdict(categorie)" libelle="Que veut dire ce verdict ?" />
  </span>
</template>
