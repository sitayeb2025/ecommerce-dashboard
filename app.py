"""
📊 E-COMMERCE DASHBOARD - MODERN DESIGN 2.0
Remplaçant Tableau par Streamlit - Version ultra-moderne
"""

import sys
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
from data_loader import load_data, display_data_info, preview_data

# ============================================================================
# 1️⃣ CONFIGURATION DE LA PAGE & THÈME MODERNE
# ============================================================================

st.set_page_config(
    page_title="E-Commerce Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={'About': "📊 Dashboard E-Commerce | Modern Design v2.0"}
)

# CSS personnalisé pour un design ultra-moderne
custom_css = """
<style>
/* Import de polices modernes */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* Fond et typographie */
body, .main {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Main content */
.main {
    padding: 2.5rem;
}

/* Metric cards */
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

/* Titres h1 */
h1 {
    color: #1a1a1a;
    font-weight: 800;
    letter-spacing: -1px;
}

/* Titres h2 */
h2 {
    color: #667eea;
    font-weight: 700;
    border-bottom: 3px solid #ff7f0e;
    padding-bottom: 0.8rem;
    margin-top: 2rem;
}

/* Titres h3 */
h3 {
    color: #333333;
    font-weight: 600;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f8f9fa 0%, #ffffff 100%);
}

/* Card styling */
.card {
    background: white;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
    border-left: 4px solid #667eea;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.card:hover {
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
    border-left-color: #ff7f0e;
    transform: translateY(-2px);
}

/* Buttons */
button {
    border-radius: 8px;
    font-weight: 600;
    transition: all 0.3s ease;
}

button:hover {
    transform: scale(1.05);
}

/* Separators */
hr {
    border: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #667eea, transparent);
    margin: 2rem 0;
}

/* Section divider */
.section-divider {
    height: 3px;
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    border-radius: 2px;
    margin: 2rem 0;
}

/* Badge styling */
.badge {
    display: inline-block;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 0.5rem 1rem;
    border-radius: 20px;
    font-weight: 600;
    font-size: 0.85rem;
    margin-right: 0.5rem;
}

/* Tab styling */
[data-testid="stTabs"] {
    background: white;
    border-radius: 10px;
    padding: 1rem;
}

[data-testid="stTabs"] > div > div > button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border-radius: 8px;
    font-weight: 600;
}

/* Expander styling */
.streamlit-expanderHeader {
    background: linear-gradient(90deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
    border-radius: 8px;
    font-weight: 600;
}
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# ============================================================================
# 2️⃣ CHARGEMENT DES DONNÉES
# ============================================================================

@st.cache_data
def load_all_data():
    """Charger les données en cache"""
    events = load_data('data/cleaning/events_donnees_nettoyees.csv', sep=';')
    categories = load_data('data/cleaning/category_tree_donnees_nettoyees.csv', sep=';')
    return events, categories

events, categories = load_all_data()

if events is None:
    st.warning("⚠️ Données non disponibles. Vérifiez les fichiers CSV.")
    st.stop()

# ============================================================================
# 3️⃣ HEADER PRINCIPAL - DESIGN MODERNE
# ============================================================================

st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 3rem; border-radius: 15px; margin-bottom: 2rem;
                box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);">
        <h1 style="color: white; margin: 0; text-align: center; font-size: 2.8rem; letter-spacing: -1px;">
            📊 E-COMMERCE DASHBOARD
        </h1>
        <p style="color: rgba(255,255,255,0.95); text-align: center; margin: 1rem 0 0 0; font-size: 1.15rem; font-weight: 500;">
            🚀 Dashboard Moderne - Remplaçant Tableau par Streamlit
        </p>
    </div>
""", unsafe_allow_html=True)

# Description avec cartes enrichies - Données réelles
col1, col2, col3, col4 = st.columns(4)

# Calculer les données en avance
total_sales = len(events)
unique_customers = events['visitorid'].nunique()
total_products = events['itemid'].nunique()
avg_transaction = len(events) / max((events['timestamp'].max() - events['timestamp'].min()).days, 1)

