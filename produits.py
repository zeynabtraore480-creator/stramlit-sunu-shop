# produits.py
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def show(df):
    st.header("Analyse des produits")

    # ----------------------
    # INDICATEURS CLÉS
    # ----------------------
    col1, col2, col3 = st.columns(3)
    col1.metric("Nombre total de produits", df["Product Name"].nunique())
    
    top_product = df.groupby("Product Name")["Quantity"].sum().idxmax()
    col2.metric("Produit le plus vendu", top_product)
    
    best_category = df.groupby("Category")["CA"].sum().idxmax()
    col3.metric("Catégorie la plus rentable", best_category)

    st.divider()

    # ----------------------
    # CA ET PROFIT PAR CATÉGORIE
    # ----------------------
    ca_category = df.groupby("Category")["CA"].sum()
    profit_category = df.groupby("Category")["Profit"].sum()

    col1, col2 = st.columns(2)
    col1.subheader("Chiffre d’affaires par catégorie")
    fig1, ax1 = plt.subplots()
    ax1.bar(ca_category.index, ca_category.values, color=plt.cm.Set3.colors)
    ax1.set_xlabel("Catégorie")
    ax1.set_ylabel("CA (USD)")
    plt.xticks(rotation=30)
    col1.pyplot(fig1)

    col2.subheader("Profit par catégorie")
    fig2, ax2 = plt.subplots()
    ax2.pie(profit_category.values, labels=profit_category.index, autopct="%1.1f%%", colors=plt.cm.Paired.colors)
    ax2.set_title("Répartition du profit par catégorie")
    col2.pyplot(fig2)

    st.divider()

    # ----------------------
    # TOP 10 PRODUITS
    # ----------------------
    top_products_qty = df.groupby("Product Name")["Quantity"].sum().sort_values(ascending=False).head(10)
    top_products_ca = df.groupby("Product Name")["CA"].sum().sort_values(ascending=False).head(10)

    col1, col2 = st.columns(2)
    col1.subheader("Top 10 produits (quantité)")
    fig3, ax3 = plt.subplots()
    ax3.barh(top_products_qty.index[::-1], top_products_qty.values[::-1], color=plt.cm.Pastel1.colors)
    ax3.set_xlabel("Quantité vendue")
    col1.pyplot(fig3)

    col2.subheader("Top 10 produits (CA)")
    fig4, ax4 = plt.subplots()
    ax4.barh(top_products_ca.index[::-1], top_products_ca.values[::-1], color=plt.cm.Pastel2.colors)
    ax4.set_xlabel("CA (USD)")
    col2.pyplot(fig4)
