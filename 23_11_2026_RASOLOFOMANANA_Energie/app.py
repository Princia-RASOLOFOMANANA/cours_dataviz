import base64
import json
import pandas as pd
import plotly.express as px
import streamlit as st

# titre de l'onglet 
st.set_page_config(page_title="Électricité et gaz en France", layout="wide")

# style 
st.markdown("""
<style>
/* Onglets centrés et en gras */
.stTabs [role="tablist"] { justify-content: center; gap: 2rem; }
.stTabs [data-testid="stTab"] p { font-weight: 700; font-size: 1.1rem; }

/* Cartes des chiffres clés */
.kpi { background: #1E63E9; border-radius: 14px; padding: 1.2rem; text-align: center; color: white; }
.kpi .valeur { font-size: 2.4rem; font-weight: 800; line-height: 1.1; }
.kpi .libelle { font-size: 1rem; opacity: 0.9; margin-top: .3rem; }

/* Encadrés : même forme, couleurs différentes, pas de barre à gauche */
.encadre { border-radius: 12px; padding: 1.2rem 1.5rem; font-size: 1.1rem; margin: .8rem 0; }
.question { background: linear-gradient(90deg, #1E63E9, #0A1A33); color: white;
            text-align: center; font-size: 1.2rem; }
.deduction { background: #F28C28; color: #0A1A33; text-align: justify; line-height: 1.7; }

/* Texte d'analyse justifié (bien carré) */
.analyse { text-align: justify; font-size: 1.05rem; line-height: 1.7; }

/* Cartes des propositions (conclusion) */
.proposition { background: #0A1A33; color: white; border-radius: 14px; padding: 1.3rem;
               min-height: 260px; text-align: justify; line-height: 1.6; }
.proposition .numero { color: #F28C28; font-size: 2rem; font-weight: 800; }
.proposition .titre { font-size: 1.15rem; font-weight: 700; margin-bottom: .5rem; }

/* Cartes du plan (introduction) : même hauteur */
.plan { border: 1px solid #DDE3EC; border-radius: 12px; padding: 1.2rem 1.4rem;
        min-height: 170px; text-align: justify; line-height: 1.6; }
.plan .titre { font-weight: 700; font-size: 1.05rem; margin-bottom: .5rem; }

/* Pied de page : fond blanc, séparé du contenu par une ligne */
.pied { border-top: 2px solid #DDE3EC; margin-top: 3rem; padding: 1.5rem 0 .5rem;
        display: flex; gap: 3rem; align-items: center; flex-wrap: wrap;
        color: #0A1A33; font-size: .95rem; line-height: 1.7; }
.pied img { height: 70px; }
.pied b { font-size: 1.05rem; }
.pied a { color: #1E63E9; }
</style>
""", unsafe_allow_html=True)

# Mes couleurs : orange = électricité, bleu = gaz, bleu nuit = les deux
COULEURS = {"Électricité": "#F28C28", "Gaz": "#1E63E9"}
BLEU_NUIT = "#0A1A33"


# @st.cache_data : le CSV n'est lu qu'une fois, pas à chaque clic
@st.cache_data
def charger_donnees():
    df = pd.read_csv("data/conso.csv", low_memory=False, dtype={"Code Département": str})
    # Je renomme les colonnes pour avoir des noms courts
    df = df.rename(columns={
        "FILIERE": "filiere",
        "Code Département": "code_dep",
        "Nom Département": "departement",
        "CODE GRAND SECTEUR": "secteur",
        "Conso totale (MWh)": "conso_mwh",
        "nombre_d_habitants": "habitants",
    })
    # Je corrige les libellés
    df["filiere"] = df["filiere"].str.replace("Electricité", "Électricité")
    df["secteur"] = df["secteur"].fillna("INCONNU").str.capitalize()
    df["secteur"] = df["secteur"].replace({"Residentiel": "Résidentiel"})
    return df


