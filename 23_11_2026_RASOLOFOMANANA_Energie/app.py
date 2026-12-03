import base64
import json
import pandas as pd
import plotly.express as px
import streamlit as st
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# titre de l'onglet 
st.set_page_config(page_title="Électricité et gaz en France", layout="wide")

# style 
st.markdown("""
<style>
/* Onglets centrés et en gras */
.stTabs [role="tablist"] { justify-content: center; gap: 2rem; }
.stTabs [data-testid="stTab"] p { font-weight: 700; font-size: 1.1rem; }

/* Cartes des KPIs */
.kpi { background: #1E63E9; border-radius: 14px; padding: 1.2rem; text-align: center; color: white; }
.kpi .valeur { font-size: 2.4rem; font-weight: 800; line-height: 1.1; }
.kpi .libelle { font-size: 1rem; opacity: 0.9; margin-top: .3rem; }

/* Cadrage */
.encadre { border-radius: 12px; padding: 1.2rem 1.5rem; font-size: 1.1rem; margin: .8rem 0; }
.question { background: linear-gradient(90deg, #1E63E9, #0A1A33); color: white;
            text-align: center; font-size: 1.2rem; }
.deduction { background: #F28C28; color: #0A1A33; text-align: justify; line-height: 1.7; }

/* Texte */
.analyse { text-align: justify; font-size: 1.05rem; line-height: 1.7; }

/* Cartes des propositions */
.proposition { background: #0A1A33; color: white; border-radius: 14px; padding: 1.3rem;
               min-height: 260px; text-align: justify; line-height: 1.6; }
.proposition .numero { color: #F28C28; font-size: 2rem; font-weight: 800; }
.proposition .titre { font-size: 1.15rem; font-weight: 700; margin-bottom: .5rem; }

/* Cartes du plan */
.plan { border: 1px solid #DDE3EC; border-radius: 12px; padding: 1.2rem 1.4rem;
        min-height: 170px; text-align: justify; line-height: 1.6; }
.plan .titre { font-weight: 700; font-size: 1.05rem; margin-bottom: .5rem; }

/* Pied de page */
.pied { border-top: 2px solid #DDE3EC; margin-top: 3rem; padding: 1.5rem 0 .5rem;
        display: flex; gap: 3rem; align-items: center; flex-wrap: wrap;
        color: #0A1A33; font-size: .95rem; line-height: 1.7; }
.pied img { height: 70px; }
.pied b { font-size: 1.05rem; }
.pied a { color: #1E63E9; }
</style>
""", unsafe_allow_html=True)

# Couleur
COULEURS = {"Électricité": "#F28C28", "Gaz": "#1E63E9"}
BLEU_NUIT = "#0A1A33"
NOM = {"Gaz": "de gaz", "Électricité": "d'électricité"}
LE = {"Industrie": "l'industrie", "Résidentiel": "le résidentiel",
      "Tertiaire": "le tertiaire", "Agriculture": "l'agriculture"}
DU = {"Industrie": "de l'industrie", "Résidentiel": "du résidentiel",
      "Tertiaire": "du tertiaire", "Agriculture": "de l'agriculture"}


#virgule nombre
def nb(x):
    return f"{x:.1f}".replace(".", ",")

@st.cache_data
def charger_donnees():
    df = pd.read_csv("data/conso.csv", low_memory=False, dtype={"Code Département": str})
    # renommage colonnes
    df = df.rename(columns={
        "FILIERE": "filiere",
        "Code Département": "code_dep",
        "Nom Département": "departement",
        "CODE GRAND SECTEUR": "secteur",
        "Conso totale (MWh)": "conso_mwh",
        "nombre_d_habitants": "habitants",
    })
    # correction libelle
    df["filiere"] = df["filiere"].str.replace("Electricité", "Électricité")
    df["secteur"] = df["secteur"].str.capitalize()
    df["secteur"] = df["secteur"].replace({"Residentiel": "Résidentiel"})
    return df


# FONCTIONS 

