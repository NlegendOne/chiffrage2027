<script setup lang="ts">
const { panneau } = useSources()
</script>

<template>
  <USlideover v-model:open="panneau.ouvert" :title="panneau.sources.length ? (panneau.sources.length > 1 ? 'Sources' : 'Source') : 'Calcul'" description="D'où vient ce chiffre" :ui="{ content: 'max-w-md' }">
    <template #body>
      <p v-if="panneau.calc" class="mb-6 rounded-md bg-elevated p-4 text-sm leading-relaxed">
        <span class="font-semibold text-highlighted">Calcul :</span> {{ typo(panneau.calc) }}
      </p>
      <ul v-if="panneau.sources.length" class="space-y-6">
        <li v-for="s in panneau.sources" :key="s.id">
          <p class="font-semibold leading-snug text-highlighted">
            <span class="aligne mr-1.5 rounded bg-elevated px-1.5 py-0.5 text-xs font-semibold text-muted">{{ s.id }}</span>{{ s.titre }}
          </p>
          <p class="mt-1 text-sm text-muted">{{ s.auteur }} · {{ dfr(s.date) }}</p>
          <UButton :to="s.url" target="_blank" rel="noopener" variant="link" size="sm" trailing-icon="i-lucide-arrow-up-right" class="mt-1 px-0">
            Ouvrir la source<template v-if="domaine(s.url)"> ({{ domaine(s.url) }})</template>
          </UButton>
        </li>
      </ul>
      <p v-else-if="!panneau.calc" class="text-sm text-muted">Calcul ou donnée de l'auteur, sans source externe.</p>
    </template>
  </USlideover>
</template>
