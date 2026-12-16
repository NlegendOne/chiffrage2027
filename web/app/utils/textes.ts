// Textes fixes repris mot pour mot des deux pages d'origine (gabarits le-budget.html et et-pour-moi.html).
// Le script de contrôle vérifie que chacun figure tel quel dans la page d'origine : rien n'est récrit ici.
// Seules les espaces insécables sont posées, comme dans les pages d'origine.
import { typoProfond } from './typo.mjs'

const poser = <T>(textes: T): T => typoProfond(textes)

export const T_BUDGET = poser({
  titre: 'Ce que les programmes annoncent, ce que nous avons pu vérifier',
  portee: 'La grille juge le chiffrage, pas les mesures ni les candidats. Le résultat « Et le déficit ? » décrit ce qui est documenté à ce jour, pas l\'effet certain d\'un programme : un candidat qui publie le détail de ses économies voit son solde vérifié évoluer.',
  axeTient: 'Une fois les chiffres vérifiés, le programme réduit-il le déficit, ou le creuse-t-il, et de combien ?',
  axeNiveaux: 'Le résultat se lit en un mot et un montant : le programme creuse le déficit, le réduit, ou le ramène sous 3 %.',
  axeFiables: 'Les montants annoncés sont-ils proches des chiffrages indépendants, ou enjolivés ?',
  apresVerification: [
    'Calcul de l\'auteur du rapport : chaque mesure est comptée à son niveau de 2032, chaque chiffre du candidat confronté à un repère dont l\'origine et l\'année sont données.',
    'Ce n\'est ni un chiffrage officiel ni une prévision : un calcul statique, sans gain de croissance.',
    'Les mesures juridiquement fragiles sont comptées à part.'
  ],
  losange: 'Le losange montre ce que le programme annonce : la somme, faite par l\'auteur, des annonces chiffrées du candidat, qui peut différer du total qu\'il affiche.',
  soldePositif: 'Un solde positif réduit le déficit. Les montants sont convertis en points de PIB 2026.',
  cheminDe: '(de 5,4 % du PIB en 2026 à 3 % en 2032)',
  detailEcart: 'Le détail de l\'écart entre l\'annonce et ce que nous avons pu vérifier est sur la fiche de chaque candidat.',
  axe: 'Points de PIB 2026, solde des mesures en 2032',
  legende: { annonce: 'Ce que le programme annonce', sans: 'Sans les mesures fragiles', avec: 'Avec les mesures fragiles' },
  listeAPart: 'signe du solde non établi : moins de trois mesures chiffrées ou chiffrables',
  incompletTitre: 'Données incomplètes : plusieurs programmes sont incomplets ou non officialisés',
  incompletFin: 'Chaque fiche dit si son programme est incomplet, non officialisé ou ancien.',
  toutesLesLignes: 'Afficher toutes les lignes',
  confronteesSeules: 'Afficher seulement les lignes confrontées à un repère',
  chiffresLede: 'Une recette surestimée ou un coût sous-estimé enjolive le programme. Chaque carte reprend une ligne examinée des fiches du rapport : le chiffre du candidat, le repère avec son origine et son année, le verdict. Les lignes confrontées à un repère, celles qui comptent pour « Chiffres fiables ? », sont affichées d\'abord ; les autres restent à un clic.',
  situationLede: 'Les quatre chiffres que tout programme doit affronter.',
  comparerLede: 'Choisissez deux candidats : les mêmes lignes s\'affichent en regard.',
  sources: 'Sources : programmes des candidats, données officielles et chiffrages de tiers (détail dans les fiches)',
  origines: [
    ['Le candidat', 'Ce que dit le programme, avec la date du document lu.'],
    ['Repère', 'Le chiffre de comparaison (chiffrage d\'un tiers, chiffrage d\'un promoteur ou donnée officielle), avec son origine et son année.'],
    ['Calcul de l\'auteur', 'Chiffre calculé par nous, et non repris d\'un candidat ou d\'un tiers.']
  ] as [string, string][],
  mots: {
    confronte: 'se dit d\'un montant annoncé qu\'on a pu comparer à un repère public.',
    nonVerifiable: 'aucun repère public n\'existe pour ce montant.',
    fragile: 'obstacle constitutionnel, conventionnel ou européen documenté ; la mesure sort du calcul du solde ; le résultat obtenu avec elle est donné à côté. Son montant reste confronté à un repère quand il en existe un pour la même mesure ; « juridiquement fragile » n\'est le verdict d\'une ligne que faute d\'un tel repère.',
    autreBout: 'quand nos repères forment une fourchette, nous retenons la valeur la plus favorable au candidat ; l\'autre bout est la valeur la moins favorable, toujours publiée.',
    tropPeu: 'signale un programme peu chiffré, pas un programme exact.',
    listeAPart: 'moins de trois mesures chiffrées ou chiffrables ; le signe du solde n\'est pas établi.'
  },
  methode: [
    'Sources : documents des candidats lus en entier ou page par page (liste par fiche dans le rapport), données officielles (Insee, Haut Conseil des finances publiques, Cour des comptes, lois de finances) et chiffrages de tiers, chacun avec son année.',
    'Chaque mesure est comptée à son niveau de 2032 ; chaque montant du candidat est confronté à un repère quand il en existe un, et l\'écart retenu est le plus favorable au candidat.',
    'Lignes floues et totaux non détaillés non crédités ; coûts annoncés sans financement comptés en entier ; mesures juridiquement fragiles comptées à part.',
    'Calcul statique : ni gain de croissance, ni effet sur les comportements, ni effet sur les taux d\'intérêt.'
  ],
  limites: [
    'Le repère commun (3 % de déficit en 2032) est un parti pris : il juge chaque programme à l\'aune de l\'engagement européen, pas de ses propres objectifs.',
    'Plusieurs programmes sont incomplets, non officialisés ou anciens : la fiche le signale.',
    'Les verdicts et les chiffrages de l\'auteur sont la part subjective du travail ; chaque solde est recalculé une seconde fois, sans voir le premier calcul, par une autre session de l\'assistant, et les verdicts sont relus de la même façon.',
    'Les choix du 15/11/2026 ont été arbitrés après avoir vu les résultats : ils sont datés, et le résultat obtenu avec l\'autre choix est donné quand il diffère.',
    'Les programmes évoluent : chaque fiche indique la date du programme analysé.'
  ],
  renvoi: 'La méthode complète (annexe B), les choix datés (annexe C) et l\'historique des mises à jour (annexe F) sont dans le rapport'
})

