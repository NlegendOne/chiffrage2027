<script setup lang="ts">
// Une mesure d'un programme : son effet sur le foyer et, à la demande, ce qui en reste après prime d'activité, allocations et impôt.
const props = defineProps<{ sim: ReturnType<typeof creerSimulateur>, etat: any, id: string, m: any }>()
const ouvert = ref(false)
const blocs = computed(() => ouvert.value ? props.sim.cascade(props.etat, props.id, props.m.k) : [])
</script>

<template>
  <li class="rounded-lg border border-default bg-default">
    <div class="p-4">
      <button type="button" class="flex w-full cursor-pointer items-start gap-2 rounded-md py-0.5 text-left outline-primary/40 focus-visible:outline-2" :aria-expanded="ouvert" :data-casc="id + '|' + m.k" @click="ouvert = !ouvert">
        <UIcon name="i-lucide-chevron-right" class="mt-0.5 size-4 shrink-0 text-muted transition-transform" :class="ouvert ? 'rotate-90' : ''" />
        <span class="font-medium text-highlighted">{{ m.lab }}</span>
      </button>
      <p class="mt-2.5 flex flex-wrap items-center gap-x-3 gap-y-2 pl-6"><span class="aligne font-semibold text-highlighted" data-mesure>{{ m.valeur }}</span><Niveau :n="m.niveau" /><SourceBtn :ids="m.src" /></p>
    </div>
    <div v-if="ouvert" class="space-y-3 border-t border-default p-4">
      <dl v-for="(b, i) in blocs" :key="i" class="space-y-1.5" :data-lecture="i">
        <p v-if="b.lecture" class="text-xs font-semibold uppercase tracking-wider text-muted">{{ b.lecture }}</p>
        <div v-for="x in b.lignes" :key="x[0]" class="flex justify-between gap-4"><dt class="text-muted">{{ x[0] }}</dt><dd class="aligne">{{ x[1] }}</dd></div>
        <div class="flex justify-between gap-4 border-t border-default pt-1.5 font-semibold text-highlighted"><dt>Ce qui reste vraiment</dt><dd class="aligne" :data-net="b.net">{{ b.reste }}</dd></div>
      </dl>
    </div>
  </li>
</template>
