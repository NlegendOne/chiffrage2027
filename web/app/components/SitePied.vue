<script setup lang="ts">
const site = useSite()
// Titres de colonne sans niveau de titre : le pied de page ne crée pas de saut dans le plan de la page.
const colonnes: { label: string, children: { label: string, to: string, externe?: boolean }[] }[] = [
  { label: 'Explorer', children: [
    { label: 'L\'essentiel en une page', to: '/en-bref/' },
    { label: 'Le budget', to: '/le-budget/' },
    { label: 'Le simulateur', to: '/et-pour-moi/' },
    { label: 'Les candidats', to: '/candidats/' },
    { label: 'Comparer deux candidats', to: '/le-budget/comparer/' }
  ] },
  { label: 'Comprendre', children: [
    { label: 'Méthode', to: '/methode/' },
    { label: 'Le rapport complet', to: '/rapport/' },
    { label: 'Corrections', to: '/corrections/' },
    { label: 'Annonces modifiées', to: '/annonces-modifiees/' },
    { label: 'Incohérences', to: '/incoherences/' }
  ] },
  { label: 'À propos', children: [
    { label: 'Qui sommes-nous', to: '/qui-sommes-nous/' },
    { label: 'Données et code', to: '/donnees-et-code/' },
    { label: 'Mentions légales', to: '/mentions-legales/' },
    { label: 'Signaler une erreur', to: '/signaler/' },
    { label: CONTACT, to: 'mailto:' + CONTACT, externe: true }
  ] }
]
</script>

<template>
  <UFooter id="pied" class="border-t border-default bg-elevated/40" :ui="{ top: 'border-b border-default py-12 lg:py-16', container: 'py-6 lg:py-6', left: 'justify-start', right: 'justify-start lg:justify-end' }">
    <template #top>
      <UContainer>
        <div class="grid gap-x-16 gap-y-10 lg:grid-cols-[1.3fr_2fr]">
          <div>
            <NuxtLink to="/" aria-label="chiffrage2027.fr, accueil" class="inline-block">
              <Marque />
            </NuxtLink>
            <p class="mt-4 max-w-xs text-sm leading-relaxed text-muted">
              Les programmes économiques des candidats à la présidentielle 2027, lus avec la même grille pour tous.
            </p>
            <p class="mt-4 text-sm text-muted">
              État au <time :datetime="site.date_recherche">{{ dLong(site.date_recherche) }}</time>
            </p>
          </div>
          <nav class="grid gap-x-8 gap-y-10 sm:grid-cols-3" aria-label="Pied de page">
            <div v-for="colonne in colonnes" :key="colonne.label">
              <p class="text-sm font-semibold text-highlighted">{{ colonne.label }}</p>
              <ul class="mt-3 space-y-1">
                <li v-for="lien in colonne.children" :key="lien.label">
                  <a v-if="lien.externe" :href="lien.to" class="inline-block py-1 text-sm text-muted underline-offset-4 hover:text-highlighted hover:underline">{{ lien.label }}</a>
                  <NuxtLink v-else :to="lien.to" class="inline-block py-1 text-sm text-muted underline-offset-4 hover:text-highlighted hover:underline">{{ lien.label }}</NuxtLink>
                </li>
              </ul>
            </div>
          </nav>
        </div>
      </UContainer>
    </template>

    <template #left>
      <p class="text-sm text-muted">
        Présidentielle 2027, par <NuxtLink to="/qui-sommes-nous/" class="underline underline-offset-4 hover:text-highlighted">{{ AUTEUR }}</NuxtLink>. {{ T_SITE.mention }} {{ T_SITE.statut }} {{ T_SITE.viePrivee }}
      </p>
    </template>

    <template #right>
      <p class="max-w-md text-xs leading-relaxed text-muted lg:text-right">
        {{ T_SITE.ia }}
      </p>
    </template>
  </UFooter>
</template>
