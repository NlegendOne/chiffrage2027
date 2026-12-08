<script setup lang="ts">
// Une section de page : titre, phrase d'introduction, contenu. Beaucoup d'air entre deux sections.
defineProps<{ titre: string, id?: string, fond?: boolean }>()
</script>

<template>
  <section :id="id" :aria-labelledby="id ? 't-' + id : undefined" :class="fond ? 'border-y border-default bg-elevated/40' : ''">
    <UContainer class="py-16 sm:py-20">
      <h2 :id="id ? 't-' + id : undefined" class="max-w-3xl text-balance text-2xl font-bold text-highlighted sm:text-3xl">{{ titre }}</h2>
      <div v-if="$slots.intro" class="mt-4 max-w-3xl text-pretty text-lg leading-relaxed text-muted">
        <slot name="intro" />
      </div>
      <div class="mt-10">
        <slot />
      </div>
    </UContainer>
  </section>
</template>
