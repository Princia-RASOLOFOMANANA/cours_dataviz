# Émissions de CO₂ : une même donnée, plusieurs interprétations

**Problématique :** quels pays contribuent le plus aux émissions de CO₂, et comment notre interprétation change-t-elle selon les indicateurs et les représentations graphiques utilisés ?

**Données :** [émissions de CO₂ par pays](https://github.com/owid/co2-data), Our World in Data, de 1750 à 2025. Le fichier compte le CO₂ issu des énergies fossiles et de l'industrie, hors déforestation.

**Outils :** Python avec `pandas` et `plotly`.

Pour chaque choix (indicateur, période, échelle), deux graphiques construits avec les mêmes données conduisent à des interprétations différentes. Une version améliorée, qui applique au moins 5 règles [GoldenViz](https://goldenviz.org/fr/summary.html), corrige ensuite leurs défauts.

## Effet de l'indicateur : émissions totales ou par habitant

| Émissions totales | Émissions par habitant |
|---|---|
| ![Émissions totales](images/co2_onglet2_total.png) | ![Émissions par habitant](images/co2_onglet2_par_habitant.png) |
| La Chine émet 12 417 Mt, soit 2,5 fois le volume des États-Unis. Le graphique la désigne comme principal responsable, sans tenir compte du nombre d'habitants. | Le Qatar arrive en tête avec 31,5 t par habitant, soit 6,6 fois la moyenne mondiale. Il ne représente pourtant que 0,3 % des émissions mondiales. |

**Graphique amélioré : nuage de points, part de la population et part des émissions**

![Part de la population et part des émissions](images/co2_onglet2_ameliore.png)

Chaque pays est placé selon sa part de la population mondiale et sa part des émissions mondiales. Au-dessus de la diagonale, le pays émet plus que son poids démographique. Le nombre écrit après le nom est l'indice de surémission : 3,9 pour l'Arabie saoudite, 3,1 pour les États-Unis, 1,9 pour la Chine et 0,5 pour l'Inde. Sur les 10 plus gros émetteurs, 8 sont au-dessus de la diagonale. Les axes sont logarithmiques pour que les petits pays ne soient pas tassés près de zéro : l'écart à la diagonale se lit de la même façon pour tous.

**Règles GoldenViz appliquées au nuage de points**

- **Clarté des unités et de l'échelle (règle 3)** : les Mt à gauche et les tonnes par habitant à droite ne se comparent pas. Le nuage utilise une seule unité sur les deux axes, le % du total mondial.
- **Contexte d'annotation (règle 5)** : rien ne permettait de juger si une valeur est élevée. La diagonale et les deux zones nommées donnent ce repère.
- **Surimpression dans les nuages de points (règle 13)** : peu de points, chacun nommé, avec des étiquettes placées pour ne pas se chevaucher.
- **Économie visuelle (règle 16)** : il fallait croiser deux graphiques de tête. Les deux indicateurs sont réunis dans un seul point.
- **Échelle appropriée (règle 17)** : sur une échelle linéaire, les petits pays seraient tassés près de zéro. Les axes sont logarithmiques, avec la même étendue en largeur et en hauteur.


## Effet de la période : une année ou depuis 1750

| Émissions de 2025 | Émissions cumulées depuis 1750 |
|---|---|
| ![Part des émissions de 2025](images/co2_onglet3_annee.png) | ![Part des émissions cumulées](images/co2_onglet3_cumul.png) |
| La Chine représente 32 % des émissions de 2025. Le graphique invite à lui demander l'essentiel de l'effort, alors qu'il ne couvre qu'une année. | Les États-Unis ont émis 23 % du CO₂ mondial depuis 1750, devant la Chine (16 %). Le graphique ne dit pas si ces émissions sont anciennes ou récentes. |

**Graphique amélioré : le poids de l'année relié au poids historique**

![Part de l'année et part du cumul](images/co2_onglet3_ameliore.png)

Les États-Unis passent de 13 % des émissions de 2025 à 23 % du cumul, la Chine de 32 % à 16 %. Le Royaume-Uni, l'Allemagne et la Russie pèsent aussi plus lourd dans le cumul. Rapporté à la population actuelle, le cumul est de 1 265 t par habitant pour les États-Unis et de 47 t pour l'Inde.

**Règles GoldenViz appliquées au graphique en pente**

- **Contexte d'annotation (règle 5)** : aucun lien visible entre l'année et le cumul. Chaque ligne relie les deux valeurs d'un pays.
- **Économie visuelle (règle 16)** : il fallait chercher chaque pays dans deux graphiques. Tout est réuni dans un seul.
- **Échelle appropriée (règle 17)** : des angles à gauche, des longueurs à droite. Le graphique utilise le même axe en %, à partir de zéro.
- **Type de graphique (règle 18)** : les angles du camembert se comparent mal. Les valeurs sont des positions sur un axe.
- **Cohérence des couleurs catégorielles (règle 24)** : les pays sont en couleur à gauche et tous en vert à droite. Chaque pays garde la même couleur que dans les autres graphiques.

## Effet de l'échelle : linéaire ou logarithmique

Les deux graphiques montrent les mêmes données. À gauche, chaque graduation de l'axe ajoute la même quantité de CO₂. À droite, chaque graduation multiplie la quantité par 10.

| Échelle linéaire | Échelle logarithmique |
|---|---|
| ![Échelle linéaire](images/co2_onglet4_lineaire.png) | ![Échelle logarithmique](images/co2_onglet4_log.png) |
| Les volumes se comparent bien, mais les pays du bas paraissent immobiles. | Les rythmes se comparent bien, mais les volumes paraissent proches alors que la Chine émet 14,5 fois plus que l'Iran. |

**Graphique amélioré : indice base 100 en 1990**

![Indice base 100 en 1990](images/co2_onglet4_ameliore.png)

Depuis 1990, les émissions sont multipliées par 5,5 en Inde, par 5 en Chine et par 4 en Iran. Elles varient de −2 % aux États-Unis, de −17 % au Japon et de −31 % en Russie. L'ensemble du monde est à 171, soit +71 %.

**Règles GoldenViz appliquées aux courbes en base 100**

- **Contexte d'annotation (règle 5)** : aucun point de comparaison. La ligne du niveau de 1990 et la valeur du monde servent de repère.
- **Échelle appropriée (règle 17)** : à gauche, les évolutions sont cachées ; à droite, les écarts sont écrasés. L'indice base 100 part de zéro et montre les évolutions de tous les pays.
- **Économie visuelle (règle 16)** : deux graphiques pour une même question. Un seul graphique, lisible pour tous les pays.
- **Type de graphique (règle 18)** : les volumes empêchent de comparer les évolutions. Tous les pays partent du même point.
- **Référence zéro pour les valeurs divergentes (règle 25)** : hausses et baisses n'étaient pas séparées. Les hausses sont au-dessus de la ligne 100, les baisses en dessous.

## Réponse à la problématique

### Quels pays contribuent le plus ?

Aucun pays n'arrive en tête partout. En 2025, la Chine émet le plus (31,8 % du total mondial), les États-Unis ont le plus émis depuis 1750 (23,3 %) et le Qatar émet le plus par habitant (31,5 t, pour une moyenne mondiale de 4,7 t). La Chine et les États-Unis sont dans les trois premiers à la fois pour les émissions de l'année et pour le cumul depuis 1750 : ce sont les plus gros contributeurs, mais leur responsabilité ne se mesure pas de la même façon.

### Comment l'interprétation change

| Choix | Ce qui change dans la lecture | Risque de mauvaise interprétation |
|---|---|---|
| Indicateur : total ou par habitant | Le premier pays passe de la Chine au Qatar | Le total accuse les pays très peuplés, la moyenne par habitant les petits pays producteurs de pétrole |
| Période : une année ou depuis 1750 | Le premier pays passe de la Chine aux États-Unis | Une seule année efface la responsabilité historique des pays industrialisés tôt |
| Échelle : linéaire ou logarithmique | Les volumes ou les rythmes deviennent lisibles, jamais les deux | En logarithmique, un écart de 14,5 fois entre le 1er et le 6e émetteur paraît faible |
| Graphique : camembert ou barres | Les parts se lisent en angles ou en longueurs | Deux parts proches paraissent égales sur un camembert |

Le classement des pays dépend donc autant du choix de l'indicateur que des données.

## Limites et risques de mauvaise interprétation

| Limite | Conséquence |
|---|---|
| Seul le CO₂ fossile et industriel est compté | Le méthane, le protoxyde d'azote et la déforestation sont absents |
| Les émissions sont comptées là où elles sont produites | Un pays qui importe paraît plus sobre |
| 3,2 % des émissions ne sont attribuées à aucun pays | L'aviation et le transport maritime internationaux manquent |
| Le classement par habitant dépend du seuil de population | Le premier pays change selon le seuil choisi (1 million d'habitants ici) |
| La moyenne par habitant est nationale | Les inégalités à l'intérieur d'un pays sont cachées |
| Les données anciennes sont reconstruites | L'URSS est répartie entre les pays actuels |
| Le fichier ne donne pas de marge d'erreur | Un petit écart entre deux pays ne permet pas de les classer avec certitude |
