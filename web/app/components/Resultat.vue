<script setup lang="ts">
import type { Segment } from '~/utils/grille'

// Une ligne de résultat : le mot (ou le libellé de « Et le déficit ? ») et le montant en tête, ce qui les précise en second niveau.
// « sansPostes » : la liste des postes n'est pas répétée quand la cascade, placée au-dessus, les donne déjà.
const props = defineProps<{ parts: Segment[], fort?: boolean, sansPostes?: boolean }>()
const x = computed(() => teteEtSuite(props.parts))
// Le libellé de « Et le déficit ? » dit déjà le montant (« Creuse le déficit de 69,8 Md€ ») : le solde signé ne se répète pas à côté.
const valeur = computed(() => x.value.pastille && 'ax' in x.value.pastille ? undefined : x.value.valeur)
const tete = computed(() => !!(x.value.pastille || valeur.value))
// Une suite de quelques mots (« en 2032 ») reste sur la ligne du montant.
const courte = computed(() => x.value.suite.length === 1 && typeof x.value.suite[0] === 'string' && x.value.suite[0].length < 14)
const reste = computed(() => x.value.suite.some(s => s !== ''))
</script>

<template>
  <template v-if="tete">
    <p class="flex flex-wrap items-center gap-x-2.5 gap-y-1.5">
      <Lettre v-if="x.pastille && 'lettre' in x.pastille" :l="x.pastille.lettre" :taille="fort ? 'md' : 'sm'" />
      <span v-else-if="x.pastille && 'ax' in x.pastille" class="font-semibold text-highlighted" :data-ax="x.pastille.cle">{{ typo(x.pastille.ax) }}</span>
      <Mot v-else-if="x.pastille && 'mot' in x.pastille" :l="x.pastille.mot" class="whitespace-normal!" />
      <span v-if="valeur" class="chiffre text-highlighted" :class="fort ? 'text-2xl' : 'text-xl'"><N :v="valeur" /></span>
      <span v-if="courte && reste" class="text-muted"><Segments :parts="x.suite" /></span>
    </p>
    <p v-if="!courte && reste" class="mt-1.5 max-w-xl text-sm leading-relaxed text-muted"><Segments :parts="x.suite" /></p>
    <ul v-if="x.postes.length && !sansPostes" class="mt-2 max-w-xl list-disc space-y-1 pl-5 text-sm leading-relaxed text-muted marker:text-dimmed">
      <li v-for="(poste, i) in x.postes" :key="i"><Segments :parts="poste" /></li>
    </ul>
  </template>
  <p v-else class="max-w-xl leading-relaxed text-default"><Segments :parts="parts" /></p>
</template>
