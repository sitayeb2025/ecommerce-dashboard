"""
🧪 TESTS A/B - OPTIMISATION DU SITE
Page dédiée aux résultats des tests A/B
"""

import streamlit as st
import pandas as pd
import json
import os
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="Tests A/B", page_icon="🧪", layout="wide")

# CSS
custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
body, .main { font-family: 'Inter', sans-serif; }
h1 { color: #1a1a1a; font-weight: 800; }
h2 { color: #667eea; border-bottom: 3px solid #ff7f0e; padding-bottom: 0.8rem; }
.success { background-color: #d4edda; padding: 1rem; border-radius: 8px; }
.warning { background-color: #fff3cd; padding: 1rem; border-radius: 8px; }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

st.title("🧪 Tests A/B - Optimisation du Site")
st.markdown("---")

# Charger les résultats A/B
ab_results_path = 'results/ab_test_results.json'

if os.path.exists(ab_results_path):
    with open(ab_results_path, 'r') as f:
        ab_results = json.load(f)
    
    st.markdown("### 📊 Résultats des tests A/B")
    
    # Créer des tabs pour chaque test
    test_names = [result['scenario'] for result in ab_results]
    test_tabs = st.tabs([f"🎯 {name}" for name in test_names])
    
    for idx, (tab, result) in enumerate(zip(test_tabs, ab_results)):
        with tab:
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.markdown("#### 📋 Détails")
                st.write(f"**Hypothèse:** {result.get('hypothesis', 'N/A')}")
                st.write(f"**Variante A:** {result.get('variant_a', 'N/A')}")
                st.write(f"**Variante B:** {result.get('variant_b', 'N/A')}")
                st.write(f"**Métrique:** {result.get('metric', 'N/A')}")
            
            with col2:
                st.markdown("#### 🎯 Résultats statistiques")
                col_a, col_b = st.columns(2)
                
                with col_a:
                    st.metric("Variante A", f"{result.get('conversion_rate_a', 0):.2%}")
                
                with col_b:
                    st.metric("Variante B", f"{result.get('conversion_rate_b', 0):.2%}")
                
                improvement = result.get('improvement', 0)
                col_imp, col_pval = st.columns(2)
                
                with col_imp:
                    st.metric("Amélioration", f"{improvement:.1f}%")
                
                with col_pval:
                    p_val = result.get('p_value', 1.0)
                    st.metric("P-value", f"{p_val:.4f}")
            
            # Indicateur de significativité
            st.markdown("---")
            
            if result.get('significant', False):
                st.success(f"""
                ✅ **RÉSULTAT SIGNIFICATIF**
                
                La variante B montre une amélioration statistiquement significative de **{improvement:.1f}%**.
                
                **Recommandation:** 🎯 **IMPLÉMENTER LA VARIANTE B**
                
                Impact estimé: +{result.get('revenue_impact', 0):,.0f}€/an
                """)
            else:
                st.warning(f"""
                ⚠️ **RÉSULTAT NON SIGNIFICATIF**
                
                La différence n'est pas statistiquement significative (p={p_val:.4f}).
                
                **Recommandation:** ❓ **CONTINUER LE TEST** avec un plus grand échantillon
                """)
    
    st.markdown("---")
    st.markdown("### 📈 Résumé des améliorations")
    
    # Créer un graphique récapitulatif
    improvements = [r.get('improvement', 0) for r in ab_results]
    scenarios = [r.get('scenario', 'Inconnu') for r in ab_results]
    
    fig_summary = px.bar(
        x=scenarios,
        y=improvements,
        title="Amélioration par test A/B",
        labels={"x": "Test", "y": "Amélioration (%)"},
        color=improvements,
        color_continuous_scale="Viridis"
    )
    fig_summary.update_layout(height=400, template='plotly_white', showlegend=False)
    st.plotly_chart(fig_summary, use_container_width=True)
    
    # Statistiques globales
    st.markdown("### 📊 Statistiques globales")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        avg_improvement = sum(improvements) / len(improvements) if improvements else 0
        st.metric("Amélioration moyenne", f"{avg_improvement:.1f}%")
    
    with col2:
        significant_count = sum(1 for r in ab_results if r.get('significant', False))
        st.metric("Tests significatifs", f"{significant_count}/{len(ab_results)}")
    
    with col3:
        total_impact = sum(r.get('revenue_impact', 0) for r in ab_results)
        st.metric("Impact total annuel", f"+{total_impact:,.0f}€")

else:
    st.info("""
    📊 Les résultats A/B testing ne sont pas disponibles.
    
    Pour générer les résultats, lancez:
    ```bash
    python scripts/run_ab_tests.py
    ```
    
    Ou consultez le guide: `docs/COMMENT_LANCER_AB_TESTS.md`
    """)
