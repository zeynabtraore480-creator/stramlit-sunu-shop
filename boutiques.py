# boutiques.py
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

def show(df):
    st.header("Analyse des boutiques")

    # ==================================================
    # 1️⃣ INDICATEURS CLÉS
    # ==================================================
    boutiques_par_pays = (
        df.groupby("Country_y")["StoreKey"]
        .nunique()
        .sort_values(ascending=False)
    )

    boutiques_par_continent = (
        df.groupby("Continent")["StoreKey"]
        .nunique()
        .sort_values(ascending=False)
    )

    total_stores = df["StoreKey"].nunique()
    top_country = boutiques_par_pays.index[0]
    top_continent = boutiques_par_continent.index[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Nombre total de boutiques", total_stores)
    col2.metric("Pays avec le plus de boutiques", top_country)
    col3.metric("Continent dominant", top_continent)

    st.divider()

    # ==================================================
    # 2️⃣ BOUTIQUES PAR PAYS & CONTINENT (CÔTE À CÔTE)
    # ==================================================
    st.subheader("Répartition géographique des boutiques")

    col1, col2 = st.columns(2)

    # --- Boutiques par pays (couleurs différenciées)
    fig1, ax1 = plt.subplots(figsize=(6,4))
    ax1.bar(
        boutiques_par_pays.index,
        boutiques_par_pays.values,
        color=plt.cm.tab20.colors[:len(boutiques_par_pays)]
    )
    ax1.set_title("Nombre de boutiques par pays")
    ax1.set_xlabel("Pays")
    ax1.set_ylabel("Nombre de boutiques")
    ax1.tick_params(axis="x", rotation=45)
    col1.pyplot(fig1)

    # --- Boutiques par continent (couleurs différenciées)
    fig2, ax2 = plt.subplots(figsize=(6,4))
    ax2.bar(
        boutiques_par_continent.index,
        boutiques_par_continent.values,
        color=plt.cm.Set3.colors[:len(boutiques_par_continent)]
    )
    ax2.set_title("Nombre de boutiques par continent")
    ax2.set_xlabel("Continent")
    ax2.set_ylabel("Nombre de boutiques")
    col2.pyplot(fig2)

    st.divider()

    # ==================================================
    # 3️⃣ TOP BOUTIQUES (CÔTE À CÔTE)
    # ==================================================
    st.subheader("Performance des boutiques")

    top_stores_ca = (
        df.groupby("StoreKey")["CA"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    top_stores_sales = (
        df.groupby("StoreKey")["Order Number"]
        .count()
        .sort_values(ascending=False)
        .head(5)
    )

    col1, col2 = st.columns(2)

    # --- Top 5 par CA
    fig3, ax3 = plt.subplots(figsize=(6,4))
    ax3.bar(
        top_stores_ca.index.astype(str),
        top_stores_ca.values,
        color=plt.cm.Set2.colors
    )
    ax3.set_title("Top 5 boutiques par chiffre d’affaires")
    ax3.set_xlabel("StoreKey")
    ax3.set_ylabel("CA (USD)")
    col1.pyplot(fig3)

    # --- Top 5 par ventes
    fig4, ax4 = plt.subplots(figsize=(6,4))
    ax4.bar(
        top_stores_sales.index.astype(str),
        top_stores_sales.values,
        color=plt.cm.Pastel1.colors
    )
    ax4.set_title("Top 5 boutiques par nombre de ventes")
    ax4.set_xlabel("StoreKey")
    ax4.set_ylabel("Nombre de ventes")
    col2.pyplot(fig4)

    # ==================================================
    # 4️⃣ LECTURE ANALYTIQUE
    # ==================================================
    st.info(
        " **Lecture analytique** :\n"
        "- Les boutiques sont concentrées dans un nombre limité de pays et de continents.\n"
        "- Un continent domine clairement le réseau physique.\n"
        "- La boutique en ligne est la plus performante individuellement, tandis que le réseau physique reste stratégique par son volume cumulé."
    )
