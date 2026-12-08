<script setup lang="ts">
import { fr } from '@nuxt/ui/locale'

defineProps<{ error: { statusCode?: number } }>()
useSeoMeta({ title: 'Page introuvable : chiffrage2027.fr', description: 'Cette adresse n\'existe pas sur chiffrage2027.fr.', robots: 'noindex' })
</script>

<template>
  <UApp :locale="fr">
    <SiteEntete />
    <UMain class="flex flex-col bg-elevated/40">
      <UContainer class="flex flex-1 flex-col items-center justify-center py-16 text-center sm:py-24">
        <p class="text-sm font-semibold uppercase tracking-wider text-primary">Erreur {{ error.statusCode || 404 }}</p>
        <h1 class="mt-4 text-balance text-3xl font-bold leading-tight text-highlighted sm:text-4xl lg:text-5xl">Page introuvable</h1>
        <p class="mt-5 max-w-xl text-pretty text-lg leading-relaxed text-muted">Cette adresse n'existe pas. Les deux outils et la liste des candidats sont à un clic.</p>
        <div class="mt-8 flex flex-wrap justify-center gap-3">
          <UButton to="/" icon="i-lucide-house">Retour à l'accueil</UButton>
          <UButton to="/le-budget/" color="neutral" variant="outline" icon="i-lucide-landmark">Le budget</UButton>
          <UButton to="/et-pour-moi/" color="neutral" variant="outline" icon="i-lucide-calculator">Le simulateur</UButton>
          <UButton to="/candidats/" color="neutral" variant="outline">Les candidats</UButton>
        </div>
      </UContainer>
    </UMain>
    <SitePied />
  </UApp>
</template>
