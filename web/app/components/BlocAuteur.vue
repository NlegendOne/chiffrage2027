<script setup lang="ts">
// « Qui a fait ce travail » : paragraphe repris tel quel des deux pages d'origine.
const { auteur } = useTextes()
</script>

<template>
  <!-- eslint-disable-next-line vue/no-v-html -->
  <p class="text-sm leading-relaxed text-muted [&>strong]:font-semibold [&>strong]:text-highlighted" v-html="auteur" />
</template>
