<script setup lang="ts">
// Mot de l'axe « Chiffres fiables ? » : fiables, plutôt fiables, enjolivés, très enjolivés.
defineProps<{ l: string }>()
</script>

<template>
  <span class="inline-block whitespace-nowrap rounded px-2 py-0.5 text-sm font-semibold" :class="l === RIEN ? 'bg-elevated font-medium text-default' : 'text-highlighted ring ring-inset ring-(--ui-border-accented)'">{{ l === RIEN ? TROP_PEU : (MOTS[l] || l) }}</span>
</template>
