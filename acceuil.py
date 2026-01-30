# accueil.py
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

def show(df):
    # --- Titre principal ---
    st.markdown("<h1 style='text-align: center; color: #2E86C1; font-size:50px;'>SUNU E-SHOP</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #117A65; font-size:28px;'>TABLEAU DE BORD INTERACTIF</h3>", unsafe_allow_html=True)
    st.write(" ")  # espace

    # --- Indicateurs clés ---
    st.subheader("Indicateurs clés", anchor=None)

    # Décalage des colonnes pour éviter trop à gauche
    col1, col2, col3 = st.columns([1,1,0.3])
    
    # Colonnes avec metrics
    col1.metric(label="Chiffre d'affaires total (USD)", value=f"{df['CA'].sum():,.0f}", delta=None)
    col1.metric(label="Profit total (USD)", value=f"{df['Profit'].sum():,.0f}", delta=None)

    col2.metric(label="Nombre de ventes", value=f"{len(df)}", delta=None)
    col2.metric(label="Nombre de clients", value=f"{df['CustomerKey'].nunique()}", delta=None)

    col3.metric(label="Nombre de boutiques", value=f"{df['StoreKey'].nunique()}", delta=None)

    st.write(" ")  # petit espace

    # --- Graphiques côte à côte ---
    st.subheader("Visualisations")
    col1, col2 = st.columns(2)

    # --- Graphique 1 : CA par année ---
    ca_year = df.groupby("Year")["CA"].sum().reset_index()
    colors = plt.cm.Set2(np.linspace(0.3, 0.9, len(ca_year)))
    fig1, ax1 = plt.subplots(figsize=(6,4))
    ax1.bar(ca_year["Year"], ca_year["CA"], color=colors)
    ax1.set_title("Chiffre d'affaires par année", fontsize=14)
    ax1.set_ylabel("USD", fontsize=12)
    ax1.set_xlabel("Année", fontsize=12)
    col1.pyplot(fig1)

    # --- Graphique 2 : CA par catégorie ---
    ca_category = df.groupby("Category")["CA"].sum().reset_index()
    colors_cat = plt.cm.Pastel1(np.linspace(0.2, 0.8, len(ca_category)))
    fig2, ax2 = plt.subplots(figsize=(6,4))
    ax2.bar(ca_category['Category'], ca_category['CA'], color=colors_cat)
    ax2.set_title("Chiffre d'affaires par catégorie", fontsize=14)
    ax2.set_ylabel("USD", fontsize=12)
    ax2.set_xlabel("Catégorie", fontsize=12)
    plt.xticks(rotation=30)
    col2.pyplot(fig2)

    st.write(" ")  # petit espace

    # --- Client le plus rentable ---
    st.subheader("Client le plus rentable")
    client_top = df.groupby("CustomerKey")["CA"].sum().sort_values(ascending=False).head(1)
    client_id = client_top.index[0]
    client_ca = client_top.values[0]
    st.metric("Client ID", client_id, f"CA total: {client_ca:,.0f} USD")
