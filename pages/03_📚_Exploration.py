"""
📚 EXPLORATION DES DONNÉES
Page d'exploration avec tableaux détaillés et filtres
"""

import streamlit as st
import pandas as pd
from data_loader import load_events_only, load_categories_only, preview_data

st.set_page_config(page_title="Exploration", page_icon="📚", layout="wide")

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

st.title("📚 Exploration des Données")
st.markdown("---")

# Onglets principaux
tab1, tab2, tab3 = st.tabs(["📊 Transactions", "🗂️ Catégories", "📈 Statistiques"])

with tab1:
    st.markdown("### 📊 Dataset - Transactions")
    
    # Filtres
    col1, col2 = st.columns(2)
    with col1:
        min_trans = st.number_input("Filtrer par nombre min. de transactions", value=0, min_value=0, max_value=100)
    with col2:
        show_rows = st.slider("Nombre de lignes à afficher", 1, 100, 20)
    
    # Afficher les données
    st.write(f"**Total: {len(events):,} transactions**")
    st.dataframe(events.head(show_rows), use_container_width=True)
    
    # Statistiques
    st.markdown("#### 📊 Statistiques")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Transactions", f"{len(events):,}")
    with col2:
        st.metric("Clients uniques", f"{events['visitorid'].nunique():,}")
    with col3:
        st.metric("Produits uniques", f"{events['itemid'].nunique():,}")
    with col4:
        st.metric("Période", f"{(events['timestamp'].max() - events['timestamp'].min()).days} jours")

with tab2:
    st.markdown("### 🗂️ Dataset - Catégories")
    
    show_cat_rows = st.slider("Nombre de catégories à afficher", 1, 100, 20)
    
    st.write(f"**Total: {len(categories):,} catégories**")
    st.dataframe(categories.head(show_cat_rows), use_container_width=True)
    
    # Statistiques catégories
    st.markdown("#### 📊 Statistiques")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Catégories", f"{len(categories):,}")
    with col2:
        if 'categoryid' in categories.columns:
            st.metric("Catégories uniques", f"{categories['categoryid'].nunique():,}")
    with col3:
        if 'parentid' in categories.columns:
            st.metric("Parents uniques", f"{categories['parentid'].nunique():,}")

with tab3:
    st.markdown("### 📈 Statistiques générales")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Transactions**")
        st.write(events['visitorid'].describe())
    
    with col2:
        st.markdown("**Produits**")
        st.write(f"""
        - Total produits: {events['itemid'].nunique():,}
        - Transactions par produit (moy): {len(events) / events['itemid'].nunique():.1f}
        """)

st.markdown("---")
st.markdown("### 🔍 Recherche personnalisée")

# Recherche simple
search_visitor = st.text_input("Chercher par ID visiteur")
if search_visitor:
    visitor_data = events[events['visitorid'].astype(str) == search_visitor]
    st.write(f"**Trouvé {len(visitor_data)} transactions**")
    st.dataframe(visitor_data, use_container_width=True)
