<script setup lang="ts">
// Infobulle de méthode ou de formule : au survol, au clavier, et au toucher (un appui l'ouvre ou la ferme).
// « pastille » : le contenu est une pastille, où le soulignement pointillé ne se voit pas ; une icône la signale.
// « bloc » : une ligne de graphique, sans texte lisible par un lecteur d'écran ; « libelle » lui donne son nom.
defineProps<{ texte?: string | string[], titre?: string, libelle?: string, bloc?: boolean, colle?: boolean, pastille?: boolean }>()
const ouvert = ref(false)
</script>

<template>
  <UTooltip v-model:open="ouvert" disable-closing-trigger arrow :content="{ side: 'top', sideOffset: 6, collisionPadding: 8 }">
    <button
      type="button"
      data-infobulle
      :aria-label="bloc ? libelle : $slots.default ? undefined : (libelle || 'Explication')"
      class="rounded-sm align-baseline outline-primary/40 focus-visible:outline-2"
      :style="bloc ? undefined : { cursor: 'help' }"
      :class="bloc ? 'block w-full cursor-default text-left' : pastille ? 'inline-flex items-center gap-1 text-dimmed hover:text-default' : $slots.default ? '-my-0.5 py-0.5 text-left underline decoration-dotted decoration-(--ui-text-dimmed) underline-offset-4 hover:decoration-current' : ['inline-grid size-6 shrink-0 translate-y-1 place-items-center text-dimmed hover:text-default', colle && '-mr-1']"
      @click.stop.prevent="ouvert = !ouvert"
    >
      <slot><UIcon name="i-lucide-info" class="size-4" /></slot><UIcon v-if="pastille" name="i-lucide-info" class="size-3.5" />
    </button>
    <template #content>
      <!-- Une infobulle longue ne sort pas de l'écran : sa hauteur suit la place disponible, et elle défile. -->
      <div class="bulle space-y-1.5 overflow-y-auto text-left font-normal text-default">
        <p v-if="titre" class="font-semibold text-highlighted">{{ titre }}</p>
        <slot name="contenu">
          <p v-for="(t, i) in (Array.isArray(texte) ? texte : [texte || ''])" :key="i"><Signes :t="t" /></p>
        </slot>
      </div>
    </template>
  </UTooltip>
</template>

<style scoped>
.bulle { max-height: calc(var(--reka-tooltip-content-available-height, 100vh) - 1.5rem); }
</style>
