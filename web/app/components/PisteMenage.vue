<script setup lang="ts">
import type { Barre } from '~/utils/simulateur'

// Barres d'un programme : le gain ou la perte du foyer et, en dessous, la facture du programme, sur sa propre échelle.
defineProps<{ piste: { barres: Barre[], zero: number }, facture?: Barre[] }>()
</script>

<template>
  <span class="relative block" :class="facture?.length ? 'h-8' : 'h-4'" aria-hidden="true">
    <i class="absolute inset-x-0 top-0 h-3 rounded-sm bg-elevated" />
    <i v-for="(b, i) in piste.barres" :key="i" class="absolute top-0 h-3 rounded-xs" :class="b.clair ? 'hachure' : 'bg-(--donnee)'" :style="{ left: b.gauche + '%', width: b.largeur + '%' }" />
    <i v-for="(b, i) in facture || []" :key="'f' + i" class="absolute top-5.5 h-2 rounded-xs" :class="b.clair ? 'bg-(--contexte)/40' : 'bg-(--contexte)'" :style="{ left: b.gauche + '%', width: b.largeur + '%' }" />
    <i class="absolute -top-1 h-5 w-0.5 -translate-x-1/2 bg-(--ui-text-highlighted)" :style="{ left: piste.zero + '%' }" />
  </span>
</template>
