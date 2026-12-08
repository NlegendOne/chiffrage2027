<script setup lang="ts">
const p = pageSeo('le-budget')
const liens = useLiensBudget()
const site = useSite()
const D = await chargerJeu()
fournirSources(D.sources)
const g = lireGrille(D, useAxe())
const { pret, trier } = useOrdre()
const chemin = useChemins()
const { GM } = g
const V = GM.il_dit_vrai
// La phrase des données renvoie ensuite à un fichier de travail : seule sa première partie s'affiche.
const presentation = (GM.methode.match(/^(.*?)\s+Détail\s*:/) || [])[1] || ''

// Une ligne par niveau de « Et le déficit ? », dans l'ordre fixe de la méthode ; dans chaque ligne, un groupe par mot de « Chiffres fiables ? ».
const colonnes = ['A', 'B', 'C', 'D', RIEN]
const rangs = computed(() => g.lignesNiveaux.map(([r, libelle]) => ({
  r, libelle,
  groupes: colonnes.map(col => ({ col, liste: trier(g.grille).filter((c: any) => g.niveau(c) === r && fiables(c.grille) === col) })).filter(x => x.liste.length)
})))
const aPart = computed(() => trier(g.aPart))
const hors = computed(() => trier(g.hors))
const indicatifs = g.grille.filter((c: any) => c.grille.indicatif)
const tuiles = g.tuiles()
const n = g.comptes
const seuilMot = (col: string) => col === RIEN ? V.rien_a_verifier : 'enjolive ' + V.seuils[col] + ' des montants vérifiés'
</script>