def choisir_energie(cle):
    choix = st.radio("Énergie", ["Les deux", "Électricité", "Gaz"], horizontal=True, key=cle)
    if choix == "Les deux":
        return ["Électricité", "Gaz"]
    return [choix]


def choisir_periode(cle, valeur_depart):
    return st.slider("Période", 2018, 2025, valeur_depart, key=cle)


def couleur_selon(filieres):
    if filieres == ["Gaz"]:
        return COULEURS["Gaz"]
    if filieres == ["Électricité"]:
        return COULEURS["Électricité"]
    return BLEU_NUIT


def texte_analyse(observation, interpretation=None):
    st.markdown("#### Observation")
    st.markdown(f'<div class="analyse">{observation}</div>', unsafe_allow_html=True)
    if interpretation:
        st.markdown("#### Interprétation d'une valeur")
        st.markdown(f'<div class="analyse">{interpretation}</div>', unsafe_allow_html=True)


def deduction(texte):
    st.markdown(f'<div class="encadre deduction"><b>Déduction :</b> {texte}</div>',
                unsafe_allow_html=True)


def image_base64(chemin):
    with open(chemin, "rb") as f:
        return base64.b64encode(f.read()).decode()


df = charger_donnees()

# une valeur par département
pop = df.groupby("code_dep")["habitants"].max()

# filtre 2018-2025
df = df[df["annee"] >= 2018]

st.title("Énergie : la France a-t-elle changé ses habitudes ?")

onglet1, onglet2, onglet3, onglet4, onglet5 = st.tabs(["Introduction", "Evolution dans le temps", "Secteurs d'activité", "Disparités territoriales", "Conclusion"])


# PERSONNALISATION DES ONGLETS

# onglet 1 : intro
with onglet1:
    col_texte, col_image = st.columns([3, 2], gap="large", vertical_alignment="center")

    with col_texte:
        st.subheader("Moins de gaz, des besoins en électricité qui résistent, des territoires aux consommations très différentes… Que s'est-il passé dans nos habitudes énergétiques depuis 2018 ?", anchor=False)
        st.markdown("<div class='analyse'>En sept ans, la consommation de gaz en France a diminué d'environ "
                    "<b>un quart</b>. Mais cette évolution cache des réalités bien différentes selon les "
                    "secteurs d'activité et les départements.</div>", unsafe_allow_html=True)

    with col_image:
        st.image("assets/energie.jpg", width="stretch")

    # KPI calculs
    total = df.groupby(["annee", "filiere"])["conso_mwh"].sum() / 1_000_000
    gaz_evol = (total[(2025, "Gaz")] / total[(2018, "Gaz")] - 1) * 100
    elec_evol = (total[(2025, "Électricité")] / total[(2018, "Électricité")] - 1) * 100

    k1, k2, k3 = st.columns(3)
    k1.markdown(f'<div class="kpi"><div class="valeur">{total[2025].sum():.0f} TWh</div><div class="libelle">consommés en 2025</div></div>', unsafe_allow_html=True)
    k2.markdown(f'<div class="kpi"><div class="valeur">{gaz_evol:+.0f} %</div><div class="libelle">de gaz depuis 2018</div></div>', unsafe_allow_html=True)
    k3.markdown(f'<div class="kpi"><div class="valeur">{elec_evol:+.0f} %</div><div class="libelle">d\'électricité depuis 2018</div></div>', unsafe_allow_html=True)
    st.write("")  

    # Problematique
    st.markdown('<div class="encadre question"><b>Posons-nous cette question :</b> Comment la consommation énergétique varie-t-elle selon les territoires, les secteurs d\'activité et les années ?</div>', unsafe_allow_html=True)
    st.markdown("Dans cet espace de découverte, explorez les grandes évolutions de la consommation énergétique française, les différences entre secteurs d'activité et celles qui se dessinent entre les territoires.")

    # Plan
    st.markdown("### Décryptage de la consommation énergétique")
    plan = [
        ("1. L'évolution dans le temps",
         "Découvrez comment les consommations d'électricité et de gaz ont évolué entre 2018 et 2025"),
        ("2. Les secteurs d'activité",
         "Découvrez la place du résidentiel, du tertiaire, de l'industrie et de l'agriculture dans la consommation énergétique"),
        ("3. Les disparités territoriales",
         "Identifiez les départements les plus consommateurs et découvrez les différences entre les territoires"),
    ]
    for colonne, (titre, texte) in zip(st.columns(3), plan):
        colonne.markdown(f'<div class="plan"><div class="titre">{titre}</div>{texte}</div>',
                         unsafe_allow_html=True)

    # Source
    st.markdown("### Quelques repères sur les données")
    st.markdown("""
Les données proviennent de l'**Agence ORE** et présentent les consommations annuelles en MWh, par département, par énergie et par secteur d'activité.

La période étudiée s'étend de **2018 à 2025**. Les données antérieures à 2018 ne sont pas comparables, car les professionnels étaient alors regroupés avec les particuliers.
""")
    st.markdown("**À noter :** les consommations ne sont pas corrigées des variations météorologiques. Les conditions climatiques peuvent donc influencer les évolutions observées.")

    # Bonne visite
    st.markdown("**Bonne visite !**")


