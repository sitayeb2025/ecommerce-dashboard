"""
📚 JEUX DE DONNÉES - EXPLORATION COMPLÈTE
Page dédiée à l'exploration des datasets
"""

import streamlit as st
import pandas as pd
import sys
import plotly.express as px
import plotly.graph_objects as go
from data_loader import load_all_datasets

st.set_page_config(page_title="Jeux de Données", page_icon="📚", layout="wide")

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

# Charger les données (cette page a besoin de tous les datasets)
with st.spinner("⏳ Chargement des jeux de données..."):
    events, categories, item_properties = load_all_datasets()

st.title("📚 Jeux de Données - Exploration Complète")
st.markdown("---")

# Onglets principaux
dataset_tabs = st.tabs([
    "📊 Events (Transactions)",
    "🗂️ Catégories",
    "📦 Propriétés Produits",
    "📈 Comparaison"
])

# TAB 1: Events
with dataset_tabs[0]:
    st.markdown("### 📊 Dataset - Events (Transactions)")
    st.write("Dataset des transactions et événements du site e-commerce.")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📋 Transactions", f"{len(events):,}")
    with col2:
        st.metric("👥 Visiteurs uniques", f"{events['visitorid'].nunique():,}")
    with col3:
        st.metric("📦 Produits uniques", f"{events['itemid'].nunique():,}")
    with col4:
        st.metric("⏰ Période", f"{(events['timestamp'].max() - events['timestamp'].min()).days} jours")
    
    exp_tabs = st.tabs(["👀 Aperçu", "📊 Statistiques", "⚠️ Qualité"])
    
    with exp_tabs[0]:
        st.write("**Premières transactions:**")
        st.dataframe(events.head(20), use_container_width=True)
    
    with exp_tabs[1]:
        st.write(events.describe())
    
    with exp_tabs[2]:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("🔄 Doublons", f"{events.duplicated().sum()}")
        with col2:
            st.metric("⚠️ Manquantes", f"{events.isnull().sum().sum()}")
        with col3:
            missing = events.isnull().sum().sum()
            completeness = (1 - missing/(len(events)*len(events.columns)))*100 if len(events) > 0 else 0
            st.metric("✅ Complétude", f"{completeness:.1f}%")

# TAB 2: Catégories
with dataset_tabs[1]:
    st.markdown("### 🗂️ Dataset - Catégories")
    st.write("Hiérarchie des catégories de produits.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📂 Catégories", f"{len(categories):,}")
    with col2:
        unique_parent = categories['parentid'].nunique() if 'parentid' in categories.columns else 0
        st.metric("🌳 Parents uniques", f"{unique_parent}")
    with col3:
        st.metric("📝 Colonnes", f"{len(categories.columns)}")
    
    exp_tabs = st.tabs(["👀 Aperçu", "🌳 Hiérarchie", "⚠️ Qualité"])
    
    with exp_tabs[0]:
        st.dataframe(categories.head(20), use_container_width=True)
    
    with exp_tabs[1]:
        if 'parentid' in categories.columns:
            parent_counts = categories['parentid'].value_counts().head(15)
            fig = px.bar(
                x=parent_counts.values,
                y=parent_counts.index.astype(str),
                orientation='h',
                title="Top 15 Parents - Nombre de sous-catégories",
                color_discrete_sequence=['#667eea']
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with exp_tabs[2]:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("🔄 Doublons", f"{categories.duplicated().sum()}")
        with col2:
            st.metric("⚠️ Manquantes", f"{categories.isnull().sum().sum()}")
        with col3:
            missing = categories.isnull().sum().sum()
            completeness = (1 - missing/(len(categories)*len(categories.columns)))*100 if len(categories) > 0 else 0
            st.metric("✅ Complétude", f"{completeness:.1f}%")

# TAB 3: Item Properties
with dataset_tabs[2]:
    st.markdown("### 📦 Dataset - Propriétés Produits")
    st.write("⚠️ **Note:** Dataset volumineux (~1GB). Statistiques basées sur les données disponibles.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📊 Propriétés", f"{len(item_properties):,}")
    with col2:
        st.metric("💾 Taille approx", "~1 GB")
    with col3:
        st.metric("📏 Colonnes", len(item_properties.columns))
    
    exp_tabs = st.tabs(["👀 Aperçu", "📋 Structure", "⚠️ Qualité"])
    
    with exp_tabs[0]:
        sample_size = min(50, len(item_properties))
        st.dataframe(item_properties.head(sample_size), use_container_width=True)
    
    with exp_tabs[1]:
        type_info = pd.DataFrame({
            'Colonne': item_properties.columns,
            'Type': item_properties.dtypes.astype(str),
        })
        st.dataframe(type_info, use_container_width=True)
    
    with exp_tabs[2]:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("🔄 Doublons", f"{item_properties.duplicated().sum():,}")
        with col2:
            missing = item_properties.isnull().sum().sum()
            st.metric("⚠️ Manquantes", f"{missing:,}")
        with col3:
            completeness = (1 - missing/(len(item_properties)*len(item_properties.columns)))*100 if len(item_properties) > 0 else 0
            st.metric("✅ Complétude", f"{completeness:.1f}%")

# TAB 4: Comparaison
with dataset_tabs[3]:
    st.markdown("### 📈 Comparaison des Datasets")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📊 Events", f"{len(events):,} lignes")
    with col2:
        st.metric("🗂️ Catégories", f"{len(categories):,} lignes")
    with col3:
        st.metric("📦 Item Props", f"{len(item_properties):,} lignes")
    
    st.markdown("### 📊 Résumé Comparatif")
    
    comparison_data = {
        'Dataset': ['Events', 'Catégories', 'Item Properties'],
        'Lignes': [len(events), len(categories), len(item_properties)],
        'Colonnes': [len(events.columns), len(categories.columns), len(item_properties.columns)],
        'Mémoire (MB)': [
            events.memory_usage(deep=True).sum() / 1024**2,
            categories.memory_usage(deep=True).sum() / 1024**2,
            item_properties.memory_usage(deep=True).sum() / 1024**2
        ],
    }
    
    comparison_df = pd.DataFrame(comparison_data)
    st.dataframe(comparison_df, use_container_width=True)
    
    # Graphique volume
    fig = go.Figure()
    fig.add_trace(go.Bar(
        name='Lignes (milliers)',
        x=comparison_data['Dataset'],
        y=[x/1000 for x in comparison_data['Lignes']],
        marker_color=['#667eea', '#764ba2', '#ff7f0e']
    ))
    fig.update_layout(
        title="Volume de données par dataset",
        yaxis_title="Nombre de lignes (milliers)",
        height=300,
        template='plotly_white'
    )
    st.plotly_chart(fig, use_container_width=True)
