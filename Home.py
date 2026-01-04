"""
📊 E-COMMERCE DASHBOARD - ACCUEIL
Remplaçant Tableau par Streamlit - Version multi-pages
"""

import streamlit as st
import pandas as pd
import numpy as np
from data_loader import load_all_datasets

# Configuration
st.set_page_config(
    page_title="E-Commerce Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé
custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

body, .main {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.main {
    padding: 2.5rem;
}

[data-testid="metric-container"] {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    border: none;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

[data-testid="metric-container"]:hover {
    transform: translateY(-8px);
    box-shadow: 0 12px 30px rgba(102, 126, 234, 0.3);
}

h1 {
    color: #1a1a1a;
    font-weight: 800;
    letter-spacing: -1px;
}

h2 {
    color: #667eea;
    font-weight: 700;
    border-bottom: 3px solid #ff7f0e;
    padding-bottom: 0.8rem;
    margin-top: 2rem;
}

.section-divider {
    height: 2px;
    background: linear-gradient(90deg, transparent, #667eea, transparent);
    margin: 3rem 0;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f8f9fa 0%, #ffffff 100%);
}
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# Afficher le titre immédiatement
st.markdown("""
<div style="text-align: center; margin-bottom: 3rem;">
    <h1>📊 E-Commerce Dashboard</h1>
    <p style="font-size: 1.2rem; color: #666; margin-top: 0.5rem;">
        Analyse complète des performances - Design moderne & interactif
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# Charger et afficher progressivement les données
import time

# Placeholder pour les statistiques
stats_placeholder = st.empty()

# Afficher les stats Events rapidement
stats_placeholder.info("⏳ Chargement des statistiques...")

# Charger Events
events = load_events_only()

# Afficher les stats Events
with stats_placeholder.container():
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📋 Transactions", f"{len(events):,}")
    with col2:
        st.metric("👥 Clients uniques", f"{events['visitorid'].nunique():,}")
    with col3:
        st.metric("📦 Produits", f"{events['itemid'].nunique():,}")
    with col4:
        st.markdown("⏳ Catégories (chargement...)")

time.sleep(0.2)

# Charger les catégories
categories = load_categories_only()

# Mettre à jour avec les catégories
with stats_placeholder.container():
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📋 Transactions", f"{len(events):,}")
    with col2:
        st.metric("👥 Clients uniques", f"{events['visitorid'].nunique():,}")
    with col3:
        st.metric("📦 Produits", f"{events['itemid'].nunique():,}")
    with col4:
        st.metric("🗂️ Catégories", f"{len(categories):,}")

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# Afficher les statistiques principales
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📋 Transactions", f"{len(events):,}")
with col2:
    st.metric("👥 Clients uniques", f"{events['visitorid'].nunique():,}")
with col3:
    st.metric("📦 Produits", f"{events['itemid'].nunique():,}")
with col4:
    st.metric("🗂️ Catégories", f"{len(categories):,}")

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# Présentation des sections
st.markdown("## 🧭 Sections disponibles")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 📈 **KPIs - Indicateurs Clés**
    Visualisez les métriques de performance principales du site.
    - Transactions par jour
    - Revenus et conversions
    - Tendances temporelles
    """)

with col2:
    st.markdown("""
    ### 📊 **Analyses Détaillées**
    Explorez les données en profondeur.
    - Graphiques interactifs
    - Distribution des ventes
    - Analyse par catégorie
    """)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 📚 **Exploration des Données**
    Parcourez les transactions et catégories.
    - Tableaux détaillés
    - Filtrage avancé
    - Statistiques par produit
    """)

with col2:
    st.markdown("""
    ### 🧪 **Tests A/B**
    Résultats des tests d'optimisation.
    - Design de page
    - Stratégies de tarification
    - Position du bouton d'achat
    """)

st.markdown("""
### 📚 **Jeux de Données**
Exploration complète des datasets.
- Distributions de données
- Analyses de qualité
- Corrélations
""")

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# Utilise le menu de navigation dans la sidebar pour accéder aux autres pages
st.markdown("""
## 🚀 Commencez

Utilisez le **menu de navigation** dans la barre latérale pour accéder aux différentes sections du dashboard.
Chaque page contient des analyses détaillées et des visualisations interactives.
""")

# Footer
st.markdown("""
---
**Dashboard E-Commerce** | Powered by Streamlit | Version 2.0 - Multi-pages
""")
