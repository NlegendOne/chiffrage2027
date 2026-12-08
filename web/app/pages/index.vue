<script setup lang="ts">
const p = pageSeo('accueil')
const site = useSite()
const D = useSynthese()
fournirSources(D.sources)
const g = lireGrille(D, useAxe())
const n = g.comptes
// Décomptes de « Et le déficit ? » : clés écrites ici, hors du gabarit, dont le texte reçoit des espaces insécables.
const sous3 = { n: n.niveaux['sous 3 %']!, d: 0, k: 'cnt:axe:sous 3 %' }
const creusent = { n: n.niveaux.creuse!, d: 0, k: 'cnt:axe:creuse' }
const autres = [['réduit', 'le réduit', 'le réduisent'], ['inchangé', 'le laisse inchangé', 'le laissent inchangé']]
  .map(([niv, un, plusieurs]) => ({ v: { n: n.niveaux[niv!] ?? 0, d: 0, k: 'cnt:axe:' + niv }, un, plusieurs }))
  .filter(x => x.v.n)
const candidats = useCandidats()
const groupes = [
  { titre: 'Dans la grille', liste: candidats.filter(c => c.groupe === 'grille') },
  { titre: 'Liste à part', liste: candidats.filter(c => c.groupe === 'a_part') },
  { titre: 'Candidature retirée', liste: candidats.filter(c => c.groupe === 'retire') }
].filter(x => x.liste.length)
const garanties = [
  { icon: 'i-lucide-scale', title: 'La même grille pour tous', description: 'Même profondeur de lecture pour chaque candidat. Une même mesure reçoit le même repère chez tous.' },
  { icon: 'i-lucide-file-search', title: 'Chaque chiffre daté et sourcé', description: 'Ce que dit le candidat, ce que disent les tiers et le calcul de l\'auteur sont toujours distingués. La source s\'ouvre en un geste.' },
  { icon: 'i-lucide-lock', title: 'Une méthode fixée avant les résultats', description: 'Tout changement de méthode est daté et justifié.' },
  { icon: 'i-lucide-history', title: 'Des corrections publiques', description: 'Chaque erreur corrigée est publiée avec sa date et son effet, comme chaque annonce modifiée par un candidat.' }
].map(x => ({ ...x, description: typo(x.description) }))
</script>