# ---------- Mes petites fonctions, pour ne pas répéter le même code ----------

def choisir_energie(cle):
    """Bouton pour choisir l'énergie. Renvoie la liste des énergies choisies."""
    choix = st.radio("Énergie", ["Les deux", "Électricité", "Gaz"], horizontal=True, key=cle)
    if choix == "Les deux":
        return ["Électricité", "Gaz"]
    return [choix]


def choisir_periode(cle, valeur_depart):
    """Curseur à deux poignées pour choisir une période."""
    return st.slider("Période", 2018, 2025, valeur_depart, key=cle)


def couleur_selon(filieres):
    """Bleu si gaz, orange si électricité, bleu nuit si les deux."""
    if filieres == ["Gaz"]:
        return COULEURS["Gaz"]
    if filieres == ["Électricité"]:
        return COULEURS["Électricité"]
    return BLEU_NUIT


def texte_analyse(observation, interpretation=None):
    """Affiche l'observation, et l'interprétation d'une valeur s'il y en a une."""
    st.markdown("#### Ce que j'observe")
    st.markdown(f'<div class="analyse">{observation}</div>', unsafe_allow_html=True)
    if interpretation:
        st.markdown("#### Interprétation d'une valeur")
        st.markdown(f'<div class="analyse">{interpretation}</div>', unsafe_allow_html=True)


def deduction(texte):
    """Encadré orange pour la déduction."""
    st.markdown(f'<div class="encadre deduction"><b>Ce qu\'on peut en déduire :</b> {texte}</div>',
                unsafe_allow_html=True)


def image_base64(chemin):
    """Transforme une image en texte, pour pouvoir la mettre dans du HTML."""
    with open(chemin, "rb") as f:
        return base64.b64encode(f.read()).decode()


df = charger_donnees()

# La population n'est donnée que pour 2025 : une valeur par département
pop = df.groupby("code_dep")["habitants"].max()

# Avant 2018, les secteurs étaient comptés autrement, donc je garde 2018-2025
df = df[df["annee"] >= 2018]

st.title("Énergie : la France a-t-elle changé ses habitudes ?")

onglet1, onglet2, onglet3, onglet4, onglet5 = st.tabs(["Introduction", "Evolution dans le temps", "Secteurs d'activité", "Disparités territoriales", "Conclusion"])


# PERSONNALISATION DES ONGLETS

