# ventes.py
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

def show(df):
    st.header("Analyse des ventes")

    # ======================================================
    # 1️⃣ ANALYSE PAR CANAL DE VENTE (ONLINE vs MAGASINS)
    # ======================================================
    st.subheader("Comparaison des ventes par canal")

    # Création d'une colonne Canal
    df["Canal"] = df["StoreKey"].apply(lambda x: "En ligne" if x == 0 else "En magasin")

    # KPI par canal
    canal_ca = df.groupby("Canal")["CA"].sum()
    canal_ventes = df.groupby("Canal")["Order Number"].count()

    # Affichage des KPI
    col1, col2 = st.columns(2)
    col1.metric("CA – En ligne", f"{canal_ca['En ligne']:,.0f} USD")
    col2.metric("CA – En magasin", f"{canal_ca['En magasin']:,.0f} USD")

    col3, col4 = st.columns(2)
    col3.metric("Nombre de ventes – En ligne", int(canal_ventes["En ligne"]))
    col4.metric("Nombre de ventes – En magasin", int(canal_ventes["En magasin"]))

    # Graphiques côte à côte
    col1, col2 = st.columns(2)

    # Graphique CA par canal
    fig1, ax1 = plt.subplots(figsize=(6,4))
    ax1.bar(canal_ca.index, canal_ca.values, color=['#1f77b4','#ff7f0e'])
    ax1.set_title("Chiffre d'affaires par canal")
    ax1.set_ylabel("CA (USD)")
    col1.pyplot(fig1)

    # Graphique nombre de ventes par canal
    fig2, ax2 = plt.subplots(figsize=(6,4))
    ax2.bar(canal_ventes.index, canal_ventes.values, color=['#1f77b4','#ff7f0e'])
    ax2.set_title("Nombre de ventes par canal")
    ax2.set_ylabel("Nombre de ventes")
    col2.pyplot(fig2)

    st.divider()

    # ======================================================
    # 2️⃣ ANALYSE PAR BOUTIQUE (STOREKEY)
    # ======================================================
    st.subheader("Performance par boutique")

    # CA par boutique
    ca_store = df.groupby("StoreKey")["CA"].sum().sort_values(ascending=False)

    # Nombre de ventes par boutique
    sales_store = df.groupby("StoreKey")["Order Number"].count().sort_values(ascending=False)

    # Top 5 boutiques
    top5_ca = ca_store.head(5)
    top5_sales = sales_store.head(5)

    col1, col2 = st.columns(2)

    # Graphique Top 5 CA
    col1.subheader("Top 5 boutiques par chiffre d’affaires")
    fig3, ax3 = plt.subplots(figsize=(6,4))
    ax3.bar(top5_ca.index.astype(str), top5_ca.values, color='#2ca02c')
    ax3.set_xlabel("StoreKey")
    ax3.set_ylabel("CA (USD)")
    col1.pyplot(fig3)

    # Graphique Top 5 ventes
    col2.subheader("Top 5 boutiques par nombre de ventes")
    fig4, ax4 = plt.subplots(figsize=(6,4))
    ax4.bar(top5_sales.index.astype(str), top5_sales.values, color='#d62728')
    ax4.set_xlabel("StoreKey")
    ax4.set_ylabel("Nombre de ventes")
    col2.pyplot(fig4)

    # Message analytique
    st.info(
        "🔎 **Analyse** :\n"
        "- La boutique en ligne (StoreKey = 0) est la boutique la plus performante individuellement.\n"
        "- Les magasins physiques représentent un réseau plus large, avec des performances réparties.\n"
        "- Le canal online est donc stratégique, tandis que les magasins apportent un volume complémentaire."
    )
