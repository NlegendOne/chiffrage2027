import glossaire from '~~/.donnees/glossaire.json'
import synthese from '~~/.donnees/synthese.json'
import { sansInsecables } from '~/utils/typo.mjs'
import { T_BUDGET } from '~/utils/textes'

// Règles de calcul du jeu de données, réparties par sujet : chacune va dans une infobulle, et une seule.
const GM: any = synthese.meta.grille
const surFragiles = (r: string) => /fragile/.test(r)
const surRepere = (r: string) => !surFragiles(r) && /repère|verdict/.test(r)
export const reglesDeCalcul: string[] = GM.regles.filter((r: string) => !surFragiles(r) && !surRepere(r))
const reglesFragiles: string[] = GM.regles.filter(surFragiles)
const reglesDuRepere: string[] = GM.regles.filter(surRepere)

// Glossaire du rapport et verdicts de la méthode, extraits tels quels par scripts/preparer.mjs : les infobulles
// n'écrivent aucune définition elles-mêmes. Un terme absent arrête la génération.
const termes: Record<string, string> = Object.fromEntries(Object.entries(glossaire.termes).map(([t, d]) => [sansInsecables(t), d]))
const verdicts: Record<string, string> = glossaire.verdicts

export function definirTerme(terme: string): string {
  const d = termes[sansInsecables(terme)]
  if (!d) throw new Error('terme absent du glossaire du rapport : ' + terme)
  return d
}

// Précisions ajoutées à la définition d'un terme, partout où il s'affiche.
const PRECISIONS: Record<string, string[]> = {
  'repère': reglesDuRepere,
  'liste à part': [GM.liste_a_part],
  'chemin vers 3 %': [T_BUDGET.limites[0]!]
}
export const expliquerTerme = (terme: string): string[] => [definirTerme(terme), ...(PRECISIONS[sansInsecables(terme)] || [])]

// « à risque » : la règle de la méthode suffit ; la définition complète du glossaire est donnée sur les lignes « fragiles ».
const TERME_DU_VERDICT: Record<string, string | null> = { 'non vérifiable': 'non vérifiable', 'à risque': null }

// Un verdict : sa règle dans la méthode, puis l'entrée du glossaire qui le concerne.
export function definirVerdict(categorie: string): string[] {
  const regle = verdicts[categorie]
  if (!regle) throw new Error('verdict absent de la méthode : ' + categorie)
  const terme = categorie in TERME_DU_VERDICT ? TERME_DU_VERDICT[categorie] : 'confronté'
  return [regle.charAt(0).toUpperCase() + regle.slice(1) + '.', ...(terme ? [definirTerme(terme)] : [])]
}

const TERME_DE_LIGNE: Record<string, string> = {
  'Et le déficit ? Ce que nous avons pu vérifier': 'Et le déficit ?',
  'Solde strict': 'solde strict',
  'Avec les mesures juridiquement fragiles': 'fragile',
  'Chiffres fiables ?': 'Chiffres fiables ?'
}

// Terme du glossaire qui explique une ligne de résultat (page d'un candidat, comparaison).
export const termeDeLigne = (libelle: string): string | undefined => TERME_DE_LIGNE[sansInsecables(libelle)]

// Lignes sans terme au glossaire : la règle de la page d'origine ou des données qui les explique.
const REGLE_DE_LIGNE: Record<string, string[]> = {
  'Ce que le programme annonce': [T_BUDGET.origines[0]![1]],
  'D\'où vient l\'écart': [T_BUDGET.methode[1]!, T_BUDGET.methode[2]!],
  'Mesures juridiquement fragiles': [GM.ca_tient.fragiles, ...reglesFragiles],
  'Choix de calcul qui changent le résultat': [T_BUDGET.limites[3]!, GM.decisions]
}
export const regleDeLigne = (libelle: string): string[] | undefined => REGLE_DE_LIGNE[sansInsecables(libelle)]
