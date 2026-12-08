<script setup lang="ts">
import { fr } from '@nuxt/ui/locale'

// L'impression se fait toujours en clair : texte foncé sur papier blanc.
onMounted(() => {
  const html = document.documentElement
  let sombre = false
  window.addEventListener('beforeprint', () => { sombre = html.classList.replace('dark', 'light') })
  window.addEventListener('afterprint', () => { if (sombre) html.classList.replace('light', 'dark') })
})
</script>

<template>
  <UApp :locale="fr" :tooltip="{ delayDuration: 120 }">
    <a href="#contenu" class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-100 focus:rounded-md focus:bg-inverted focus:px-4 focus:py-2 focus:text-inverted">Aller au contenu</a>
    <SiteEntete />
    <UMain id="contenu" tabindex="-1" class="outline-none">
      <NuxtPage />
    </UMain>
    <SitePied />
    <PanneauSources />
  </UApp>
</template>
