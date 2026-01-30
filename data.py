import pandas as pd
import streamlit as st

# Charger les fichiers avec cache pour accélérer
@st.cache_data
def load_sales():
    try:
        return pd.read_csv("Dataset/Sales.csv")
    except FileNotFoundError:
        st.error("Fichier Sales.csv non trouvé !")
        return pd.DataFrame()

@st.cache_data
def load_products():
    return pd.read_csv("Dataset/Products.csv")

@st.cache_data
def load_customers():
    return pd.read_excel("Dataset/Customers.xlsx")

@st.cache_data
def load_stores():
    return pd.read_csv("Dataset/Stores.csv")


# Nettoyage et fusion des données
@st.cache_data
def clean_data():
    sales = load_sales()
    products = load_products()
    customers = load_customers()
    stores = load_stores()

    if sales.empty:
        return pd.DataFrame()  # Retourne vide si pas de données

    df = sales.merge(products, on="ProductKey") \
              .merge(customers, on="CustomerKey") \
              .merge(stores, on="StoreKey")

    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
    df['Year'] = df['Order Date'].dt.year
    df['Quarter'] = df['Order Date'].dt.to_period('Q')

    # Nettoyage des colonnes prix et calcul du CA et profit
    df['Unit Price USD'] = df['Unit Price USD'].astype(str).str.replace('[\$,]', '', regex=True).astype(float)
    df['Unit Cost USD'] = df['Unit Cost USD'].astype(str).str.replace('[\$,]', '', regex=True).astype(float)
    df['CA'] = df['Quantity'] * df['Unit Price USD']
    df['Profit'] = df['CA'] - (df['Quantity'] * df['Unit Cost USD'])
    

    return df
