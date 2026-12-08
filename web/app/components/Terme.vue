<script setup lang="ts">
// Un terme du glossaire du rapport : sa définition s'ouvre en infobulle, sur le texte donné ou, à défaut, sur une icône.
const props = defineProps<{ t: string, titre?: string, pastille?: boolean }>()
const texte = expliquerTerme(props.t)
const nom = props.titre || props.t.charAt(0).toUpperCase() + props.t.slice(1)
</script>

<template>
  <InfoBulle v-if="$slots.default" :titre="nom" :texte="texte" :pastille="pastille"><slot /></InfoBulle>
  <InfoBulle v-else :titre="nom" :texte="texte" :libelle="'Définition : ' + t" />
</template>
