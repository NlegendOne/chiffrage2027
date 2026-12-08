<script setup lang="ts">
// Une ligne vérifiée : le chiffre du candidat, le repère avec son origine et son année, le verdict.
const props = defineProps<{ g: ReturnType<typeof lireGrille>, c: any, m: any, i: number, nom?: boolean }>()
const chemin = useChemins()
const K = computed(() => 'lv:' + props.c.id + ':' + props.i + ':')
const b = computed(() => props.g.barres(props.m))
const f = (v: number) => String(Math.round(v * 100) / 100).replace('.', ',')
const w = (v: number) => (v / b.value!.max * 100).toFixed(2) + '%'
const chiffre = computed(() => props.m.chiffre_candidat_md)
// Deux décimales quand une seule arrondirait le chiffre : la carte ne donne pas deux arrondis du même montant.
const decimales = computed(() => Math.abs(chiffre.value * 10 - Math.round(chiffre.value * 10)) < 1e-9 ? 1 : 2)
</script>

<template>
  <article :id="'l-' + c.id + '-' + i" class="rounded-xl border border-default bg-default p-6 sm:p-8">
    <p v-if="nom" class="mb-4 flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 text-sm text-muted">
      <NuxtLink :to="chemin(c.id)" class="titre text-base font-semibold text-highlighted underline-offset-4 hover:underline">{{ c.nom }}</NuxtLink>
      <span><Programme :c="c" sans-date="version non datée" /> · {{ STATUT[c.statut] || c.statut }}</span>
    </p>
    <h3 class="text-pretty text-lg font-semibold leading-snug text-highlighted">{{ m.mesure }}</h3>

    <dl class="mt-5 grid gap-x-10 gap-y-4 sm:grid-cols-[auto_1fr]">
      <div>
        <dt class="text-sm text-muted">Chiffre du candidat</dt>
        <dd class="mt-1 text-highlighted">
          <template v-if="chiffre !== null && chiffre !== undefined">
            <span class="chiffre text-2xl"><N :v="{ n: chiffre, d: decimales, u: 'Md€', k: K + 'chiffre_candidat_md' }" /></span>
            <span v-if="m.nature" class="text-sm text-muted"> ({{ m.nature }})</span>
          </template>
          <span v-else class="text-muted">Non chiffré par le candidat</span>
        </dd>
      </div>
      <div>
        <dt class="text-sm text-muted">Verdict</dt>
        <dd class="mt-1.5 flex flex-wrap items-center gap-x-3 gap-y-2">
          <Verdict :categorie="m.categorie" :libelle="m.verdict" />
          <Terme v-if="m.fragile && m.categorie !== 'à risque'" t="fragile" titre="Juridiquement fragile" pastille><UBadge color="neutral" variant="subtle">juridiquement fragile</UBadge></Terme>
        </dd>
      </div>
    </dl>

    <div v-if="b" class="mt-6" :data-rb="[b.ch, b.lo, b.hi].join('|')">
      <p class="flex flex-wrap gap-x-8 gap-y-1 text-sm text-muted">
        <span class="flex items-center gap-2"><i class="h-3.5 w-1 rounded-full bg-(--annonce)" aria-hidden="true" />Chiffre du candidat <b class="aligne font-semibold text-highlighted">{{ f(b.ch) }} Md€</b></span>
        <span class="flex items-center gap-2"><i class="size-2.5 rounded-sm bg-(--donnee)" aria-hidden="true" /><Terme t="repère">Repère</Terme> <b class="aligne font-semibold text-highlighted">{{ b.hi > b.lo ? f(b.lo) + ' à ' + f(b.hi) : f(b.lo) }} Md€</b></span>
      </p>
      <span v-if="b.hi > 0" class="relative mt-2.5 block h-2.5 rounded-full bg-elevated" aria-hidden="true">
        <i class="absolute inset-y-0 left-0 rounded-full bg-(--donnee)" :style="{ width: w(b.lo) }" />
        <i v-if="b.hi > b.lo" class="absolute inset-y-0 rounded-r-full bg-(--donnee) opacity-35" :style="{ left: w(b.lo), width: w(b.hi - b.lo) }" />
        <i class="absolute -inset-y-1.5 w-1 -translate-x-1/2 rounded-full bg-(--annonce) ring-2 ring-(--ui-bg)" :style="{ left: 'clamp(2px, ' + w(b.ch) + ', calc(100% - 2px))' }" />
      </span>
    </div>

    <p class="mt-5 max-w-3xl text-sm leading-relaxed text-muted">
      <template v-if="m.repere">
        <span class="font-medium text-default">Origine du repère :</span>
        <template v-if="m.origine_comparaison">&nbsp;<TexteSources :t="m.origine_comparaison" /><span class="whitespace-nowrap"><template v-if="m.annee_comparaison">, {{ m.annee_comparaison }}</template><Terme v-if="/promoteur/i.test(m.origine_comparaison)" t="promoteur" /><Terme v-else-if="/calcul de l.auteur/i.test(m.origine_comparaison)" t="calcul de l'auteur" /></span></template>
        <template v-else> non précisée</template>
      </template>
      <template v-else>Aucun repère public</template>
    </p>

    <details v-if="m.repere || m.traitement_solde_2032" class="group mt-4 border-t border-default pt-4">
      <summary class="inline-flex cursor-pointer list-none items-center gap-1.5 rounded-md py-1 text-sm font-medium text-primary outline-primary/40 focus-visible:outline-2">
        Le repère et le calcul en détail<UIcon name="i-lucide-chevron-down" class="size-4 transition-transform group-open:rotate-180" />
      </summary>
      <div class="mt-3 max-w-3xl space-y-3 text-sm leading-relaxed text-default">
        <p v-if="m.repere"><span class="font-semibold text-highlighted">Repère.</span> <TexteSources :t="m.repere" /><Terme v-if="/autre bout/i.test(m.repere)" t="autre bout" /></p>
        <p v-if="m.traitement_solde_2032"><span class="font-semibold text-highlighted">Dans le solde 2032 :</span> <TexteSources :t="m.traitement_solde_2032" /></p>
      </div>
    </details>
    <p v-if="c.mention_programme" class="mt-4 max-w-3xl text-sm text-muted">{{ c.mention_programme }}</p>
  </article>
</template>
