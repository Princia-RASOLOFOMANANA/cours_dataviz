import json
import pandas as pd
import plotly.express as px
import streamlit as st

# Réglages de la page : titre de l'onglet et pleine largeur
st.set_page_config(page_title="Électricité et gaz en France", layout="wide")

# Mes couleurs : jaune = électricité, bleu = gaz
COULEURS = {"Électricité": "#F2A900", "Gaz": "#1D5FD1"}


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


df = charger_donnees()

# La population n'est donnée que pour 2025 : une valeur par département
pop = df.groupby("code_dep")["habitants"].max()

# Avant 2018, les secteurs étaient comptés autrement, donc je garde 2018-2025
df = df[df["annee"] >= 2018]

st.title("Comment la consommation énergétique varie-t-elle selon les territoires, les secteurs d'activité et les années ?")
st.caption("Source : Agence ORE, publié sur data.gouv.fr. Données de 2018 à 2025.")

#filtres et onglets
st.sidebar.header("Filtres")
filieres = st.sidebar.multiselect("Énergie", ["Électricité", "Gaz"], default=["Électricité", "Gaz"])
annee = st.sidebar.slider("Année", 2018, 2025, 2025)

# d = les données filtrées selon les choix de l'utilisateur
d = df[df["filiere"].isin(filieres)]

onglet1, onglet2, onglet3, onglet4, onglet5 = st.tabs(["Introduction","Les années", "Les secteurs", "Les territoires", "Conclusion"])