<script setup lang="ts">
// Légende des résultats, juste au-dessus : le gain ou la perte du foyer, sa partie hachurée, et l'effet du programme sur le déficit, dit en texte sous chaque gain.
defineProps<{ nm: { valeur: number, libelle: string }, sansFacture?: boolean }>()
</script>

<template>
  <ul class="flex flex-col gap-y-2 text-sm leading-relaxed text-default" aria-label="Légende des barres">
    <li class="flex items-start gap-2.5">
      <i class="mt-1.5 h-3 w-6 shrink-0 rounded-xs bg-(--donnee)" aria-hidden="true" /><span>Votre gain ou votre perte</span><InfoBulle titre="Comment le gain est calculé" :texte="[T_MENAGES.methode[2]!, T_MENAGES.methode[1]!, T_MENAGES.montants]" libelle="Comment le gain est calculé" />
    </li>
    <li class="flex items-start gap-2.5 text-muted">
      <i class="hachure mt-1.5 h-3 w-6 shrink-0 rounded-xs" aria-hidden="true" /><span>Partie hachurée : écart entre les lectures possibles du texte. Trait vertical : zéro du gain.</span>
    </li>
    <li v-if="!sansFacture" class="flex items-start gap-2.5 text-muted">
      <span class="w-6 shrink-0" aria-hidden="true" /><span>{{ T_MENAGES.budgetLegende }}<InfoBulle titre="Effet du programme sur le déficit" :texte="[T_MENAGES.deuxChiffres.facture, T_MENAGES.deuxChiffres.garde, 'Solde après vérification ÷ ' + fmt(nm.valeur / 1e6, 1) + ' millions de ménages, soit les ' + nm.libelle + '.', T_MENAGES.limites[3]!]" libelle="Comment lire l'effet du programme sur le déficit" /></span>
    </li>
  </ul>
</template>
