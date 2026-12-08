<script setup lang="ts">
// Texte du jeu de données : les identifiants de source (S12) deviennent des boutons qui ouvrent la source.
const props = defineProps<{ t: string }>()
const { parId } = useSources()
const morceaux = computed(() => props.t.split(/\b(S\d{1,3})\b/).map((m, i) => ({ m, source: i % 2 === 1 && !!parId[m] })))
</script>

<template>
  <template v-for="(x, i) in morceaux" :key="i"><SourceBtn v-if="x.source" :ids="[x.m]" :label="x.m" /><template v-else>{{ x.m }}</template></template>
</template>
