<script setup lang="ts">
const route = useRoute()
const slug = String(route.params.slug)
const fiche = useCandidats().find(c => c.slug === slug)
if (!fiche) throw createError({ statusCode: 404, statusMessage: 'Page introuvable', fatal: true })
const p = pageSeo(slug)
const D = await chargerJeu()
fournirSources(D.sources)
const g = lireGrille(D, useAxe())
const c = D.candidats.find((x: any) => x.id === fiche.id)
const gr = c.grille || {}
const dansGrille = gr.liste_a_part === false
const ct = gr.ca_tient
const nLignes = (c.lignes_verifiees || []).length
// Les trois chiffres clefs portent toute leur ligne de résultat (montant, mot, précision) : le tableau de détail,
// en dessous, ne les répète pas. Le bilan publié par le candidat, qui suivait l'annonce dans la page d'origine, y a sa ligne.
const blocsAnnonce = dansGrille ? parBlocs(g.annonce(c)) : []
const cle = dansGrille ? { annonce: teteEtSuite(blocsAnnonce[0]!), tient: teteEtSuite(g.caTient(c)), fiables: teteEtSuite(g.chiffresFiables(c)) } : null
const lignes = g.lignesFiche.filter(l => ![g.annonce, g.caTient, g.chiffresFiables].includes(l[1]))
const etapesCascade = dansGrille ? g.cascade(c) : null
// L'annexe est repliée : un lien vers l'une de ses parties, d'ici ou d'une autre page, l'ouvre avant le défilement.
const annexe = ref<HTMLDetailsElement>()
function deplier() { if (annexe.value) annexe.value.open = true }
function versAncre() {
  const cible = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)))
  if (cible && annexe.value?.contains(cible) && !annexe.value.open) { annexe.value.open = true; nextTick(() => cible.scrollIntoView()) }
}
onMounted(() => { versAncre(); addEventListener('hashchange', versAncre) })
onBeforeUnmount(() => removeEventListener('hashchange', versAncre))
const horsGrille = gr.liste_a_part === null || gr.liste_a_part === undefined
const fragiles = parMesures(dansGrille ? g.listeFragiles(c) : [])
const sections = [
  { label: 'En bref', to: '#resume' }, { label: 'Les mesures, une par une', to: '#mesures' }, { label: 'La fiche', to: '#fiche' }, { label: 'Le détail des calculs', to: '#detail' }
].filter(s => (!horsGrille || s.to !== '#resume') && (p.mesures || s.to !== '#mesures'))
</script>

