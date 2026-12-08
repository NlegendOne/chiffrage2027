// Espaces insécables : mêmes règles que le générateur du site (construire_site.py, TYPO) et que les deux pages d'origine.
const REGLES = [
  [/(\d) (?=\d{3}(?!\d))/g, '$1 '],
  [/ (?=[;:?!»%€]|Md€|M€)/g, ' '],
  [/« /g, '« '],
  [/(\d) (?=(?:postes|emplois|ans|points?|milliards?|millions?|enfants?)(?![a-zà-ÿ]))/g, '$1 ']
]

export function typo(texte) {
  for (const [regle, valeur] of REGLES) texte = texte.replace(regle, valeur)
  return texte
}

// Applique typo() à toutes les chaînes d'un objet, sauf aux adresses.
export function typoProfond(valeur, cle) {
  if (typeof valeur === 'string') return cle === 'url' ? valeur : typo(valeur)
  if (Array.isArray(valeur)) return valeur.map(v => typoProfond(v))
  if (valeur && typeof valeur === 'object') return Object.fromEntries(Object.entries(valeur).map(([k, v]) => [k, typoProfond(v, k)]))
  return valeur
}

export const sansInsecables = texte => texte.replace(/[  ]/g, ' ')
