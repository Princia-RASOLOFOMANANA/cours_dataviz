# Émissions de CO₂ : qui contribue le plus ?

## Présentation du projet
Le projet répond à la question suivante :

**Quels pays contribuent le plus aux émissions de CO₂, et comment notre interprétation change-t-elle selon les indicateurs et les représentations graphiques utilisés ?**

Elle s'adresse à un analyste ou un négociateur climat qui doit argumenter sur la répartition des réductions d'émissions. En négociation, chaque pays met en avant l'indicateur qui l'arrange. Cet utilisateur doit savoir ce que chaque graphique montre et ce qu'il cache.

## Données utilisées

Les données viennent de [Our World in Data](https://github.com/owid/co2-data) (fichiers `owid-co2-data.csv` et `owid-co2-codebook.csv`), à partir du Global Carbon Project. Le fichier `owid-co2-data.csv` compte 56 269 lignes et 79 colonnes : une ligne par pays ou région et par année, de 1750 à 2025, pour 259 pays et régions. Il couvre le CO₂ des énergies fossiles et de l'industrie, hors déforestation. La licence CC BY 4.0 autorise sa réutilisation en citant Our World in Data.

## Préparation des données

Le script de préparation produit le fichier `co2_pays.csv` (7 867 lignes, 219 pays, de 1990 à 2025) et affiche les contrôles suivants.

- **Colonnes** : 11 colonnes gardées sur 79 (pays, année, code ISO, population, émissions totales, par habitant, cumulées, parts mondiales, émissions liées à la consommation).
- **Agrégats** : 35 regroupements mélangés aux pays (monde, continents, groupes de revenus, aviation et transport maritime internationaux) sont retirés grâce à leur code ISO.
- **Kosovo** : il n'a pas de code ISO, mais il est gardé car c'est un pays.
- **Période** : 1990 à 2025 pour comparer les pays. Le cumul depuis 1750 est déjà calculé dans le fichier.
- **Valeurs manquantes** : 197 lignes sans population ou sans CO₂ (11 territoires, dont Monaco et le Vatican) sont retirées.
- **Consommation** : ces émissions ne sont connues que pour 120 pays et s'arrêtent en 2024. Elles restent vides ailleurs, et l'année utilisée est indiquée dans le tableau de bord.
- **Total mondial** : la somme des pays fait 96,8 % du total mondial en 2025, le reste venant des transports internationaux. Les totaux et moyennes du monde sont donc pris sur la ligne `World`.
- **Valeurs négatives** : aucune.
- **Petits territoires** : des territoires très peu peuplés arrivent en tête par habitant. Un seuil de population, 1 million d'habitants par défaut, les écarte du classement.
- **Koweït** : 493 Mt en 1991 contre 38 Mt en 1990. La valeur est gardée, car ce pic vient des incendies de puits de pétrole de la guerre du Golfe.

## Indicateurs utilisés

- **Émissions totales** (`co2`, en Mt) : qui émet le plus en volume.
- **Part des émissions mondiales** (`share_global_co2`, en %) : quel poids dans le total.
- **Émissions par habitant** (`co2_per_capita` = co2 / population, en t) : qui émet le plus par personne.
- **Part de la population mondiale** (`part_pop` = population / population mondiale × 100, en %) : quel poids démographique.
- **Indice de surémission** (`indice_suremission` = part des émissions / part de la population) : au-dessus de 1, le pays émet plus que son poids.
- **Part du cumul depuis 1750** (`share_global_cumulative_co2`, en %) : qui est responsable du CO₂ accumulé.
- **Cumul par habitant** (`cumul_par_hab` = émissions cumulées / population, en t) : dette historique par personne.
- **Indice base 100 en 1990** (`indice_1990` = co2 / co2 en 1990 × 100) et **variation depuis 1990** (`variation_1990`, en %) : qui a réduit depuis Kyoto.
- **Écart consommation / production** (`trade_co2_share`, en %) : positif quand le pays importe du CO₂ dans les produits qu'il achète.

## Total ou par habitant : le choix de l'indicateur

| Émissions totales | Émissions par habitant |
|---|---|
| ![Émissions totales](images/co2_onglet2_total.png) | ![Émissions par habitant](images/co2_onglet2_par_habitant.png) |
| La Chine émet 12 417 Mt, soit 2,5 fois le volume des États-Unis. Le graphique la désigne comme principal responsable, sans tenir compte du nombre d'habitants. | Le Qatar arrive en tête avec 31,5 t par habitant, soit 6,6 fois la moyenne mondiale. Il ne représente pourtant que 0,3 % des émissions mondiales. |

**Graphique amélioré : nuage de points, part de la population et part des émissions**

![Part de la population et part des émissions](images/co2_onglet2_ameliore.png)

Chaque pays est placé selon sa part de la population mondiale et sa part des émissions mondiales. Au-dessus de la diagonale, le pays émet plus que son poids démographique. Le nombre écrit après le nom est l'indice de surémission : 3,9 pour l'Arabie saoudite, 3,1 pour les États-Unis, 1,9 pour la Chine et 0,5 pour l'Inde. Sur les 10 plus gros émetteurs, 8 sont au-dessus de la diagonale. Les axes sont logarithmiques pour que les petits pays ne soient pas tassés près de zéro : l'écart à la diagonale se lit de la même façon pour tous.

**Argument pour la négociation.** Avec 31,8 % des émissions pour 17,2 % de la population, la Chine émet 1,9 fois sa part : sa taille ne justifie pas un effort plus faible. L'Inde émet 0,5 fois sa part : lui demander le même effort qu'aux pays au-dessus de la diagonale serait injuste.

**Règles GoldenViz appliquées au nuage de points**

- **Clarté des unités et de l'échelle (règle 3)** : les Mt à gauche et les tonnes par habitant à droite ne se comparent pas. Le nuage utilise une seule unité sur les deux axes, le % du total mondial.
- **Contexte d'annotation (règle 5)** : rien ne permettait de juger si une valeur est élevée. La diagonale et les deux zones nommées donnent ce repère.
- **Surimpression dans les nuages de points (règle 13)** : peu de points, chacun nommé, avec des étiquettes placées pour ne pas se chevaucher.
- **Économie visuelle (règle 16)** : il fallait croiser deux graphiques de tête. Les deux indicateurs sont réunis dans un seul point.
- **Échelle appropriée (règle 17)** : sur une échelle linéaire, les petits pays seraient tassés près de zéro. Les axes sont logarithmiques, avec la même étendue en largeur et en hauteur.

Le seuil de population change le classement par habitant. Avec 100 000 habitants, Brunei entre dans les 5 premiers. Avec 5 millions, le Qatar et Bahreïn disparaissent, et l'Arabie saoudite, Oman et le Kazakhstan entrent dans les 5 premiers.

## Une année ou depuis 1750 : le choix de la période

| Émissions de 2025 | Émissions cumulées depuis 1750 |
|---|---|
| ![Part des émissions de 2025](images/co2_onglet3_annee.png) | ![Part des émissions cumulées](images/co2_onglet3_cumul.png) |
| La Chine représente 32 % des émissions de 2025. Le graphique invite à lui demander l'essentiel de l'effort, alors qu'il ne couvre qu'une année. | Les États-Unis ont émis 23 % du CO₂ mondial depuis 1750, devant la Chine (16 %). Le graphique ne dit pas si ces émissions sont anciennes ou récentes. |

**Graphique amélioré : le poids de l'année relié au poids historique**

![Part de l'année et part du cumul](images/co2_onglet3_ameliore.png)

Les États-Unis passent de 13 % des émissions de 2025 à 23 % du cumul, la Chine de 32 % à 16 %. Le Royaume-Uni, l'Allemagne et la Russie pèsent aussi plus lourd dans le cumul. Rapporté à la population actuelle, le cumul est de 1 265 t par habitant pour les États-Unis et de 47 t pour l'Inde.

**Argument pour la négociation.** Les États-Unis pèsent 12,9 % des émissions de 2025 mais 23,3 % de tout le CO₂ émis depuis 1750 : cette dette historique justifie de leur demander une plus grande part du financement de la transition des pays du Sud. La Chine peut répondre que son poids historique (15,8 %) est inférieur à son poids actuel (31,8 %).

**Règles GoldenViz appliquées au graphique en pente**

- **Contexte d'annotation (règle 5)** : aucun lien visible entre l'année et le cumul. Chaque ligne relie les deux valeurs d'un pays.
- **Économie visuelle (règle 16)** : il fallait chercher chaque pays dans deux graphiques. Tout est réuni dans un seul.
- **Échelle appropriée (règle 17)** : des angles à gauche, des longueurs à droite. Le graphique utilise le même axe en %, à partir de zéro.
- **Type de graphique (règle 18)** : les angles du camembert se comparent mal. Les valeurs sont des positions sur un axe.
- **Cohérence des couleurs catégorielles (règle 24)** : les pays sont en couleur à gauche et tous en vert à droite. Chaque pays garde la même couleur que dans les autres onglets.

## Linéaire ou logarithmique : le choix de l'échelle

Les deux graphiques montrent les mêmes données. À gauche, chaque graduation de l'axe ajoute la même quantité de CO₂. À droite, chaque graduation multiplie la quantité par 10.

| Échelle linéaire | Échelle logarithmique |
|---|---|
| ![Échelle linéaire](images/co2_onglet4_lineaire.png) | ![Échelle logarithmique](images/co2_onglet4_log.png) |
| Les volumes se comparent bien, mais les pays du bas paraissent immobiles. | Les rythmes se comparent bien, mais les volumes paraissent proches alors que la Chine émet 14,5 fois plus que l'Iran. |

**Graphique amélioré : indice base 100 en 1990**

![Indice base 100 en 1990](images/co2_onglet4_ameliore.png)

Depuis 1990, les émissions sont multipliées par 5,5 en Inde, par 5 en Chine et par 4 en Iran. Elles varient de −2 % aux États-Unis, de −17 % au Japon et de −31 % en Russie. L'ensemble du monde est à 171, soit +71 %.

**Argument pour la négociation.** La Russie a réduit ses émissions de 31 % depuis 1990, pendant que celles de l'Inde ont augmenté de 448 %. Un pays qui a déjà réduit peut demander que l'effort porte d'abord sur ceux qui augmentent. Un pays en forte hausse répondra avec ses émissions par habitant ou son faible poids historique.

**Règles GoldenViz appliquées aux courbes en base 100**

- **Contexte d'annotation (règle 5)** : aucun point de comparaison. La ligne du niveau de 1990 et la valeur du monde servent de repère.
- **Échelle appropriée (règle 17)** : à gauche, les évolutions sont cachées ; à droite, les écarts sont écrasés. L'indice base 100 part de zéro et montre les évolutions de tous les pays.
- **Économie visuelle (règle 16)** : deux graphiques pour une même question. Un seul graphique, lisible pour tous les pays.
- **Type de graphique (règle 18)** : les volumes empêchent de comparer les évolutions. Tous les pays partent du même point.
- **Référence zéro pour les valeurs divergentes (règle 25)** : hausses et baisses n'étaient pas séparées. Les hausses sont au-dessus de la ligne 100, les baisses en dessous.

## Réponse à la problématique

### Quels pays contribuent le plus ?

Aucun pays n'arrive en tête partout. En 2025, la Chine émet le plus (31,8 % du total mondial), les États-Unis ont le plus émis depuis 1750 (23,3 %) et le Qatar émet le plus par habitant (31,5 t, pour une moyenne mondiale de 4,7 t). La Chine et les États-Unis sont dans les trois premiers à la fois pour les émissions de l'année et pour le cumul depuis 1750 : ce sont les plus gros contributeurs, mais leur responsabilité ne se mesure pas de la même façon.

Le tableau de bord réunit, pour les plus gros émetteurs, leur rang selon chaque indicateur. Il ajoute l'écart entre le CO₂ lié à la consommation et le CO₂ produit (2024, dernière année disponible) : la Chine consomme 12 % de moins qu'elle ne produit, l'Allemagne consomme 32 % de plus qu'elle ne produit. En 2025, la réponse est la suivante.

| Question | Indicateur | Pays en tête |
|---|---|---|
| Qui émet le plus aujourd'hui ? | Émissions totales | Chine (31,8 %) |
| Qui émet le plus par personne ? | Émissions par habitant, pays de plus de 1 million d'habitants | Qatar (31,5 t) |
| Qui émet plus que son poids ? | Indice de surémission, parmi les 10 premiers émetteurs | Arabie saoudite (3,9) |
| Qui est responsable du réchauffement ? | Part du cumul depuis 1750 | États-Unis (23,3 %) |
| Qui a le plus réduit depuis 1990 ? | Indice base 100, parmi les 10 premiers émetteurs | Allemagne (−46 %) |
| Qui consomme plus qu'il ne produit ? | Écart consommation / production, parmi les 10 premiers émetteurs | Allemagne (+32 % en 2024) |

### Comment l'interprétation change selon l'indicateur et le graphique

| Choix | Ce qui change dans la lecture | Risque de mauvaise interprétation |
|---|---|---|
| Indicateur : total ou par habitant | Le premier pays passe de la Chine au Qatar | Le total accuse les pays très peuplés, la moyenne par habitant les petits pays producteurs de pétrole |
| Période : une année ou depuis 1750 | Le premier pays passe de la Chine aux États-Unis | Une seule année efface la responsabilité historique des pays industrialisés tôt |
| Échelle : linéaire ou logarithmique | Les volumes ou les rythmes deviennent lisibles, jamais les deux | En logarithmique, un écart de 14,5 fois entre le 1er et le 6e émetteur paraît faible |
| Graphique : camembert ou barres | Les parts se lisent en angles ou en longueurs | Deux parts proches paraissent égales sur un camembert |

Le classement des pays dépend donc autant du choix de l'indicateur que des données.

## Règles GoldenViz

Les règles viennent de la [synthèse GoldenViz](https://goldenviz.org/fr/summary.html). Les 25 règles ont été vérifiées sur les graphiques de l'application.

### Corrections apportées par les graphiques améliorés

| Règle | Limite des graphiques côte à côte | Correction |
|---|---|---|
| Clarté des unités et de l'échelle (règle 3) | Mt et t par habitant ne se comparent pas | Une seule unité par graphique |
| Contexte d'annotation (règle 5) | Aucun repère pour juger une valeur | Part de la population, indice de surémission, niveau de 1990 |
| Surimpression dans les nuages de points (règle 13) | Sans objet | Peu de points, chacun nommé, étiquettes placées sans se chevaucher |
| Économie visuelle (règle 16) | Il faut croiser deux graphiques de tête | Les deux lectures sur un seul graphique |
| Échelle appropriée (règle 17) | Évolutions cachées, écarts écrasés, petits pays tassés près de zéro | Indice base 100 avec axe à partir de zéro, axes logarithmiques de même étendue pour le nuage de points |
| Type de graphique (règle 18) | Les angles du camembert se comparent mal | Positions sur un axe commun |
| Référence zéro pour les valeurs divergentes (règle 25) | Hausses et baisses ne sont pas séparées | Hausses au-dessus de la ligne 100, baisses en dessous |

### Règles appliquées à tous les graphiques

| Règle | Application |
|---|---|
| Titre clair (règle 1) | Chaque titre précise ce qui est mesuré, pour quels pays et sur quelle période, comme le demande GoldenViz |
| Étiquettes d'axes (règle 2) | Chaque axe porte un nom |
| Clarté de la légende (règle 4) | Aucune légende à chercher : chaque barre, courbe, point et part porte le nom du pays |
| Étiquettes et graduations lisibles (règle 7) | Noms de pays à l'horizontale, jamais coupés |
| Accessibilité des couleurs (règle 8) | Couleurs foncées sur fond blanc, toujours accompagnées du nom du pays |
| Étiquetage direct (règle 9) | Valeur écrite au bout des barres et des courbes, et à côté des parts du camembert |
| Éviter le chartjunk (règle 10) | Fond blanc, sans quadrillage ni effet 3D |
| Trier les barres catégorielles (règle 12) | Barres triées de la plus grande à la plus petite |
| Trop de catégories (règle 11) | Filtre limité aux 8 premiers pays pour les courbes et le camembert, aux 15 premiers pour les barres |
| Précision décimale (règle 14) | Une décimale au maximum, aucune pour les volumes |
| Formatage des dates (règle 15) | Années écrites en entier, espacées de 5 ou 10 ans |
| Éviter les doubles axes (règle 20) | Un seul axe de valeurs par graphique |
| Rapport hauteur/largeur cohérent (règle 22) | Même hauteur et même largeur pour les deux échelles comparées |
| Cohérence des couleurs catégorielles (règle 24) | Chaque pays garde sa couleur d'un onglet à l'autre |

### Règles sans objet ou signalées comme limite

| Règle | Raison |
|---|---|
| Représentation de l'incertitude (règle 6) | Le fichier ne donne pas de marge d'erreur, ce point est signalé dans les limites |
| Qualité de la palette continue (règle 19) | Aucune couleur continue |
| Base des aires (règle 21) | Aucun graphique en aires, et toutes les barres partent de zéro |
| Qualité des classes d'histogramme (règle 23) | Aucun histogramme |

L'échelle logarithmique et le camembert sont gardés volontairement dans les graphiques côte à côte. Ils montrent comment un choix graphique change l'interprétation, et le graphique amélioré corrige ensuite leurs défauts.

## Limites et risques de mauvaise interprétation

| Limite | Conséquence |
|---|---|
| Seul le CO₂ fossile et industriel est compté | Le méthane, le protoxyde d'azote et la déforestation sont absents |
| Les émissions sont comptées là où elles sont produites | Un pays qui importe paraît plus sobre (Allemagne : +32 % en 2024) |
| 3,2 % des émissions ne sont attribuées à aucun pays | L'aviation et le transport maritime internationaux manquent |
| Le classement par habitant dépend du seuil de population | Le premier pays peut changer avec le filtre |
| La moyenne par habitant est nationale | Les inégalités à l'intérieur d'un pays sont cachées |
| Les données anciennes sont reconstruites | L'URSS est répartie entre les pays actuels |
| Le fichier ne donne pas de marge d'erreur | Un petit écart entre deux pays ne permet pas de les classer avec certitude |

## Conclusion du projet

Le premier émetteur change avec la question posée. La Chine a le plus gros volume annuel, le Qatar la moyenne par habitant la plus élevée, et les États-Unis ont le plus émis depuis 1750. Pour le négociateur, aucun indicateur ne suffit seul : une répartition des efforts défendable combine le total (l'impact actuel), les émissions par habitant (l'équité), le cumul depuis 1750 (la responsabilité) et l'évolution depuis 1990 (les efforts déjà faits). Un graphique honnête annonce dans son titre ce qu'il mesure, et ne laisse pas croire qu'il répond aux autres questions.
