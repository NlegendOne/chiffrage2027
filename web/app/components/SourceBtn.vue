<script setup lang="ts">
const props = defineProps<{ ids: (string | null | undefined)[], label?: string }>()
const { parId, ouvrir } = useSources()
const connus = computed(() => props.ids.filter((i): i is string => !!i && !!parId[i]))
const titre = computed(() => connus.value.length === 1 ? 'Source ' + connus.value[0] + ' : ' + parId[connus.value[0]!]!.titre : undefined)
</script>

<template>
  <button v-if="connus.length" type="button" class="aligne inline-flex cursor-pointer items-center gap-1 min-h-6 rounded bg-elevated px-1.5 py-0.5 text-xs font-medium text-muted outline-primary/40 hover:bg-accented hover:text-default focus-visible:outline-2" :aria-label="titre" :title="titre" @click="ouvrir(connus)">{{ label || 'Sources' }}</button>
</template>
