<script setup lang="ts">
import type { Nombre } from '~/utils/grille'

// Un nombre du jeu de données : sa clé (data-k) et sa formule (data-calc) servent au contrôle ; la formule s'ouvre en infobulle, une source dans le panneau.
const props = defineProps<{ v: Nombre }>()
const { ouvrir } = useSources()
// « oppose » : le nombre s'affiche avec le signe opposé (effet d'un poste de l'écart sur le solde) ; le contrôle le sait par data-oppose.
const texte = computed(() => fmt(props.v.tronque ? tronq(props.v.n, props.v.d) : (props.v.oppose ? -props.v.n : props.v.n), props.v.d, props.v.s))
const cle = computed(() => ({ 'data-k': props.v.k, 'data-d': props.v.d, 'data-s': props.v.s ? 1 : 0, 'data-oppose': props.v.oppose ? 1 : undefined, 'data-tronque': props.v.tronque ? 1 : undefined, 'data-calc': props.v.calc }))
// Un nombre cliquable est un bloc pour le navigateur, qui peut couper la ligne juste après lui malgré l'espace insécable :
// le premier mot de l'unité est donc tenu avec lui.
const unite = computed(() => { const u = props.v.u || ''; const i = u.indexOf(' '); return i < 0 ? [u, ''] : [u.slice(0, i), u.slice(i)] })
</script>

<template>
  <span class="whitespace-nowrap"><button v-if="v.src?.length" type="button" v-bind="cle" class="aligne cursor-pointer rounded-sm underline decoration-(--ui-text-dimmed) decoration-1 underline-offset-4 outline-primary/40 hover:decoration-current focus-visible:outline-2" :aria-label="texte + (v.u ? ' ' + v.u : '') + '. Voir la source.'" @click="ouvrir(v.src, v.calc)">{{ texte }}</button><InfoBulle v-else-if="v.calc" titre="Calcul" :texte="v.calc"><span v-bind="cle" class="aligne">{{ texte }}</span></InfoBulle><span v-else v-bind="cle" class="aligne">{{ texte }}</span><template v-if="v.u">&nbsp;{{ unite[0] }}</template></span>{{ unite[1] }}
</template>
