<script setup lang="ts">
import type { Niveau } from '~/utils/simulateur'

// Niveau de confiance d'un montant : sa définition s'affiche en infobulle.
const props = defineProps<{ n: Niveau }>()
const definitions: Record<string, string> = useSynthese().meta.niveaux_confiance_cas_types || {}
const definition = computed(() => definitions[Object.keys(NIV).find(k => NIV[k] === props.n) || ''] || '')
</script>

<template>
  <InfoBulle titre="Niveau de confiance" :texte="definition">
    <span class="inline-flex items-center gap-1.5 whitespace-nowrap rounded-md bg-elevated px-2.5 py-1 text-xs font-medium text-default">
      <i class="size-2 rounded-full border border-(--ui-text-muted)" :class="{ P: 'bg-(--ui-text-muted)', L: 'bg-linear-to-r from-(--ui-text-muted) from-50% to-transparent to-50%', I: '' }[n]" aria-hidden="true" />{{ NIVEAUX[n] }}<UIcon name="i-lucide-info" class="size-3.5 text-dimmed" />
    </span>
  </InfoBulle>
</template>
