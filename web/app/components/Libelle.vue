<script setup lang="ts">
// Libellé suivi d'une icône d'information : l'icône reste sur la ligne du dernier mot, jamais seule à la ligne.
const props = defineProps<{ t: string }>()
const s = computed(() => typo(props.t))
const i = computed(() => s.value.lastIndexOf(' '))
</script>

<template>
  {{ s.slice(0, i + 1) }}<span class="whitespace-nowrap">{{ s.slice(i + 1) }}<slot /></span>
</template>
