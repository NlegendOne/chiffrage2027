<script setup lang="ts">
import type { NavigationMenuItem } from '@nuxt/ui'

const route = useRoute()
const site = useSite()
const candidats = useCandidats()

const dansCandidats = computed(() => route.path.startsWith('/candidats') || candidats.some(c => route.path.startsWith(c.chemin)))
const liens = computed<NavigationMenuItem[][]>(() => [
  [
    { label: 'Le budget', to: '/le-budget/', icon: 'i-lucide-landmark', active: route.path.startsWith('/le-budget') },
    { label: 'Le simulateur', to: '/et-pour-moi/', icon: 'i-lucide-calculator', active: route.path.startsWith('/et-pour-moi') }
  ],
  [
    { label: 'Les candidats', to: '/candidats/', active: dansCandidats.value },
    { label: 'Le rapport', to: '/rapport/', active: route.path.startsWith('/rapport') },
    { label: 'Méthode', to: '/methode/', active: route.path.startsWith('/methode') }
  ]
])
</script>

<template>
  <UHeader to="/" title="chiffrage2027.fr, accueil" mode="slideover" :ui="{ root: 'bg-default/95', center: 'hidden lg:flex' }">
    <template #title>
      <Marque />
    </template>

    <UNavigationMenu :items="liens" variant="link" highlight aria-label="Navigation principale" :ui="{ linkLeadingIcon: 'size-4.5' }" />

    <template #right>
      <span class="hidden items-center gap-1.5 text-sm text-muted xl:flex">
        <span class="size-1.5 rounded-full bg-(--donnee)" aria-hidden="true" />
        <span>État au <time :datetime="site.date_recherche">{{ dLong(site.date_recherche) }}</time></span>
      </span>
      <UColorModeButton />
    </template>

    <template #body>
      <UNavigationMenu :items="liens" orientation="vertical" aria-label="Navigation principale" class="-mx-2.5" />
      <p class="mt-6 text-sm text-muted">
        État au <time :datetime="site.date_recherche">{{ dLong(site.date_recherche) }}</time>
      </p>
    </template>
  </UHeader>
</template>