# onglet 1 : intro
with onglet1:
        # Texte à gauche, image à droite, centrés l'un par rapport à l'autre
    col_texte, col_image = st.columns([3, 2], gap="large", vertical_alignment="center")

    with col_texte:
        st.subheader("Moins de gaz, des besoins en électricité qui évoluent, des territoires aux consommations très différentes… Que s'est-il passé dans nos habitudes énergétiques depuis 2018 ?", anchor=False)
        st.markdown("<div class='analyse'>En sept ans, la consommation de gaz en France a diminué d'environ "
                    "<b>un quart</b>. Mais cette évolution cache des réalités bien différentes selon les "
                    "secteurs d'activité et les départements.</div>", unsafe_allow_html=True)

    with col_image:
        st.image("assets/energie.jpg", width="stretch")

    # 3 chiffres clés, sur toute la largeur, dans des cartes de couleur
    total = df.groupby(["annee", "filiere"])["conso_mwh"].sum() / 1_000_000
    gaz_evol = (total[(2025, "Gaz")] / total[(2018, "Gaz")] - 1) * 100
    elec_evol = (total[(2025, "Électricité")] / total[(2018, "Électricité")] - 1) * 100

    k1, k2, k3 = st.columns(3)
    k1.markdown(f'<div class="kpi"><div class="valeur">{total[2025].sum():.0f} TWh</div><div class="libelle">consommés en 2025</div></div>', unsafe_allow_html=True)
    k2.markdown(f'<div class="kpi"><div class="valeur">{gaz_evol:+.0f} %</div><div class="libelle">de gaz depuis 2018</div></div>', unsafe_allow_html=True)
    k3.markdown(f'<div class="kpi"><div class="valeur">{elec_evol:+.0f} %</div><div class="libelle">d\'électricité depuis 2018</div></div>', unsafe_allow_html=True)
    st.write("")  # petit espace

    # La question dans un encadré en dégradé
    st.markdown('<div class="encadre question"><b>Posons-nous cette question :</b> Comment la consommation énergétique varie-t-elle selon les territoires, les secteurs d\'activité et les années ?</div>', unsafe_allow_html=True)
    st.markdown("Dans cet espace de découverte, explorez les grandes évolutions de la consommation énergétique française et les différences qui se dessinent entre les territoires.")

    # --- Le plan, en 3 cartes ---
    st.markdown("### Décryptage de la consommation énergétique")
    plan = [
        ("1. L'évolution dans le temps",
         "Découvrez comment les consommations d'électricité et de gaz ont évolué entre 2018 et 2025."),
        ("2. Les secteurs d'activité",
         "Découvrez la place du résidentiel, du tertiaire, de l'industrie et de l'agriculture dans la consommation énergétique."),
        ("3. Les disparités territoriales",
         "Identifiez les départements les plus consommateurs et découvrez les différences entre les territoires."),
    ]
    for colonne, (titre, texte) in zip(st.columns(3), plan):
        colonne.markdown(f'<div class="plan"><div class="titre">{titre}</div>{texte}</div>',
                         unsafe_allow_html=True)

    # --- Repères sur les données ---
    st.markdown("### Quelques repères sur les données")
    st.markdown("""
Les données proviennent de l'**Agence ORE** et présentent les consommations annuelles en MWh, par département, par énergie et par secteur d'activité.

La période étudiée s'étend de **2018 à 2025**. Les données antérieures à 2018 ne sont pas comparables, car les professionnels étaient alors regroupés avec les particuliers.
""")
    st.markdown('<b>À noter :</b> les consommations ne sont pas corrigées des variations météorologiques. Les conditions climatiques peuvent donc influencer les évolutions observées.', unsafe_allow_html=True)

    # --- Bonne lecture ---
    st.markdown('<b>Bonne visite !</b>', unsafe_allow_html=True)


# onglet 2 : Années
with onglet2:
    st.subheader("Est-ce qu'on consomme moins qu'avant ?")

    # Filtre : seulement l'énergie
    filieres = choisir_energie("energie_annees")
    d = df[df["filiere"].isin(filieres)]

    # Total par année et par énergie
    par_an = d.groupby(["annee", "filiere"], as_index=False)["conso_mwh"].sum()
    par_an["TWh"] = par_an["conso_mwh"] / 1_000_000

    # Graphique à gauche, texte à droite
    col_graph, col_texte = st.columns([3, 2], gap="large", vertical_alignment="center")

    with col_graph:
        fig = px.line(par_an, x="annee", y="TWh", color="filiere", markers=True,
                      color_discrete_map=COULEURS,
                      title="Consommation d'électricité et de gaz par an (TWh)",
                      labels={"annee": "Année", "TWh": "Consommation (TWh)", "filiere": "Énergie"})
        fig.update_yaxes(rangemode="tozero")
        fig.add_vline(x=2022, line_dash="dot", annotation_text="Crise de l'énergie")
        st.plotly_chart(fig, width="stretch")

    with col_texte:
        st.markdown("#### Ce que je vois")
        st.markdown('<div class="analyse">On observe que la consommation de gaz, initialement supérieure à celle de '
                    'l\'électricité, connaît plusieurs fluctuations jusqu\'en 2021, avant d\'amorcer une baisse '
                    'importante à partir de 2022, notamment après la crise énergétique. Elle passe ainsi d\'environ '
                    '470 TWh en 2018 à 350 TWh en 2025. À l\'inverse, la consommation d\'électricité reste '
                    'relativement stable sur l\'ensemble de la période, malgré une légère diminution à partir de '
                    '2022, avant de se maintenir autour de 400 TWh.</div>', unsafe_allow_html=True)

    # Déduction
    deduction("La consommation d'énergie en France n'évolue pas de la même manière selon le type "
              "d'énergie. Le gaz connaît une forte baisse, tandis que l'électricité reste globalement "
              "stable. Cela montre que la diminution de la consommation énergétique concerne surtout le gaz.")


