<script setup lang="ts">
// Page de texte reprise du rapport : sommaire à côté du texte sur grand écran, replié au-dessus sinon.
const props = defineProps<{ nom: string, repere?: string }>()
const p = pageSeo(props.nom)
const sommaire: { niveau: number, id: string, texte: string }[] = p.sommaire || []
const haut = Math.min(...sommaire.map(s => s.niveau))
// Le rapport ouvre sur son propre sommaire : sur petit écran, le sommaire replié ferait doublon.
const replie = sommaire.length > 0 && sommaire[0]!.id !== 'sommaire'
</script>

<template>
  <div>
    <header class="border-b border-default bg-elevated/40">
      <UContainer class="py-10 sm:py-12">
        <p v-if="repere" class="mb-4 flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-primary"><UIcon name="i-lucide-file-text" class="size-4.5" />{{ repere }}</p>
        <h1 class="max-w-4xl text-pretty text-3xl font-bold leading-tight text-highlighted sm:text-4xl lg:text-5xl">{{ p.h1 }}</h1>
        <!-- eslint-disable-next-line vue/no-v-html -->
        <p v-if="p.chapo" class="mt-5 max-w-3xl text-lg leading-relaxed text-muted [&>a]:text-primary [&>a]:underline [&>a]:underline-offset-4" v-html="p.chapo" />
        <!-- eslint-disable-next-line vue/no-v-html -->
        <p v-if="p.fil" class="mt-4 max-w-3xl text-sm text-muted [&>a]:text-primary [&>a]:underline [&>a]:underline-offset-4" v-html="p.fil" />
      </UContainer>
    </header>
    <UContainer class="grid gap-x-12 gap-y-8 py-12 sm:py-16" :class="sommaire.length ? 'xl:grid-cols-[1fr_15rem]' : ''">
      <details v-if="replie" class="group rounded-xl border border-default p-5 xl:hidden">
        <summary class="flex cursor-pointer list-none items-center justify-between font-semibold text-highlighted">Sommaire<UIcon name="i-lucide-chevron-down" class="size-5 text-muted transition-transform group-open:rotate-180" /></summary>
        <ul class="mt-4 space-y-1 text-sm">
          <li v-for="s in sommaire" :key="s.id" :class="s.niveau > haut ? 'pl-4' : ''"><a :href="'#' + s.id" class="block py-1 text-muted hover:text-highlighted">{{ s.texte }}</a></li>
        </ul>
      </details>
      <article class="min-w-0">
        <TexteRepris :nom="nom" />
      </article>
      <nav v-if="sommaire.length" class="hidden xl:block" aria-label="Sommaire">
        <div class="sticky top-24 max-h-[calc(100vh-8rem)] overflow-y-auto">
          <p class="mb-3 text-sm font-semibold text-highlighted">Sur cette page</p>
          <ul class="space-y-0.5 border-l border-default text-sm">
            <li v-for="s in sommaire" :key="s.id"><a :href="'#' + s.id" class="-ml-px block border-l border-transparent py-1 text-muted hover:border-primary hover:text-highlighted" :class="s.niveau > haut ? 'pl-8' : 'pl-5'">{{ s.texte }}</a></li>
          </ul>
        </div>
      </nav>
    </UContainer>
  </div>
</template>
