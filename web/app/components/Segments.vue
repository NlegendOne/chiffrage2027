<script setup lang="ts">
import type { Segment } from '~/utils/grille'

const props = defineProps<{ parts: Segment[] }>()
// Même précaution que dans N.vue quand l'unité est écrite dans le segment de texte qui suit le nombre. Une lettre ou un mot
// en pastille est un bloc après et avant lequel le navigateur peut couper : la ponctuation fermante qui suit y reste collée,
// et la lettre garde devant elle le dernier mot du texte (« et lettre A »).
const morceaux = computed(() => {
  const r: { s: Segment, tete?: string, suite?: string }[] = []
  for (const s of props.parts) {
    const avant = r[r.length - 1]
    const a = avant && typeof avant.s === 'object' ? avant.s : null
    const colle = typeof s !== 'string' || !a
      ? null
      : 'n' in a && !a.u ? typo(s).match(/^[\u00a0\u202f]\S*/) : ('lettre' in a || 'mot' in a) ? typo(s).match(/^[).,]+/) : null
    if (colle) { avant!.suite = colle[0]; r.push({ s: typo(s as string).slice(colle[0].length) }); continue }
    const mot = typeof s === 'object' && 'lettre' in s && avant && typeof avant.s === 'string' ? typo(avant.s).match(/\S+ $/) : null
    if (mot) { avant!.s = typo(avant!.s as string).slice(0, -mot[0].length); r.push({ s, tete: mot[0] }) } else r.push({ s })
  }
  return r
})
</script>

<template>
  <template v-for="({ s, tete, suite }, i) in morceaux" :key="i"><template v-if="typeof s === 'string'">{{ typo(s) }}</template><span v-else-if="'n' in s && suite" class="whitespace-nowrap"><N :v="s" />{{ suite }}</span><N v-else-if="'n' in s" :v="s" /><span v-else-if="'lettre' in s" :class="(tete || suite) && 'whitespace-nowrap'">{{ tete }}<Lettre :l="s.lettre" class="mx-0.5 align-middle" />{{ suite }}</span><span v-else-if="'mot' in s" :class="suite && 'whitespace-nowrap'"><Mot :l="s.mot" class="align-middle" />{{ suite }}</span><span v-else-if="'ax' in s" :data-ax="s.cle">{{ typo(s.ax) }}</span><span v-else-if="'nul' in s" class="text-muted">{{ typo(s.nul) }}</span><SourceBtn v-else-if="'src' in s" :ids="s.src" :label="s.label" /><template v-else-if="'txt' in s"><TexteSources v-if="s.liens" :t="s.txt" /><template v-else>{{ s.txt }}</template></template><br v-else></template>
</template>