# onglet 3 : Secteurs
with onglet3:
    st.subheader("Qui consomme le plus ?")

    # Filtres : énergie + période (curseur à deux poignées)
    f1, f2 = st.columns(2, gap="large")
    with f1:
        filieres = choisir_energie("energie_secteurs")
    with f2:
        debut, fin = choisir_periode("periode_secteurs", (2018, 2025))
    d = df[(df["filiere"].isin(filieres)) & (df["secteur"] != "Inconnu")]

    # --- Graphique 1 à gauche, texte à droite ---
    par_secteur = d[d["annee"] == fin].groupby(["secteur", "filiere"], as_index=False)["conso_mwh"].sum()
    par_secteur["TWh"] = par_secteur["conso_mwh"] / 1_000_000

    col_graph, col_texte = st.columns([3, 2], gap="large", vertical_alignment="center")
    with col_graph:
        fig = px.bar(par_secteur, x="TWh", y="secteur", color="filiere", orientation="h",
                     barmode="group", color_discrete_map=COULEURS, text_auto=".0f",
                     title=f"Consommation par secteur en {fin} (TWh)",
                     labels={"TWh": "Consommation (TWh)", "secteur": "", "filiere": "Énergie"})
        fig.update_yaxes(categoryorder="total ascending")
        st.plotly_chart(fig, width="stretch")
    with col_texte:
        texte_analyse(
            "On observe que la consommation énergétique varie selon les secteurs d'activité et le type "
            "d'énergie utilisé. L'industrie consomme davantage de gaz (181 TWh) que d'électricité (105 TWh). "
            "À l'inverse, dans le secteur résidentiel, l'électricité (153 TWh) est plus consommée que le gaz "
            "(99 TWh). Le secteur tertiaire présente également une consommation d'électricité (137 TWh) "
            "supérieure à celle du gaz (67 TWh). Enfin, l'agriculture affiche les consommations les plus "
            "faibles pour les deux énergies.",
            "Dans l'industrie, la consommation de gaz atteint 181 TWh, ce qui en fait le secteur qui utilise "
            "le plus cette énergie.")

    # --- Graphique 2 : texte à gauche, graphique à droite ---
    debut_sect = d[d["annee"] == debut].groupby("secteur")["conso_mwh"].sum()
    fin_sect = d[d["annee"] == fin].groupby("secteur")["conso_mwh"].sum()
    evol = ((fin_sect / debut_sect - 1) * 100).reset_index(name="evolution").sort_values("evolution")

    col_texte, col_graph = st.columns([2, 3], gap="large", vertical_alignment="center")
    with col_texte:
        texte_analyse(
            "On observe que la consommation énergétique diminue dans les quatre secteurs entre 2018 et 2025. "
            "L'industrie enregistre la baisse la plus importante, avec -18 %, suivie du résidentiel avec "
            "-16 %, du tertiaire avec -13 % et de l'agriculture avec -11 %. Les évolutions sont donc toutes "
            "négatives, mais leur importance varie selon les secteurs.",
            "L'industrie enregistre une baisse de 18 % sur la période. Cela signifie que sa consommation "
            "énergétique a davantage diminué que celle des autres secteurs.")
    with col_graph:
        fig = px.bar(evol, x="evolution", y="secteur", orientation="h", text_auto=".0f",
                     color_discrete_sequence=[couleur_selon(filieres)],
                     title=f"Évolution de la consommation entre {debut} et {fin} (%)",
                     labels={"evolution": "Évolution (%)", "secteur": ""})
        fig.add_vline(x=0, line_color="black")
        st.plotly_chart(fig, width="stretch")

    deduction("La consommation énergétique diminue dans tous les secteurs, mais les besoins restent "
              "différents selon les activités. L'industrie consomme davantage de gaz, tandis que le "
              "résidentiel et le tertiaire utilisent plus d'électricité. Malgré la baisse générale, "
              "l'industrie reste le secteur le plus consommateur de gaz. Ces différences montrent que la "
              "consommation d'énergie dépend principalement du type d'activité et de ses besoins.")


