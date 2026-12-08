<script setup lang="ts">
// Date du programme analysé ; le document lu s'affiche en infobulle.
const props = defineProps<{ c: any, sansDate?: string }>()
const dv = computed(() => props.c.date_version_programme || {})
// Sans programme, le libellé des données commence par « Aucune ; », réponse à un intitulé que l'infobulle ne porte pas.
const lu = computed(() => String(dv.value.libelle || '').replace(/^Aucune\s*;\s*(.)/, (_, l) => l.toUpperCase()))
</script>

<template>
  <InfoBulle v-if="dv.libelle" titre="Programme analysé" :texte="[lu, T_BUDGET.limites[4]!, T_BUDGET.limites[1]!]">
    <template v-if="dv.date">programme du <span :data-dt="'c:' + c.id + ':date_version_programme.date'">{{ dfr(dv.date) }}</span></template>
    <template v-else>{{ sansDate || 'programme non daté' }}</template>
  </InfoBulle>
  <template v-else>{{ dv.date ? 'programme du ' + dfr(dv.date) : (sansDate || 'programme non daté') }}</template>
</template>
