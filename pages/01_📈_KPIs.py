"""
📈 KPIs - INDICATEURS CLÉS DE PERFORMANCE
Page dédiée aux métriques principales
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
from data_loader import load_events_only

st.set_page_config(page_title="KPIs", page_icon="📈", layout="wide")

# CSS
custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
body, .main { font-family: 'Inter', sans-serif; }

[data-testid="metric-container"] {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    transition: all 0.3s;
}

[data-testid="metric-container"]:hover {
    transform: translateY(-8px);
    box-shadow: 0 12px 30px rgba(102, 126, 234, 0.3);
}

h1 { color: #1a1a1a; font-weight: 800; }
h2 { color: #667eea; border-bottom: 3px solid #ff7f0e; padding-bottom: 0.8rem; }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# Afficher le titre immédiatement
st.title("📈 KPIs - Indicateurs Clés de Performance")
st.markdown("---")

# Filtres dans le sidebar
st.sidebar.markdown("### 📅 Filtres")

# Placeholder pour les statistiques
kpis_placeholder = st.empty()

# Afficher le spinner
with st.spinner("⏳ Chargement des données..."):
    # Charger les données
    events = load_events_only()
    
    min_date = events['timestamp'].min().date()
    max_date = events['timestamp'].max().date()

date_range = st.sidebar.date_input(
    "Période",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
    label_visibility="collapsed"
)

# Appliquer les filtres
if len(date_range) == 2:
    events_filtered = events[
        (events['timestamp'].dt.date >= date_range[0]) &
        (events['timestamp'].dt.date <= date_range[1])
    ]
else:
    events_filtered = events

# Afficher les KPIs progressivement
import time

# KPIs principaux - Affichage rapide
with kpis_placeholder.container():
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_tx = len(events_filtered)
        st.metric("📋 Transactions", f"{total_tx:,}")
    
    with col2:
        unique_customers = events_filtered['visitorid'].nunique()
        st.metric("👥 Clients uniques", f"{unique_customers:,}")
    
    with col3:
        unique_products = events_filtered['itemid'].nunique()
        st.metric("📦 Produits uniques", f"{unique_products:,}")
    
    with col4:
        days = (events_filtered['timestamp'].max() - events_filtered['timestamp'].min()).days
        st.metric("⏰ Période (jours)", f"{days}")

st.markdown("---")

# KPIs supplémentaires
st.markdown("### 📊 Métriques avancées")
col1, col2, col3 = st.columns(3)

with col1:
    trans_by_customer = len(events_filtered) / unique_customers if unique_customers > 0 else 0
    st.metric("📊 Tx/Client", f"{trans_by_customer:.1f}")

with col2:
    products_by_customer = unique_products / unique_customers if unique_customers > 0 else 0
    st.metric("📦/Client", f"{products_by_customer:.1f}")

with col3:
    trans_per_day = len(events_filtered) / max(days, 1)
    st.metric("Tx/Jour", f"{trans_per_day:.0f}")

st.markdown("---")
st.markdown("### 📊 Évolution temporelle")

# Graphique transactions par jour avec placeholder
chart_placeholder = st.empty()
chart_placeholder.info("⏳ Génération du graphique...")

# Générer le graphique
transactions_by_day = events_filtered.groupby(events_filtered['timestamp'].dt.date).size()
fig_trend = px.area(
    x=transactions_by_day.index,
    y=transactions_by_day.values,
    title="Transactions par jour",
    labels={"x": "Date", "y": "Nombre de transactions"},
    color_discrete_sequence=['#667eea']
)
fig_trend.update_layout(height=400, template='plotly_white')
chart_placeholder.plotly_chart(fig_trend, use_container_width=True)

# Statistiques par heure (si les données le permettent)
st.markdown("### ⏰ Distribution horaire")
events_filtered_copy = events_filtered.copy()
events_filtered_copy['hour'] = events_filtered_copy['timestamp'].dt.hour

hourly_dist = events_filtered_copy.groupby('hour').size()
fig_hourly = px.bar(
    x=hourly_dist.index,
    y=hourly_dist.values,
    title="Transactions par heure",
    labels={"x": "Heure du jour", "y": "Nombre de transactions"},
    color_discrete_sequence=['#ff7f0e']
)
fig_hourly.update_layout(height=300, template='plotly_white')
st.plotly_chart(fig_hourly, use_container_width=True)
