# clients.py
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

def show(df):
    st.header("Analyse des clients")

    # ======================
    # 1️⃣ INDICATEURS CLÉS
    # ======================
    total_clients = df["CustomerKey"].nunique()

    clients_country = (
        df.groupby("Country_x")["CustomerKey"]
        .nunique()
        .sort_values(ascending=False)
    )
    top_country = clients_country.index[0]

    # 🔥 TOP CLIENT PAR CHIFFRE D'AFFAIRES
    client_top = (
        df.groupby("Name")["CA"]
        .sum()
        .sort_values(ascending=False)
        .head(1)
    )

    top_client_name = client_top.index[0]
    top_client_ca = client_top.values[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Nombre total de clients", total_clients)
    col2.metric("Pays avec le plus de clients", top_country)
    col3.metric(
        "Client le plus rentable",
        top_client_name,
        f"{top_client_ca:,.0f} USD"
    )

    st.divider()

    # ======================
    # 2️⃣ CLIENTS PAR PAYS & PAR VILLE (CÔTE À CÔTE)
    # ======================
    st.subheader("Répartition géographique des clients")

    clients_city = (
        df.groupby("City")["CustomerKey"]
        .nunique()
        .sort_values(ascending=False)
        .head(10)  # top 10 villes pour lisibilité
    )

    col1, col2 = st.columns(2)

    # --- Clients par pays ---
    fig1, ax1 = plt.subplots(figsize=(7,4))
    ax1.bar(
        clients_country.index,
        clients_country.values,
        color=plt.cm.Set2.colors[:len(clients_country)]
    )
    ax1.set_title("Clients par pays")
    ax1.set_xlabel("Pays")
    ax1.set_ylabel("Nombre de clients")
    ax1.tick_params(axis="x", rotation=30)
    col1.pyplot(fig1)

    # --- Clients par ville ---
    fig2, ax2 = plt.subplots(figsize=(7,4))
    ax2.bar(
        clients_city.index,
        clients_city.values,
        color=plt.cm.Pastel1.colors
    )
    ax2.set_title("Clients par ville (Top 10)")
    ax2.set_xlabel("Ville")
    ax2.set_ylabel("Nombre de clients")
    ax2.tick_params(axis="x", rotation=45)
    col2.pyplot(fig2)

    st.divider()

    # ======================
    # 3️⃣ RÉPARTITION PAR GENRE
    # ======================
    if "Gender" in df.columns:
        clients_gender = df.groupby("Gender").agg(
            Nombre_de_clients=("CustomerKey", "nunique"),
            CA_total=("CA", "sum")
        )

        col1, col2 = st.columns(2)

        col1.subheader("Nombre de clients par genre")
        fig3, ax3 = plt.subplots()
        ax3.bar(
            clients_gender.index,
            clients_gender["Nombre_de_clients"],
            color=plt.cm.Accent.colors
        )
        col1.pyplot(fig3)

        col2.subheader("Chiffre d’affaires par genre")
        fig4, ax4 = plt.subplots()
        ax4.pie(
            clients_gender["CA_total"],
            labels=clients_gender.index,
            autopct="%1.1f%%",
            colors=plt.cm.Pastel2.colors
        )
        col2.pyplot(fig4)

    else:
        st.info("Colonne 'Gender' non disponible dans le dataset.")

    # ======================
    # 4️⃣ LECTURE ANALYTIQUE
    # ======================
    st.info(
        "🔎 **Analyse** :\n"
        "- La clientèle est concentrée dans un nombre limité de pays et de grandes villes.\n"
        "- Certaines villes ressortent comme des pôles commerciaux majeurs.\n"
        "- La présence de clients à forte valeur, comme "
        f"**{top_client_name}**, représente un levier stratégique de fidélisation."
    )
