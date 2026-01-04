"""
📊 MODULE D'ANALYSE A/B - Visualisation et interprétation des résultats
======================================================================

Ce module fournit des utilitaires pour analyser et visualiser les résultats
des tests A/B dans Streamlit.
"""

import pandas as pd
import numpy as np
from ab_testing import ABTestRunner
import plotly.graph_objects as go
import plotly.express as px


class ABTestAnalyzer:
    """Classe pour analyser et visualiser les résultats A/B."""
    
    def __init__(self, results_dict):
        """
        Initialiser l'analyseur.
        
        Args:
            results_dict (dict): Dictionnaire des résultats des tests
        """
        self.results = results_dict
    
    def create_comparison_chart(self, test_key):
        """
        Créer un graphique de comparaison pour un test.
        
        Args:
            test_key (str): Clé du test
            
        Returns:
            plotly.graph_objects.Figure: Graphique de comparaison
        """
        result = self.results[test_key]
        
        fig = go.Figure()
        
        if test_key == 'design':
            metrics = ['conversion_rate_a', 'conversion_rate_b']
            values = [result['conversion_rate_a'], result['conversion_rate_b']]
            labels = ['Variant A (Current)', 'Variant B (New)']
            colors = ['#667eea', '#ff7f0e']
            
        elif test_key == 'pricing':
            metrics = ['avg_order_value_a', 'avg_order_value_b']
            values = [result['avg_order_value_a'], result['avg_order_value_b']]
            labels = ['Variant A (Standard)', 'Variant B (Dynamic)']
            colors = ['#667eea', '#ff7f0e']
            
        elif test_key == 'cta':
            metrics = ['cta_rate_a', 'cta_rate_b']
            values = [result['cta_rate_a'], result['cta_rate_b']]
            labels = ['Variant A (Bottom)', 'Variant B (Floating)']
            colors = ['#667eea', '#ff7f0e']
            
        elif test_key == 'recommendations':
            metrics = ['addon_rate_a', 'addon_rate_b']
            values = [result['addon_rate_a'], result['addon_rate_b']]
            labels = ['Variant A (No Recommendations)', 'Variant B (With Recommendations)']
            colors = ['#667eea', '#ff7f0e']
        
        fig.add_trace(go.Bar(
            name='Variants',
            x=labels,
            y=values,
            marker_color=colors,
            text=[f'{v:.2f}' for v in values],
            textposition='auto',
        ))
        
        fig.update_layout(
            title=f"📊 {result['name']} - Comparaison des variantes",
            yaxis_title=result['metric'],
            xaxis_title="Variantes",
            showlegend=False,
            template='plotly_white',
            height=400,
        )
        
        return fig
    
    def create_significance_chart(self):
        """
        Créer un graphique montrant la signification statistique.
        
        Returns:
            plotly.graph_objects.Figure: Graphique de significativité
        """
        test_names = []
        improvements = []
        colors = []
        
        for key, result in self.results.items():
            test_names.append(result['name'])
            improvements.append(result.get('improvement', 0))
            
            if result.get('significant', False):
                colors.append('#00a86b' if result.get('improvement', 0) > 0 else '#ff6b6b')
            else:
                colors.append('#95a3a3')
        
        fig = go.Figure(data=[
            go.Bar(
                x=improvements,
                y=test_names,
                orientation='h',
                marker_color=colors,
                text=[f'{v:.1f}%' for v in improvements],
                textposition='auto',
            )
        ])
        
        fig.update_layout(
            title="📈 Amélioration Relative - Variante B vs A",
            xaxis_title="Amélioration (%)",
            yaxis_title="Test",
            template='plotly_white',
            height=350,
        )
        
        return fig
    
    def create_pvalue_chart(self):
        """
        Créer un graphique montrant les p-values.
        
        Returns:
            plotly.graph_objects.Figure: Graphique des p-values
        """
        test_names = []
        p_values = []
        
        for key, result in self.results.items():
            test_names.append(result['name'])
            p_values.append(result.get('p_value', 1.0))
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=p_values,
            y=test_names,
            orientation='h',
            marker_color=['#00a86b' if p < 0.05 else '#ff6b6b' for p in p_values],
            text=[f'{p:.4f}' for p in p_values],
            textposition='auto',
        ))
        
        # Ajouter une ligne de seuil de signification
        fig.add_vline(x=0.05, line_dash="dash", line_color="red", 
                      annotation_text="Seuil (p=0.05)", annotation_position="right")
        
        fig.update_layout(
            title="🎯 Signification Statistique (p-value)",
            xaxis_title="P-value",
            yaxis_title="Test",
            template='plotly_white',
            height=350,
        )
        
        return fig
    
    def get_detailed_results_df(self):
        """
        Obtenir un DataFrame détaillé des résultats.
        
        Returns:
            pd.DataFrame: Résultats détaillés
        """
        rows = []
        
        for key, result in self.results.items():
            rows.append({
                'Test': result['name'],
                'Variant A': result.get('variant_a', 'N/A'),
                'Variant B': result.get('variant_b', 'N/A'),
                'Amélioration (%)': f"{result.get('improvement', 0):.2f}",
                'P-value': f"{result.get('p_value', 'N/A'):.4f}",
                'Significatif': '✅ OUI' if result.get('significant', False) else '❌ NON',
                'Durée (jours)': result.get('duration_days', 'N/A'),
            })
        
        return pd.DataFrame(rows)


def create_ab_test_summary_table(results_dict):
    """
    Créer un tableau récapitulatif des tests A/B.
    
    Args:
        results_dict (dict): Résultats des tests
        
    Returns:
        pd.DataFrame: Tableau récapitulatif
    """
    summary_data = []
    
    for key, result in results_dict.items():
        summary_data.append({
            '🧪 Test': result['name'],
            '📊 Métrique': result['metric'],
            '📈 Amélioration': f"{result.get('improvement', 0):.1f}%",
            '🎯 P-value': f"{result.get('p_value', 'N/A'):.4f}",
            '✅ Significatif': 'OUI ✓' if result.get('significant', False) else 'NON ✗',
            '💡 Recommandation': 'Implémenter B' if (result.get('significant', False) and result.get('improvement', 0) > 0) else 'Continuer test',
        })
    
    return pd.DataFrame(summary_data)


if __name__ == "__main__":
    # Test l'analyseur
    runner = ABTestRunner()
    results = runner.run_all_tests(sample_size=5000)
    
    analyzer = ABTestAnalyzer(results)
    
    print("\n" + "=" * 80)
    print("📊 ANALYSE DÉTAILLÉE DES RÉSULTATS A/B")
    print("=" * 80)
    
    df = analyzer.get_detailed_results_df()
    print(df.to_string(index=False))
    
    print("\n" + "=" * 80)
    print("📈 RÉSUMÉ EXÉCUTIF")
    print("=" * 80)
    
    summary_df = create_ab_test_summary_table(results)
    print(summary_df.to_string(index=False))