# onglet 4 : Territoires
with onglet4:
    st.subheader("Où consomme-t-on le plus ?")

    # Filtres : énergie + période (curseur à deux poignées)
    f1, f2 = st.columns(2, gap="large")
    with f1:
        filieres = choisir_energie("energie_territoires")
    with f2:
        debut, fin = choisir_periode("periode_territoires", (2025, 2025))
    d = df[df["filiere"].isin(filieres)]

    with open("data/departements.geojson", encoding="utf-8") as f:
        geo = json.load(f)

    # Consommation moyenne par an sur la période, divisée par le nombre d'habitants
    nb_annees = fin - debut + 1
    dep = (d[d["annee"].between(debut, fin)]
           .groupby(["code_dep", "departement"], as_index=False)["conso_mwh"].sum())
    dep["habitants"] = dep["code_dep"].map(pop)
    dep["mwh_par_hab"] = dep["conso_mwh"] / nb_annees / dep["habitants"]
    periode = f"en {fin}" if debut == fin else f"en moyenne par an, {debut}-{fin}"

    # Même couleur que les barres : bleu (gaz), orange (électricité) ou bleu nuit (les deux)
    couleur = couleur_selon(filieres)

    # --- Carte à gauche, texte à droite ---
    col_graph, col_texte = st.columns([3, 2], gap="large", vertical_alignment="center")
    with col_graph:
        fig = px.choropleth(dep, geojson=geo, locations="code_dep", featureidkey="properties.code",
                            color="mwh_par_hab", hover_name="departement",
                            color_continuous_scale=["#F3F5F9", couleur],
                            range_color=(0, dep["mwh_par_hab"].quantile(0.95)),
                            labels={"mwh_par_hab": "MWh / habitant"},
                            title=f"Consommation par habitant {periode}")
        fig.update_geos(fitbounds="locations", visible=False)
        st.plotly_chart(fig, width="stretch")
        st.caption("Échelle plafonnée pour que la Seine-Maritime n'écrase pas toutes les couleurs.")
    with col_texte:
        texte_analyse(
            "On observe que la consommation énergétique par habitant varie selon les départements. La carte "
            "montre des niveaux de consommation différents sur le territoire français. Les zones les plus "
            "foncées correspondent aux départements où la consommation par habitant est la plus élevée, "
            "tandis que les zones plus claires indiquent une consommation plus faible.")

    # --- Texte à gauche, classement à droite ---
    col_texte, col_graph = st.columns([2, 3], gap="large", vertical_alignment="center")
    with col_texte:
        texte_analyse(
            "On observe que la Seine-Maritime occupe la première place avec 28,6 MWh par habitant. Le "
            "Haut-Rhin arrive en deuxième position avec 21,1 MWh, suivi du Jura (19,7 MWh) et de la Savoie "
            "(19,3 MWh). Les autres départements présentent des consommations comprises entre 16 et 17 MWh "
            "par habitant.",
            "La consommation de la Seine-Maritime atteint 28,6 MWh par habitant, contre 16 MWh pour le Nord. "
            "Cela représente une différence importante entre les deux départements et montre que les besoins "
            "énergétiques ne sont pas les mêmes sur l'ensemble du territoire.")
    with col_graph:
        top10 = dep.nlargest(10, "mwh_par_hab")
        fig = px.bar(top10, x="mwh_par_hab", y="departement", orientation="h", text_auto=".1f",
                     color_discrete_sequence=[couleur],
                     title=f"Les 10 départements qui consomment le plus par habitant ({periode})",
                     labels={"mwh_par_hab": "MWh / habitant", "departement": ""})
        fig.update_yaxes(categoryorder="total ascending")
        st.plotly_chart(fig, width="stretch")

    deduction("La consommation énergétique par habitant est particulièrement élevée dans certains "
              "départements, avec un écart important entre la Seine-Maritime et les autres territoires du "
              "classement. La répartition de la consommation énergétique n'est donc pas uniforme en France.")


