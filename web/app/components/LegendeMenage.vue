<script setup lang="ts">
// Légende des barres d'un programme, juste au-dessus des résultats : le gain ou la perte du foyer, sa partie hachurée, la facture du programme.
// La phrase de la facture y est dite une fois, en entier ; chaque ligne n'en garde que le montant.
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
    <li v-if="!sansFacture" class="flex items-start gap-2.5">
      <i class="mt-2 h-2 w-6 shrink-0 rounded-xs bg-(--contexte)" aria-hidden="true" /><span>Le {{ FACTURE_QUOI }} du programme,{{ FACTURE_UNITE }}.<InfoBulle titre="Déficit supplémentaire du programme" :texte="[T_MENAGES.deuxChiffres.facture, T_MENAGES.deuxChiffres.garde, 'Sa barre est ' + T_MENAGES.factureEchelle + '.', 'Solde après vérification ÷ ' + fmt(nm.valeur / 1e6, 1) + ' millions de ménages, soit les ' + nm.libelle + '.', T_MENAGES.limites[3]!]" libelle="Comment lire le déficit supplémentaire du programme" /></span>
    </li>
  </ul>
</template>
