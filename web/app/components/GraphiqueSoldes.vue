<script setup lang="ts">
import type { Nombre } from '~/utils/grille'

// Solde des mesures en 2032, en points de PIB : ce que le programme annonce (losange) et ce qui reste après vérification (point).
// Positions lues dans le jeu de données, sans calcul ; ordre des candidats tiré au hasard à chaque visite.
const props = defineProps<{ g: ReturnType<typeof lireGrille>, complet?: boolean }>()
const { pret, trier } = useOrdre()
const chemin = useChemins()
const site = useSite()
const meta = useSynthese().meta

const sc = props.g.echelle(true)
const pas = (sc.hi - sc.lo) > 8 ? 2 : 1
const graduations = Array.from({ length: sc.hi - sc.lo + 1 }, (_, i) => sc.lo + i)
const etiquette = (v: number) => (v > 0 ? '+' : '') + (v < 0 ? '-' + Math.abs(v) : v)

const lignes = computed(() => trier(props.g.grille).map((c: any) => {
  const ct = c.grille.ca_tient
  const K = 'g:' + c.id + ':ca_tient.'
  const nb = (cle: string, u?: string): Nombre => ({ n: lire(ct, cle), d: 1, s: true, u, k: K + cle, calc: props.g.formule(c, 'ca_tient.' + cle) })
  const an = ct.annonce.solde_points as number | null
  return {
    c, ct, an, ax: props.g.AX(c.id), a: ct.solde_2032_points as number, b: ct.solde_avec_fragiles_points as number,
    annonce: an === null ? null : { md: nb('annonce.solde_md', 'Md€'), pts: nb('annonce.solde_points', ptu(an)) },
    verifie: { md: nb('solde_2032_md', 'Md€'), pts: nb('solde_2032_points', ptu(ct.solde_2032_points)), court: nb('solde_2032_points') },
    fragiles: { md: nb('solde_avec_fragiles_md', 'Md€'), pts: nb('solde_avec_fragiles_points', ptu(ct.solde_avec_fragiles_points)) }
  }
}))
const dit = (v: Nombre) => fmt(v.n, v.d, v.s) + ' ' + v.u
const besoin: Nombre = { n: sc.entier, d: 1, u: 'points de PIB', k: 'need:full', calc: fmt(props.g.CHEMIN, 2) + ' ÷ ' + fmt(props.g.PT, 1) + ' = ' + fmt(sc.entier, 2) }
const point: Nombre = { n: props.g.PT, d: 1, u: 'Md€', k: 'r:meta.grille.ca_tient.point_de_pib_md' }
</script>