# onglet 2 : Années
with onglet2:
    st.subheader("Est-ce qu'on consomme moins qu'avant ?")

    # Filtre energie
    filieres = choisir_energie("energie_annees")
    d = df[df["filiere"].isin(filieres)]

    # calcul : Total par année et par énergie
    par_an = d.groupby(["annee", "filiere"], as_index=False)["conso_mwh"].sum()
    par_an["TWh"] = par_an["conso_mwh"] / 1_000_000

    # emplacement graphique 
    col_graph, col_texte = st.columns([3, 2], gap="large", vertical_alignment="center")

    with col_graph:
        fig = px.line(par_an, x="annee", y="TWh", color="filiere", markers=True,
                      color_discrete_map=COULEURS,
                      title="Consommation d'électricité et de gaz par an (TWh)",
                      labels={"annee": "Année", "TWh": "Consommation (TWh)", "filiere": "Énergie"})
        fig.update_yaxes(rangemode="tozero")
        fig.update_xaxes(dtick=1)
        fig.add_vline(x=2022, line_dash="dot", annotation_text="Crise de l'énergie")
        st.plotly_chart(fig, width="stretch")

    # changement valeur en fonction des filtres
    t = par_an.pivot(index="annee", columns="filiere", values="TWh")
    phrases = []
    if "Gaz" in filieres:
        sujet = ("La consommation de gaz, initialement supérieure à celle de l'électricité,"
                 if len(filieres) == 2 else "La consommation de gaz")
        phrases.append(f"{sujet} connaît plusieurs fluctuations jusqu'en 2021, avant d'amorcer une baisse "
                       "importante à partir de 2022, notamment après la crise énergétique. Elle passe ainsi "
                       f"d'environ {round(t.loc[2018, 'Gaz'], -1):.0f} TWh en 2018 à "
                       f"{round(t.loc[2025, 'Gaz'], -1):.0f} TWh en 2025.")
    if "Électricité" in filieres:
        sujet = ("À l'inverse, la consommation d'électricité" if len(filieres) == 2
                 else "La consommation d'électricité")
        phrases.append(f"{sujet} reste assez stable sur l'ensemble de la période, malgré une petite "
                       "diminution à partir de 2022, avant de se maintenir autour de "
                       f"{round(t.loc[2025, 'Électricité'], -1):.0f} TWh.")

    with col_texte:
        texte_analyse(" ".join(phrases))

    # Déduction
    deduction("Sur l'ensemble de la période 2018-2025, la consommation d'énergie en France n'évolue "
            "pas de la même manière selon le type d'énergie. Le gaz connaît une forte baisse, tandis "
            "que l'électricité reste globalement stable. La diminution de la consommation énergétique "
            "concerne donc surtout le gaz.")


