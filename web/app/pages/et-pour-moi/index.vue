<script setup lang="ts">
import type { TabsItem } from '@nuxt/ui'

pageSeo('et-pour-moi')
const site = useSite()
const [D, SIM, Moteur] = await Promise.all([chargerMenages(), chargerSimulateur(), chargerMoteur()])
fournirSources(D.sources)
const sim = creerSimulateur(D, SIM, Moteur)
const { pret, trier } = useOrdre()
const chemin = useChemins()
const ordre = computed(() => trier(sim.candidats).map((c: any) => c.id as string))
const nm = D.meta.nombre_menages
const retires = (D.candidats as any[]).filter(c => c.statut === 'retire').map(c => c.nom as string)

const onglets: TabsItem[] = [
  { label: 'Profils types', icon: 'i-lucide-users', value: 'profils', slot: 'profils' },
  { label: 'Ma situation', icon: 'i-lucide-sliders-horizontal', value: 'situation', slot: 'situation' },
  { label: 'Transmission', icon: 'i-lucide-gift', value: 'transmission', slot: 'transmission' }
]
const onglet = ref('profils')

// Profils types : montants publiés dans le jeu de données.
const idProfil = ref('C2')
const profil = computed(() => sim.profil(idProfil.value, ordre.value))
const profils = (D.cas_types as any[]).filter(c => c.id !== 'C6').map(c => ({ id: c.id as string, court: typo(PROFILS_COURTS[c.id] || c.libelle), libelle: c.libelle as string }))

// Ma situation : réglages du foyer, calculés par le moteur.
const st = reactive(sim.etatInitial())
const plage = computed(() => sim.PLAGES[st.situation]!)
const res = computed(() => sim.calculer(st, ordre.value))
const situation = computed({
  get: () => st.situation,
  set: (v: string) => { if (st.situation !== v) { st.situation = v; st.revenu1 = REVENU_PAR_DEFAUT[v]!; st.revenu2 = st.revenu1 } sim.normaliser(st) }
})
const couple = computed({ get: () => st.couple, set: (v: boolean) => { st.couple = v; if (!v) { st.enfants = 0; st.moins3 = false } sim.normaliser(st) } })
const enfants = computed({ get: () => st.enfants, set: (v: number) => { st.enfants = v; if (!v) st.moins3 = false; sim.normaliser(st) } })
const conjoint = computed({ get: () => st.conjointRevenu, set: (v: boolean) => { st.conjointRevenu = v; sim.normaliser(st) } })
function moyennes() {
  const p = sim.moyennes(st.carburant)
  st.litres = p.litres
  st.facture = p.facture
}
const tr = reactive({ P: 2000000, n: 2 })
const palier = computed({
  get: () => PALIERS_TRANSMISSION.reduce((b, v, k) => Math.abs(v - tr.P) < Math.abs(PALIERS_TRANSMISSION[b]! - tr.P) ? k : b, 0),
  set: (k: number) => { tr.P = PALIERS_TRANSMISSION[k]! }
})
const transmission = computed(() => sim.transmission(tr.P, tr.n, ordre.value))

function ouvrirProfil(id: string) {
  if (id === 'C6') { tr.P = 2000000; tr.n = 2; onglet.value = 'transmission' } else { sim.appliquerProfil(st, id); onglet.value = 'situation' }
  if (import.meta.client) nextTick(() => document.getElementById('outil')?.scrollIntoView({ behavior: 'smooth' }))
}