<template>
  <figure>
    <ul class="mb-6 flex flex-wrap gap-x-6 gap-y-2 text-sm text-muted" aria-label="Légende">
      <li class="flex items-center gap-2"><span class="marque-annonce" aria-hidden="true" />{{ T_BUDGET.legende.annonce }}</li>
      <li class="flex items-center gap-2"><span class="marque-verifie" aria-hidden="true" />Après vérification<template v-if="complet">, sans les mesures fragiles</template></li>
      <li class="flex items-center gap-2"><span class="h-0.5 w-5 bg-(--ui-border-accented)" aria-hidden="true" />Écart entre annoncé et vérifié</li>
      <li class="flex items-center gap-2"><span class="h-4 border-l-2 border-dashed border-primary" aria-hidden="true" /><span>Moitié du <Terme t="chemin vers 3 %">chemin vers 3 %</Terme></span></li>
      <li class="flex items-center gap-2"><span class="h-4 border-l-2 border-primary" aria-hidden="true" />Chemin entier</li>
    </ul>

    <div class="grille-soldes">
      <p class="text-xs leading-snug text-muted">{{ T_BUDGET.axe }}</p>
      <div class="relative mx-2.5 h-11 text-xs text-muted" aria-hidden="true">
        <template v-for="v in graduations" :key="v">
          <span v-if="v % pas === 0" class="aligne absolute top-0 -translate-x-1/2" :style="{ left: sc.x(v) + '%' }">{{ etiquette(v) }}</span>
        </template>
        <span class="absolute bottom-1 -translate-x-full whitespace-nowrap pr-2.5" :style="{ left: sc.x(0) + '%' }">← creuse le déficit</span>
        <span class="absolute bottom-1 whitespace-nowrap pl-2.5" :style="{ left: sc.x(0) + '%' }">le réduit →</span>
      </div>
      <div class="text-right text-xs text-muted max-sm:hidden">Solde vérifié, en Md€</div>
    </div>

    <ol class="divide-y divide-default border-y border-default" :class="pret ? 'ordre-pret' : 'attente-ordre'">
      <li v-for="l in lignes" :key="l.c.id" class="grille-soldes relative py-3 sm:py-0">
        <p><NuxtLink :to="chemin(l.c.id)" class="font-semibold text-highlighted underline-offset-4 hover:underline">{{ court(l.c) }}</NuxtLink></p>
        <InfoBulle bloc :libelle="l.c.nom + ' : ' + (l.annonce ? 'annoncé ' + dit(l.annonce.pts) + ', ' : '') + 'après vérification ' + dit(l.verifie.pts) + ' : ' + l.ax.libelle">
          <!-- Sur téléphone, le résultat de la ligne et le signe qu'elle s'ouvre au toucher, à droite du nom. -->
          <span class="absolute right-0 top-3 flex items-center gap-2 text-sm sm:hidden"><span class="aligne font-semibold text-highlighted">{{ dit(l.verifie.md) }}</span><UIcon name="i-lucide-info" class="size-3.5 text-dimmed" /></span>
          <span class="piste-soldes">
            <template v-for="v in graduations" :key="v">
              <i v-if="v % pas === 0" :class="v === 0 ? 'zero' : 'graduation'" :style="{ left: sc.x(v) + '%' }" />
            </template>
            <i class="seuil moitie" :style="{ left: sc.x(sc.moitie) + '%' }" />
            <i class="seuil" :style="{ left: sc.x(sc.entier) + '%' }" />
            <i v-if="l.an !== null" class="lien" :style="{ left: Math.min(sc.x(l.an), sc.x(l.a)) + '%', width: Math.abs(sc.x(l.an) - sc.x(l.a)) + '%' }" />
            <i v-if="l.an !== null" class="marque-annonce pos" :style="{ left: sc.x(l.an) + '%' }" />
            <i class="marque-verifie pos" :style="{ left: sc.x(l.a) + '%' }" />
          </span>
          <template #contenu>
            <p class="font-semibold text-highlighted">{{ l.c.nom }}</p>
            <p v-if="l.annonce"><span class="marque-annonce mr-2 inline-block" aria-hidden="true" />Annoncé : {{ dit(l.annonce.md) }}, soit {{ dit(l.annonce.pts) }}</p>
            <p v-else class="text-muted">{{ l.ct.annonce.mention }}</p>
            <p><span class="marque-verifie mr-2 inline-block" aria-hidden="true" />Après vérification : {{ dit(l.verifie.md) }}, soit {{ dit(l.verifie.pts) }}</p>
            <p class="pl-5 font-semibold text-highlighted">{{ l.ax.libelle }}</p>
            <p v-if="complet && l.b !== l.a" class="pl-5">Avec les mesures fragiles : {{ dit(l.fragiles.md) }}, soit {{ dit(l.fragiles.pts) }}</p>
          </template>
        </InfoBulle>
        <p class="flex items-center justify-end gap-2.5 max-sm:hidden">
          <span class="font-semibold text-highlighted"><N :v="l.verifie.md" /></span>
        </p>
        <p v-if="complet" class="ecart text-xs leading-relaxed text-muted"><span class="font-semibold text-default">D'où vient l'écart</span> : <Segments :parts="g.ecart(l.c)" />.</p>
      </li>
    </ol>

    <figcaption class="mt-6 max-w-2xl space-y-2 text-sm leading-relaxed text-muted">
      <p>
        {{ T_BUDGET.soldePositif }} Le chemin entier vers 3 % représente <N :v="besoin" /> {{ T_BUDGET.cheminDe }} ; un point de PIB vaut <span class="whitespace-nowrap"><N :v="point" /><InfoBulle colle titre="Point de PIB" :texte="meta.reference_pib.methode" libelle="D'où vient le point de PIB" />.</span>
      </p>
      <p>Ordre des candidats tiré au hasard à chaque visite. {{ T_BUDGET.sources }}, état au <!-- La date porte la classe js-etat sans attribut de portée : controle/pages/controle_statique.py la relit. --><!-- eslint-disable-next-line vue/no-v-html --><span v-html="'<span class=&quot;js-etat&quot;>' + dLong(site.date_recherche) + '</span>'" />. Soldes : calcul de <span class="whitespace-nowrap">l'auteur<InfoBulle colle titre="Sources et calcul" :texte="[T_BUDGET.methode[0]!, T_BUDGET.methode[3]!, T_BUDGET.limites[2]!]" libelle="Sources et limites du calcul" />.</span></p>
      <AideInfobulles> Une ligne du graphique donne ses chiffres de la même façon.</AideInfobulles>
    </figcaption>

    <details class="group mt-6">
      <summary class="inline-flex cursor-pointer list-none items-center gap-1.5 rounded-md py-1 text-sm font-medium text-primary outline-primary/40 focus-visible:outline-2">
        <UIcon name="i-lucide-table-2" class="size-4" />Voir les chiffres en tableau<UIcon name="i-lucide-chevron-down" class="size-4 transition-transform group-open:rotate-180" />
      </summary>
      <!-- En fiches tant que le cadre est trop étroit pour les colonnes : rien à faire défiler. -->
      <div class="chiffres mt-4">
        <div class="cadre overflow-x-auto rounded-lg border border-default">
          <table class="w-full text-left text-sm">
            <caption class="sr-only">Solde des mesures en 2032 : annoncé par le programme et après vérification</caption>
            <thead class="bg-elevated text-highlighted">
              <tr>
                <th scope="col" class="cellule font-semibold">Candidat</th>
                <th scope="col" class="cellule font-semibold">{{ T_BUDGET.legende.annonce }}</th>
                <th scope="col" class="cellule font-semibold">{{ T_BUDGET.legende.sans }}</th>
                <th v-if="complet" scope="col" class="cellule font-semibold">{{ T_BUDGET.legende.avec }}</th>
              </tr>
            </thead>
            <tbody :class="pret ? 'ordre-pret' : 'attente-ordre'">
              <tr v-for="l in lignes" :key="l.c.id">
                <th scope="row" class="cellule font-semibold text-highlighted">{{ l.c.nom }}</th>
                <td class="cellule">
                  <span class="intitule">{{ T_BUDGET.legende.annonce }}</span>
                  <span v-if="l.annonce" class="groupe"><N :v="l.annonce.md" /> = <N :v="l.annonce.pts" /></span>
                  <span v-else class="text-muted">{{ l.ct.annonce.mention }}</span>
                </td>
                <td class="cellule"><span class="intitule">{{ T_BUDGET.legende.sans }}</span><span class="groupe"><N :v="l.verifie.md" /> = <N :v="l.verifie.pts" /></span></td>
                <td v-if="complet" class="cellule"><span class="intitule">{{ T_BUDGET.legende.avec }}</span><span class="groupe"><N :v="l.fragiles.md" /> = <N :v="l.fragiles.pts" /></span></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </details>
  </figure>