export const T_MENAGES = poser({
  titre: 'Et pour moi ? Ce que les programmes changeraient pour votre foyer',
  lede: 'Le simulateur applique les mesures chiffrables de chaque programme aux barèmes 2026.',
  retire: 'absent du simulateur, sa fiche reste dans le rapport.',
  retires: 'absents du simulateur, leurs fiches restent dans le rapport.',
  tri: { trier: 'Trier par gain, à ma demande', revenir: 'Revenir à l\'ordre tiré au hasard', parGain: 'par gain, sur le milieu de chaque fourchette, à votre demande', hasard: 'tiré au hasard à chaque visite' },
  conventions: ['Barèmes 2026', 'Calcul statique', 'En année pleine', 'Sans effet sur l\'emploi ni sur les prix'],
  deuxChiffres: {
    gain: 'Votre gain ou votre perte : ce que ses mesures chiffrables changent pour votre foyer.',
    facture: 'Son effet sur le déficit : ce qu\'il ajoute au déficit, ou lui retire, en 2032 après vérification, divisé entre tous les ménages.',
    garde: 'C\'est une moyenne nationale, pas votre part : on ne sait pas qui le paiera (impôts, économies ou dette). Les deux chiffres ne se soustraient pas l\'un de l\'autre.'
  },
  incomplet: 'contiennent au moins une mesure chiffrable pour un ménage ; les autres mesures annoncées apparaissent en pastilles « Annoncé, non chiffrable ». Plusieurs montants dépendent d\'une lecture du texte : ils sont affichés en fourchette.',
  profilsNote: 'Profils du rapport : quand une mesure dépend d\'un détail absent du profil (un enfant de moins de trois ans, par exemple), la fourchette couvre les deux cas.',
  parentIsole: 'Personne seule sans enfant : le parent isolé est hors du périmètre de ce simulateur.',
  energieNote: 'Volumes et facture préremplis avec la moyenne des ménages (SDES 2024) ; carburant au prix moyen de 2026.',
  aideLogement: 'Avec une aide au logement, la prime d\'activité et l\'aide elle-même réagissent à chaque euro de revenu (forfait logement, barème des aides au logement), ce que ce simulateur ne modélise pas. Un chiffre serait trompeur : nous préférons ne pas en afficher. Décochez la case pour voir le calcul sans aide au logement.',
  joint: 'Total calculé en appliquant les mesures ensemble : il diffère de la somme des lignes, car les mesures agissent sur les mêmes impôts ou prestations (par exemple, un impôt déjà annulé ne peut pas baisser une seconde fois).',
  cascadeAide: 'Sélectionnez une mesure pour voir ce qui reste vraiment après prime d\'activité, allocations et impôt.',
  sansEffet: 'mesures annoncées mais non chiffrables, ou sans effet sur ce foyer.',
  montants: 'Variation par an, signe écrit : « + » pour un gain, « - » pour une perte.',
  factureLegende: 'C\'est une moyenne nationale, pas la part de votre foyer : ce chiffre ne dit pas qui paiera ce déficit (impôts, économies ou dette), et il ne se retranche pas de votre gain.',
  financement: {
    avant: 'Ces gains sont-ils financés ? Voir l\'effet de chaque programme sur le déficit, sous la liste.',
    titre: 'Ces gains sont-ils financés ?',
    sousTitre: 'Effet de chaque programme sur le déficit public en 2032, après vérification, en euros par ménage et par an, moyenne nationale.',
    chapeau: 'Ce n\'est pas la facture de votre foyer. C\'est ce que le programme ajoute au déficit public, ou lui retire, divisé par le nombre de ménages. Personne ne sait aujourd\'hui qui le paiera : ne le retranchez pas de votre gain.'
  },
  pourquoi: {
    titre: 'Pourquoi les deux chiffres se ressemblent souvent ?',
    texte: 'Quand un programme baisse des impôts ou augmente des prestations sans les financer entièrement, l\'argent que reçoivent les ménages est une partie de ce qu\'il ajoute au déficit. Ramenés à un ménage, les deux chiffres sont alors du même ordre. Mais ils ne mesurent pas la même chose : votre gain est calculé pour votre foyer, sur les barèmes de 2026 ; l\'effet sur le déficit est une moyenne nationale, en 2032. Un déficit se paiera plus tard, par des impôts, des économies ou de la dette, et personne ne sait aujourd\'hui qui le paiera. C\'est pourquoi on ne retranche pas l\'un de l\'autre.'
  },
  profilsTransmission: 'Transmission d\'un patrimoine : somme versée une fois, au décès, calculée à part.',
  transmissionUneFois: 'Montant versé une fois, pas chaque année.',
  transmissionLede: 'Bloc séparé : droits de succession pour un patrimoine transmis par un parent à ses enfants, hors assurance-vie, et effet des mesures publiées.',
  transmissionBase: '(abattement de 100 000 € par enfant, barème en ligne directe).',
  transmissionNote: 'Autres candidats : aucune mesure chiffrable sur les successions et donations.',
  villepinNonChiffrable: 'successions en ligne directe exonérées jusqu\'à 1 M€ par enfant ; au-delà, barème non publié, non chiffrable.',
  partage: 'Rien n\'est enregistré ni envoyé : seule la personne à qui vous donnez le lien les verra.',
  horsChamp: [
    'Aides au logement (APL, ALS, ALF) et forfait logement de la prime d\'activité', 'Parent isolé (majorations et demi-part)', 'Plus de trois enfants',
    'Couple dont l\'un est salarié et l\'autre retraité', 'Micro-entreprise', 'Revenus du capital (épargne, loyers, dividendes)',
    'Complément familial et prestations de la petite enfance', 'Majoration des allocations familiales pour les enfants de 14 ans et plus',
    'Décalage de deux ans des ressources prises en compte pour les allocations familiales (revenus stables supposés)', 'Effets sur l\'emploi, les salaires et les prix'
  ],
  methode: [
    'Barèmes 2026 officiels : impôt sur le revenu (quotient familial, décote), prime d\'activité, allocations familiales, cotisations, CSG et CRDS, CSG des retraités selon le revenu fiscal de référence, droits de succession, TVA et accises.',
    'Seules les mesures dont les paramètres sont publiés sont calculées ; une mesure qui admet plusieurs lectures est calculée pour chacune et affichée en fourchette ; une mesure dont les modalités ne sont pas publiées n\'est pas chiffrée.',
    'Chaque mesure est appliquée puis la prime d\'activité, les allocations et l\'impôt sont recalculés : « ce qui reste vraiment » est le gain net.',
    'Le moteur retrouve les cas-types du rapport et des exemples officiels, et donne les mêmes résultats qu\'un second calculateur écrit séparément sur 6 000 situations.',
    'Montants arrondis à 10 €, en année pleine, sans effet sur l\'emploi ni sur les prix.'
  ],
  limites: [
    'Le revenu disponible ne tient pas compte des aides au logement, des revenus du capital ni des dépenses contraintes.',
    'Les ressources prises en compte par la Caf sont celles de deux ans plus tôt : le calcul utilise vos revenus actuels.',
    'Les gains d\'énergie supposent une baisse de taxe entièrement répercutée dans les prix. Carburant : volumes moyens de 2024 (SDES) au prix moyen de 2026 (gazole 2,06 €/L, SP95-E10 1,94 €/L, provisoire). Électricité et gaz : facture moyenne de 2024 par défaut ; saisissez la vôtre.',
    'La moyenne nationale du déficit par ménage ne dit rien de la répartition réelle de son financement.'
  ]
})

export const T_SITE = poser({
  mention: 'Outil d\'information, pas une consigne de vote.',
  statut: 'Projet personnel et citoyen, sans financement ni commanditaire.',
  viePrivee: 'Ni compte, ni cookie, ni traceur publicitaire.',
  // Quand aucun montant n'est confronté à un repère (choix P1 du générateur, accueil et tête des fiches).
  calculAuteur: ', selon le calcul de l\'auteur',
  // Phrase de « Comment lire les cartes » de l'accueil du générateur, redite là où l'écart se voit pour la première fois.
  ecart: 'L\'écart entre les deux ne dit pas qu\'un candidat se trompe sur tout : il vient d\'économies ou de recettes non détaillées, de mesures juridiquement fragiles, de chiffres corrigés par un repère et de mesures que le candidat ne chiffre pas.',
  ia: 'Réalisé avec l\'assistance d\'une IA (lecture des documents, calculs, rédaction) ; l\'auteur a fixé la méthode, tranche ce qui engage son nom et répond des chiffres et des verdicts.'
})