# onglet 3 : Secteurs
with onglet3:
    st.subheader("Qui consomme le plus ?")

    # Filtres : énergie + période 
    f1, f2 = st.columns(2, gap="large")
    with f1:
        filieres = choisir_energie("energie_secteurs")
    with f2:
        debut, fin = choisir_periode("periode_secteurs", (2018, 2025))
    d = df[(df["filiere"].isin(filieres)) & (df["secteur"] != "Inconnu")]

    # emplacement graphique 1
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
    
    # texte calculé
    tab = par_secteur.pivot(index="secteur", columns="filiere", values="TWh")
    if len(filieres) == 2:
        obs1 = ("La consommation énergétique varie selon les secteurs d'activité et le type d'énergie utilisé. "
                f"L'industrie consomme davantage de gaz ({tab.loc['Industrie', 'Gaz']:.0f} TWh) que "
                f"d'électricité ({tab.loc['Industrie', 'Électricité']:.0f} TWh). À l'inverse, dans le secteur "
                f"résidentiel, l'électricité ({tab.loc['Résidentiel', 'Électricité']:.0f} TWh) est plus "
                f"consommée que le gaz ({tab.loc['Résidentiel', 'Gaz']:.0f} TWh). Le secteur tertiaire présente "
                f"également une consommation d'électricité ({tab.loc['Tertiaire', 'Électricité']:.0f} TWh) "
                f"supérieure à celle du gaz ({tab.loc['Tertiaire', 'Gaz']:.0f} TWh). Enfin, l'agriculture "
                "affiche les consommations les plus faibles pour les deux énergies.")
        interp1 = (f"Dans l'industrie, la consommation de gaz atteint {tab.loc['Industrie', 'Gaz']:.0f} TWh, "
                   "ce qui en fait le secteur qui utilise le plus cette énergie.")
    else:
        e = filieres[0]
        ordre = tab[e].sort_values(ascending=False)
        s1, s2, s3, s4 = ordre.index[:4]
        obs1 = (f"La consommation {NOM[e]} varie selon les secteurs d'activité. "
                f"{LE[s1].capitalize()} est le secteur qui en consomme le plus ({ordre[s1]:.0f} TWh), "
                f"suivi {DU[s2]} ({ordre[s2]:.0f} TWh) et {DU[s3]} ({ordre[s3]:.0f} TWh). "
                f"Enfin, {LE[s4]} affiche la consommation la plus faible ({ordre[s4]:.0f} TWh).")
        interp1 = (f"Dans {LE[s1]}, la consommation {NOM[e]} atteint {ordre[s1]:.0f} TWh, "
                   "ce qui en fait le secteur qui utilise le plus cette énergie.")

    with col_texte:
        texte_analyse(obs1, interp1)

    # emplacement graphique 2
    debut_sect = d[d["annee"] == debut].groupby("secteur")["conso_mwh"].sum()
    fin_sect = d[d["annee"] == fin].groupby("secteur")["conso_mwh"].sum()
    evol = ((fin_sect / debut_sect - 1) * 100).reset_index(name="evolution").sort_values("evolution")

    col_texte, col_graph = st.columns([2, 3], gap="large", vertical_alignment="center")
    
    # texte calculé
    if debut == fin:
        obs2 = "Choisissez deux années différentes pour voir l'évolution de la consommation."
        interp2 = None
    else:
        s = list(evol["secteur"])
        v = list(evol["evolution"])
        if max(v) < 0:
            tendance = "diminue dans les quatre secteurs"
            bilan = "Les évolutions sont donc toutes négatives, mais leur importance varie selon les secteurs."
        elif min(v) > 0:
            tendance = "augmente dans les quatre secteurs"
            bilan = "Les évolutions sont donc toutes positives, mais leur importance varie selon les secteurs."
        else:
            tendance = "n'évolue pas dans le même sens selon les secteurs"
            bilan = "Les évolutions ne vont donc pas toutes dans le même sens."
        plus = "la baisse la plus importante" if v[0] < 0 else "la hausse la plus faible"
        suivi = "suivie" if s[0] in ("Industrie", "Agriculture") else "suivi"
        obs2 = (f"La consommation énergétique {tendance} entre {debut} et {fin}. "
                f"{LE[s[0]].capitalize()} enregistre {plus}, avec {v[0]:+.0f} %, {suivi} {DU[s[1]]} avec "
                f"{v[1]:+.0f} %, {DU[s[2]]} avec {v[2]:+.0f} % et {DU[s[3]]} avec {v[3]:+.0f} %. {bilan}")
        if v[0] < 0:
            interp2 = (f"{LE[s[0]].capitalize()} enregistre une baisse de {abs(v[0]):.0f} % sur la période. "
                       "Cela signifie que sa consommation énergétique a davantage diminué que celle des autres secteurs.")
        else:
            interp2 = (f"{LE[s[0]].capitalize()} enregistre une hausse de {v[0]:.0f} % sur la période. "
                       "Cela signifie que sa consommation énergétique a moins augmenté que celle des autres secteurs.")

    with col_texte:
        texte_analyse(obs2, interp2)

    with col_graph:
        fig = px.bar(evol, x="evolution", y="secteur", orientation="h", text_auto=".0f",
                     color_discrete_sequence=[couleur_selon(filieres)],
                     title=f"Évolution de la consommation entre {debut} et {fin} (%)",
                     labels={"evolution": "Évolution (%)", "secteur": ""})
        fig.add_vline(x=0, line_color="black")
        st.plotly_chart(fig, width="stretch")

    deduction("Entre 2018 et 2025, toutes énergies confondues, la consommation diminue dans tous les "
              "secteurs, mais les besoins restent différents selon les activités. L'industrie consomme "
              "davantage de gaz, tandis que le résidentiel et le tertiaire utilisent plus d'électricité. "
              "La consommation d'énergie dépend donc principalement du type d'activité et de ses besoins.")


