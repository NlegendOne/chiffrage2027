<script setup lang="ts">
// Curseur et saisie d'un montant. Le curseur parcourt les bornes et les multiples du pas, comme dans la page d'origine ;
// la saisie accepte toute valeur entre les bornes.
const props = defineProps<{ label: string, lo: number, hi: number, pas: number, unite: string }>()
const valeur = defineModel<number>({ required: true })
const id = useId()

const paliers = computed(() => {
  const liste = [props.lo]
  for (let v = Math.ceil(props.lo / props.pas) * props.pas; v < props.hi; v += props.pas) if (v > props.lo) liste.push(v)
  liste.push(props.hi)
  return liste
})
const indice = computed({
  get: () => paliers.value.reduce((meilleur, v, k) => Math.abs(v - valeur.value) < Math.abs(paliers.value[meilleur]! - valeur.value) ? k : meilleur, 0),
  set: (k: number) => { valeur.value = paliers.value[k]! }
})
function saisir(e: Event) {
  const champ = e.target as HTMLInputElement
  const v = Math.min(Math.max(+champ.value || props.lo, props.lo), props.hi)
  champ.value = String(v)
  valeur.value = v
}
const dit = (v: number) => String(v).replace('.', ',') + ' ' + props.unite
</script>

<template>
  <div>
    <label :for="id" class="mb-2 block text-sm font-medium text-default">{{ label }}</label>
    <div class="flex items-center gap-4">
      <USlider v-model="indice" :min="0" :max="paliers.length - 1" :step="1" :aria-label="label" :aria-valuetext="dit(valeur)" class="flex-1" :ui="{ thumb: 'size-6' }" />
      <UInput :id="id" :model-value="valeur" type="number" :min="lo" :max="hi" step="any" class="w-28" :ui="{ base: 'aligne text-right' }" @change="saisir" />
    </div>
    <p class="mt-1.5 text-xs text-muted">{{ unite }}, de {{ fmt(lo) }} à {{ fmt(hi) }}</p>
  </div>
</template>
