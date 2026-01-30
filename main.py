import streamlit as st
from data import clean_data
import acceuil, ventes, produits, clients, boutiques

# --- Page config ---
st.set_page_config(page_title="SUNU e-SHOP Dashboard", layout="wide")
st.sidebar.image("Asset/logo.png.jpeg", width=140)

# --- Menu ---
menu = st.sidebar.radio(
    "Navigation",
    ["Accueil", "Ventes", "Produits", "Clients", "Boutiques"]
)

st.sidebar.title('Filtres')



# --- Charger données (une seule fois) ---
df = clean_data()

years = st.sidebar.selectbox(
    "Années",
    ["Tous"] + sorted(df["Year"].unique())
)

countries = st.sidebar.selectbox(
    "Pays",
    ["Tous"] + sorted(df["Country_x"].unique())
)



if years != "Tous":
    df = df[df["Year"] == years]
    
if countries != "Tous":
    df = df[df["Country_x"] == countries]


# --- Navigation onglets ---
if menu == "Accueil":
    acceuil.show(df)
elif menu == "Ventes":
    ventes.show(df)
elif menu == "Produits":
    produits.show(df)
elif menu == "Clients":
    clients.show(df)
elif menu == "Boutiques":
    boutiques.show(df)

