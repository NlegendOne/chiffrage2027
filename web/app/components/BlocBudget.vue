<script setup lang="ts">
// Maquette du lot 2 : le budget, à part, sous les gains du foyer. Une ligne par programme affiché plus haut, même ordre.
defineProps<{ lignes: any[], nm: { valeur: number, libelle: string, sources: string[] } }>()
const chemin = useChemins()
</script>

<template>
  <section class="mt-12 rounded-xl border border-default bg-elevated/40 p-6" aria-labelledby="titre-budget" data-budget>
    <h3 id="titre-budget" class="text-lg font-bold text-highlighted">Et le budget ? Ces gains sont-ils financés ?</h3>
    <p class="mt-2 max-w-2xl text-sm leading-relaxed text-default">Ce que chaque programme ajoute au déficit public, ou lui retire, en 2032, après vérification, divisé entre tous les ménages. C'est une moyenne nationale, pas la part de votre foyer : elle ne se retranche pas de votre gain.<InfoBulle titre="Calcul" :texte="['Solde des mesures en 2032 après vérification, avec et sans les mesures juridiquement fragiles, ÷ ' + fmt(nm.valeur / 1e6, 1) + ' millions de ménages, soit les ' + nm.libelle + ' ; calcul de l\'auteur.']" libelle="Calcul du déficit par ménage" /></p>
    <ul class="mt-5 divide-y divide-default border-y border-default">
      <li v-for="l in lignes" :key="l.id" class="grid gap-x-6 gap-y-1 py-3 sm:grid-cols-[12rem_1fr_auto] sm:items-center" :data-bid="l.id">
        <NuxtLink v-if="chemin(l.id)" :to="chemin(l.id)" class="font-medium text-highlighted underline decoration-(--ui-border-accented) underline-offset-4">{{ l.nom }}</NuxtLink><span v-else class="font-medium text-highlighted">{{ l.nom }}</span>
        <span class="relative block h-2 rounded-sm bg-elevated" aria-hidden="true"><i class="absolute inset-y-0 left-0 rounded-xs" :class="l.budget.sens === 'reduit' ? 'bg-(--donnee)' : 'bg-(--contexte)'" :style="{ width: l.budget.largeur + '%' }" /></span>
        <span class="text-sm text-default sm:text-right">{{ l.budget.texte }}<template v-if="l.budget.montant"> : <b class="aligne font-semibold text-highlighted">{{ l.budget.montant }}</b><template v-if="l.budget.sens !== 'entre'"> par ménage et par an</template></template></span>
      </li>
    </ul>
    <p class="mt-2 text-xs text-muted">Barres sur leur propre échelle : la plus longue correspond au plus fort écart. En 2032, en moyenne par ménage et par an.</p>
    <details class="group mt-4">
      <summary class="inline-flex cursor-pointer list-none items-center gap-1.5 py-1 text-sm font-medium text-primary">Pourquoi les deux chiffres se ressemblent souvent ?<UIcon name="i-lucide-chevron-down" class="size-4 transition-transform group-open:rotate-180" /></summary>
      <p class="mt-3 max-w-2xl text-sm leading-relaxed text-default">Quand un programme baisse des impôts ou augmente des prestations sans les financer entièrement, l'argent que reçoivent les ménages est une partie de ce qu'il ajoute au déficit. Ramenés à un ménage, les deux chiffres sont alors du même ordre. Mais ils ne mesurent pas la même chose : votre gain est calculé pour votre foyer, sur les barèmes de 2026 ; le déficit supplémentaire est une moyenne nationale, en 2032. Ce déficit se paiera plus tard, par des impôts, des économies ou de la dette, et personne ne sait aujourd'hui qui le paiera. C'est pourquoi on ne retranche pas l'un de l'autre.</p>
    </details>
  </section>
</template>
