<script setup lang="ts">
import type { Segment } from '~/utils/grille'

seo('/le-budget/comparer/', 'Présidentielle 2027, le budget : comparer deux candidats', T_BUDGET.comparerLede, 'Présidentielle 2027 : comparer deux candidats')
const liens = useLiensBudget()
const D = await chargerJeu()
fournirSources(D.sources)
const g = lireGrille(D, useAxe())
const route = useRoute()
const parId: Record<string, any> = Object.fromEntries(g.tous.map((c: any) => [c.id, c]))
const choix = useCandidats().filter(c => parId[c.id]).map(c => ({ label: c.nom, value: c.id }))
const premier = ref<string>()
const second = ref<string>()
const a = computed(() => premier.value ? parId[premier.value] : null)
const b = computed(() => second.value ? parId[second.value] : null)
// Chaque cellule : des blocs, le premier avec sa valeur en tête, les suivants (le commentaire) en second niveau ; ou une liste.
interface Cellule { blocs?: Segment[][], liste?: Segment[][] }
const lignes: [string, (c: any) => Cellule][] = [
  ...g.lignesFiche.map(([lab, f]) => [lab, (c: any) => ({ blocs: parBlocs(f(c)) })] as [string, (c: any) => Cellule]),
  ['Transparence', c => ({ blocs: [g.transparence(c)] })],
  ['Mesures juridiquement fragiles', (c) => { const l = parMesures(g.listeFragiles(c)); return l.length > 1 ? { liste: l } : { blocs: l } }],
  ['Choix de calcul qui changent le résultat', (c) => { const l = g.choix(c); return l.length > 1 ? { liste: l } : { blocs: l } }]
]
// Liste à part : toutes ses lignes disent la même phrase. Elle s'écrit une fois, à la première ; les cases suivantes restent
// vides (grisées, « Sans objet » pour un lecteur d'écran), et une ligne sans objet pour les deux candidats ne s'affiche pas.
const sansObjet = (x: Cellule) => x.blocs?.length === 1 && x.blocs[0]!.length === 1 && x.blocs[0]![0] === SANS
const premierSans = (c: any) => lignes.findIndex(l => sansObjet(l[1](c)))
const repete = (c: any, rang: number) => sansObjet(lignes[rang]![1](c)) && rang > premierSans(c)
const visibles = computed(() => lignes.map((l, rang) => ({ l, rang })).filter(({ rang }) => !(repete(a.value, rang) && repete(b.value, rang))))
// Le tirage au hasard prend deux candidats de la grille, dont toutes les lignes se comparent.
function auHasard() {
  const ids = choix.map(x => x.value).filter(id => parId[id].grille.liste_a_part === false)
  const i = Math.floor(Math.random() * ids.length)
  let j = Math.floor(Math.random() * (ids.length - 1))
  if (j >= i) j++
  premier.value = ids[i]
  second.value = ids[j]
}
onMounted(() => {
  if (parId[String(route.query.a)]) premier.value = String(route.query.a)
  if (parId[String(route.query.b)]) second.value = String(route.query.b)
})
</script>

