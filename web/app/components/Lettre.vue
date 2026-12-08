<script setup lang="ts">
// Pastille « trop peu de chiffres vérifiables » de « Chiffres fiables ? ». Les lettres de « Et le déficit ? » ne s'affichent plus.
defineProps<{ l: string, taille?: 'sm' | 'md' | 'lg' }>()
</script>

<template>
  <span v-if="l === RIEN" class="inline-block rounded bg-elevated px-2 py-0.5 text-sm font-medium text-default">{{ TROP_PEU }}</span>
  <span v-else class="titre inline-grid shrink-0 place-items-center rounded bg-primary font-extrabold text-inverted" :class="{ sm: 'size-6 text-sm', md: 'size-8 text-lg', lg: 'size-12 rounded-md text-3xl' }[taille || 'sm']">{{ l }}</span>
</template>
