<script setup lang="ts">
// Sous la liste des gains : l'effet de chaque programme sur le déficit public, à part, sans barre (choix de l'auteur du 15/12/2026).
// Mêmes programmes et même ordre que la liste ; l'unité est dite une fois, dans le sous-titre.
defineProps<{ lignes: any[], nm: { valeur: number, libelle: string, sources: string[] }, ancre: string }>()
const chemin = useChemins()
</script>

<template>
  <section :id="ancre" class="mt-10 scroll-mt-24 rounded-xl border border-default p-6" :aria-labelledby="ancre + '-titre'" data-financement>
    <h3 :id="ancre + '-titre'" class="text-lg font-bold text-highlighted">{{ T_MENAGES.financement.titre }}</h3>
    <p class="mt-1 text-sm text-muted">{{ T_MENAGES.financement.sousTitre }}<InfoBulle titre="Calcul" :texte="['Solde des mesures en 2032 après vérification, avec et sans les mesures juridiquement fragiles, ÷ ' + fmt(nm.valeur / 1e6, 1) + ' millions de ménages, soit les ' + nm.libelle + ' ; calcul de l\'auteur.', T_MENAGES.limites[3]!]" libelle="Calcul du déficit par ménage" /><SourceBtn :ids="nm.sources" label="Source" class="ml-1" /></p>
    <p class="mt-3 max-w-2xl text-sm leading-relaxed text-default">{{ T_MENAGES.financement.chapeau }}</p>
    <ul class="mt-4 divide-y divide-default border-y border-default">
      <li v-for="l in lignes" :key="l.id" class="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-0.5 py-2.5 text-sm" :data-fid="l.id">
        <NuxtLink v-if="chemin(l.id)" :to="chemin(l.id)" class="font-medium text-highlighted underline decoration-(--ui-border-accented) underline-offset-4">{{ l.nom }}</NuxtLink><span v-else class="font-medium text-highlighted">{{ l.nom }}</span>
        <span class="aligne text-default">{{ l.financement }}</span>
      </li>
    </ul>
    <PourquoiMenage class="mt-4" />
  </section>
</template>
