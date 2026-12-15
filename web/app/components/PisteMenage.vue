<script setup lang="ts">
import type { Barre } from '~/utils/simulateur'

// Barre d'un programme : le gain ou la perte du foyer. L'effet sur le déficit se lit en texte, sans barre (choix de l'auteur du 14/12/2026).
defineProps<{ piste: { barres: Barre[], zero: number } }>()
</script>

<template>
  <span class="relative block h-4" aria-hidden="true">
    <i class="absolute inset-x-0 top-0 h-3 rounded-sm bg-elevated" />
    <i v-for="(b, i) in piste.barres" :key="i" class="absolute top-0 h-3 rounded-xs" :class="b.clair ? 'hachure' : 'bg-(--donnee)'" :style="{ left: b.gauche + '%', width: b.largeur + '%' }" />
    <i class="absolute -top-1 h-5 w-0.5 -translate-x-1/2 bg-(--ui-text-highlighted)" :style="{ left: piste.zero + '%' }" />
  </span>
</template>