with col1:
    st.markdown(f"""
        <div class="card" style="background: linear-gradient(135deg, rgba(102,126,234,0.1) 0%, rgba(102,126,234,0.05) 100%);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h4 style="color: #667eea; margin-top: 0; margin-bottom: 0.5rem;">📈 Tendances</h4>
                    <p style="font-size: 0.9rem; color: #666; margin: 0;">Ventes en temps réel</p>
                </div>
                <div style="font-size: 2.5rem; opacity: 0.3;">📊</div>
            </div>
            <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid rgba(102,126,234,0.2);">
                <p style="margin: 0.3rem 0; font-size: 0.85rem; color: #999;">Total des achats:</p>
                <p style="margin: 0; font-size: 1.8rem; color: #667eea; font-weight: 700;">{total_sales:,}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="card" style="background: linear-gradient(135deg, rgba(118,75,162,0.1) 0%, rgba(118,75,162,0.05) 100%);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h4 style="color: #764ba2; margin-top: 0; margin-bottom: 0.5rem;">👥 Clients</h4>
                    <p style="font-size: 0.9rem; color: #666; margin: 0;">Comportement et engagement</p>
                </div>
                <div style="font-size: 2.5rem; opacity: 0.3;">👤</div>
            </div>
            <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid rgba(118,75,162,0.2);">
                <p style="margin: 0.3rem 0; font-size: 0.85rem; color: #999;">Clients uniques:</p>
                <p style="margin: 0; font-size: 1.8rem; color: #764ba2; font-weight: 700;">{unique_customers:,}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="card" style="background: linear-gradient(135deg, rgba(255,127,14,0.1) 0%, rgba(255,127,14,0.05) 100%);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h4 style="color: #ff7f0e; margin-top: 0; margin-bottom: 0.5rem;">📦 Produits</h4>
                    <p style="font-size: 0.9rem; color: #666; margin: 0;">Performance du catalogue</p>
                </div>
                <div style="font-size: 2.5rem; opacity: 0.3;">📦</div>
            </div>
            <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid rgba(255,127,14,0.2);">
                <p style="margin: 0.3rem 0; font-size: 0.85rem; color: #999;">Produits vendus:</p>
                <p style="margin: 0; font-size: 1.8rem; color: #ff7f0e; font-weight: 700;">{total_products:,}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="card" style="background: linear-gradient(135deg, rgba(102,126,234,0.1) 0%, rgba(118,75,162,0.1) 100%);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h4 style="color: #667eea; margin-top: 0; margin-bottom: 0.5rem;">🏆 Analyse</h4>
                    <p style="font-size: 0.9rem; color: #666; margin: 0;">Insights et KPIs clés</p>
                </div>
                <div style="font-size: 2.5rem; opacity: 0.3;">📈</div>
            </div>
            <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid rgba(102,126,234,0.2);">
                <p style="margin: 0.3rem 0; font-size: 0.85rem; color: #999;">Achats/Jour:</p>
                <p style="margin: 0; font-size: 1.8rem; color: #667eea; font-weight: 700;">{avg_transaction:.1f}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# ============================================================================
# 4️⃣ SECTION FILTRES (SIDEBAR) - DESIGN MODERNE
# ============================================================================

st.sidebar.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;
                box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);">
        <h2 style="color: white; margin: 0; font-size: 1.5rem;">🔍 FILTRES</h2>
    </div>
""", unsafe_allow_html=True)

# Navigation dans le sidebar
st.sidebar.markdown("### 🧭 Navigation")
nav_sections = {
    "📈 KPIs": "#kpis",
    "📊 Analyses Détaillées": "#analyses",
    "📚 Exploration des Données": "#exploration",
    "🧪 Tests A/B": "#tests-ab",
    "📚 Jeux de Données": "#jeux-donnees"
}

for label, anchor in nav_sections.items():
    st.sidebar.markdown(f"[{label}]({anchor})", unsafe_allow_html=True)

st.sidebar.markdown("---")

# Filtre : Période
st.sidebar.markdown("### 📅 Période")
min_date = events['timestamp'].min().date()
max_date = events['timestamp'].max().date()

date_range = st.sidebar.date_input(
    "Sélectionner une période",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
    label_visibility="collapsed"
)

# Appliquer le filtre date
if len(date_range) == 2:
    events_filtered = events[
        (events['timestamp'].dt.date >= date_range[0]) &
        (events['timestamp'].dt.date <= date_range[1])
    ]
else:
    events_filtered = events

st.sidebar.markdown("---")

# Filtre : Nombre minimum de transactions
st.sidebar.markdown("### 📊 Seuils")
min_transactions = st.sidebar.slider(
    "Transactions minimum",
    min_value=1,
    max_value=100,
    value=10,
    label_visibility="collapsed"
)

