<script setup lang="ts">
// Bloc repliable : le contenu reste dans la page (lisible sans script, trouvable par une recherche dans la page).
defineProps<{ titre: string, ouvert?: boolean }>()
</script>

<template>
  <details class="group border-b border-default" :open="ouvert">
    <summary class="flex cursor-pointer list-none items-center justify-between gap-4 py-5 text-lg font-semibold text-highlighted outline-primary/40 focus-visible:outline-2">
      {{ titre }}<UIcon name="i-lucide-chevron-down" class="size-5 shrink-0 text-muted transition-transform group-open:rotate-180" />
    </summary>
    <div class="max-w-3xl space-y-4 pb-8 leading-relaxed text-default">
      <slot />
    </div>
  </details>
</template>
