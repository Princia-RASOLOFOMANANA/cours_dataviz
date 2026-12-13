# Émissions de CO₂ : une même donnée, plusieurs interprétations

Les émissions de CO₂ sont au centre des discussions sur le climat. Selon les données choisies et la manière de les présenter, les pays considérés comme les plus pollueurs peuvent être différents.

Nous nous posons donc la question suivante :

**Quels pays contribuent le plus aux émissions de CO₂, et comment notre interprétation change-t-elle selon les indicateurs et les représentations graphiques utilisés ?**

**Données :** [émissions de CO₂ par pays](https://github.com/owid/co2-data), Our World in Data, de 1750 à 2025. Le fichier compte le CO₂ issu des énergies fossiles et de l'industrie, hors déforestation.

**Outils :** Python avec `pandas`, `plotly` et `streamlit`.

**Plan :** nous étudions l'effet de trois choix sur la réponse : l'indicateur (partie 1), la période (partie 2) et l'échelle (partie 3). 

Pour chacun, deux graphiques construits avec les mêmes données conduisent à des interprétations différentes. Une version améliorée, qui applique au moins 5 règles [GoldenViz](https://goldenviz.org/fr/summary.html), corrige ensuite leurs défauts. 

## 1. Choix de l'indicateur : émissions totales ou par habitant

| Émissions totales | Émissions par habitant |
|---|---|
| ![Émissions totales](images/co2_onglet2_total.png) | ![Émissions par habitant](images/co2_onglet2_par_habitant.png) |
| La Chine émet 12 417 Mt de CO₂, soit 2,5 fois plus que les États-Unis. Ce graphique la désigne comme principal responsable, sans tenir compte de sa population. | Le Qatar arrive en tête avec 31,5 t par habitant, soit 6,6 fois la moyenne mondiale. Il ne pèse pourtant que 0,3 % des émissions mondiales : ce graphique met en avant de petits pays dont l'impact global est faible. |

**Graphique amélioré : nuage de points, part de la population et part des émissions**

![Part de la population et part des émissions](images/co2_onglet2_ameliore.png)

**Lecture du graphique** 

Chaque point représente un pays, placé selon sa part de la population mondiale (axe horizontal) et sa part des émissions mondiales (axe vertical). La diagonale correspond aux pays dont la part des émissions est égale à leur part de la population. Au-dessus, le pays émet plus que son poids démographique ; en dessous, il émet moins. Le nombre indiqué après le nom est l'indice de surémission, c'est-à-dire la part des émissions divisée par la part de la population. Les axes sont logarithmiques, de sorte que l'écart à la diagonale se lit de la même façon pour les petits et les grands pays.

**Interprétation** 

Parmi les 10 plus gros émetteurs de 2025, 8 se situent au-dessus de la diagonale. L'indice de surémission varie de 0,5 pour l'Inde à 3,9 pour l'Arabie saoudite ; il vaut 3,1 pour les États-Unis et 1,9 pour la Chine. Ce graphique corrige les biais des deux précédents : le total seul pénalise les pays très peuplés, tandis que la moyenne par habitant seule met en avant des pays dont le poids global est faible.

**Règles de dataviz appliquées**

- **N°3 - Clarté des unités et de l'échelle** : les mégatonnes à gauche et les tonnes par habitant à droite ne peuvent pas être comparées. Le nuage utilise une seule unité sur les deux axes, le pourcentage du total mondial ;
- **N°5 - Contexte d'annotation** : rien ne permettait de juger si une valeur était élevée. La diagonale et les deux zones nommées fournissent ce repère ;
- **N°13 - Surimpression dans les nuages de points** : le nombre de points est limité, chacun est nommé et les étiquettes sont placées de façon à ne pas se chevaucher ;
- **N°16 - Économie visuelle** : le lecteur devait croiser deux graphiques de tête. Les deux indicateurs sont désormais réunis dans un seul point ;
- **N°17 - Échelle appropriée** : sur une échelle linéaire, les petits pays seraient tassés près de zéro. Les axes sont logarithmiques, avec la même étendue en largeur et en hauteur.

## 2. Choix de la période : une année ou depuis 1750

| Émissions de 2025 | Émissions cumulées depuis 1750 |
|---|---|
| ![Part des émissions de 2025](images/co2_onglet3_annee.png) | ![Part des émissions cumulées](images/co2_onglet3_cumul.png) |
| La Chine représente 32 % des émissions de 2025. Ce graphique conduit à lui attribuer l'essentiel de l'effort, alors qu'il ne porte que sur une seule année. | Les États-Unis ont émis 23 % du CO₂ mondial depuis 1750, devant la Chine (16 %). Ce graphique ne permet pas de savoir si ces émissions sont anciennes ou récentes. |

**Graphique amélioré : le poids de l'année relié au poids historique**

![Part de l'année et part du cumul](images/co2_onglet3_ameliore.png)

**Lecture du graphique** 

Chaque ligne relie, pour un pays, sa part des émissions de 2025 (à gauche) et sa part de l'ensemble du CO₂ émis depuis 1750 (à droite). Une ligne qui monte indique que le pays pèse davantage dans l'histoire que dans les émissions actuelles ; une ligne qui descend indique l'inverse.

**Interprétation** 

Les États-Unis passent de 13 % des émissions de 2025 à 23 % du cumul, tandis que la Chine passe de 32 % à 16 %. Le Royaume-Uni, l'Allemagne et la Russie pèsent également plus lourd dans le cumul. Comme le CO₂ reste plusieurs siècles dans l'atmosphère, c'est ce cumul qui explique le réchauffement actuel. Rapporté à la population actuelle, il atteint 1 265 t par habitant aux États-Unis, contre 47 t en Inde.

**Règles de dataviz appliquées**

- **N°5 - Contexte d'annotation** : aucun lien visible n'existait entre l'année et le cumul. Chaque ligne relie désormais les deux valeurs d'un même pays ;
- **N°16 - Économie visuelle** : il fallait chercher chaque pays dans deux graphiques. Les deux périodes sont réunies dans un seul ;
- **N°17 - Échelle appropriée** : les valeurs étaient lues sous forme d'angles à gauche et de longueurs à droite. Le graphique utilise un même axe en pourcentage, à partir de zéro ;
- **N°18 - Type de graphique** : les angles d'un camembert se comparent mal. Les valeurs sont représentées par des positions sur un axe ;
- **N°24 - Cohérence des couleurs catégorielles** : les pays étaient en couleur à gauche et tous en vert à droite. Chaque pays garde la même couleur dans tous les graphiques.

## 3. Choix de l'échelle : linéaire ou logarithmique

Les deux graphiques représentent exactement les mêmes données ; seule la graduation de l'axe vertical change. Sur l'échelle linéaire, chaque graduation ajoute la même quantité de CO₂. Sur l'échelle logarithmique, chaque graduation multiplie la quantité par 10.

| Échelle linéaire | Échelle logarithmique |
|---|---|
| ![Échelle linéaire](images/co2_onglet4_lineaire.png) | ![Échelle logarithmique](images/co2_onglet4_log.png) |
| Les volumes se comparent facilement, mais les pays les moins émetteurs semblent stables, même lorsque leurs émissions varient fortement. | Les rythmes d'évolution se comparent facilement, mais les écarts de volume sont écrasés : la Chine émet 14,5 fois plus que l'Iran, alors que les deux courbes paraissent proches. |

**Graphique amélioré : indice base 100 en 1990**

![Indice base 100 en 1990](images/co2_onglet4_ameliore.png)

**Lecture du graphique** 

Les émissions de chaque pays sont ramenées à 100 en 1990, année de référence du protocole de Kyoto. Une valeur de 200 signifie que les émissions ont doublé, une valeur de 50 qu'elles ont été divisées par deux. Sous la ligne pointillée, le pays a réduit ses émissions ; au-dessus, il les a augmentées. Tous les pays partant du même point, leurs évolutions se comparent quelle que soit leur taille.

**Interprétation** 

Depuis 1990, les émissions ont été multipliées par 5,5 en Inde, par 5 en Chine et par 4 en Iran. Elles ont baissé de 2 % aux États-Unis, de 17 % au Japon et de 31 % en Russie. À l'échelle mondiale, l'indice atteint 171, soit une hausse de 71 %.

**Règles de dataviz appliquées**

- **N°5 - Contexte d'annotation** : aucun point de comparaison n'était donné. La ligne du niveau de 1990 et la valeur mondiale servent de repère ;
- **N°16 - Économie visuelle** : deux graphiques étaient nécessaires pour une même question. Un seul graphique suffit désormais, lisible pour tous les pays ;
- **N°17 - Échelle appropriée** : l'échelle linéaire cachait les évolutions et l'échelle logarithmique écrasait les écarts. L'indice base 100, avec un axe partant de zéro, montre les évolutions de tous les pays ;
- **N°18 - Type de graphique** : les volumes empêchaient de comparer les évolutions. Tous les pays partent désormais du même point ;
- **N°25 - Référence zéro pour les valeurs divergentes** : hausses et baisses n'étaient pas distinguées. Les hausses se situent au-dessus de la ligne 100, les baisses en dessous.

## Conclusion

### Quels pays contribuent le plus ?

Un tableau est ici plus adapté qu'un graphique car il permet de lire, pour chaque pays, sa position sur tous les indicateurs à la fois et d'en comparer les valeurs exactes. Un graphique ne pourrait montrer qu'un ou deux indicateurs sans devenir illisible. Les petites barres vertes donnent en plus un ordre de grandeur des parts sans gêner la lecture des chiffres. La dernière colonne compare le CO₂ des produits consommés par le pays au CO₂ produit sur son sol (un chiffre positif signifie qu'il importe une partie de ses émissions).

![Tableau de bord 2025](images/co2_tableau_de_bord.png)


Aucun pays n'arrive en tête sur tous les indicateurs. La Chine est le premier émetteur en 2025, avec 31,8 % du total mondial, mais elle n'est que 20e par habitant. Les États-Unis sont les premiers responsables du CO₂ accumulé depuis 1750 (23,3 %) et se classent 9e par habitant. Le Qatar, absent de ce tableau car son volume total est faible, est le premier émetteur par habitant (31,5 t, pour une moyenne mondiale de 4,7 t). La Chine et les États-Unis sont les seuls pays classés dans les trois premiers à la fois pour l'année et pour le cumul : ce sont les plus gros contributeurs, mais leur responsabilité ne se mesure pas de la même façon.

### Comment l'interprétation change

- **Indicateur** : le premier pays passe de la Chine, en émissions totales, au Qatar, en émissions par habitant.
- **Période** : le premier pays passe de la Chine, sur la seule année 2025, aux États-Unis, sur le cumul depuis 1750.
- **Échelle** : l'échelle logarithmique fait paraître proches des volumes très différents, tandis que l'échelle linéaire masque l'évolution des petits émetteurs.
- **Type de graphique** : sur un camembert, deux parts proches paraissent égales, alors que des barres permettent de les départager.

Le classement des pays dépend donc autant des choix de représentation que des données elles-mêmes. Un graphique bien conçu indique précisément ce qu’il mesure et ne laisse pas penser qu’il répond à une autre question.

## Limites des données

- **Seul le CO₂ fossile et industriel est compté** : le méthane, le protoxyde d'azote et la déforestation ne sont pas pris en compte.
- **Les émissions sont attribuées au pays qui les produit** : un pays qui importe une grande partie de ses biens paraît plus sobre qu'il ne l'est.
- **3,2 % des émissions ne sont attribuées à aucun pays** : elles correspondent à l'aviation et au transport maritime internationaux.
- **Le classement par habitant dépend du seuil de population** : avec un autre seuil que 1 million d'habitants, le premier pays change.
- **La moyenne par habitant est nationale** : elle masque les inégalités d'émissions à l'intérieur d'un même pays.


## Application Streamlit

Pour aller plus loin, j'ai également réalisé une application Streamlit qui reprend ces visualisations. Elle s'adresse par exemple à un négociateur climat : elle lui montre qu'il faut se méfier des chiffres présentés sous un seul angle, puis lui propose pour chaque question un graphique plus fiable. Elle se termine par un tableau de bord qui réunit tous les indicateurs, afin de donner l'image la plus juste possible de la responsabilité de chaque pays dans les émissions de CO₂. L'année et le nombre de pays affichés peuvent être modifiés.

**Lien vers l'application : https://co2-emissions-pays.streamlit.app/**