# onglet 4 : Territoires
with onglet4:
    st.subheader("Où consomme-t-on le plus ?")

    # Filtres : énergie + période 
    f1, f2 = st.columns(2, gap="large")
    with f1:
        filieres = choisir_energie("energie_territoires")
    with f2:
        debut, fin = choisir_periode("periode_territoires", (2024, 2025))
    d = df[df["filiere"].isin(filieres)]

    with open("data/departements.geojson", encoding="utf-8") as f:
        geo = json.load(f)

    # calcul
    nb_annees = fin - debut + 1
    dep = (d[d["annee"].between(debut, fin)]
           .groupby(["code_dep", "departement"], as_index=False)["conso_mwh"].sum())
    dep["habitants"] = dep["code_dep"].map(pop)
    dep["mwh_par_hab"] = dep["conso_mwh"] / nb_annees / dep["habitants"]
    periode = f"en {fin}" if debut == fin else f"en moyenne par an, {debut}-{fin}"
    moy_nat = dep["conso_mwh"].sum() / nb_annees / dep["habitants"].sum()
    top10 = dep.nlargest(10, "mwh_par_hab")
    noms = list(top10["departement"])
    vals = list(top10["mwh_par_hab"])
    # couleur 
    couleur = couleur_selon(filieres)

    # emplacement graphique 1
    col_graph, col_texte = st.columns([3, 2], gap="large", vertical_alignment="center")
    with col_graph:
        fig = px.choropleth(dep, geojson=geo, locations="code_dep", featureidkey="properties.code",
                            color="mwh_par_hab", hover_name="departement",
                            color_continuous_scale=["#F3F5F9", couleur],
                            range_color=(0, dep["mwh_par_hab"].max()),
                            labels={"mwh_par_hab": "MWh / habitant"},
                            title=f"Consommation par habitant {periode}")
        fig.update_geos(fitbounds="locations", visible=False)
        fig.update_layout(height=600, margin=dict(l=0, r=0, t=50, b=0))
        st.plotly_chart(fig, width="stretch")

    with col_texte:
        texte_analyse(
            "La consommation énergétique par habitant varie selon les départements. La carte "
            "montre des niveaux de consommation différents sur le territoire français. Les zones les plus "
            "foncées correspondent aux départements où la consommation par habitant est la plus élevée, "
            "tandis que les zones plus claires indiquent une consommation plus faible. "
            f"Les plus foncés sont {', '.join(noms[:3])}, au-dessus de la moyenne nationale "
            f"de {nb(moy_nat)} MWh par habitant.")

    # -Emplacement graphique 2
    col_texte, col_graph = st.columns([2, 3], gap="large", vertical_alignment="center")
    with col_texte:
        texte_analyse(
            f"{noms[0]} occupe la première place avec {nb(vals[0])} MWh par habitant. "
            f"{noms[1]} arrive en deuxième position avec {nb(vals[1])} MWh, suivi par {noms[2]} "
            f"({nb(vals[2])} MWh) et {noms[3]} ({nb(vals[3])} MWh). Les autres départements du classement "
            f"présentent des consommations comprises entre {nb(vals[-1])} et {nb(vals[4])} MWh par habitant.",
            f"La consommation de {noms[0]} atteint {nb(vals[0])} MWh par habitant, contre {nb(moy_nat)} MWh "
            f"en moyenne nationale, soit {nb(vals[0] / moy_nat)} fois plus. Cela représente une différence "
            "importante et montre que les besoins énergétiques ne sont pas les mêmes sur l'ensemble du "
            "territoire. Cet indicateur inclut l'industrie, ce qui explique en partie ce résultat.")
    with col_graph:
        fig = px.bar(top10, x="mwh_par_hab", y="departement", orientation="h", text_auto=".1f",
                     color_discrete_sequence=[couleur],
                     title=f"Les 10 départements qui consomment le plus par habitant ({periode})",
                     labels={"mwh_par_hab": "MWh / habitant", "departement": ""})
        fig.update_yaxes(categoryorder="total ascending")
        st.plotly_chart(fig, width="stretch")

    deduction("Sur les dernières années, toutes énergies confondues, quelques départements consomment bien plus par "
              "habitant que la moyenne nationale. C'est le cas de la Seine-Maritime, dont la zone "
              "industrielle et portuaire du Havre pèse fortement, car la consommation par habitant "
              "inclut l'industrie. La répartition de la consommation n'est donc pas uniforme en France : "
              "elle dépend surtout de la présence d'activités industrielles.")


