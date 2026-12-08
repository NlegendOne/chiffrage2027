<script setup lang="ts">
import type { NavigationMenuItem } from '@nuxt/ui'

// En-tête commun d'une section (budget, simulateur) ou d'une page : repère, titre, chapô, et sous-menu de la section.
defineProps<{ repere?: string, icone?: string, titre: string, liens?: NavigationMenuItem[], retour?: { label: string, to: string } }>()
// Sur petit écran, le sous-menu défile dans sa bande : la page ouverte y est amenée à l'affichage.
const bande = ref<HTMLElement>()
onMounted(() => {
  const actif = bande.value?.querySelector<HTMLElement>('[aria-current="page"]')
  const cadre = actif?.closest<HTMLElement>('.overflow-x-auto')
  if (actif && cadre) cadre.scrollLeft += Math.max(0, actif.getBoundingClientRect().right - cadre.getBoundingClientRect().right + 16)
})
</script>

<template>
  <header class="border-b border-default bg-elevated/40">
    <UContainer class="pt-10 sm:pt-12" :class="liens?.length ? 'pb-0' : 'pb-10 sm:pb-12'">
      <UButton v-if="retour" :to="retour.to" variant="link" color="neutral" size="sm" icon="i-lucide-arrow-left" class="-ml-2.5 mb-4 px-2.5">{{ retour.label }}</UButton>
      <p v-if="repere" class="mb-4 flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-primary">
        <UIcon v-if="icone" :name="icone" class="size-4.5" />{{ repere }}
      </p>
      <h1 class="max-w-4xl text-balance text-3xl font-bold leading-tight text-highlighted sm:text-4xl lg:text-5xl">{{ titre }}</h1>
      <div v-if="$slots.default" class="mt-5 max-w-3xl space-y-4 text-pretty text-lg leading-relaxed text-muted">
        <slot />
      </div>
      <div v-if="$slots.apres" class="mt-6">
        <slot name="apres" />
      </div>
      <div v-if="liens?.length" ref="bande">
        <UNavigationMenu :items="liens" variant="pill" highlight class="mt-8 -mx-2.5" aria-label="Pages de la section" :ui="{ root: 'overflow-x-auto', item: 'shrink-0', link: 'whitespace-nowrap py-3', linkLabel: 'overflow-visible', linkLeadingIcon: 'hidden sm:block' }" />
      </div>
    </UContainer>
  </header>
</template>