# Aperçu des données filtrées
st.sidebar.markdown("---")
st.sidebar.markdown("### 📈 Aperçu")
with st.sidebar.expander("📊 Voir les statistiques"):
    st.markdown(f"""
        **Transactions:** `{len(events_filtered):,}`  
        **Clients:** `{events_filtered['visitorid'].nunique():,}`  
        **Produits:** `{events_filtered['itemid'].nunique():,}`  
        **Période:** `{date_range[0]}` → `{date_range[1]}`
    """)

# ============================================================================
# 5️⃣ SECTION KPI (KEY PERFORMANCE INDICATORS) - MODERN DESIGN
# ============================================================================

st.markdown('<div id="kpis"></div>', unsafe_allow_html=True)
st.markdown("""
    <h2 style="color: #667eea; border-bottom: 3px solid #ff7f0e; padding-bottom: 0.8rem;">
        📈 KPIs - Indicateurs Clés de Performance
    </h2>
""", unsafe_allow_html=True)

# Créer 4 colonnes pour afficher les KPIs
col1, col2, col3, col4 = st.columns(4)

# KPI 1: Nombre total de transactions
with col1:
    total_transactions = len(events_filtered)
    st.metric(
        label="📊 Transactions",
        value=f"{total_transactions:,}",
        delta=f"{len(events_filtered) - len(events):,}" if len(events_filtered) != len(events) else None
    )

# KPI 2: Nombre de clients uniques
with col2:
    unique_visitors = events_filtered['visitorid'].nunique()
    st.metric(
        label="👥 Clients Uniques",
        value=f"{unique_visitors:,}",
        delta=f"{(unique_visitors / events['visitorid'].nunique() * 100):.1f}%"
    )

# KPI 3: Nombre de produits uniques
with col3:
    unique_products = events_filtered['itemid'].nunique()
    st.metric(
        label="📦 Produits",
        value=f"{unique_products:,}",
        delta=f"{(unique_products / events['itemid'].nunique() * 100):.1f}%"
    )

# KPI 4: Transactions par jour (moyenne)
with col4:
    days_in_period = max((events_filtered['timestamp'].max() - events_filtered['timestamp'].min()).days + 1, 1)
    avg_per_day = total_transactions / days_in_period
    st.metric(
        label="⏱️ Trans./Jour",
        value=f"{avg_per_day:.1f}",
        delta=f"Moyenne sur {days_in_period} jours"
    )

# ============================================================================
# 6️⃣ SECTION GRAPHIQUES INTERACTIFS AVEC PLOTLY
# ============================================================================

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
st.markdown('<div id="analyses"></div>', unsafe_allow_html=True)
st.markdown("""
    <h2 style="color: #667eea; border-bottom: 3px solid #ff7f0e; padding-bottom: 0.8rem;">
        📊 Analyses Détaillées & Visualisations
    </h2>
""", unsafe_allow_html=True)

# Créer 2 colonnes pour les graphiques principaux
col_left, col_right = st.columns(2)

# GRAPHIQUE 1 : Transactions par jour (Plotly - Moderne)
with col_left:
    st.markdown("### 📈 Transactions par Jour")
    
    # Préparer les données
    daily_transactions = events_filtered.groupby(events_filtered['timestamp'].dt.date).size().reset_index()
    daily_transactions.columns = ['Date', 'Transactions']
    
    # Créer le graphique Plotly
    fig_daily = px.area(
        daily_transactions, 
        x='Date', 
        y='Transactions',
        labels={'Transactions': 'Nombre de transactions', 'Date': 'Date'},
        template="plotly_white"
    )
    
    fig_daily.update_traces(
        fillcolor='rgba(102, 126, 234, 0.3)',
        line=dict(color='#667eea', width=3),
        hovertemplate='<b>%{x}</b><br>Transactions: %{y:,}<extra></extra>'
    )
    
    fig_daily.update_layout(
        height=400,
        hovermode='x unified',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='white',
        font=dict(family="Inter", size=12, color="#333"),
        showlegend=False,
        margin=dict(l=0, r=0, t=0, b=0)
    )
    
    st.plotly_chart(fig_daily, use_container_width=True, config={'displayModeBar': False})

