<script setup lang="ts">
// Texte courant : un signe entre guillemets (« - ») reste sur une ligne, la coupure étant permise après un trait d'union.
const props = defineProps<{ t: string }>()
const morceaux = computed(() => typo(props.t).split(/(«\u00a0\S{1,2}\u00a0»)/))
</script>

<template>
  <template v-for="(m, i) in morceaux" :key="i"><span v-if="i % 2" class="whitespace-nowrap">{{ m }}</span><template v-else>{{ m }}</template></template>
</template>