# onglet 5 : conclusion
with onglet5:
    # Texte à gauche, image à droite
    col_texte, col_image = st.columns([3, 2], gap="large", vertical_alignment="center")
    with col_texte:
        st.subheader("Ce que je retiens")
        st.markdown('<div class="analyse">La consommation énergétique varie de manière différente selon les '
                    'trois critères étudiés. <b>Dans le temps</b>, le gaz connaît une baisse importante depuis '
                    '2018, alors que l\'électricité reste relativement stable. <b>Selon les secteurs '
                    'd\'activité</b>, l\'industrie est la plus consommatrice de gaz, tandis que le résidentiel '
                    'et le tertiaire utilisent davantage d\'électricité. <b>Selon les territoires</b>, les '
                    'niveaux de consommation par habitant sont inégaux : certains départements, comme la '
                    'Seine-Maritime, affichent des valeurs bien supérieures à d\'autres.</div>',
                    unsafe_allow_html=True)
    with col_image:
        st.image("assets/energie.jpg", width="stretch")

    # Les propositions, chacune dans sa carte
    st.subheader("Ce que je proposerais")
    propositions = [
        ("Accompagner l'industrie",
         "Développer les économies d'énergie dans les secteurs les plus consommateurs, en accompagnant les "
         "industries dans la modernisation de leurs équipements et la réduction de leur consommation de gaz."),
        ("Mieux consommer dans les bâtiments",
         "Encourager une consommation plus responsable dans les logements et les bâtiments tertiaires, grâce à "
         "une meilleure isolation, à des équipements économes en énergie et à une sensibilisation aux gestes "
         "du quotidien."),
        ("Agir selon les territoires",
         "Adapter les politiques énergétiques aux réalités des territoires, en étudiant les départements où la "
         "consommation par habitant est élevée pour identifier les besoins et mettre en place des actions "
         "adaptées."),
    ]
    colonnes = st.columns(3)
    for numero, (colonne, (titre, texte)) in enumerate(zip(colonnes, propositions), start=1):
        colonne.markdown(f'<div class="proposition"><div class="numero">{numero}</div>'
                         f'<div class="titre">{titre}</div>{texte}</div>', unsafe_allow_html=True)

# Pied de page
logo = image_base64("assets/logo_ore.svg")
st.markdown(f"""
<div class="pied">
  <img src="data:image/svg+xml;base64,{logo}" alt="Agence ORE">
  <div>
    <b>Sources</b><br>
    Données : <a href="https://www.data.gouv.fr/datasets/consommation-annuelle-delectricite-et-gaz-par-departement" target="_blank">Agence ORE, sur data.gouv.fr</a><br>
    Licence Ouverte Etalab 2.0<br>
    Contours des départements : <a href="https://github.com/gregoiredavid/france-geojson" target="_blank">france-geojson</a>
  </div>
  <div>
    <b>Le projet</b><br>
    Pensé et développé par Princia RASOLOFOMANANA<br>
    BUT 3 – Dataviz, 2026<br>
    Réalisé avec Python, Streamlit et Plotly
  </div>
</div>
""", unsafe_allow_html=True)