<template>
  <div>
    <EnteteSection repere="Le budget" icone="i-lucide-landmark" titre="Comparer deux candidats" :liens="liens">
      <p>{{ T_BUDGET.comparerLede }}</p>
    </EnteteSection>

    <UContainer class="py-12 sm:py-16">
      <div class="grid gap-5 sm:grid-cols-2">
        <UFormField label="Premier candidat">
          <USelect v-model="premier" :items="choix" placeholder="Choisir un candidat" size="xl" class="w-full" />
        </UFormField>
        <UFormField label="Second candidat">
          <USelect v-model="second" :items="choix" placeholder="Choisir un candidat" size="xl" class="w-full" />
        </UFormField>
      </div>

      <div v-if="!a || !b" class="mt-10 rounded-xl border border-dashed border-default p-12 text-center text-muted" data-vide>
        <p>{{ a || b ? 'Choisissez l\'autre candidat.' : 'Aucun candidat choisi.' }}</p>
        <UButton v-if="!a && !b" class="mt-5" color="neutral" variant="outline" icon="i-lucide-shuffle" @click="auHasard">Deux candidats au hasard</UButton>
      </div>
      <div v-else class="mt-10 rounded-xl border border-default">
        <div class="sticky top-(--ui-header-height) z-10 hidden grid-cols-[14rem_1fr_1fr] rounded-t-xl border-b border-default bg-elevated text-highlighted md:grid">
          <span />
          <p v-for="c in [a, b]" :key="c.id" class="px-6 py-4 font-semibold">{{ c.nom }}</p>
        </div>
        <div class="grid border-b border-default last:border-b-0 md:grid-cols-[14rem_1fr_1fr]">
          <p class="bg-elevated/50 px-6 py-4 text-sm font-semibold text-highlighted md:py-5">Programme analysé</p>
          <div v-for="c in [a, b]" :key="c.id" class="px-6 py-4 leading-relaxed md:border-l md:border-default md:py-5">
            <p class="mb-1 text-sm font-semibold text-muted md:hidden">{{ court(c) }}</p>
            {{ STATUT[c.statut] || c.statut }}, <Programme :c="c" />
          </div>
        </div>
        <div v-for="{ l, rang } in visibles" :key="l[0]" class="group grid border-b border-default last:border-b-0 md:grid-cols-[14rem_1fr_1fr]">
          <p class="bg-elevated/50 px-6 py-4 text-sm font-semibold text-highlighted group-last:rounded-bl-xl md:py-6"><Libelle :t="l[0]"><Terme v-if="termeDeLigne(l[0])" :t="termeDeLigne(l[0])!" :titre="l[0]" /><InfoBulle v-else-if="l[0] === 'Transparence'" titre="Transparence" :texte="g.GM.transparence" libelle="Comment la transparence est mesurée" /><InfoBulle v-else-if="regleDeLigne(l[0])" :titre="l[0]" :texte="regleDeLigne(l[0])" :libelle="'Règle de méthode : ' + l[0]" /></Libelle></p>
          <div v-for="c in [a, b]" :key="c.id" class="px-6 py-4 leading-relaxed md:border-l md:border-default md:py-6" :class="repete(c, rang) && 'bg-elevated/40 max-md:hidden'" :data-cmp="c.id">
            <p class="mb-1 text-sm font-semibold text-muted md:hidden">{{ court(c) }}</p>
            <template v-for="(x, k) in [l[1](c)]" :key="k">
              <span v-if="repete(c, rang)" class="sr-only">Sans objet</span>
              <ul v-else-if="x.liste" class="list-disc space-y-1.5 pl-5 text-sm leading-relaxed marker:text-dimmed">
                <li v-for="(parts, i) in x.liste" :key="i"><Segments :parts="parts" /></li>
              </ul>
              <template v-else>
                <template v-for="(parts, i) in x.blocs" :key="i">
                  <Resultat v-if="!i" :parts="parts" :fort="l[0].startsWith('Ça')" />
                  <Bilan v-else-if="bilanEnDeux(parts)" :bloc="parts" etiquette class="mt-5" />
                  <p v-else class="mt-2 text-sm leading-relaxed text-muted"><Segments :parts="parts" /></p>
                </template>
              </template>
            </template>
          </div>
        </div>
      </div>
      <p class="mt-5 max-w-xl text-sm leading-relaxed text-muted">{{ T_BUDGET.sources }}. Résultats : calcul de <span class="whitespace-nowrap">l'auteur<InfoBulle colle titre="Règles de calcul" :texte="reglesDeCalcul" libelle="Règles de calcul" />.</span> Un chiffre souligné en pointillé donne son calcul au survol ou au toucher.</p>
    </UContainer>
  </div>
</template>
