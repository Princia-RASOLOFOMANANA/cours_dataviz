# Énergie : la France a-t-elle changé ses habitudes ?

**Lien de l’application sur streamlit : [https://energie-france.streamlit.app/](https://energie-france.streamlit.app/)**

Projet Dataviz - Santatriniaina RASOLOFOMANANA

---

## Présentation

C'est une application interactive faite avec **Streamlit**. Elle répond à la question :

**Comment la consommation énergétique varie-t-elle selon les territoires, les secteurs d'activité et les années ?**

Elle est faite pour les **collectivités** (régions, départements), les **acteurs de la transition énergétique** et toute personne curieuse de savoir comment la France consomme son électricité et son gaz.

L'application a 5 onglets :
- **Introduction :** Contexte, chiffres clés, problématique et plan 
- **Évolution dans le temps :**  Évolution de la consommation de 2018 à 2025 
- **Secteurs d'activité :**  Répartition et évolution par secteur (industrie, résidentiel, tertiaire, agriculture) 
- **Disparités territoriales :**  Carte de France par département et top 10, en MWh par habitant 
- **Conclusion :**  Bilan et propositions pour agir 

### Aperçu onglet « Secteurs d'activité »

![Aperçu de l'onglet Secteurs d'activité](assets/apercu_secteurs.png)

*On choisit l'énergie et la période avec les filtres. Le graphique compare la consommation de gaz (bleu) et d'électricité (orange) par secteur, avec l'observation et l'interprétation à droite.*


Dans chaque partie, on peut filtrer par **énergie** (électricité, gaz ou les deux). Dans les parties secteurs et territoires, on peut aussi choisir la **période**.

**Données :** *Consommation annuelle d'électricité et de gaz par département*, Agence ORE, sur [data.gouv.fr](https://www.data.gouv.fr) (Licence Ouverte Etalab 2.0). Contours des départements : [france-geojson](https://github.com/gregoiredavid/france-geojson)

---

## Ma méthodologie 

1. **Compréhension des données.** J'ai d'abord exploré le fichier avec pandas : environ 137 000 lignes de 2011 à 2025, avec la filière (électricité ou gaz), le secteur, le département et la consommation en MWh
2. **Nettoyage.**
   - J'ai renommé les colonnes pour qu'elles soient plus simples.
   - J'ai corrigé les accents (« Electricité » en « Électricité », « Residentiel » en « Résidentiel »)
   - J'ai gardé seulement la période **2018–2025**, parce qu'avant 2018 les professionnels étaient regroupés avec les particuliers, les données ne sont donc pas comparables.
3. **Choix des graphiques.** Pour chaque partie de la question, j'ai choisi le graphique le plus adapté :
   - une **courbe** pour l'évolution dans le temps ;
   - des **barres** pour comparer les secteurs et les départements ;
   - une **carte** pour voir les différences entre territoires
4. **Adaptation des textes selon les filtres.** Pour chaque observation et interprétation, j'ai adapté le texte en fonction des filtres choisis par l'utilisateur, pour que le texte corresponde toujours au graphique affiché.
5. **Construction de l'appli.** Je l'ai construite onglet par onglet. Chaque graphique est accompagné d'une observation, d'une interprétation d'une valeur, puis d'une déduction.
6. **Mise en ligne.** J'ai déployé l'appli sur Streamlit Community Cloud à partir de mon dépôt GitHub.

---

## Mes résultats

- **La consommation baisse.** Entre 2018 et 2025, le gaz passe de 469 à 350 TWh (**-25 %**) et l'électricité de 438 à 406 TWh (**-7 %**). Le gaz baisse beaucoup plus vite.
- **Tous les secteurs baissent** (2018-2025, gaz et électricité confondus) : l'industrie de -18 %, le résidentiel de -16 %, le tertiaire de -13 % et l'agriculture de -11 %.
- **Chaque énergie a son usage.** L'industrie consomme plus de la moitié du gaz (52 %), alors que l'électricité sert surtout au résidentiel (38 %) et au tertiaire (34 %).
- **Les territoires sont très inégaux.** Quand on rapporte la consommation au nombre d'habitants, les départements industriels sont en tête : en 2025, la **Seine-Maritime** consomme 28,6 MWh par habitant, soit 2,6 fois la moyenne nationale (11,2 MWh). Cela s'explique par sa zone industrielle et portuaire (Le Havre).

**Conclusion :** La France a commencé à changer ses habitudes, surtout pour le gaz. Mais l'effort dépend beaucoup du secteur et du territoire.

**Limites :**
- Les données ne sont pas corrigées de la météo, donc un hiver doux fait baisser la consommation.
- La consommation par habitant inclut l'industrie : elle mesure le poids économique d'un territoire plus que les habitudes de ses habitants.


---

## Voici quelques exemples de règles de dataviz appliquées 

1. **J’ai cité les sources.** La source des données, la licence et le logo de l'Agence ORE sont en bas de l'appli
2. **J’ai choisi des couleurs cohérentes.** Le gaz est toujours en bleu et l'électricité toujours en orange, dans tous les graphiques
3. **Les barres commencent à zéro.** Les axes des diagrammes en barres partent de 0, pour ne pas exagérer les écarts
4. **J’ai comparé ce qui est comparable.** Sur la carte, j'utilise des **MWh par habitant** et pas la consommation totale, sinon les départements les plus peuplés seraient toujours en tête
5. **J’ai choisi une période cohérente.** Je n'ai gardé que 2018-2025 à cause du changement de méthode en 2018
6. **J’ai choisi un graphique correspondant aux données.** Une courbe pour le temps, des barres pour comparer, une carte pour la géographie 
7. **Une échelle de couleur lisible.** La carte utilise une seule couleur, du clair au foncé. L'échelle va de 0 au maximum, pour que l'écart des départements les plus consommateurs reste visible
8. **J’ai mis des titres et des unités.** Chaque graphique a un titre qui dit ce qu'on regarde et l'unité (TWh, MWh/hab)

---

## Pour lancer l’application en local, il faut :

1. Cloner le dépôt :
   ```bash
   git clone https://github.com/Princia-RASOLOFOMANANA/cours_dataviz.git
   cd cours_dataviz/23_11_2026_RASOLOFOMANANA_Energie
   ```
2. Installer les bibliothèques :
   ```bash
   pip install -r requirements.txt
   ```
3. Lancer l'application :
   ```bash
   streamlit run app.py
   ```
4. L'appli s'ouvre dans le navigateur à l'adresse `http://localhost:8501`.

**Fichiers du projet :**
```
23_11_2026_RASOLOFOMANANA_Energie/
├── app.py # le code de l'application
├── requirements.txt # les bibliothèques à installer
├── .streamlit/config.toml # le thème 
├── assets/ # l'image et le logo ORE
└── data/ # les données (CSV) et la carte (GeoJSON)
```

---

## Difficultés rencontrées

- **Première fois avec Streamlit.** J'ai dû apprendre comment marchent les onglets, les colonnes, les filtres 
- **Le design.** Streamlit ne permet pas tout de base. Pour centrer les onglets ou faire des encadrés de couleur, j'ai dû ajouter du CSS
- **Comprendre les données.** Au début, je n'avais pas vu le changement de méthode en 2018. J’avais aussi du mal à trouver les bons KPI parce que je ne suis pas familiarisée avec des données d’énergies.
- **La carte.** Il a fallu relier les codes des départements du CSV à ceux du fichier GeoJSON
- **Le plus dur : adapter les textes selon les filtres.** Au début, mes textes étaient écrits avec des chiffres fixes, donc quand on changeait de filtre, ils ne correspondaient plus au graphique. J'ai voulu améliorer l'appli, donc j'ai  dû calculer chaque valeur à partir des données filtrées, écrire les phrases avec des variables, et ajouter des conditions quand le sens change (une seule énergie, une hausse au lieu d'une baisse…). Ensuite, j'ai testé chaque combinaison de filtres pour vérifier que le texte correspondait toujours au graphique