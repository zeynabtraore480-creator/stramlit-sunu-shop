import streamlit as st
import matplotlib.pyplot as plt

def show(df):
    st.header("Conclusion / Stratégie marketing")
    
    st.subheader("Focus sur les ventes en ligne")
    ca_online = df[df["Type de Vente"]=="En Ligne"].groupby("Year")["CA"].sum()
    ca_store = df[df["Type de Vente"]=="En Magasin"].groupby("Year")["CA"].sum()
    fig, ax = plt.subplots()
    ax.plot(ca_online.index, ca_online.values, marker='o', label="En ligne")
    ax.plot(ca_store.index, ca_store.values, marker='o', label="Magasin")
    ax.set_title("CA en ligne vs en magasin par année")
    ax.set_ylabel("CA (USD)")
    ax.legend()
    st.pyplot(fig)
    
    st.subheader("Stratégie marketing recommandée")
    st.image("Asset/Marketing.jpg", width=500)
