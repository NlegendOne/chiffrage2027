<script setup lang="ts">
import type { Nombre } from '~/utils/grille'

defineProps<{ v: Nombre, repere: string }>()
</script>

<template>
  <div class="px-6 py-7 sm:px-8">
    <p class="text-sm font-semibold uppercase tracking-wider text-muted">{{ repere }}</p>
    <p class="chiffre mt-2 text-6xl leading-none text-highlighted sm:text-7xl"><N :v="v" /></p>
    <p class="mt-3 text-pretty leading-relaxed text-default"><slot /></p>
  </div>
</template>
