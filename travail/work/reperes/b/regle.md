# Règle de relevé du repère numérique (fixée le 16/11/2026 à 15 h 55, avant tout relevé)

But : pour chaque ligne vérifiée, relever dans le texte du repère la valeur en Md€ à laquelle le chiffre du candidat est comparé, pour tracer deux barres sur une même échelle. Aucun calcul nouveau, aucune estimation.

1. Le repère numérique est la valeur, en Md€ par an, que le texte du repère donne pour la même mesure, la même grandeur et le même périmètre que le chiffre du candidat. Quand le texte ramène lui-même un chiffrage au périmètre du candidat (règle de proportion, conversion déjà écrite avec son résultat), on relève ce résultat, pas le chiffre de départ.
2. Fourchette écrite dans le texte : repere_min_md et repere_max_md. Valeur unique : les deux champs sont égaux. « Environ 5 » se relève 5. Plusieurs sources donnant des valeurs différentes pour la même grandeur : min et max de ces valeurs.
3. On ne calcule rien qui ne soit pas écrit : si le texte ne donne pas de valeur en Md€ pour la grandeur comparée (autre unité, autre périmètre non converti, ordre de grandeur sans chiffre, simple jugement), les deux champs valent null et statut = "non trouvé".
4. Pas de repère (champ vide, « aucun repère public ») : null, statut = "sans repère".
5. Ligne sans chiffre du candidat : on relève quand même le repère s'il existe.
6. Les valeurs sont relevées en valeur absolue, dans le sens du chiffre du candidat (un coût de 5 Md€ se relève 5, une économie de 5 Md€ se relève 5).
7. En cas de doute entre deux lectures : null, statut = "ambigu", et la raison en une phrase.

Sortie : un fichier JSON, liste de 122 objets {"cle", "repere_min_md", "repere_max_md", "statut" ("relevé", "non trouvé", "sans repère", "ambigu"), "extrait" (les mots du texte d'où vient la valeur, 12 mots au plus)}. Nombres en décimal avec point. Même ordre que l'entrée.