# GRAPHIQUE 2 : Top Produits (Plotly - Horizontal Bars)
with col_right:
    st.markdown("### 🏆 Top 10 Produits")
    
    # Préparer les données
    top_products = events_filtered['itemid'].value_counts().head(10).reset_index()
    top_products.columns = ['ProductID', 'Ventes']
    top_products = top_products.sort_values('Ventes')
    
    # Créer le graphique Plotly
    fig_top = px.bar(
        top_products,
        x='Ventes',
        y='ProductID',
        orientation='h',
        template="plotly_white",
        color='Ventes',
        color_continuous_scale=['#667eea', '#764ba2', '#ff7f0e']
    )
    
    fig_top.update_traces(
        hovertemplate='<b>Produit #%{y}</b><br>Ventes: %{x:,}<extra></extra>'
    )
    
    fig_top.update_layout(
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='white',
        font=dict(family="Inter", size=12, color="#333"),
        showlegend=False,
        xaxis_title="Nombre de ventes",
        yaxis_title="",
        margin=dict(l=0, r=0, t=0, b=0)
    )
    
    st.plotly_chart(fig_top, use_container_width=True, config={'displayModeBar': False})

# Graphiques supplémentaires en ligne
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 👥 Distribution des Achats par Client")
    
    client_purchases = events_filtered.groupby('visitorid').size()
    purchase_dist = client_purchases.value_counts().sort_index()
    
    fig_dist = px.bar(
        x=purchase_dist.index,
        y=purchase_dist.values,
        labels={'x': 'Nombre d\'achats', 'y': 'Nombre de clients'},
        template="plotly_white",
        color=purchase_dist.values,
        color_continuous_scale=['#667eea', '#764ba2']
    )
    
    fig_dist.update_traces(
        hovertemplate='Achats: %{x}<br>Clients: %{y:,}<extra></extra>'
    )
    
    fig_dist.update_layout(
        height=350,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='white',
        font=dict(family="Inter", size=12, color="#333"),
        showlegend=False,
        xaxis_title="Nombre d'achats par client",
        yaxis_title="Nombre de clients",
        margin=dict(l=0, r=0, t=0, b=0)
    )
    
    st.plotly_chart(fig_dist, use_container_width=True, config={'displayModeBar': False})

with col2:
    st.markdown("### 📊 Statistiques Clients")
    
    total_customers = events_filtered['visitorid'].nunique()
    repeat_customers = events_filtered.groupby('visitorid').size()
    avg_purchases = repeat_customers.mean()
    max_purchases = repeat_customers.max()
    
    # Créer des cartes de statistiques
    stat_col1, stat_col2, stat_col3 = st.columns(3)
    
    with stat_col1:
        st.markdown(f"""
            <div class="card" style="text-align: center;">
                <h4 style="color: #667eea; margin: 0; font-size: 1.5rem;">👥</h4>
                <p style="font-size: 2rem; color: #667eea; margin: 0.5rem 0; font-weight: 700;">{total_customers:,}</p>
                <p style="color: #666; margin: 0; font-size: 0.85rem; font-weight: 500;">Clients uniques</p>
            </div>
        """, unsafe_allow_html=True)
    
    with stat_col2:
        st.markdown(f"""
            <div class="card" style="text-align: center;">
                <h4 style="color: #764ba2; margin: 0; font-size: 1.5rem;">📈</h4>
                <p style="font-size: 2rem; color: #764ba2; margin: 0.5rem 0; font-weight: 700;">{avg_purchases:.1f}</p>
                <p style="color: #666; margin: 0; font-size: 0.85rem; font-weight: 500;">Achats moyens</p>
            </div>
        """, unsafe_allow_html=True)
    
    with stat_col3:
        st.markdown(f"""
            <div class="card" style="text-align: center;">
                <h4 style="color: #ff7f0e; margin: 0; font-size: 1.5rem;">⭐</h4>
                <p style="font-size: 2rem; color: #ff7f0e; margin: 0.5rem 0; font-weight: 700;">{max_purchases:,}</p>
                <p style="color: #666; margin: 0; font-size: 0.85rem; font-weight: 500;">Max achats</p>
            </div>
        """, unsafe_allow_html=True)

# ============================================================================
# 7️⃣ EXPLORATION DES DONNÉES
# ============================================================================

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
st.markdown('<div id="exploration"></div>', unsafe_allow_html=True)
st.markdown("""
    <h2 style="color: #667eea; border-bottom: 3px solid #ff7f0e; padding-bottom: 0.8rem;">
        🔍 Exploration des Données
    </h2>
""", unsafe_allow_html=True)