// Lien de partage : les réglages arrondis vont dans l'adresse, rien n'est envoyé.
const base = ref(DOMAINE + '/et-pour-moi/')
const lien = computed(() => base.value + '#' + sim.code(st))
const copie = ref('')
async function copier() {
  try { await navigator.clipboard.writeText(lien.value); copie.value = 'Lien copié.' } catch { copie.value = 'Copie impossible : sélectionnez le lien.' }
}
onMounted(() => {
  base.value = location.origin + '/et-pour-moi/'
  if (sim.lireCode(location.hash, st)) { sim.normaliser(st); onglet.value = 'situation' }
})
const LIRE_BARRES = 'Barre pleine : borne basse ; partie hachurée : écart entre les lectures possibles du texte ; trait vertical : zéro.'
const axe = (dom: [number, number]) => [dom[0] < 0 ? eur10(dom[0]) + ' €' : '0 €', eur10(dom[1]) + ' €']
const conjointA = computed(() => st.situation === 'retraite' ? 'une pension' : st.situation === 'independant' ? 'un revenu d\'indépendant' : 'un salaire')
</script>

<template>
  <div>
    <EnteteSection repere="Le simulateur" icone="i-lucide-calculator" :titre="T_MENAGES.titre">
      <p>{{ T_MENAGES.lede }}</p>
      <p v-if="retires.length" class="text-sm" data-retires>{{ retires.join(', ') }} : {{ STATUT_MENAGES.retire!.toLowerCase() }} ; {{ T_MENAGES.retire }}</p>
      <template #apres>
        <ul class="flex flex-wrap gap-2" aria-label="Conventions du calcul">
          <li v-for="t in T_MENAGES.conventions" :key="t"><UBadge color="neutral" variant="outline" size="lg">{{ typo(t) }}</UBadge></li>
          <li class="flex items-center"><InfoBulle titre="Conventions du calcul" :texte="[T_MENAGES.methode[0]!, T_MENAGES.methode[2]!, T_MENAGES.methode[4]!]" libelle="Ce que veulent dire ces conventions" /></li>
        </ul>
      </template>
    </EnteteSection>

    <UContainer id="outil" class="scroll-mt-20 pb-12 pt-10 sm:pb-16 sm:pt-12">
      <UTabs v-model="onglet" :items="onglets" :unmount-on-hide="false" size="xl" variant="pill" :ui="{ root: 'items-start', list: 'mb-8 w-full max-w-2xl', trigger: 'flex-1 px-1 text-[0.8125rem] sm:px-3 sm:text-base', leadingIcon: 'hidden sm:block' }">
        <template #profils>
          <div class="grid gap-8 lg:grid-cols-[22rem_1fr] lg:gap-12">
            <div class="self-start rounded-xl border border-default bg-elevated/40 p-6 lg:sticky lg:top-24">
              <p id="choix-profil" class="mb-3 text-sm font-medium text-default">Choisissez un profil type</p>
              <div class="grid grid-cols-2 gap-2 lg:grid-cols-1" role="group" aria-labelledby="choix-profil">
                <UButton v-for="x in profils" :key="x.id" :color="idProfil === x.id ? 'primary' : 'neutral'" :variant="idProfil === x.id ? 'solid' : 'outline'" class="justify-center text-center lg:justify-start lg:text-left" :aria-pressed="idProfil === x.id" :title="x.libelle" :data-syn="x.id" @click="idProfil = x.id">{{ x.court }}</UButton>
              </div>
              <p class="mt-4 text-sm leading-relaxed text-muted">Transmission d'un patrimoine : somme versée une fois, au décès. <button type="button" class="cursor-pointer font-medium text-primary underline underline-offset-4" @click="ouvrirProfil('C6')">Voir l'onglet Transmission</button>.</p>
            </div>
            <div class="min-w-0" data-profil>
              <h2 class="text-xl font-bold text-highlighted">{{ profil.libelle }}</h2>
              <p class="mt-2 text-muted">{{ profil.unite }} Ordre des candidats tiré au hasard.</p>
              <details class="group mt-3">
                <summary class="inline-flex cursor-pointer list-none items-center gap-1.5 py-1 text-sm font-medium text-primary">Hypothèses de ce profil<UIcon name="i-lucide-chevron-down" class="size-4 transition-transform group-open:rotate-180" /></summary>
                <p class="mt-3 text-sm leading-relaxed text-default"><TexteSources :t="profil.description" /></p>
              </details>
              <LegendeMenage class="mt-5" :nm="nm" :sans-facture="profil.transmission" />
              <p class="aligne mt-3 flex items-center justify-between text-xs text-muted"><span>{{ axe(profil.dom)[0] }}</span><span class="flex items-center gap-1">échelle des gains, commune à tous<InfoBulle titre="Lire les barres" :texte="[LIRE_BARRES, T_MENAGES.montants]" libelle="Comment lire les barres" /></span><span>{{ axe(profil.dom)[1] }}</span></p>
              <div class="mt-2 divide-y divide-default border-y border-default" :class="pret ? 'ordre-pret' : 'attente-ordre'">
                <LigneMenage v-for="l in profil.lignes" :key="idProfil + l.id" :l="l" attribut="data-sg" plie="Hypothèses et source" deplie="Masquer les hypothèses" :sans-facture="profil.transmission">
                  <p v-if="l.confiance"><strong class="font-semibold text-highlighted">Niveau de confiance.</strong> <TexteSources :t="l.confiance" /></p>
                  <p v-if="l.hypotheses"><strong class="font-semibold text-highlighted">Hypothèses du calcul.</strong> <TexteSources :t="l.hypotheses" /></p>
                  <p v-if="l.source"><SourceBtn :ids="[l.source]" label="Source" /></p>
                  <p v-else class="text-muted">Source : non trouvé.</p>
                </LigneMenage>
              </div>
              <p v-if="profil.nuls.length" class="mt-6 text-sm leading-relaxed text-default" :class="pret ? 'ordre-pret' : 'attente-ordre'"><strong class="font-semibold text-highlighted">Ne change rien pour ce profil (moins de 5 € par an) :</strong> {{ profil.nuls.join(', ') }}.</p>
              <p v-if="profil.sans.length" class="mt-6 text-sm leading-relaxed text-default" :class="pret ? 'ordre-pret' : 'attente-ordre'"><strong class="font-semibold text-highlighted">Aucun effet chiffrable pour ce profil :</strong> {{ profil.sans.join(', ') }}.</p>
              <p class="mt-3 text-sm leading-relaxed text-muted">{{ T_MENAGES.profilsNote }}</p>
              <BlocBudget v-if="!profil.transmission" :lignes="profil.lignes" :nm="nm" />
              <UButton class="mt-8" trailing-icon="i-lucide-arrow-right" @click="ouvrirProfil(idProfil)">{{ profil.transmission ? 'Ouvrir le calcul de transmission' : 'Personnaliser ce profil dans le simulateur' }}</UButton>
            </div>
          </div>
        </template>

        <template #situation>
          <div class="grid gap-8 lg:grid-cols-[22rem_1fr] lg:gap-12">
            <form class="space-y-6 self-start rounded-xl border border-default bg-elevated/40 p-6 lg:sticky lg:top-24" aria-label="Réglages de votre situation" @submit.prevent>
              <div>
                <p class="mb-2 text-sm font-medium text-default">Partir d'un profil type</p>
                <div class="flex flex-wrap gap-1.5">
                  <UButton v-for="x in profils" :key="x.id" size="xs" color="neutral" variant="outline" :title="x.libelle" :data-cas="x.id" @click="ouvrirProfil(x.id)">{{ x.court }}</UButton>
                </div>
              </div>
              <Choix v-model="situation" label="Situation" :options="SITUATIONS" colonnes />
              <Choix v-model="couple" label="Foyer" :options="[[false, 'Seul'], [true, 'En couple, marié ou pacsé']]" />
              <template v-if="st.couple">
                <Choix v-model="enfants" label="Enfants à charge" :options="[[0, '0'], [1, '1'], [2, '2'], [3, '3']]" />
                <UCheckbox v-if="st.enfants > 0" v-model="st.moins3" label="Un enfant a moins de 3 ans" />
              </template>
              <p v-else class="text-sm text-muted">{{ T_MENAGES.parentIsole }}</p>
              <Curseur v-model="st.revenu1" :label="plage[3] + (st.couple ? ' (vous)' : '')" :lo="plage[0]" :hi="plage[1]" :pas="plage[2]" :unite="plage[4]" />
              <template v-if="st.couple">
                <UCheckbox v-model="conjoint" :label="'Le conjoint a aussi ' + conjointA + ' (même situation)'" />
                <Curseur v-if="st.conjointRevenu" v-model="st.revenu2" :label="plage[3] + ' (conjoint)'" :lo="plage[0]" :hi="plage[1]" :pas="plage[2]" :unite="plage[4]" />
              </template>
              <Choix v-if="st.situation === 'retraite'" v-model="st.age65" label="Âge" :options="[[false, 'Moins de 65 ans'], [true, '65 ans ou plus']]" />
              <template v-else>
                <UCheckbox v-model="st.y1" :label="(st.couple ? 'Vous avez' : 'J\'ai') + ' moins de 30 ans'" />
                <UCheckbox v-if="st.couple && st.conjointRevenu" v-model="st.y2" label="Le conjoint a moins de 30 ans" />
              </template>
              <details class="group border-y border-default py-4">
                <summary class="flex cursor-pointer list-none items-start justify-between gap-3">
                  <span><span class="flex items-center gap-1 text-sm font-medium text-default">Énergie<InfoBulle titre="Gains d'énergie" :texte="[T_MENAGES.limites[2]!, T_MENAGES.energieNote]" libelle="Hypothèses des gains d'énergie" /></span><span class="mt-1 block text-xs leading-relaxed text-muted" data-energie>{{ sim.resumeEnergie(st) }}.</span></span>
                  <UIcon name="i-lucide-chevron-down" class="mt-0.5 size-4 shrink-0 text-muted transition-transform group-open:rotate-180" />
                </summary>
                <div class="mt-5 space-y-5">
                  <Choix v-model="st.carburant" label="Carburant" :options="[['gazole', 'Gazole'], ['sp95e10', 'Essence SP95-E10']]" />
                  <Curseur v-model="st.litres" label="Carburant consommé par an" :lo="0" :hi="3000" :pas="10" unite="litres" />
                  <Curseur v-model="st.facture" label="Facture annuelle d'électricité et de gaz, TTC" :lo="0" :hi="5000" :pas="10" unite="€ par an" />
                  <p class="text-xs leading-relaxed text-muted">{{ T_MENAGES.energieNote }}</p>
                  <UButton size="sm" color="neutral" variant="outline" @click="moyennes">Revenir aux moyennes</UButton>
                </div>
              </details>
              <UCheckbox v-model="st.aideLog" label="Je touche une aide au logement (APL, ALS ou ALF)" />
              <p class="flex items-center gap-1 border-t border-default pt-4 text-xs text-muted">Ce que le simulateur ne calcule pas<InfoBulle titre="Ce que le simulateur ne calcule pas" :texte="T_MENAGES.horsChamp.join(' ; ') + '.'" libelle="Ce que le simulateur ne calcule pas" /></p>
            </form>

            <div class="min-w-0">
              <h2 class="text-xl font-bold text-highlighted">Votre situation, programme par programme</h2>
              <UAlert v-if="res.nonCalcule" class="mt-6" color="neutral" variant="subtle" icon="i-lucide-triangle-alert" title="Résultat non calculé." :description="typo(T_MENAGES.aideLogement)" data-non-calcule />
              <template v-else>
                <p class="mt-4 leading-relaxed text-default" data-base>
                  Votre situation aujourd'hui : revenu disponible de <strong class="aligne font-semibold text-highlighted"><span data-b="dispo">{{ res.base.dispo }}</span> € par an</strong>
                  <InfoBulle titre="Comment ce revenu est calculé" libelle="Comment ce revenu est calculé" :texte="['Barèmes 2026, par an : revenus nets ' + res.base.net + ' € + prime d\'activité ' + res.base.pa + ' € + allocations familiales ' + res.base.af + ' € - impôt sur le revenu ' + res.base.ir + ' €.', T_MENAGES.limites[0]!, T_MENAGES.limites[1]!]" />
                  <SourceBtn :ids="sim.BSRC" label="Barèmes" class="ml-2" />
                </p>
                <p class="mt-5 flex flex-wrap items-center gap-x-4 gap-y-2 text-sm text-muted">
                  <UButton size="sm" color="neutral" variant="outline" icon="i-lucide-arrow-up-down" data-tri @click="st.tri = !st.tri">{{ st.tri ? T_MENAGES.tri.revenir : T_MENAGES.tri.trier }}</UButton>
                  <span>Ordre en cours : {{ st.tri ? T_MENAGES.tri.parGain : T_MENAGES.tri.hasard }}.</span>
                </p>
                <p v-if="!res.lignes.length" class="mt-6 text-default">Aucun programme n'a de mesure chiffrable pour cette situation.</p>
                <LegendeMenage v-if="res.lignes.length" class="mt-6" :nm="nm" />
                <p v-if="res.lignes.length" class="aligne mt-4 flex items-center justify-between text-xs text-muted"><span>{{ axe(res.dom)[0] }}</span><span class="flex items-center gap-1">échelle des gains, commune à tous<InfoBulle titre="Lire les barres" :texte="[LIRE_BARRES, T_MENAGES.montants]" libelle="Comment lire les barres" /></span><span>{{ axe(res.dom)[1] }}</span></p>
                <div v-if="res.lignes.length" class="mt-2 divide-y divide-default border-y border-default" :class="pret ? 'ordre-pret' : 'attente-ordre'" data-resultats>
                  <LigneMenage v-for="l in res.lignes" :key="l.id" :l="l" attribut="data-g" plie="Voir le détail et le calcul" deplie="Masquer le détail">
                    <p class="text-muted">{{ l.ver.texte }}</p>
                    <ul class="space-y-2">
                      <MesureMenage v-for="m in l.mesures" :key="m.k" :sim="sim" :etat="st" :id="l.id" :m="m" />
                    </ul>
                    <p v-if="l.joint" class="text-muted" data-joint="1">{{ T_MENAGES.joint }}</p>
                    <p class="text-muted">{{ T_MENAGES.cascadeAide }}</p>
                    <ul v-if="l.pastilles.length" class="flex flex-wrap items-center gap-2">
                      <li v-for="x in l.pastilles" :key="x" class="rounded-md border border-dashed border-(--ui-border-accented) px-3 py-1 text-xs leading-relaxed text-muted">Annoncé, non chiffrable : {{ x }}</li>
                      <li class="flex items-center"><InfoBulle titre="Annoncé, non chiffrable" :texte="[D.meta.niveaux_confiance_cas_types.illustration, T_MENAGES.methode[1]!]" libelle="Pourquoi ces mesures ne sont pas chiffrées" /></li>
                    </ul>
                    <p v-if="false" data-facture>
                      <strong class="font-semibold text-highlighted">Déficit supplémentaire du programme, en moyenne par ménage.</strong> {{ l.facture.texte }}<template v-if="l.facture.calcul">
                        <InfoBulle titre="Calcul" :texte="l.facture.calcul" libelle="Calcul du déficit supplémentaire du programme" /><SourceBtn :ids="nm.sources" label="Source" class="ml-1" />. {{ l.facture.garde }}</template>
                      <NuxtLink v-if="l.facture.lien && chemin(l.id)" :to="chemin(l.id)" class="ml-1 font-medium text-primary underline underline-offset-4">Voir sa page</NuxtLink>
                    </p>
                  </LigneMenage>
                </div>
                <BlocBudget v-if="res.lignes.length" :lignes="res.lignes" :nm="nm" />
                <div v-if="res.sans.length" class="mt-8 rounded-xl border border-default p-6" :class="pret ? 'ordre-pret' : 'attente-ordre'">
                  <p class="text-sm leading-relaxed text-default"><strong class="font-semibold text-highlighted">Sans effet chiffrable pour votre situation</strong> : {{ T_MENAGES.sansEffet }} Sélectionnez un nom pour le détail.</p>
                  <details v-for="x in res.sans" :key="x.id" class="group mt-3 border-t border-default pt-3 text-sm" :data-nid="x.id">
                    <summary class="flex cursor-pointer list-none items-center justify-between py-1 font-medium text-highlighted">{{ x.nom }}<UIcon name="i-lucide-chevron-down" class="size-4 text-muted transition-transform group-open:rotate-180" /></summary>
                    <div class="mt-2 space-y-2 leading-relaxed text-default">
                      <p class="text-muted">{{ x.ver.texte }}</p>
                      <p v-if="x.ver.mention" class="text-muted">{{ x.ver.mention }}</p>
                      <p>{{ x.texte }}</p>
                      <ul v-if="x.pastilles.length" class="flex flex-wrap gap-2">
                        <li v-for="y in x.pastilles" :key="y" class="rounded-md border border-dashed border-(--ui-border-accented) px-3 py-1 text-xs leading-relaxed text-muted">Annoncé, non chiffrable : {{ y }}</li>
                      </ul>
                    </div>
                  </details>
                </div>
              </template>

              <div class="mt-10 rounded-xl border border-default bg-elevated/40 p-6">
                <h3 class="font-semibold text-highlighted">Partager ces réglages</h3>
                <p class="mt-1.5 text-sm leading-relaxed text-muted">Le lien contient vos réglages arrondis (situation, foyer, revenus arrondis, énergie). {{ T_MENAGES.partage }}</p>
                <div class="mt-4 flex flex-col gap-2 sm:flex-row">
                  <UInput :model-value="lien" readonly aria-label="Lien avec vos réglages arrondis" class="flex-1" :ui="{ base: 'text-muted' }" data-lien />
                  <UButton color="neutral" variant="outline" icon="i-lucide-copy" @click="copier">Copier le lien</UButton>
                </div>
                <p class="mt-2 text-sm text-muted" aria-live="polite">{{ copie }}</p>
              </div>
            </div>
          </div>
        </template>

        <template #transmission>
          <div class="grid gap-8 lg:grid-cols-[22rem_1fr] lg:gap-12">
            <form class="space-y-6 self-start rounded-xl border border-default bg-elevated/40 p-6 lg:sticky lg:top-24" aria-label="Réglages de la transmission" @submit.prevent>
              <div>
                <label class="mb-2 flex items-baseline justify-between gap-4 text-sm font-medium text-default" for="patrimoine">Patrimoine transmis<span class="chiffre aligne text-xl text-highlighted" data-patrimoine>{{ grp(tr.P) }} €</span></label>
                <USlider id="patrimoine" v-model="palier" :min="0" :max="PALIERS_TRANSMISSION.length - 1" :step="1" aria-label="Patrimoine transmis" :aria-valuetext="grp(tr.P) + ' €'" :ui="{ thumb: 'size-6' }" />
              </div>
              <Choix v-model="tr.n" label="Nombre d'enfants" :options="[[1, '1'], [2, '2'], [3, '3'], [4, '4']]" />
            </form>
            <div class="min-w-0">
            <h2 class="text-xl font-bold text-highlighted">Transmission d'un patrimoine</h2>
            <p class="mt-2 max-w-3xl leading-relaxed text-muted">{{ T_MENAGES.transmissionLede }} <strong class="font-semibold text-default">Montant versé une fois, pas chaque année.</strong></p>
            <p class="mt-6 leading-relaxed text-default">
              <strong class="font-semibold text-highlighted">Droits de succession aujourd'hui</strong> : <span class="aligne font-semibold text-highlighted"><span data-tb="1">{{ transmission.droits }}</span> €</span> au total pour {{ transmission.enfants + (transmission.enfants > 1 ? ' enfants' : ' enfant') }} {{ T_MENAGES.transmissionBase }} <SourceBtn :ids="['S160']" />
            </p>
            <ul class="mt-6 divide-y divide-default border-y border-default" :class="pret ? 'ordre-pret' : 'attente-ordre'">
              <li v-for="l in transmission.lignes" :key="l.id" class="grid gap-x-8 gap-y-2 py-6 sm:grid-cols-[1fr_auto]" :data-cid="l.id">
                <div>
                  <p class="flex flex-wrap items-center gap-x-3 gap-y-1"><span class="text-lg font-semibold text-highlighted">{{ l.nom }}</span><Niveau :n="l.niveau" /></p>
                  <p class="mt-1.5 max-w-xl text-sm leading-relaxed text-muted">{{ typo(l.texte) }} <SourceBtn :ids="l.src" /></p>
                </div>
                <p class="chiffre aligne text-xl text-highlighted sm:text-right">
                  <template v-if="l.valeurs.length > 1">de <span :data-tg="l.min">{{ l.valeurs[0] }}</span> à <span :data-tg="l.max">{{ l.valeurs[1] }}</span> €</template>
                  <template v-else><span :data-tg="l.min">{{ l.valeurs[0] }}</span> €</template>
                  <span class="block font-sans text-sm font-normal text-muted">de droits en moins, en une fois</span>
                </p>
              </li>
            </ul>
            <p v-if="transmission.villepinNonChiffrable" class="mt-5 text-sm leading-relaxed text-default">
              <strong class="font-semibold text-highlighted">{{ transmission.villepinNonChiffrable.nom }}</strong> : {{ T_MENAGES.villepinNonChiffrable }} <SourceBtn :ids="transmission.villepinNonChiffrable.src" />
            </p>
            <p class="mt-5 max-w-xl text-sm leading-relaxed text-muted">Ordre des candidats tiré au hasard, le même pendant toute la visite. {{ T_MENAGES.transmissionNote }}</p>
            </div>
          </div>
        </template>
      </UTabs>
      <p class="mt-10 max-w-3xl text-sm leading-relaxed text-muted">Sources : programmes des candidats et barèmes 2026, état au {{ dLong(site.date_recherche) }}. Montants : calcul de <span class="whitespace-nowrap">l'auteur<InfoBulle colle titre="Contrôle du calcul" :texte="T_MENAGES.methode[3]" libelle="Comment le calcul est contrôlé" />.</span></p>
    </UContainer>

    <SectionPage id="lire" titre="Ce que ces résultats ne disent pas" fond>
      <UAlert color="neutral" variant="subtle" icon="i-lucide-triangle-alert" title="Données incomplètes : ce qui est chiffré, ce qui ne l'est pas" :ui="{ description: 'max-w-2xl' }" :description="typo(sim.comptes.chiffrables + ' programmes sur ' + sim.comptes.total + ' ' + T_MENAGES.incomplet)" />
      <div class="mt-10 border-t border-default">
        <Repli titre="Ce que le simulateur ne calcule pas">
          <ul class="list-disc space-y-2 pl-5">
            <li v-for="t in T_MENAGES.horsChamp" :key="t">{{ typo(t) }}</li>
          </ul>
        </Repli>
        <Repli titre="Limites">
          <ul class="list-disc space-y-2 pl-5">
            <li v-for="t in T_MENAGES.limites" :key="t">{{ typo(t) }}</li>
          </ul>
        </Repli>
        <Repli titre="Qui a fait ce travail">
          <BlocAuteur />
        </Repli>
      </div>
      <p class="mt-8 max-w-3xl text-sm leading-relaxed text-muted">Le gain, les barres, le déficit supplémentaire et les niveaux de confiance s'expliquent là où ils s'affichent, dans leur infobulle.</p>
      <div class="mt-5 flex flex-wrap items-center gap-x-6 gap-y-3">
        <UButton to="/rapport/" color="neutral" variant="outline">Méthode et mises à jour (rapport complet)</UButton>
        <UButton to="/le-budget/" variant="link" trailing-icon="i-lucide-arrow-right" class="px-0">Le budget : annonce, vérification et qualité du chiffrage</UButton>
      </div>
    </SectionPage>
  </div>
</template>
