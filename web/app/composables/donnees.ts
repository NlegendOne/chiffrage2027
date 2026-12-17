import site from '~~/.donnees/site.json'
import synthese from '~~/.donnees/synthese.json'
import axe from '~~/.donnees/axe.json'
import pages from '~~/.donnees/pages.json'
import textes from '~~/.donnees/textes.json'

export const DOMAINE = 'https://chiffrage2027.fr'
export const AUTEUR = 'Nicolas Langlois d\'Estaintot'
export const CONTACT = 'contact@chiffrage2027.fr'

export const useSite = () => site
export const useSynthese = (): any => synthese
export const useAxe = (): any => axe
export const usePages = (): Record<string, any> => pages
export const useTextes = () => textes

// Jeux complets, chargés seulement par les pages qui les affichent.
export const chargerJeu = (): Promise<any> => import('~~/.donnees/jeu.json').then(m => m.default)
export const chargerMenages = (): Promise<any> => import('~~/.donnees/menages.json').then(m => m.default)
export const chargerSimulateur = (): Promise<any> => import('~~/.donnees/simulateur.json').then(m => m.default)
export const chargerMoteur = (): Promise<any> => import('~~/.donnees/moteur.mjs').then(m => m.default)

export interface FicheCandidat { id: string, slug: string, chemin: string, groupe: 'grille' | 'a_part' | 'retire', nom: string, parti: string, carte?: { annonce: string, deficit: string } }

const nomDeFamille = (nom: string) => (nom.startsWith('Dominique') ? 'Villepin' : nom.split(' ').slice(1).join(' ')).normalize('NFD').replace(/[̀-ͯ]/g, '')

// Candidats qui ont une page, par ordre alphabétique du nom de famille (ordre de l'accueil d'origine).
export function useCandidats(): FicheCandidat[] {
  const parId: Record<string, any> = Object.fromEntries(synthese.candidats.map((c: any) => [c.id, c]))
  return (site.candidats as any[])
    .map(c => ({ ...c, nom: parId[c.id].nom, parti: parId[c.id].parti }))
    .sort((a, b) => nomDeFamille(a.nom).localeCompare(nomDeFamille(b.nom), 'fr'))
}

export function useChemins() {
  const chemins: Record<string, string> = Object.fromEntries((site.candidats as any[]).map(c => [c.id, c.chemin]))
  return (id: string): string | undefined => chemins[id]
}

export function pageSeo(nom: string) {
  const p = pages[nom as keyof typeof pages] as any
  useSeoMeta({ title: p.titre, description: p.description, ogTitle: p.titreCourt, ogDescription: p.description, ogUrl: DOMAINE + p.chemin })
  useHead({ link: [{ rel: 'canonical', href: DOMAINE + p.chemin }], script: p.jsonld ? [{ type: 'application/ld+json', innerHTML: p.jsonld }] : [] })
  return p
}

export function seo(chemin: string, titre: string, description: string, titreCourt?: string) {
  useSeoMeta({ title: titre, description, ogTitle: titreCourt || titre, ogDescription: description, ogUrl: DOMAINE + chemin })
  useHead({ link: [{ rel: 'canonical', href: DOMAINE + chemin }] })
}