<template>
  <div>
    <EnteteSection repere="Le budget" icone="i-lucide-landmark" :titre="T_BUDGET.titre" :liens="liens">
      <p class="reponse text-xl leading-relaxed text-highlighted sm:text-2xl"><Segments :parts="g.reponse()" /></p>
    </EnteteSection>
    <!-- Sans JavaScript : la grille en tableau, dans l'ordre alphabétique (bloc <noscript> du générateur). -->
    <!-- eslint-disable-next-line vue/no-v-html -->
    <UContainer><div class="rapport" v-html="p.statique" /></UContainer>

    <SectionPage id="grille" titre="La grille">
      <template #intro>
        <p>
          <InfoBulle titre="Et le déficit ?" :texte="[g.sensAxe, T_BUDGET.axeNiveaux]"><strong class="font-semibold text-highlighted">Et le déficit ?</strong></InfoBulle> {{ T_BUDGET.axeTient }}
        </p>
        <p class="mt-2">
          <InfoBulle titre="Chiffres fiables ?" :texte="[V.definition, '« Fiables » : ' + V.seuils.A + ' ; « plutôt fiables » : ' + V.seuils.B + ' ; « enjolivés » : ' + V.seuils.C + ' ; « très enjolivés » : ' + V.seuils.D + '.']"><strong class="font-semibold text-highlighted">Chiffres fiables ?</strong></InfoBulle> {{ T_BUDGET.axeFiables }}
        </p>
      </template>

      <ul class="space-y-4" :class="pret ? 'ordre-pret' : 'attente-ordre'">
        <li v-for="x in rangs" :key="x.r" class="grid gap-x-8 gap-y-5 rounded-xl border border-default p-6 sm:p-8 lg:grid-cols-[19rem_1fr]">
          <p class="titre self-center text-pretty text-xl font-bold leading-snug text-highlighted">
            <span class="sr-only">Et le déficit ? </span>{{ x.libelle }}
          </p>
          <p v-if="!x.groupes.length" class="self-center text-muted">Aucun programme</p>
          <ul v-else class="space-y-3 self-center">
            <li v-for="gr in x.groupes" :key="gr.col" class="flex flex-wrap items-center gap-x-4 gap-y-2">
              <InfoBulle titre="Chiffres fiables ?" :texte="seuilMot(gr.col)" pastille><Mot :l="gr.col" /></InfoBulle>
              <span class="flex flex-wrap gap-x-4 gap-y-1">
                <span v-for="c in gr.liste" :key="c.id">
                  <NuxtLink :to="chemin(c.id)" class="font-medium text-highlighted underline decoration-(--ui-border-accented) underline-offset-4 hover:decoration-current">{{ court(c) }}</NuxtLink> <span class="whitespace-nowrap text-default">{{ g.AX(c.id).libelle_court }}</span><span v-if="c.grille.indicatif" class="text-sm text-muted"> (indicatif)</span>
                </span>
              </span>
            </li>
          </ul>
        </li>
      </ul>
      <p class="mt-8 max-w-3xl leading-relaxed text-default">{{ g.sensAxe }}</p>
      <p class="mt-3 max-w-3xl leading-relaxed text-default">{{ T_BUDGET.portee }}</p>
      <p class="mt-3 max-w-3xl text-sm leading-relaxed text-muted">{{ presentation }} Le tirage est refait à chaque visite.</p>
      <p v-if="indicatifs.length" class="mt-2 max-w-3xl text-sm leading-relaxed text-muted">
        <template v-for="(c, i) in indicatifs" :key="c.id"><template v-if="i"> ; </template>{{ court(c) }} (indicatif) : {{ c.grille.indicatif }}</template>.
      </p>
    </SectionPage>

    <SectionPage id="annonce" titre="Qui réduit le déficit, qui le creuse" fond>
      <template #intro>
        Le losange montre ce que le programme annonce, sur les chiffres du candidat. Le point plein montre le solde des mesures en 2032 après <span class="whitespace-nowrap">vérification<InfoBulle colle titre="Après vérification" :texte="T_BUDGET.apresVerification" libelle="Que veut dire « après vérification » ?" />,</span> sans les mesures juridiquement fragiles ; le même solde avec elles est donné en touchant la ligne et dans le tableau des chiffres. Le trait relie l'annonce à ce que nous avons pu vérifier ; sous chaque ligne, l'écart est décomposé en postes.
      </template>
      <div class="rounded-xl border border-default bg-default p-6 sm:p-10">
        <GraphiqueSoldes :g="g" complet />
      </div>

      <h3 class="mt-14 flex items-center gap-2 text-xl font-bold text-highlighted">Liste à part<Terme t="liste à part" /></h3>
      <p class="mt-2 max-w-3xl text-muted">Signe du solde non établi : moins de trois mesures chiffrées ou chiffrables.</p>
      <ul class="mt-6 grid gap-4 md:grid-cols-2" :class="pret ? 'ordre-pret' : 'attente-ordre'">
        <li v-for="c in aPart" :key="c.id" class="rounded-xl border border-default bg-default p-6">
          <p class="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1">
            <NuxtLink :to="chemin(c.id)" class="font-semibold text-highlighted underline-offset-4 hover:underline">{{ c.nom }}</NuxtLink>
            <span class="text-sm text-muted"><Programme :c="c" /> · {{ STATUT[c.statut] || c.statut }}</span>
          </p>
          <p class="mt-3 text-sm leading-relaxed text-default first-letter:uppercase"><TexteSources :t="c.grille.motif || ''" />. Solde : <span class="text-muted">Non calculable</span>.</p>
          <p v-if="c.grille.documents_lus?.length" class="mt-3"><SourceBtn :ids="c.grille.documents_lus" label="Documents lus" /></p>
        </li>
      </ul>
      <p v-if="hors.length" class="mt-6 text-sm text-muted">
        <span class="font-semibold text-default">Hors grille :</span>
        <template v-for="(c, i) in hors" :key="c.id"><template v-if="i">, </template> {{ c.nom }} ({{ c.grille ? c.grille.motif : '' }})</template>.
      </p>
      <UAlert class="mt-8" color="neutral" variant="subtle" icon="i-lucide-triangle-alert" :title="T_BUDGET.incompletTitre" :ui="{ description: 'max-w-2xl leading-relaxed' }">
        <template #description>
          Sur <N :v="{ n: n.total, d: 0, k: 'cnt:total' }" /> candidats analysés, <N :v="{ n: n.grille, d: 0, k: 'cnt:grille' }" /> ont un solde 2032 reconstitué mesure par mesure ; <N :v="{ n: n.apart, d: 0, k: 'cnt:apart' }" /> sont en liste à part, faute de montants suffisants. {{ T_BUDGET.incompletFin }}
        </template>
      </UAlert>
    </SectionPage>

    <SectionPage id="situation" titre="D'où l'on part">
      <template #intro>
        {{ T_BUDGET.situationLede }} Sélectionnez un chiffre pour voir sa source.
      </template>
      <ul class="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <li v-for="t in tuiles" :key="t.lab" class="flex flex-col rounded-xl border border-default p-6">
          <p class="flex min-h-11 items-start justify-between gap-2 text-sm font-semibold text-muted">{{ t.lab }}<InfoBulle :titre="t.lab" :texte="t.exp" :libelle="'Que mesure : ' + t.lab" /></p>
          <p class="mt-4 text-highlighted"><span class="chiffre text-5xl"><N :v="t.valeur" /></span> <span class="text-muted">{{ t.unite }}</span></p>
          <p class="mt-2 text-sm text-muted">{{ t.periode }} · <SourceBtn :ids="[t.source]" :label="'Source ' + t.source" /></p>
          <p class="mt-4 text-sm text-default"><Segments :parts="t.sous" /></p>
          <div v-if="t.jauge" class="mt-auto pt-5">
            <span class="relative block h-2 rounded-full bg-elevated" aria-hidden="true">
              <i class="absolute inset-y-0 left-0 rounded-full bg-(--contexte)" :style="{ width: Math.min(100, t.jauge.v / t.jauge.max * 100) + '%' }" />
              <i class="absolute -inset-y-1.5 border-l-2 border-dashed border-primary" :style="{ left: (t.jauge.repere / t.jauge.max * 100) + '%' }" />
            </span>
            <p class="mt-2.5 flex items-center justify-between gap-2 text-xs text-muted"><span><Segments :parts="t.jauge.legende" /></span><InfoBulle titre="Engagement européen" :texte="D.meta.engagement_europeen.libelle" libelle="Quel engagement européen" /></p>
          </div>
          <div v-else-if="t.paire" class="mt-auto space-y-1.5 pt-5 text-xs text-muted">
            <p v-for="(r, i) in t.paire" :key="r[0]" class="grid grid-cols-[4.5rem_1fr_auto] items-center gap-2">
              <span>{{ r[0] }}</span>
              <span class="block h-2 rounded-full bg-elevated" aria-hidden="true"><i class="block h-2 rounded-full" :class="i ? 'bg-(--contexte)/50' : 'bg-(--contexte)'" :style="{ width: (r[1].n / Math.max(...t.paire.map(x => x[1].n)) * 100) + '%' }" /></span>
              <span><N :v="r[1]" /></span>
            </p>
          </div>
        </li>
      </ul>
      <p class="mt-5 text-sm text-muted">Sources : une par chiffre, à ouvrir en sélectionnant le chiffre. État au {{ dLong(site.date_recherche) }}.</p>
    </SectionPage>

    <SectionPage id="lire" titre="Comprendre la grille" fond>
      <template #intro>
        En tout : <N :v="{ n: n.total, d: 0, k: 'cnt:total' }" /> candidats analysés, <N :v="{ n: n.grille, d: 0, k: 'cnt:grille' }" /> placés sur la grille, <N :v="{ n: n.conf, d: 0, k: 'cnt:conf' }" /> montants confrontés à un repère, <N :v="{ n: n.frag, d: 0, k: 'cnt:frag' }" /> mesures juridiquement fragiles.
      </template>
      <dl class="grid gap-4 md:grid-cols-3">
        <div v-for="o in T_BUDGET.origines" :key="o[0]" class="rounded-xl border border-default bg-default p-6">
          <dt><UBadge color="neutral" variant="subtle" size="lg">{{ o[0] }}</UBadge></dt>
          <dd class="mt-3 leading-relaxed text-default">{{ typo(o[1]) }}</dd>
        </div>
      </dl>
      <div class="mt-10 border-t border-default">
        <Repli titre="Limites">
          <ul class="list-disc space-y-2 pl-5">
            <li v-for="t in T_BUDGET.limites" :key="t">{{ typo(t) }}</li>
          </ul>
        </Repli>
        <Repli titre="Qui a fait ce travail">
          <BlocAuteur />
        </Repli>
      </div>
      <p class="mt-8 max-w-3xl text-sm leading-relaxed text-muted">Les mots de la grille et les règles de calcul s'expliquent là où ils s'affichent, dans leur infobulle. {{ T_BUDGET.renvoi }}.</p>
      <div class="mt-5 flex flex-wrap items-center gap-x-6 gap-y-3">
        <UButton to="/methode/" color="neutral" variant="outline">Lire la méthode</UButton>
        <UButton to="/rapport/" color="neutral" variant="link" trailing-icon="i-lucide-arrow-right" class="px-0">Ouvrir le rapport</UButton>
      </div>
    </SectionPage>
  </div>
</template>

<style scoped>
/* Les nombres de la phrase de réponse ressortent, comme sur la page d'origine. */
.reponse :deep([data-k]) { font-weight: 700; }
</style>
