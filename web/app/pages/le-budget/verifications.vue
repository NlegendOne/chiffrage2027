<script setup lang="ts">
seo('/le-budget/verifications/', 'Présidentielle 2027, le budget : les chiffres des programmes, un par un', T_BUDGET.chiffresLede, 'Présidentielle 2027 : les chiffres, un par un')
const liens = useLiensBudget()
const D = await chargerJeu()
fournirSources(D.sources)
const g = lireGrille(D, useAxe())
const { pret, trier } = useOrdre()
const route = useRoute()

const PAS = 10
const lignes = computed(() => g.toutesLignes(trier(g.tous)))
const avecLignes = useCandidats().filter(c => (g.tous.find((x: any) => x.id === c.id)?.lignes_verifiees || []).length)
const candidat = ref('tous')
const verdict = ref('tous')
const affichees = ref(PAS)
const choixCandidats = [{ label: 'Tous les candidats', value: 'tous' }, ...avecLignes.map(c => ({ label: c.nom, value: c.id }))]
const base = computed(() => lignes.value.filter(o => candidat.value === 'tous' || o.c.id === candidat.value))
const tout = ref(false)
const parVerdict = computed(() => base.value.filter(o => verdict.value === 'tous' || o.m.categorie === verdict.value))
// Un verdict choisi montre toutes ses lignes : le lecteur l'a demandé.
const confrontees = computed(() => !tout.value && verdict.value === 'tous')
const selection = computed(() => parVerdict.value.filter(o => !confrontees.value || o.m.compte_pour_il_dit_vrai))
const boutons = computed(() => VERDICTS.map(v => ({
  valeur: v[0], symbole: v[1], famille: v[2],
  libelle: (v[0] === 'à risque' ? 'juridiquement fragile' : v[0]).replace(/^./, x => x.toUpperCase()),
  nombre: base.value.filter(o => o.m.categorie === v[0]).length
})))
watch([candidat, verdict, tout], () => { affichees.value = PAS })
onMounted(() => {
  const voulu = String(route.query.candidat || '')
  if (avecLignes.some(c => c.id === voulu)) candidat.value = voulu
})
</script>

<template>
  <div>
    <EnteteSection repere="Le budget" icone="i-lucide-landmark" titre="Les chiffres, un par un" :liens="liens">
      <p>{{ T_BUDGET.chiffresLede }}</p>
    </EnteteSection>

    <UContainer class="py-12 sm:py-16">
      <div class="flex flex-col gap-6 lg:flex-row lg:items-start lg:gap-12">
        <div class="w-full shrink-0 lg:w-72">
          <label for="filtre-candidat" class="mb-2 block text-sm font-medium text-default">Candidat</label>
          <USelect id="filtre-candidat" v-model="candidat" :items="choixCandidats" size="lg" class="w-full" />
        </div>
        <div role="group" aria-labelledby="filtre-verdict">
          <p id="filtre-verdict" class="mb-2 text-sm font-medium text-default">Verdict</p>
          <div class="flex flex-wrap gap-2">
            <UButton size="md" :color="verdict === 'tous' ? 'primary' : 'neutral'" :variant="verdict === 'tous' ? 'solid' : 'outline'" :aria-pressed="verdict === 'tous'" data-v="tous" @click="verdict = 'tous'">Tous les verdicts</UButton>
            <UButton v-for="b in boutons" :key="b.valeur" size="md" :color="verdict === b.valeur ? 'primary' : 'neutral'" :variant="verdict === b.valeur ? 'solid' : 'outline'" :aria-pressed="verdict === b.valeur" :data-v="b.valeur" @click="verdict = b.valeur">
              <span aria-hidden="true" class="font-bold" :style="verdict === b.valeur ? undefined : { color: 'var(--v-' + b.famille + ')' }">{{ b.symbole }}</span>{{ b.libelle }} <span class="aligne opacity-70">({{ b.nombre }})</span>
            </UButton>
          </div>
        </div>
      </div>

      <div class="mt-8 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <p class="text-sm text-muted" aria-live="polite" data-compte>{{ typo(g.compteLignes(selection.length, candidat === 'tous' && verdict === 'tous', affichees, confrontees, parVerdict.length - selection.length)) }}</p>
        <UButton color="neutral" variant="outline" size="md" class="self-start sm:self-auto" :aria-pressed="tout" :icon="tout ? 'i-lucide-filter' : 'i-lucide-list'" data-tout @click="tout = !tout">{{ tout ? T_BUDGET.confronteesSeules : T_BUDGET.toutesLesLignes }}</UButton>
      </div>
      <AideInfobulles class="mt-2" />

      <h2 class="sr-only">Lignes vérifiées</h2>
      <div class="mt-5 space-y-5" :class="pret ? 'ordre-pret' : 'attente-ordre'">
        <LigneVerifiee v-for="o in selection.slice(0, affichees)" :key="o.c.id + '-' + o.i" :g="g" :c="o.c" :m="o.m" :i="o.i" nom />
        <p v-if="!selection.length" class="rounded-xl border border-dashed border-default p-10 text-center text-muted">Aucune ligne pour ce choix.</p>
      </div>
      <div v-if="selection.length > affichees" class="mt-8 text-center">
        <UButton color="neutral" variant="outline" size="xl" icon="i-lucide-plus" @click="affichees += PAS">Voir plus</UButton>
      </div>
    </UContainer>
  </div>
</template>
