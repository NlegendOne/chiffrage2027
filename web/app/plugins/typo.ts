import { typo } from '~/utils/typo.mjs'

declare module 'vue' {
  interface ComponentCustomProperties { $typo: <T>(valeur: T) => T }
}

// Appelée par chaque interpolation des gabarits (greffon typo-gabarits de nuxt.config.ts).
export default defineNuxtPlugin((nuxtApp) => {
  nuxtApp.vueApp.config.globalProperties.$typo = <T>(valeur: T) => (typeof valeur === 'string' ? typo(valeur) : valeur) as T
})
