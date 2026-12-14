<script setup lang="ts">
// Un programme dans les résultats du simulateur : le montant, sa barre, la facture du programme et le détail à déplier.
const props = defineProps<{ l: any, attribut: 'data-g' | 'data-sg', plie: string, deplie: string, sansFacture?: boolean }>()
const ouvert = ref(false)
const valeurs = computed(() => montant(props.l.min, props.l.max))
const bruts = computed(() => valeurs.value.length > 1 ? [props.l.min, props.l.max] : [props.l.min])
</script>

<template>
  <article class="py-6" :data-cid="l.id">
    <div class="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1">
      <p class="flex flex-wrap items-center gap-x-3 gap-y-1"><span class="text-lg font-semibold text-highlighted">{{ l.nom }}</span><Niveau :n="l.niveau" /></p>
      <p class="chiffre aligne text-xl text-highlighted">
        <template v-for="(v, i) in valeurs" :key="i"><template v-if="i"> à </template><span v-bind="{ [attribut]: Math.round(bruts[i]) }">{{ v }}</span></template> € <span class="font-sans text-sm font-normal text-muted [word-spacing:normal] [font-stretch:normal]">{{ sansFacture ? 'en une fois' : 'par an' }}</span>
      </p>
    </div>
    <PisteMenage class="mt-3" :piste="l.piste" :facture="sansFacture ? [] : l.pisteFacture" />
    <p v-if="!sansFacture" class="mt-2.5 text-sm leading-relaxed text-muted">
      <template v-if="l.factureCourte.montant">Déficit supplémentaire : <b class="aligne font-semibold text-default">{{ l.factureCourte.montant }}</b> par ménage et par an, en 2032</template>
      <template v-else>{{ l.factureCourte.avant }}</template>
    </p>
    <p v-if="l.mention" class="mt-1 text-sm text-muted">{{ l.mention }}</p>
    <button type="button" class="mt-2 inline-flex cursor-pointer items-center gap-1.5 rounded-md py-1 text-sm font-medium text-primary outline-primary/40 focus-visible:outline-2" :aria-expanded="ouvert" @click="ouvert = !ouvert">
      {{ ouvert ? deplie : plie }}<UIcon name="i-lucide-chevron-down" class="size-4 transition-transform" :class="ouvert ? 'rotate-180' : ''" />
    </button>
    <div v-show="ouvert" class="mt-4 space-y-4 rounded-lg bg-elevated/60 p-5 text-sm leading-relaxed text-default">
      <slot />
    </div>
  </article>
</template>
