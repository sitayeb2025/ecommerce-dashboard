"""
📊 ANALYSES DÉTAILLÉES & VISUALISATIONS
Page d'analyses avancées avec graphiques interactifs
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from data_loader import load_events_only, load_categories_only

st.set_page_config(page_title="Analyses", page_icon="📊", layout="wide")

# CSS
custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
body, .main { font-family: 'Inter', sans-serif; }
h1 { color: #1a1a1a; font-weight: 800; }
h2 { color: #667eea; border-bottom: 3px solid #ff7f0e; padding-bottom: 0.8rem; }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# Charger uniquement les données nécessaires
with st.spinner("⏳ Chargement des données..."):
    events = load_events_only()
    categories = load_categories_only()

st.title("📊 Analyses Détaillées & Visualisations")
st.markdown("---")

# Filtres
st.sidebar.markdown("### 📅 Filtres")

# Placeholder pour les données
data_placeholder = st.empty()
data_placeholder.info("⏳ Chargement des données...")

with st.spinner("⏳ Chargement des analyses..."):
    events = load_events_only()
    categories = load_categories_only()
    
    min_date = events['timestamp'].min().date()
    max_date = events['timestamp'].max().date()

date_range = st.sidebar.date_input(
    "Période",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
    label_visibility="collapsed"
)

if len(date_range) == 2:
    events_filtered = events[
        (events['timestamp'].dt.date >= date_range[0]) &
        (events['timestamp'].dt.date <= date_range[1])
    ]
else:
    events_filtered = events

data_placeholder.empty()

# Graphique 1: Transactions par jour - Affichage progressif
st.markdown("### 📈 Tendance des transactions")

chart1_placeholder = st.empty()
chart1_placeholder.info("⏳ Génération du graphique 1/4...")

col1, col2 = st.columns(2)

with col1:
    trans_by_day = events_filtered.groupby(events_filtered['timestamp'].dt.date).size()
    fig_trend = px.area(
        x=trans_by_day.index,
        y=trans_by_day.values,
        title="Évolution temporelle",
        color_discrete_sequence=['#667eea']
    )
    fig_trend.update_layout(height=350, template='plotly_white')
    st.plotly_chart(fig_trend, use_container_width=True)
    chart1_placeholder.empty()

with col2:
    chart2_placeholder = st.empty()
    chart2_placeholder.info("⏳ Génération du graphique 2/4...")
    
    # Cumulative
    cumsum = trans_by_day.cumsum()
    fig_cum = px.line(
        x=cumsum.index,
        y=cumsum.values,
        title="Cumul des transactions",
        color_discrete_sequence=['#764ba2']
    )
    fig_cum.update_layout(height=350, template='plotly_white')
    st.plotly_chart(fig_cum, use_container_width=True)
    chart2_placeholder.empty()

st.markdown("---")

# Graphique 2: Distribution des produits
st.markdown("### 📦 Analyse des produits")
col1, col2 = st.columns(2)

with col1:
    top_products = events_filtered['itemid'].value_counts().head(15)
    fig_products = px.bar(
        x=top_products.values,
        y=top_products.index.astype(str),
        orientation='h',
        title="Top 15 produits",
        color_discrete_sequence=['#ff7f0e']
    )
    fig_products.update_layout(height=400, template='plotly_white')
    st.plotly_chart(fig_products, use_container_width=True)

with col2:
    # Distribution des clients par nombre de transactions
    customer_dist = events_filtered['visitorid'].value_counts()
    fig_cust = px.histogram(
        customer_dist.values,
        nbins=50,
        title="Distribution des clients",
        labels={"value": "Transactions par client", "count": "Nombre de clients"},
        color_discrete_sequence=['#667eea']
    )
    fig_cust.update_layout(height=400, template='plotly_white')
    st.plotly_chart(fig_cust, use_container_width=True)

st.markdown("---")

# Graphique 3: Analyse par catégorie
st.markdown("### 🗂️ Analyse par catégorie")

# Joindre les catégories avec les transactions
events_with_cat = events_filtered.copy()
if 'categoryid' in events_with_cat.columns and 'categoryid' in categories.columns:
    events_with_cat = events_with_cat.merge(
        categories[['categoryid', 'categoryname']],
        on='categoryid',
        how='left'
    )
    
    if 'categoryname' in events_with_cat.columns:
        col1, col2 = st.columns(2)
        
        with col1:
            cat_dist = events_with_cat['categoryname'].value_counts().head(15)
            fig_cat = px.pie(
                values=cat_dist.values,
                names=cat_dist.index,
                title="Distribution par catégorie",
                hole=0.3
            )
            fig_cat.update_layout(height=400)
            st.plotly_chart(fig_cat, use_container_width=True)
        
        with col2:
            fig_cat_bar = px.bar(
                x=cat_dist.values,
                y=cat_dist.index,
                orientation='h',
                title="Top catégories",
                color_discrete_sequence=['#764ba2']
            )
            fig_cat_bar.update_layout(height=400, template='plotly_white')
            st.plotly_chart(fig_cat_bar, use_container_width=True)

st.markdown("---")

# Statistiques détaillées
st.markdown("### 📊 Statistiques détaillées")

stats_col1, stats_col2, stats_col3 = st.columns(3)

with stats_col1:
    st.metric("Transactions moyennes/jour", f"{len(events_filtered) / max((events_filtered['timestamp'].max() - events_filtered['timestamp'].min()).days, 1):.0f}")

with stats_col2:
    st.metric("Produits uniques", f"{events_filtered['itemid'].nunique():,}")

with stats_col3:
    st.metric("Clients uniques", f"{events_filtered['visitorid'].nunique():,}")