<template>
  <div>
    <UPageHero
      :ui="{ container: 'py-16 sm:py-24 lg:py-28', title: 'text-4xl sm:text-6xl lg:text-7xl text-pretty', description: 'text-lg sm:text-xl text-pretty max-w-3xl mx-auto' }"
      class="border-b border-default bg-linear-to-b from-primary-50/70 to-default dark:from-primary-950/70"
    >
      <template #headline>
        <p class="flex flex-col items-center gap-x-2 gap-y-1 text-sm font-semibold uppercase tracking-wider text-primary sm:flex-row sm:justify-center">
          Présidentielle 2027<span class="font-medium normal-case tracking-normal text-muted max-sm:first-letter:uppercase xl:hidden"><span class="max-sm:hidden" aria-hidden="true">· </span>état au {{ dLong(site.date_recherche) }}</span>
        </p>
      </template>
      <template #title>
        Les programmes des candidats, <span class="text-primary-600 dark:text-primary-300">chiffrés et vérifiés</span>
      </template>
      <template #description>
        <!-- eslint-disable-next-line vue/no-v-html -->
        <span v-html="p.chapo" />
      </template>
      <template #links>
        <UButton to="/le-budget/" size="xl" icon="i-lucide-landmark">Le budget : et le déficit ?</UButton>
        <UButton to="/et-pour-moi/" size="xl" color="neutral" variant="outline" icon="i-lucide-calculator">Le simulateur : et pour moi ?</UButton>
        <UButton to="/en-bref/" size="xl" color="neutral" variant="link" trailing-icon="i-lucide-arrow-right">L'essentiel en une page</UButton>
      </template>

      <div class="mx-auto max-w-5xl">
        <div class="grid divide-y divide-default overflow-hidden rounded-xl border border-default bg-default text-left shadow-sm sm:grid-cols-3 sm:divide-x sm:divide-y-0">
          <ChiffreCle :v="{ n: n.annoncentA, d: 0, k: 'cnt:annonce_a' }" repere="Sur leurs propres chiffres">
            {{ n.annoncentA > 1 ? 'programmes ramèneraient' : 'programme ramènerait' }} le déficit sous 3 % en 2032.
          </ChiffreCle>
          <ChiffreCle :v="sous3" repere="Après vérification">
            <template v-if="sous3.n">{{ sous3.n > 1 ? 'programmes le ramènent' : 'programme le ramène' }} sous 3 %.</template>
            <template v-else>Aucun ne le ramène sous 3 %.</template>
            <InfoBulle titre="Après vérification" :texte="T_BUDGET.apresVerification" libelle="Que veut dire « après vérification » ?" />
          </ChiffreCle>
          <ChiffreCle :v="creusent" repere="Après vérification">
            {{ creusent.n > 1 ? 'programmes creusent' : 'programme creuse' }} le déficit<template v-for="x in autres" :key="x.v.k">, <N :v="x.v" /> {{ x.v.n > 1 ? x.plusieurs : x.un }}</template>.
          </ChiffreCle>
        </div>
        <p class="mt-5 text-center text-sm text-muted">
          <N :v="{ n: n.total, d: 0, k: 'cnt:total' }" /> candidats analysés, <N :v="{ n: n.grille, d: 0, k: 'cnt:grille' }" /> placés sur la grille, <N :v="{ n: n.conf, d: 0, k: 'cnt:conf' }" /> montants confrontés à un repère.
        </p>
      </div>
    </UPageHero>

    <SectionPage id="soldes" :titre="T_BUDGET.titre">
      <template #intro>
        Pour chaque programme, le solde de ses mesures en 2032. {{ T_BUDGET.losange }} Le point montre ce qui reste après <span class="whitespace-nowrap">vérification<InfoBulle colle titre="Après vérification" :texte="T_BUDGET.apresVerification" libelle="Que veut dire « après vérification » ?" />.</span>
        <span class="mt-3 block">{{ T_SITE.ecart }}</span>
      </template>
      <GraphiqueSoldes :g="g" />
      <div class="mt-10 flex flex-wrap items-center gap-x-6 gap-y-3">
        <UButton to="/le-budget/" trailing-icon="i-lucide-arrow-right">Comprendre la grille</UButton>
        <UButton to="/le-budget/verifications/" variant="link" color="neutral" trailing-icon="i-lucide-arrow-right" class="px-0">Remonter d'un chiffre à sa source</UButton>
      </div>
    </SectionPage>

    <SectionPage id="outils" titre="Deux outils, deux questions" fond>
      <template #intro>
        Le budget juge le chiffrage d'un programme pour le pays. Le simulateur montre ce qu'il change pour un foyer. Les deux lectures ne se mélangent pas.
      </template>
      <div class="grid gap-6 lg:grid-cols-2 lg:gap-8">
        <UPageCard to="/le-budget/" variant="outline" class="bg-default" :ui="{ container: 'p-8 sm:p-10', body: 'w-full' }">
          <div class="flex h-full flex-col">
            <div class="flex items-center gap-3">
              <span class="grid size-11 place-items-center rounded-lg bg-primary text-inverted"><UIcon name="i-lucide-landmark" class="size-5.5" /></span>
              <p class="text-sm font-semibold uppercase tracking-wider text-muted">Le budget · pour le pays</p>
            </div>
            <h3 class="mt-6 text-2xl font-bold text-highlighted sm:text-3xl">Et le déficit ?</h3>
            <p class="mt-3 text-pretty leading-relaxed text-muted">{{ T_BUDGET.axeTient.charAt(0).toUpperCase() + T_BUDGET.axeTient.slice(1) }} {{ T_BUDGET.axeFiables }}</p>
            <ul class="mt-6 space-y-2.5 text-default">
              <li class="flex gap-2.5"><UIcon name="i-lucide-check" class="mt-1 size-4 shrink-0 text-primary" />La grille en deux axes, sans note unique ni rang</li>
              <li class="flex gap-2.5"><UIcon name="i-lucide-check" class="mt-1 size-4 shrink-0 text-primary" />Les chiffres confrontés à un repère, avec leur source</li>
              <li class="flex gap-2.5"><UIcon name="i-lucide-check" class="mt-1 size-4 shrink-0 text-primary" />La comparaison de deux candidats, ligne à ligne</li>
            </ul>
            <p class="mt-auto inline-flex items-center gap-1.5 pt-8 font-semibold text-primary">Ouvrir le budget<UIcon name="i-lucide-arrow-right" class="size-4" /></p>
          </div>
        </UPageCard>

        <UPageCard to="/et-pour-moi/" variant="outline" class="bg-default" :ui="{ container: 'p-8 sm:p-10', body: 'w-full' }">
          <div class="flex h-full flex-col">
            <div class="flex items-center gap-3">
              <span class="grid size-11 place-items-center rounded-lg bg-(--donnee) text-inverted"><UIcon name="i-lucide-calculator" class="size-5.5" /></span>
              <p class="text-sm font-semibold uppercase tracking-wider text-muted">Le simulateur · pour votre foyer</p>
            </div>
            <h3 class="mt-6 text-2xl font-bold text-highlighted sm:text-3xl">Et pour moi ?</h3>
            <p class="mt-3 text-pretty leading-relaxed text-muted">{{ T_MENAGES.lede }} {{ T_MENAGES.deuxChiffres.gain }}</p>
            <ul class="mt-6 space-y-2.5 text-default">
              <li class="flex gap-2.5"><UIcon name="i-lucide-check" class="mt-1 size-4 shrink-0 text-(--donnee)" />Six profils types, ou votre propre situation</li>
              <li class="flex gap-2.5"><UIcon name="i-lucide-check" class="mt-1 size-4 shrink-0 text-(--donnee)" />Le gain ou la perte par an, programme par programme</li>
              <li class="flex gap-2.5"><UIcon name="i-lucide-check" class="mt-1 size-4 shrink-0 text-(--donnee)" />Rien n'est enregistré ni envoyé</li>
            </ul>
            <p class="mt-auto inline-flex items-center gap-1.5 pt-8 font-semibold text-primary">Ouvrir le simulateur<UIcon name="i-lucide-arrow-right" class="size-4" /></p>
          </div>
        </UPageCard>
      </div>
    </SectionPage>

    <SectionPage id="candidats" titre="Les candidats">
      <template #intro>
        Une page par candidat : sa fiche, le détail des calculs et ses sources. Ordre alphabétique.
      </template>
      <div class="grid gap-x-12 gap-y-8 lg:grid-cols-[1.6fr_1fr]">
        <div v-for="(x, i) in groupes" :key="x.titre" :class="!i && 'lg:row-span-2'">
          <p class="mb-3 text-sm font-semibold uppercase tracking-wider text-muted">{{ x.titre }}</p>
          <ul class="flex flex-wrap gap-2.5">
            <li v-for="c in x.liste" :key="c.id">
              <UButton :to="c.chemin" color="neutral" variant="outline" size="lg">{{ c.nom }}</UButton>
            </li>
          </ul>
        </div>
      </div>
      <div class="mt-10">
        <UButton to="/candidats/" variant="link" trailing-icon="i-lucide-arrow-right" class="px-0">Qui est candidat, qui ne l'est pas</UButton>
      </div>
    </SectionPage>

    <SectionPage id="garanties" titre="Ce qui rend ces chiffres vérifiables" class="border-t border-default">
      <ul class="grid gap-x-10 gap-y-10 sm:grid-cols-2 lg:grid-cols-4">
        <li v-for="x in garanties" :key="x.title">
          <UIcon :name="x.icon" class="size-6 text-primary" />
          <p class="mt-4 font-semibold text-highlighted">{{ x.title }}</p>
          <p class="mt-2 text-pretty leading-relaxed text-muted">{{ x.description }}</p>
        </li>
      </ul>
      <div class="mt-12 flex flex-wrap items-center gap-x-6 gap-y-3">
        <UButton to="/methode/" color="neutral" variant="outline">Lire la méthode</UButton>
        <UButton to="/corrections/" color="neutral" variant="link" trailing-icon="i-lucide-arrow-right" class="px-0">Voir les corrections</UButton>
      </div>
    </SectionPage>
  </div>
</template>