<template>
  <div>
    <EnteteSection :repere="c.parti" :titre="p.h1" :retour="{ label: 'Les candidats', to: '/candidats/' }">
      <p v-if="!p.statutPage.startsWith(p.description.replace(/\.$/, ''))">{{ p.description }}</p>
      <template #apres>
        <div class="flex flex-wrap items-center justify-between gap-x-10 gap-y-4">
          <p class="flex flex-wrap items-center gap-x-3 gap-y-2 text-sm text-muted">
            <UBadge color="neutral" variant="subtle" size="lg">{{ p.statutPage.replace(/\.$/, '') }}</UBadge>
            <span><Programme :c="c" /></span>
            <SourceBtn v-if="gr.documents_lus?.length" :ids="gr.documents_lus" label="Documents lus" />
          </p>
          <!-- eslint-disable-next-line vue/no-v-html -->
          <p v-if="p.filTete" class="w-full text-sm text-muted [&>a]:text-primary [&>a]:underline [&>a]:underline-offset-4" v-html="p.filTete" />
          <nav class="flex flex-wrap gap-x-6 gap-y-2 text-sm font-medium" aria-label="Sur cette page">
            <a v-for="s in sections" :key="s.to" :href="s.to" class="inline-block rounded-sm py-1.5 text-default underline decoration-(--ui-border-accented) underline-offset-4 outline-primary/40 hover:decoration-current focus-visible:outline-2">{{ s.label }}</a>
          </nav>
        </div>
      </template>
    </EnteteSection>

    <SectionPage v-if="!horsGrille" id="resume" titre="En bref">
      <template #intro>
        <!-- Forme courte de « En une phrase », celle de « Le budget » : la forme complète reste dans le rapport. -->
        <Segments :parts="g.phrase(c)" />
      </template>
      <p v-if="c.mention_programme" class="-mt-4 mb-10 max-w-3xl text-sm text-muted">{{ c.mention_programme }}</p>

      <template v-if="cle">
        <ul class="grid gap-4 md:grid-cols-3">
          <li class="rounded-xl border border-default p-6 sm:p-7">
            <p class="flex min-h-7 items-center gap-1.5 text-sm font-semibold text-muted">Ce que le programme annonce<InfoBulle titre="Ce que le programme annonce" :texte="regleDeLigne('Ce que le programme annonce')" libelle="Règle de méthode : ce que le programme annonce" /></p>
            <template v-if="cle.annonce.valeur">
              <p class="chiffre mt-3 text-4xl text-highlighted md:max-lg:text-3xl"><N :v="cle.annonce.valeur" /></p>
              <p class="mt-3 text-sm leading-relaxed text-muted"><Segments :parts="cle.annonce.suite" /></p>
            </template>
            <p v-else class="mt-3 text-lg font-semibold leading-snug text-highlighted"><Segments :parts="cle.annonce.suite" /></p>
          </li>
          <li class="rounded-xl border border-default p-6 sm:p-7">
            <p class="flex min-h-7 items-center gap-1.5 text-sm font-semibold text-muted">Ce que nous avons pu vérifier<InfoBulle titre="Après vérification" :texte="T_BUDGET.apresVerification" libelle="Que veut dire « après vérification » ?" /></p>
            <p class="chiffre mt-3 text-4xl text-highlighted md:max-lg:text-3xl"><N :v="cle.tient.valeur!" /></p>
            <p class="mt-3 text-base font-semibold leading-snug text-highlighted">
              <span class="sr-only">Et le déficit ? </span><Segments :parts="[cle.tient.pastille!]" /><template v-if="!gr.il_dit_vrai?.lignes_confrontees">{{ T_SITE.calculAuteur }}</template><Terme t="Et le déficit ?" />
            </p>
            <p class="mt-2 text-sm leading-relaxed text-muted"><Segments :parts="cle.tient.suite" /></p>
          </li>
          <li class="rounded-xl border border-default p-6 sm:p-7">
            <p class="flex min-h-7 items-center gap-1.5 text-sm font-semibold text-muted">Chiffres fiables ?<Terme t="Chiffres fiables ?" /></p>
            <template v-if="cle.fiables.valeur">
              <p class="chiffre mt-3 text-4xl text-highlighted md:max-lg:text-3xl"><N :v="cle.fiables.valeur" /></p>
              <p class="mt-3 flex flex-wrap items-center gap-2 text-sm text-muted">
                <InfoBulle titre="Chiffres fiables ?" :texte="[g.GM.il_dit_vrai.definition, 'Seuil : ' + g.GM.il_dit_vrai.seuils[gr.il_dit_vrai.lettre] + '.']" pastille><Mot :l="gr.il_dit_vrai.lettre" /></InfoBulle>
              </p>
              <p v-if="p.autreBoutFiables" class="mt-2 text-sm text-muted"><Libelle :t="p.autreBoutFiables"><Terme t="autre bout" /></Libelle></p>
            </template>
            <p v-else class="mt-3 flex flex-wrap items-center gap-1.5 text-lg font-semibold leading-snug text-highlighted">{{ TROP_PEU.charAt(0).toUpperCase() + TROP_PEU.slice(1) }}<Terme t="trop peu de chiffres vérifiables" /></p>
            <p class="mt-2 text-sm leading-relaxed text-muted"><Segments :parts="cle.fiables.suite" /></p>
          </li>
        </ul>

        <div class="mt-10 overflow-hidden rounded-xl border border-default">
          <p class="flex items-center justify-between gap-3 border-b border-default bg-elevated px-6 py-4 font-semibold text-highlighted">
            Le résultat en détail<span class="flex items-center gap-1.5"><UBadge color="neutral" variant="outline">calcul de l'auteur</UBadge><InfoBulle titre="Règles de calcul" :texte="reglesDeCalcul" libelle="Règles de calcul" /></span>
          </p>
          <dl class="divide-y divide-default">
            <div v-if="blocsAnnonce[1]" class="ligne-detail">
              <dt>{{ BILAN }}</dt>
              <dd><Bilan :bloc="blocsAnnonce[1]" /></dd>
            </div>
            <div v-for="l in lignes" :key="l[0]" class="ligne-detail">
              <dt><Libelle :t="l[0]"><Terme v-if="termeDeLigne(l[0])" :t="termeDeLigne(l[0])!" :titre="l[0]" /><InfoBulle v-else-if="regleDeLigne(l[0])" :titre="l[0]" :texte="regleDeLigne(l[0])" :libelle="'Règle de méthode : ' + l[0]" /></Libelle></dt>
              <dd><Resultat :parts="l[1] === g.ecart && etapesCascade ? g.ecart(c, true) : l[1](c)" :sans-postes="l[1] === g.ecart && !!etapesCascade" /><CascadeEcart v-if="l[1] === g.ecart && etapesCascade" :etapes="etapesCascade" /></dd>
            </div>
            <div v-if="ct.mesures_fragiles.length" class="ligne-detail">
              <dt><Libelle t="Mesures juridiquement fragiles"><InfoBulle titre="Mesures juridiquement fragiles" :texte="regleDeLigne('Mesures juridiquement fragiles')" libelle="Règle de méthode : mesures juridiquement fragiles" /></Libelle></dt>
              <dd>
                <ul v-if="fragiles.length > 1" class="max-w-xl list-disc space-y-1.5 pl-5 marker:text-dimmed">
                  <li v-for="(f, i) in fragiles" :key="i"><Segments :parts="f" /></li>
                </ul>
                <Segments v-else :parts="fragiles[0]!" />
              </dd>
            </div>
            <div class="ligne-detail">
              <dt><Libelle t="Choix de calcul qui changent le résultat"><InfoBulle titre="Choix de calcul qui changent le résultat" :texte="regleDeLigne('Choix de calcul qui changent le résultat')" libelle="Règle de méthode : choix de calcul qui changent le résultat" /></Libelle></dt>
              <dd class="max-w-xl space-y-2"><p v-for="(parts, i) in g.choix(c)" :key="i"><Segments :parts="parts" /></p></dd>
            </div>
            <div class="ligne-detail">
              <dt><Libelle t="Transparence"><InfoBulle titre="Transparence" :texte="g.GM.transparence" libelle="Comment la transparence est mesurée" /></Libelle></dt>
              <dd><Segments :parts="g.transparence(c)" /></dd>
            </div>
          </dl>
        </div>
        <AideInfobulles class="mt-4" />
      </template>
      <!-- Liste à part : trois des quatre lignes du tableau de la fiche disent sans objet, comme le statut en tête de page ; reste la transparence. -->
      <dl v-else class="max-w-3xl divide-y divide-default overflow-hidden rounded-xl border border-default">
        <div class="ligne-detail">
          <dt><Libelle t="Transparence"><InfoBulle titre="Transparence" :texte="g.GM.transparence" libelle="Comment la transparence est mesurée" /></Libelle></dt>
          <dd><Segments :parts="g.transparence(c)" /></dd>
        </div>
      </dl>

      <div class="mt-8 flex flex-wrap gap-3">
        <UButton v-if="nLignes" :to="{ path: '/le-budget/verifications/', query: { candidat: c.id } }" color="neutral" variant="outline" icon="i-lucide-list-checks">Ses lignes vérifiées ({{ nLignes }})</UButton>
        <UButton v-if="gr.liste_a_part !== null && gr.liste_a_part !== undefined" :to="{ path: '/le-budget/comparer/', query: { a: c.id } }" color="neutral" variant="outline" icon="i-lucide-columns-2">Comparer avec un autre candidat</UButton>
        <UButton to="/et-pour-moi/" color="neutral" variant="outline" icon="i-lucide-calculator">Et pour moi ?</UButton>
      </div>
    </SectionPage>

    <SectionPage v-if="p.mesures" id="mesures" titre="Les mesures, une par une" fond>
      <MesuresFiche :nom="slug + '.mesures'" />
    </SectionPage>

    <SectionPage id="fiche" titre="La fiche" class="border-t border-default">
      <div :class="dansGrille ? 'sans-resultat' : p.phraseReprise ? 'sans-rappel' : gr.liste_a_part ? 'sans-tableau' : undefined">
        <TexteRepris :nom="slug + '.fiche'" />
      </div>
    </SectionPage>

    <SectionPage id="detail" titre="Le détail des calculs" fond>
      <template #intro>
        L'annexe du rapport pour ce programme : documents lus, analyse, solde 2032, transparence et sources. Elle est repliée<template v-if="!p.detailCourt"> ; choisissez une partie pour l'ouvrir</template>.
        <!-- eslint-disable-next-line vue/no-v-html -->
        <span v-if="p.filDetail" class="mt-3 block text-base [&>a]:text-primary [&>a]:underline [&>a]:underline-offset-4" v-html="p.filDetail" />
      </template>
      <nav v-if="!p.detailCourt && p.sommaireDetail?.length" aria-label="Parties du détail">
        <ul class="grid max-w-4xl gap-x-10 sm:grid-cols-2">
          <li v-for="s in p.sommaireDetail" :key="s.id" class="border-b border-default">
            <a :href="'#' + s.id" class="flex h-full items-center justify-between gap-4 py-4 font-medium text-default hover:text-primary" @click="deplier">
              {{ s.texte }}<UIcon name="i-lucide-arrow-down" class="size-4 shrink-0 text-dimmed" />
            </a>
          </li>
        </ul>
      </nav>
      <details ref="annexe" class="group" :class="p.detailCourt ? '' : 'mt-10'">
        <summary class="inline-flex cursor-pointer list-none items-center gap-2 rounded-md border border-accented bg-default px-4 py-2 text-sm font-medium text-default outline-primary/40 hover:bg-elevated focus-visible:outline-2">
          <UIcon name="i-lucide-chevron-down" class="size-4 text-muted transition-transform group-open:rotate-180" />
          <span class="group-open:hidden">Afficher tout le détail</span><span class="hidden group-open:inline">Replier le détail</span>
        </summary>
        <div class="mt-10 min-w-0">
          <TexteRepris :nom="slug + '.detail'" />
        </div>
      </details>
    </SectionPage>
  </div>
</template>

<style scoped>
.ligne-detail { display: grid; gap: .5rem 2rem; padding: 1.25rem 1.5rem; }
.ligne-detail > dt { font-weight: 600; color: var(--ui-text-highlighted); }
.ligne-detail > dd { line-height: 1.625; color: var(--ui-text); }
@media (min-width: 48rem) { .ligne-detail { grid-template-columns: 17rem 1fr; padding-block: 1.5rem; } }
</style>
