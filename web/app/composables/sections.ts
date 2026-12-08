import type { NavigationMenuItem } from '@nuxt/ui'

// Sous-menus des deux sections : le budget (pour le pays) et le simulateur (pour un foyer).
export function useLiensBudget(): ComputedRef<NavigationMenuItem[]> {
  const route = useRoute()
  const ici = (chemin: string) => route.path.replace(/\/?$/, '/') === chemin
  return computed(() => [
    { label: 'Vue d\'ensemble', to: '/le-budget/', icon: 'i-lucide-layout-grid', active: ici('/le-budget/') },
    { label: 'Chiffre par chiffre', to: '/le-budget/verifications/', icon: 'i-lucide-list-checks', active: ici('/le-budget/verifications/') },
    { label: 'Comparer', to: '/le-budget/comparer/', icon: 'i-lucide-columns-2', active: ici('/le-budget/comparer/') }
  ])
}
