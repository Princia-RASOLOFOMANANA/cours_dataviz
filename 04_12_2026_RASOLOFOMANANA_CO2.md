# Émissions de CO₂ : une même donnée, plusieurs interprétations

Le CO₂ rejeté par les activités humaines est la première cause du réchauffement climatique. En 2025, le monde en a émis 39 milliards de tonnes, soit 71 % de plus qu'en 1990. Pour savoir quels pays doivent réduire leurs émissions, il faut d'abord savoir lesquels en émettent le plus. Or la réponse dépend de la façon de compter et de représenter les données.

Nous nous posons donc la question suivante :

**Quels pays contribuent le plus aux émissions de CO₂, et comment notre interprétation change-t-elle selon les indicateurs et les représentations graphiques utilisés ?**

**Données :** [émissions de CO₂ par pays](https://github.com/owid/co2-data), Our World in Data, de 1750 à 2025. Le fichier compte le CO₂ issu des énergies fossiles et de l'industrie, hors déforestation.

**Outils :** Python avec `pandas`, `plotly` et `streamlit`.

**Plan :** nous verrons l'effet de trois choix sur la réponse : l'indicateur (partie 1), la période (partie 2) et l'échelle (partie 3). 

Pour chacun, deux graphiques construits avec les mêmes données conduisent à des interprétations différentes. Une version améliorée corrige ensuite leurs défauts. 

## 1. Choix de l'indicateur : émissions totales ou par habitant

| Émissions totales | Émissions par habitant |
|---|---|
| ![Émissions totales](images/co2_onglet2_total.png) | ![Émissions par habitant](images/co2_onglet2_par_habitant.png) |
| La Chine émet 12 417 Mt, soit 2,5 fois le volume des États-Unis. Le graphique la désigne comme principal responsable, sans tenir compte du nombre d'habitants. | Le Qatar arrive en tête avec 31,5 t par habitant, soit 6,6 fois la moyenne mondiale. Il ne représente pourtant que 0,3 % des émissions mondiales. |

**Graphique amélioré : nuage de points, part de la population et part des émissions**

![Part de la population et part des émissions](images/co2_onglet2_ameliore.png)

**Lecture du graphique** 

Chaque point est un pays, placé selon sa part de la population mondiale (axe horizontal) et sa part des émissions mondiales (axe vertical). Au-dessus de la diagonale, le pays émet plus que son poids démographique. Le nombre écrit après le nom est l'indice de surémission (part des émissions divisée par part de la population). Les axes sont logarithmiques : l'écart à la diagonale se lit de la même façon pour les petits et les grands pays.

**Interprétation** 

8 des 10 plus gros émetteurs de 2025 sont au-dessus de la diagonale. L'indice va de 0,5 pour l'Inde à 3,9 pour l'Arabie saoudite, avec 3,1 pour les États-Unis et 1,9 pour la Chine. Le total seul accuse les pays très peuplés, la moyenne par habitant seule accuse les petits pays : ce graphique croise les deux.

**Règles de dataviz appliquées**

- **N°3 - Clarté des unités et de l'échelle** : les Mt à gauche et les tonnes par habitant à droite ne se comparent pas. Le nuage utilise une seule unité sur les deux axes, le % du total mondial ;
- **N°5 - Contexte d'annotation** : rien ne permettait de juger si une valeur est élevée. La diagonale et les deux zones nommées donnent ce repère ;
- **N°13 - Surimpression dans les nuages de points** : peu de points, chacun nommé, avec des étiquettes placées pour ne pas se chevaucher ;
- **N°16 - Économie visuelle** : il fallait croiser deux graphiques de tête. Les deux indicateurs sont réunis dans un seul point ;
- **N°17 - Échelle appropriée** : sur une échelle linéaire, les petits pays seraient tassés près de zéro. Les axes sont logarithmiques, avec la même étendue en largeur et en hauteur.

## 2. Choix de la période : une année ou depuis 1750

| Émissions de 2025 | Émissions cumulées depuis 1750 |
|---|---|
| ![Part des émissions de 2025](images/co2_onglet3_annee.png) | ![Part des émissions cumulées](images/co2_onglet3_cumul.png) |
| La Chine représente 32 % des émissions de 2025. Le graphique invite à lui demander l'essentiel de l'effort, alors qu'il ne couvre qu'une année. | Les États-Unis ont émis 23 % du CO₂ mondial depuis 1750, devant la Chine (16 %). Le graphique ne dit pas si ces émissions sont anciennes ou récentes. |

**Graphique amélioré : le poids de l'année relié au poids historique**

![Part de l'année et part du cumul](images/co2_onglet3_ameliore.png)

**Lecture du graphique** 

Chaque ligne relie, pour un pays, sa part des émissions de 2025 (à gauche) et sa part de tout le CO₂ émis depuis 1750 (à droite). Si la ligne monte, le pays pèse plus lourd dans l'histoire que dans les émissions de l'année.

**Interprétation** 

Les États-Unis passent de 13 % des émissions de 2025 à 23 % du cumul, la Chine de 32 % à 16 %. Le Royaume-Uni, l'Allemagne et la Russie pèsent aussi plus lourd dans le cumul. Le CO₂ reste des siècles dans l'atmosphère, donc le réchauffement dépend de ce cumul. Rapporté à la population actuelle, il est de 1 265 t par habitant pour les États-Unis et de 47 t pour l'Inde.

**Règles de dataviz appliquées**

- **N°5 - Contexte d'annotation** : aucun lien visible entre l'année et le cumul. Chaque ligne relie les deux valeurs d'un pays ;
- **N°16 - Économie visuelle** : il fallait chercher chaque pays dans deux graphiques. Tout est réuni dans un seul ;
- **N°17 - Échelle appropriée** : des angles à gauche, des longueurs à droite. Le graphique utilise le même axe en %, à partir de zéro ;
- **N°18 - Type de graphique** : les angles du camembert se comparent mal. Les valeurs sont des positions sur un axe ;
- **N°24 - Cohérence des couleurs catégorielles** : les pays sont en couleur à gauche et tous en vert à droite. Chaque pays garde la même couleur que dans les autres graphiques.

## 3. Choix de l'échelle : linéaire ou logarithmique

Les deux graphiques montrent les mêmes données. À gauche, chaque graduation de l'axe ajoute la même quantité de CO₂. À droite, chaque graduation multiplie la quantité par 10.

| Échelle linéaire | Échelle logarithmique |
|---|---|
| ![Échelle linéaire](images/co2_onglet4_lineaire.png) | ![Échelle logarithmique](images/co2_onglet4_log.png) |
| Les volumes se comparent bien, mais les pays du bas paraissent immobiles. | Les rythmes se comparent bien, mais les volumes paraissent proches alors que la Chine émet 14,5 fois plus que l'Iran. |

**Graphique amélioré : indice base 100 en 1990**

![Indice base 100 en 1990](images/co2_onglet4_ameliore.png)

**Lecture du graphique** 

Tous les pays partent de 100 en 1990, année de référence du protocole de Kyoto. À 200, les émissions ont doublé ; à 50, elles ont été divisées par deux. Sous la ligne pointillée, le pays a réduit ses émissions ; au-dessus, il les a augmentées, quelle que soit sa taille.

**Interprétation** 

Depuis 1990, les émissions sont multipliées par 5,5 en Inde, par 5 en Chine et par 4 en Iran. Elles varient de −2 % aux États-Unis, de −17 % au Japon et de −31 % en Russie. L'ensemble du monde est à 171, soit +71 %.

**Règles de dataviz appliquées**

- **N°5 - Contexte d'annotation** : aucun point de comparaison. La ligne du niveau de 1990 et la valeur du monde servent de repère ;
- **N°16 - Économie visuelle** : deux graphiques pour une même question. Un seul graphique, lisible pour tous les pays ;
- **N°17 - Échelle appropriée** : à gauche, les évolutions sont cachées ; à droite, les écarts sont écrasés. L'indice base 100 part de zéro et montre les évolutions de tous les pays ;
- **N°18 - Type de graphique** : les volumes empêchent de comparer les évolutions. Tous les pays partent du même point ;
- **N°25 - Référence zéro pour les valeurs divergentes** : hausses et baisses n'étaient pas séparées. Les hausses sont au-dessus de la ligne 100, les baisses en dessous.

## Conclusion

### Quels pays contribuent le plus ?

Le tableau de bord ci-dessous reprend les 10 pays qui émettent le plus en 2025 et donne leur rang selon chaque indicateur. Un rang de 1 signifie que le pays est le premier sur cet indicateur.

![Tableau de bord 2025](images/co2_tableau_de_bord.png)

Aucun pays n'arrive en tête partout. La Chine émet le plus en 2025 (31,8 % du total mondial) mais n'est que 20e par habitant. Les États-Unis ont le plus émis depuis 1750 (23,3 %), et le Qatar émet le plus par habitant (31,5 t, pour une moyenne mondiale de 4,7 t). La Chine et les États-Unis sont dans les trois premiers à la fois pour l'année et pour le cumul : ce sont les plus gros contributeurs, mais leur responsabilité ne se mesure pas de la même façon.

### Comment l'interprétation change

| Choix | Ce qu'on risque de conclure |
|---|---|
| Total ou par habitant | Le premier pays passe de la Chine au Qatar |
| Une année ou depuis 1750 | Le premier pays passe de la Chine aux États-Unis |
| Échelle logarithmique | Des volumes très différents paraissent proches |
| Camembert | Deux parts proches paraissent égales |

Le classement des pays dépend donc autant du choix de l'indicateur et du graphique que des données.

## Limites des données

| Limite | Conséquence |
|---|---|
| Seul le CO₂ fossile et industriel est compté | Méthane et déforestation absents |
| Émissions comptées là où elles sont produites | Un pays qui importe paraît plus sobre |
| 3,2 % des émissions ne sont attribuées à aucun pays | Aviation et transport maritime internationaux absents |
| Classement par habitant limité aux pays de plus de 1 million d'habitants | Un autre seuil change le premier pays |
| Moyenne par habitant nationale | Inégalités internes cachées |
| Pas de marge d'erreur dans le fichier | Deux pays proches ne se départagent pas avec certitude |

## Application Streamlit

Pour aller plus loin, j'ai aussi réalisé une application Streamlit qui reprend ces graphiques. On peut y choisir l'année et le nombre de pays affichés, et elle contient le tableau de bord complet.

**Lien de l'application : lien**
