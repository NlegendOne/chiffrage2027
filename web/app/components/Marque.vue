<template>
  <span class="flex items-center gap-2.5">
    <span class="titre grid size-8 place-items-center rounded-md bg-primary text-sm font-extrabold text-inverted pastille" aria-hidden="true" />
    <span class="titre text-lg font-bold text-highlighted">chiffrage2027<span class="text-muted">.fr</span></span>
  </span>
</template>

<style scoped>
/* Le « 27 » de la pastille est un décor : écrit en CSS, il n'entre pas dans le nom lu du lien, qui commence par le texte visible. */
.pastille::before { content: "27"; }
</style>