</template>

<style scoped>
.grille-soldes { display: grid; grid-template-columns: 1fr; align-items: center; gap: .5rem; }
@media (min-width: 40rem) { .grille-soldes { grid-template-columns: 9.5rem 1fr 8.5rem; gap: 1.25rem; } }
.piste-soldes { position: relative; display: block; height: 2.75rem; margin-inline: .625rem; }
@media (min-width: 40rem) { .piste-soldes { height: 3.25rem; } }
.piste-soldes > i { position: absolute; display: block; }
.graduation, .zero, .seuil { top: 0; bottom: 0; width: 0; }
.graduation { border-left: 1px solid var(--ui-border); }
.zero { border-left: 1px solid var(--ui-text-dimmed); }
.seuil { border-left: 2px solid var(--ui-primary); transform: translateX(-1px); }
.seuil.moitie { border-left-style: dashed; }
.lien { top: 50%; height: 2px; margin-top: -1px; background: var(--ui-border-accented); }
.ecart { padding-bottom: .25rem; }
@media (min-width: 40rem) { .ecart { grid-column: 2 / -1; margin: -.5rem .625rem 0; padding-bottom: .875rem; } }
.pos { top: 50%; }
.marque-verifie, .marque-annonce { width: 13px; height: 13px; flex: none; box-sizing: border-box; }
.marque-verifie { border-radius: 50%; background: var(--donnee); }
.marque-annonce { width: 11px; height: 11px; border: 2.5px solid var(--annonce); background: var(--ui-bg); transform: rotate(45deg); }
.pos.marque-verifie { transform: translate(-50%, -50%); box-shadow: 0 0 0 2px var(--ui-bg); }
.pos.marque-annonce { transform: translate(-50%, -50%) rotate(45deg); box-shadow: 0 0 0 2px var(--ui-bg); }
/* Tableau des chiffres : en fiches tant que son cadre est trop étroit pour ses colonnes, deux fiches de front dès qu'elles tiennent. */
.chiffres { container-type: inline-size; }
.cellule { padding: .75rem 1rem; }
tbody tr { border-top: 1px solid var(--ui-border); }
.intitule { display: none; }
.groupe { white-space: nowrap; }
@container (width < 58rem) {
  .cadre { overflow: visible; border-width: 0; border-radius: 0; }
  table, tbody, tbody tr, .cellule { display: block; }
  thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
  tbody { border-bottom: 1px solid var(--ui-border); }
  tbody tr { padding-block: 1rem; }
  .cellule { padding: 0; }
  td.cellule { margin-top: .625rem; }
  .intitule { display: block; margin-bottom: .125rem; font-size: .75rem; line-height: 1.5; font-weight: 500; color: var(--ui-text-muted); }
}
@container (36rem <= width < 58rem) { tbody { display: grid; grid-template-columns: 1fr 1fr; column-gap: 2.5rem; } }
@container (width < 18rem) { .groupe { white-space: normal; } }
</style>
