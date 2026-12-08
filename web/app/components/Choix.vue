<script setup lang="ts">
// Choix entre quelques options, en boutons : une seule est active.
defineProps<{ label: string, options: [string | number | boolean, string][], colonnes?: boolean }>()
const valeur = defineModel<string | number | boolean>()
const id = useId()
</script>

<template>
  <div>
    <p :id="id" class="mb-2 text-sm font-medium text-default">{{ label }}</p>
    <div role="group" :aria-labelledby="id" class="gap-1.5" :class="colonnes ? 'grid grid-cols-2' : 'flex flex-wrap'">
      <UButton
        v-for="o in options" :key="String(o[0])" size="md" :color="valeur === o[0] ? 'primary' : 'neutral'" :variant="valeur === o[0] ? 'solid' : 'outline'"
        :aria-pressed="valeur === o[0]" class="justify-center" :class="colonnes ? '' : 'min-w-12 flex-1'" @click="valeur = o[0]"
      >
        {{ typo(o[1]) }}
      </UButton>
    </div>
  </div>
</template>