# onglet 5 : conclusion
with onglet5:
    # emplacement texte 
    col_texte, col_image = st.columns([3, 2], gap="large", vertical_alignment="center")
    with col_texte:
        st.subheader("Petit bilan")
        st.markdown('<div class="analyse">La consommation énergétique varie de manière différente selon les '
                    'trois critères étudiés. <b>Dans le temps</b>, le gaz connaît une baisse importante depuis '
                    '2018, alors que l\'électricité reste relativement stable. <b>Selon les secteurs '
                    'd\'activité</b>, l\'industrie est la plus consommatrice de gaz, tandis que le résidentiel '
                    'et le tertiaire utilisent davantage d\'électricité. <b>Selon les territoires</b>, les '
                    'niveaux de consommation par habitant sont inégaux : certains départements très '
                    'industriels, comme la Seine-Maritime, consomment plus de deux fois la moyenne nationale.</div>',
                    unsafe_allow_html=True)
    with col_image:
        st.image("assets/energie.jpg", width="stretch")

    # Propositions
    st.subheader("Propositions pour agir")
    propositions = [
        ("Accompagner l'industrie",
         "Développer les économies d'énergie dans les secteurs les plus consommateurs, en accompagnant les "
         "industries dans la modernisation de leurs équipements et la réduction de leur consommation de gaz"),
        ("Mieux consommer dans les bâtiments",
         "Encourager une consommation plus responsable dans les logements et les bâtiments tertiaires, grâce à "
         "une meilleure isolation, à des équipements économes en énergie et à une sensibilisation aux gestes "
         "du quotidien"),
        ("Agir selon les territoires",
         "Adapter les politiques énergétiques aux réalités des territoires, en étudiant les départements où la "
         "consommation par habitant est élevée pour identifier les besoins et mettre en place des actions "
         "adaptées"),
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
    Réalisé avec Python, Streamlit et Plotly
  </div>
</div>
""", unsafe_allow_html=True)