# Créer 2 tabs pour explorer les données
tab1, tab2 = st.tabs(["📊 Transactions", "🗂️ Catégories"])

with tab1:
    st.markdown("### 📊 Dataset - Transactions (Events)")
    display_data_info(events, "📊 Statistiques des transactions")
    preview_data(events, rows=10, title="👀 Aperçu des transactions")

with tab2:
    st.markdown("### 🗂️ Dataset - Catégories (Category Tree)")
    display_data_info(categories, "🗂️ Statistiques des catégories")
    preview_data(categories, rows=10, title="👀 Aperçu des catégories")

# ============================================================================
# 8️⃣ SECTION DONNÉES BRUTES (Optionnel)
# ============================================================================

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
st.markdown("""
    <h2 style="color: #667eea; border-bottom: 3px solid #ff7f0e; padding-bottom: 0.8rem;">
        📋 Données Brutes
    </h2>
""", unsafe_allow_html=True)

# Checkbox pour afficher/masquer les données brutes
if st.checkbox("📊 Afficher les données brutes des transactions"):
    st.markdown("### Aperçu des transactions (20 premières lignes)")
    st.dataframe(
        events_filtered.head(20),
        use_container_width=True,
        height=400
    )
    
    st.caption(f"📍 Affichage de 20 lignes sur {len(events_filtered):,} transactions au total")

# ============================================================================
# 9️⃣ FOOTER - DESIGN MODERNE
# ============================================================================

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
st.markdown("""
    <div style="text-align: center; padding: 2rem 1rem; background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); 
                border-radius: 10px; margin-top: 2rem;">
        <p style="color: #667eea; font-weight: 600; margin: 0.5rem 0;">
            📊 Dashboard E-Commerce | Version 2.0 - Modern Design
        </p>
        <small style="color: #999; display: block; margin-top: 0.5rem;">
            ✨ Créé avec Streamlit | Données nettoyées et validées | Mis à jour: {}<br>
            💡 Pour plus d'informations, consultez la documentation du projet
        </small>
    </div>
""".format(datetime.now().strftime("%d/%m/%Y %H:%M:%S")), unsafe_allow_html=True)
# ============================================================================
# 9️⃣ SECTION A/B TESTING
# ============================================================================

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
st.markdown('<div id="tests-ab"></div>', unsafe_allow_html=True)
st.markdown("""
    <h2 style="color: #667eea; border-bottom: 3px solid #ff7f0e; padding-bottom: 0.8rem;">
        🧪 Tests A/B - Optimisation du Site
    </h2>
""", unsafe_allow_html=True)

# Charger les résultats A/B si disponibles
import os
import json

ab_results_path = 'results/ab_test_results.json'

if os.path.exists(ab_results_path):
    with open(ab_results_path, 'r', encoding='utf-8') as f:
        ab_results = json.load(f)
    
    # Créer des onglets pour chaque test
    ab_tabs = st.tabs([f"🧪 {result['name']}" for key, result in ab_results.items()])
    
    for tab, (key, result) in zip(ab_tabs, ab_results.items()):
        with tab:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"**Description:** {result['description']}")
                st.markdown(f"**Hypothèse:** {result['hypothesis']}")
            
            with col2:
                if result.get('significant', False):
                    st.success(f"✅ Significatif (p={result.get('p_value', 0):.4f})")
                else:
                    st.warning(f"⚠️ Non significatif")
            
            # Comparaison des variantes
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.subheader("Variante A (Contrôle)")
                st.write(result.get('variant_a', 'N/A'))
                st.caption(f"{result.get('sample_size_a', 'N/A'):,} visiteurs")
            
            with col2:
                st.subheader("Amélioration")
                improvement = result.get('improvement', 0)
                color = "green" if improvement > 0 else "red"
                st.markdown(f"<h2 style='color: {color};'>{improvement:+.1f}%</h2>", unsafe_allow_html=True)
            
            with col3:
                st.subheader("Variante B (Test)")
                st.write(result.get('variant_b', 'N/A'))
                st.caption(f"{result.get('sample_size_b', 'N/A'):,} visiteurs")
            
            # Détails des résultats
            st.divider()
            st.subheader("📊 Résultats Détaillés")
            
            result_cols = st.columns(3)
            
            for idx, (k, v) in enumerate(result.items()):
                if k not in ['scenario', 'name', 'description', 'hypothesis', 'variant_a', 
                           'variant_b', 'metric', 'duration_days', 'sample_size_a', 
                           'sample_size_b', 'significant', 'improvement', 'p_value']:
                    col = result_cols[idx % 3]
                    with col:
                        if isinstance(v, float):
                            st.metric(k.replace('_', ' ').title(), f"{v:.2f}")
                        else:
                            st.metric(k.replace('_', ' ').title(), v)
            
            # Recommandation
            st.divider()
            if result.get('significant', False):
                improvement = result.get('improvement', 0)
                if improvement > 0:
                    st.success(f"🎯 **RECOMMANDATION: IMPLÉMENTER LA VARIANTE B**\n\nLa variante B montre une amélioration statistiquement significative de {improvement:.1f}%.")
                else:
                    st.error(f"🎯 **RECOMMANDATION: CONSERVER LA VARIANTE A**\n\nLa variante A surpasse la variante B.")
            else:
                st.info(f"❓ **RECOMMANDATION: CONTINUER LE TEST**\n\nRésultat non significatif (p={result.get('p_value', 0):.4f}). Augmenter la taille de l'échantillon.")

