<script setup lang="ts">
seo('/candidats/', 'Présidentielle 2027 : les candidats et leurs programmes', 'Une page par candidat : sa fiche, le détail des calculs et ses sources. Qui est candidat, qui ne l\'est pas.', 'Présidentielle 2027 : les candidats')
const D = useSynthese()
const parId: Record<string, any> = Object.fromEntries(D.candidats.map((c: any) => [c.id, c]))
const candidats = useCandidats()
const AXE = useAxe()
const groupes = [
  { titre: 'Dans la grille', note: 'Au moins trois mesures chiffrées ou chiffrables.', liste: candidats.filter(c => c.groupe === 'grille') },
  { titre: 'Liste à part', note: T_BUDGET.listeAPart.charAt(0).toUpperCase() + T_BUDGET.listeAPart.slice(1) + '.', liste: candidats.filter(c => c.groupe === 'a_part') },
  { titre: 'Hors du dossier', note: 'Fiches gardées, hors grille : candidature retirée, ou critère du dossier qui n\'est plus rempli.', liste: candidats.filter(c => c.groupe === 'retire') }
].filter(x => x.liste.length)
</script>

<template>
  <div>
    <EnteteSection repere="Les candidats" icone="i-lucide-users" titre="Une page par candidat">
      <p>Sa fiche, le détail des calculs et ses sources. Ordre alphabétique ; la grille, elle, ne classe pas les candidats.</p>
    </EnteteSection>

    <UContainer class="space-y-14 py-16 sm:py-20">
      <section v-for="x in groupes" :key="x.titre">
        <h2 class="text-2xl font-bold text-highlighted">{{ x.titre }} <span class="aligne text-lg font-medium text-muted">({{ x.liste.length }})</span></h2>
        <p class="mt-2 text-muted">
          {{ typo(x.note) }}
          <template v-if="x.liste[0]!.groupe === 'grille'">Chaque carte donne ce que le programme annonce, le résultat <span class="whitespace-nowrap">« <Terme t="Et le déficit ?">Et le déficit ?</Terme> »</span> et le mot de l'axe <span class="whitespace-nowrap">« <Terme t="Chiffres fiables ?">Chiffres fiables ?</Terme> ».</span></template>
          <Terme v-else-if="x.liste[0]!.groupe === 'a_part'" t="liste à part" />
        </p>
        <AideInfobulles v-if="x.liste[0]!.groupe === 'grille'" class="mt-3" />
        <ul class="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          <li v-for="c in x.liste" :key="c.id">
            <UPageCard :to="c.chemin" variant="outline" class="h-full" :ui="{ container: 'p-6' }">
              <div class="flex h-full flex-col">
                <p class="text-lg font-semibold text-highlighted">{{ c.nom }}</p>
                <p class="mt-2 text-sm text-muted">{{ c.parti }}</p>
                <dl v-if="c.carte" class="mt-auto space-y-4 pt-6 text-sm">
                  <div>
                    <dt class="text-xs font-medium text-muted">Ce que le programme annonce</dt>
                    <dd class="mt-1.5 leading-snug text-default">{{ c.carte.annonce }}</dd>
                  </div>
                  <div>
                    <dt class="text-xs font-medium text-muted">Et le déficit ?</dt>
                    <!-- Texte de la carte d'origine ; le libellé de l'axe, qui l'ouvre, en gras. -->
                    <dd class="mt-1.5 leading-snug text-default">
                      <template v-if="c.carte.deficit.startsWith(AXE.candidats[c.id].libelle)"><span class="font-semibold text-highlighted">{{ AXE.candidats[c.id].libelle }}</span>{{ c.carte.deficit.slice(AXE.candidats[c.id].libelle.length) }}</template>
                      <template v-else>{{ c.carte.deficit }}</template>
                    </dd>
                  </div>
                  <div>
                    <dt class="text-xs font-medium text-muted">Chiffres fiables ?</dt>
                    <dd class="mt-1.5"><Mot :l="fiables(parId[c.id].grille)" /></dd>
                  </div>
                </dl>
              </div>
            </UPageCard>
          </li>
        </ul>
      </section>
    </UContainer>

    <SectionPage id="qui-est-candidat" titre="Qui est candidat, qui ne l'est pas" fond>
      <TexteRepris nom="qui-est-candidat" />
    </SectionPage>
  </div>
</template>