else:
    st.info("📊 Les résultats A/B testing ne sont pas encore disponibles. Exécutez `python scripts/run_ab_tests.py` pour générer les résultats.")

# ============================================================================
# 🔟 SECTION JEUX DE DONNÉES - EXPLORATION ET VISUALISATION
# ============================================================================

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
st.markdown('<div id="jeux-donnees"></div>', unsafe_allow_html=True)
st.markdown("""
    <h2 style="color: #667eea; border-bottom: 3px solid #ff7f0e; padding-bottom: 0.8rem;">
        📚 Jeux de Données - Exploration Complète
    </h2>
""", unsafe_allow_html=True)

# Importer l'explorateur de données
sys.path.insert(0, 'scripts')
try:
    from dataset_explorer import DatasetExplorer
    explorer = DatasetExplorer()
    
    # Créer des onglets pour chaque dataset
    dataset_tabs = st.tabs([
        "📊 Events (Transactions)",
        "🗂️ Catégories",
        "📦 Propriétés Produits",
        "📈 Comparaison"
    ])
    
    with dataset_tabs[0]:
        st.markdown("### 📊 Dataset - Events (Transactions)")
        st.write("""
        Ce dataset contient toutes les transactions et événements du site e-commerce.
        **Colonnes principales:** visitorid, timestamp, eventtype, itemid, transactionid
        """)
        
        # Afficher les statistiques
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("📋 Transactions", f"{len(events):,}")
        with col2:
            st.metric("👥 Visiteurs uniques", f"{events['visitorid'].nunique():,}")
        with col3:
            st.metric("📦 Produits uniques", f"{events['itemid'].nunique():,}")
        with col4:
            st.metric("⏰ Période", f"{(events['timestamp'].max() - events['timestamp'].min()).days} jours")
        
        # Tabs d'exploration
        exp_tabs = st.tabs(["👀 Aperçu", "📈 Distributions", "🔗 Corrélations", "⚠️ Qualité"])
        
        with exp_tabs[0]:
            st.write("**Premières transactions:**")
            st.dataframe(events.head(20), use_container_width=True)
        
        with exp_tabs[1]:
            # Visualiser la distribution des événements
            event_dist = events['eventtype'].value_counts()
            fig = px.pie(
                values=event_dist.values,
                names=event_dist.index,
                title="Distribution des types d'événements",
                hole=0.3
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with exp_tabs[2]:
            numeric_events = events.select_dtypes(include=['int64', 'float64'])
            if len(numeric_events.columns) > 1:
                corr = numeric_events.corr()
                fig = px.imshow(corr, color_continuous_scale="RdBu_r", 
                               title="Corrélations - Events")
                st.plotly_chart(fig, use_container_width=True)
        
        with exp_tabs[3]:
            col1, col2, col3 = st.columns(3)
            with col1:
                duplicates = events.duplicated().sum()
                st.metric("🔄 Doublons", f"{duplicates}")
            with col2:
                missing = events.isnull().sum().sum()
                st.metric("⚠️ Manquantes", f"{missing}")
            with col3:
                completeness = (1 - missing/(len(events)*len(events.columns)))*100 if len(events) > 0 else 0
                st.metric("✅ Complétude", f"{completeness:.1f}%")
    
    with dataset_tabs[1]:
        st.markdown("### 🗂️ Dataset - Catégories")
        st.write("""
        Hiérarchie des catégories de produits.
        **Colonnes:** categoryid, parentid, categoryname
        """)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📂 Catégories", f"{len(categories):,}")
        with col2:
            unique_parent = categories['parentid'].nunique() if 'parentid' in categories.columns else 0
            st.metric("🌳 Parents uniques", f"{unique_parent}")
        with col3:
            st.metric("📝 Colonnes", f"{len(categories.columns)}")
        
        exp_tabs = st.tabs(["👀 Aperçu", "🌳 Hiérarchie", "📊 Structure", "⚠️ Qualité"])
        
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
            st.write("**Structure du dataset:**")
            type_info = pd.DataFrame({
                'Colonne': categories.columns,
                'Type': categories.dtypes.astype(str),
                'Non-null': categories.count(),
                'Unique': categories.nunique()
            })
            st.dataframe(type_info, use_container_width=True)
        
        with exp_tabs[3]:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("🔄 Doublons", f"{categories.duplicated().sum()}")
            with col2:
                st.metric("⚠️ Manquantes", f"{categories.isnull().sum().sum()}")
            with col3:
                missing = categories.isnull().sum().sum()
                completeness = (1 - missing/(len(categories)*len(categories.columns)))*100 if len(categories) > 0 else 0
                st.metric("✅ Complétude", f"{completeness:.1f}%")
    
    with dataset_tabs[2]:
        st.markdown("### 📦 Dataset - Propriétés Produits")
        st.write("""
        Propriétés et caractéristiques des produits.
        ⚠️ **Note:** Ce dataset est volumineux (1GB). 
        Les statistiques affichées sont basées sur les données disponibles.
        """)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📊 Propriétés", f"{len(item_properties):,}")
        with col2:
            st.metric("💾 Taille approx", "~1 GB")
        with col3:
            st.metric("📏 Colonnes", len(item_properties.columns))
        
        exp_tabs = st.tabs(["👀 Aperçu", "📋 Structure", "🏷️ Propriétés Top", "⚠️ Qualité"])
        
        with exp_tabs[0]:
            st.write("**Échantillon de propriétés:**")
            sample_size = min(50, len(item_properties))
            st.dataframe(item_properties.head(sample_size), use_container_width=True)
        
        with exp_tabs[1]:
            st.write("**Structure du dataset:**")
            type_info = pd.DataFrame({
                'Colonne': item_properties.columns,
                'Type': item_properties.dtypes.astype(str),
            })
            st.dataframe(type_info, use_container_width=True)
        
        with exp_tabs[2]:
            if 'property' in item_properties.columns:
                property_types = item_properties['property'].value_counts().head(15)
                fig = px.bar(
                    x=property_types.values,
                    y=property_types.index.astype(str),
                    orientation='h',
                    title="Top 15 propriétés de produits",
                    color_discrete_sequence=['#ff7f0e']
                )
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
        
        with exp_tabs[3]:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("🔄 Doublons", f"{item_properties.duplicated().sum():,}")
            with col2:
                missing = item_properties.isnull().sum().sum()
                st.metric("⚠️ Manquantes", f"{missing:,}")
            with col3:
                completeness = (1 - missing/(len(item_properties)*len(item_properties.columns)))*100 if len(item_properties) > 0 else 0
                st.metric("✅ Complétude", f"{completeness:.1f}%")
    
    with dataset_tabs[3]:
        st.markdown("### 📈 Comparaison des Datasets")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📊 Events", f"{len(events):,} lignes")
        with col2:
            st.metric("🗂️ Catégories", f"{len(categories):,} lignes")
        with col3:
            st.metric("📦 Item Props", f"{len(item_properties):,} lignes")
        
        # Statistiques comparatives
        st.subheader("📊 Résumé Comparatif")
        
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
        
        # Visualisation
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

except ImportError as e:
    st.warning(f"⚠️ Le module DatasetExplorer n'est pas disponible. Erreur: {e}")
    st.info("Assurez-vous que le fichier `scripts/dataset_explorer.py` existe.")