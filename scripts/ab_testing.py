"""
🧪 MODULE A/B TESTING - Implémentation de tests A/B pour l'optimisation du site
===============================================================================

Ce module gère les différents scénarios d'A/B testing pour améliorer les 
performances du site e-commerce. Il inclut:
- Simulation de données d'A/B testing
- Analyse statistique des résultats
- Visualisation des résultats
- Recommandations d'optimisation

Scénarios implémentés:
1. Test de Design: Layout de page produit
2. Test de Pricing: Stratégie de tarification
3. Test de CTA: Position du bouton d'achat
4. Test de Recommandations: Affichage de produits recommandés
"""

import pandas as pd
import numpy as np
from scipy import stats
from datetime import datetime, timedelta
import json


class ABTestScenario:
    """
    Classe représentant un scénario d'A/B test.
    
    Attributes:
        name (str): Nom du test
        description (str): Description détaillée
        variant_a (str): Description de la variante A (contrôle)
        variant_b (str): Description de la variante B (test)
        metric (str): Métrique mesurée
        hypothesis (str): Hypothèse du test
    """
    
    def __init__(self, name, description, variant_a, variant_b, metric, hypothesis):
        """Initialiser un scénario A/B test."""
        self.name = name
        self.description = description
        self.variant_a = variant_a
        self.variant_b = variant_b
        self.metric = metric
        self.hypothesis = hypothesis


class ABTestRunner:
    """
    Classe pour exécuter et analyser les A/B tests.
    
    Responsabilités:
    - Générer des données d'A/B test simulées
    - Calculer les statistiques de chaque variante
    - Effectuer des tests statistiques
    - Générer des rapports
    """
    
    def __init__(self, seed=42):
        """
        Initialiser le runner A/B testing.
        
        Args:
            seed (int): Seed pour reproductibilité
        """
        np.random.seed(seed)
        self.results = {}
        self.scenarios = self._define_scenarios()
    
    def _define_scenarios(self):
        """Définir les scénarios d'A/B testing."""
        return {
            'design': ABTestScenario(
                name="Design de Page Produit",
                description="Test du layout de la page produit pour améliorer la conversion",
                variant_a="Design actuel (liste simple)",
                variant_b="Nouveau design (galerie + détails améliorés)",
                metric="Taux de conversion (%)",
                hypothesis="Un meilleur design augmentera le taux de conversion de 10%"
            ),
            'pricing': ABTestScenario(
                name="Stratégie de Tarification",
                description="Test de l'impact de la stratégie de prix sur les achats",
                variant_a="Prix standard (baseline)",
                variant_b="Tarification dynamique avec réductions",
                metric="Panier moyen (€)",
                hypothesis="La tarification dynamique augmentera la valeur moyenne des paniers"
            ),
            'cta': ABTestScenario(
                name="Position du Bouton d'Achat",
                description="Test de l'emplacement du CTA sur la page",
                variant_a="Bouton en bas de page",
                variant_b="Bouton flottant + sticky en haut",
                metric="Taux de clics CTA (%)",
                hypothesis="Un bouton visible augmentera les clics de 15%"
            ),
            'recommendations': ABTestScenario(
                name="Produits Recommandés",
                description="Test de l'affichage des produits recommandés",
                variant_a="Sans recommandations",
                variant_b="Avec recommandations personnalisées",
                metric="Taux d'achat supplémentaire (%)",
                hypothesis="Les recommandations augmenteront les ventes croisées de 8%"
            )
        }
    
    def simulate_test_data(self, scenario_key, sample_size=5000, duration_days=30):
        """
        Simuler les données d'A/B test pour un scénario.
        
        Args:
            scenario_key (str): Clé du scénario
            sample_size (int): Nombre de visiteurs par variante
            duration_days (int): Durée du test en jours
            
        Returns:
            dict: Données simulées pour les deux variantes
        """
        scenario = self.scenarios[scenario_key]
        
        # Paramètres de simulation selon le scénario
        params = {
            'design': {
                'baseline_conversion': 0.032,
                'effect_size': 0.0032,  # 10% relative improvement
                'baseline_value': 45.0,
                'value_increase': 5.0
            },
            'pricing': {
                'baseline_value': 52.0,
                'effect_size': 8.0,  # €8 d'augmentation
                'baseline_variance': 120.0,
                'value_variance': 140.0
            },
            'cta': {
                'baseline_clicks': 0.18,
                'effect_size': 0.027,  # 15% relative improvement
                'baseline_variance': 0.15,
                'click_variance': 0.20
            },
            'recommendations': {
                'baseline_addon': 0.12,
                'effect_size': 0.0096,  # 8% relative improvement
                'baseline_value': 15.0,
                'addon_value': 22.0
            }
        }
        
        test_params = params.get(scenario_key, params['design'])
        
        # Générer dates
        start_date = datetime.now() - timedelta(days=duration_days)
        dates_a = [start_date + timedelta(hours=np.random.randint(0, 24*duration_days)) 
                   for _ in range(sample_size)]
        dates_b = [start_date + timedelta(hours=np.random.randint(0, 24*duration_days)) 
                   for _ in range(sample_size)]
        
        if scenario_key == 'design':
            # Conversion rate test
            conversion_a = np.random.binomial(1, test_params['baseline_conversion'], sample_size)
            conversion_b = np.random.binomial(
                1, 
                test_params['baseline_conversion'] + test_params['effect_size'],
                sample_size
            )
            
            data = {
                'variant_a': pd.DataFrame({
                    'visitor_id': range(sample_size),
                    'timestamp': dates_a,
                    'variant': 'A',
                    'converted': conversion_a,
                    'conversion_value': conversion_a * np.random.normal(test_params['baseline_value'], 10, sample_size)
                }),
                'variant_b': pd.DataFrame({
                    'visitor_id': range(sample_size, 2*sample_size),
                    'timestamp': dates_b,
                    'variant': 'B',
                    'converted': conversion_b,
                    'conversion_value': conversion_b * np.random.normal(test_params['baseline_value'] + 5, 10, sample_size)
                })
            }
        
        elif scenario_key == 'pricing':
            # Average order value test
            data = {
                'variant_a': pd.DataFrame({
                    'visitor_id': range(sample_size),
                    'timestamp': dates_a,
                    'variant': 'A',
                    'order_value': np.random.normal(test_params['baseline_value'], 15, sample_size),
                    'purchased': np.random.binomial(1, 0.75, sample_size)
                }),
                'variant_b': pd.DataFrame({
                    'visitor_id': range(sample_size, 2*sample_size),
                    'timestamp': dates_b,
                    'variant': 'B',
                    'order_value': np.random.normal(
                        test_params['baseline_value'] + test_params['effect_size'],
                        16, sample_size
                    ),
                    'purchased': np.random.binomial(1, 0.78, sample_size)
                })
            }
        
        elif scenario_key == 'cta':
            # CTA clicks test
            clicks_a = np.random.binomial(1, test_params['baseline_clicks'], sample_size)
            clicks_b = np.random.binomial(
                1,
                test_params['baseline_clicks'] + test_params['effect_size'],
                sample_size
            )
            
            data = {
                'variant_a': pd.DataFrame({
                    'visitor_id': range(sample_size),
                    'timestamp': dates_a,
                    'variant': 'A',
                    'cta_clicked': clicks_a,
                    'time_to_click': clicks_a * np.random.exponential(45, sample_size)
                }),
                'variant_b': pd.DataFrame({
                    'visitor_id': range(sample_size, 2*sample_size),
                    'timestamp': dates_b,
                    'variant': 'B',
                    'cta_clicked': clicks_b,
                    'time_to_click': clicks_b * np.random.exponential(30, sample_size)
                })
            }
        
        elif scenario_key == 'recommendations':
            # Addon purchases test
            addon_a = np.random.binomial(1, test_params['baseline_addon'], sample_size)
            addon_b = np.random.binomial(
                1,
                test_params['baseline_addon'] + test_params['effect_size'],
                sample_size
            )
            
            data = {
                'variant_a': pd.DataFrame({
                    'visitor_id': range(sample_size),
                    'timestamp': dates_a,
                    'variant': 'A',
                    'purchased_addon': addon_a,
                    'addon_value': addon_a * np.random.normal(test_params['baseline_value'], 5, sample_size)
                }),
                'variant_b': pd.DataFrame({
                    'visitor_id': range(sample_size, 2*sample_size),
                    'timestamp': dates_b,
                    'variant': 'B',
                    'purchased_addon': addon_b,
                    'addon_value': addon_b * np.random.normal(test_params['addon_value'], 6, sample_size)
                })
            }
        
        return data
    
    def analyze_test(self, scenario_key, test_data):
        """
        Analyser les résultats d'un A/B test avec tests statistiques.
        
        Args:
            scenario_key (str): Clé du scénario
            test_data (dict): Données du test (variant_a, variant_b)
            
        Returns:
            dict: Résultats analysés et statistiques
        """
        scenario = self.scenarios[scenario_key]
        df_a = test_data['variant_a']
        df_b = test_data['variant_b']
        
        results = {
            'scenario': scenario_key,
            'name': scenario.name,
            'description': scenario.description,
            'hypothesis': scenario.hypothesis,
            'variant_a': scenario.variant_a,
            'variant_b': scenario.variant_b,
            'metric': scenario.metric,
            'duration_days': (df_a['timestamp'].max() - df_a['timestamp'].min()).days + 1,
            'sample_size_a': len(df_a),
            'sample_size_b': len(df_b),
        }
        
        # Analyse par scénario
        if scenario_key == 'design':
            # Conversion rate comparison
            conversion_a = df_a['converted'].mean() * 100
            conversion_b = df_b['converted'].mean() * 100
            
            # Chi-square test
            contingency = np.array([
                [df_a['converted'].sum(), len(df_a) - df_a['converted'].sum()],
                [df_b['converted'].sum(), len(df_b) - df_b['converted'].sum()]
            ])
            chi2, p_value, dof, expected = stats.chi2_contingency(contingency)
            
            results.update({
                'conversion_rate_a': conversion_a,
                'conversion_rate_b': conversion_b,
                'improvement': ((conversion_b - conversion_a) / conversion_a * 100) if conversion_a > 0 else 0,
                'p_value': p_value,
                'significant': p_value < 0.05,
                'avg_value_a': df_a[df_a['converted'] > 0]['conversion_value'].mean(),
                'avg_value_b': df_b[df_b['converted'] > 0]['conversion_value'].mean(),
            })
        
        elif scenario_key == 'pricing':
            # Average order value comparison
            avg_value_a = df_a[df_a['purchased'] > 0]['order_value'].mean()
            avg_value_b = df_b[df_b['purchased'] > 0]['order_value'].mean()
            
            # T-test
            t_stat, p_value = stats.ttest_ind(
                df_a[df_a['purchased'] > 0]['order_value'],
                df_b[df_b['purchased'] > 0]['order_value']
            )
            
            results.update({
                'avg_order_value_a': avg_value_a,
                'avg_order_value_b': avg_value_b,
                'improvement': ((avg_value_b - avg_value_a) / avg_value_a * 100),
                'p_value': p_value,
                'significant': p_value < 0.05,
                'total_revenue_a': df_a[df_a['purchased'] > 0]['order_value'].sum(),
                'total_revenue_b': df_b[df_b['purchased'] > 0]['order_value'].sum(),
                'revenue_improvement': (
                    (df_b[df_b['purchased'] > 0]['order_value'].sum() - 
                     df_a[df_a['purchased'] > 0]['order_value'].sum()) /
                    df_a[df_a['purchased'] > 0]['order_value'].sum() * 100
                ),
            })
        
        elif scenario_key == 'cta':
            # CTA click rate comparison
            cta_rate_a = df_a['cta_clicked'].mean() * 100
            cta_rate_b = df_b['cta_clicked'].mean() * 100
            
            # Chi-square test
            contingency = np.array([
                [df_a['cta_clicked'].sum(), len(df_a) - df_a['cta_clicked'].sum()],
                [df_b['cta_clicked'].sum(), len(df_b) - df_b['cta_clicked'].sum()]
            ])
            chi2, p_value, dof, expected = stats.chi2_contingency(contingency)
            
            results.update({
                'cta_rate_a': cta_rate_a,
                'cta_rate_b': cta_rate_b,
                'improvement': ((cta_rate_b - cta_rate_a) / cta_rate_a * 100),
                'p_value': p_value,
                'significant': p_value < 0.05,
                'avg_time_to_click_a': df_a[df_a['cta_clicked'] > 0]['time_to_click'].mean(),
                'avg_time_to_click_b': df_b[df_b['cta_clicked'] > 0]['time_to_click'].mean(),
            })
        
        elif scenario_key == 'recommendations':
            # Addon purchase rate comparison
            addon_rate_a = df_a['purchased_addon'].mean() * 100
            addon_rate_b = df_b['purchased_addon'].mean() * 100
            
            # Chi-square test
            contingency = np.array([
                [df_a['purchased_addon'].sum(), len(df_a) - df_a['purchased_addon'].sum()],
                [df_b['purchased_addon'].sum(), len(df_b) - df_b['purchased_addon'].sum()]
            ])
            chi2, p_value, dof, expected = stats.chi2_contingency(contingency)
            
            results.update({
                'addon_rate_a': addon_rate_a,
                'addon_rate_b': addon_rate_b,
                'improvement': ((addon_rate_b - addon_rate_a) / addon_rate_a * 100),
                'p_value': p_value,
                'significant': p_value < 0.05,
                'avg_addon_value_a': df_a[df_a['purchased_addon'] > 0]['addon_value'].mean(),
                'avg_addon_value_b': df_b[df_b['purchased_addon'] > 0]['addon_value'].mean(),
                'total_addon_revenue_a': df_a[df_a['purchased_addon'] > 0]['addon_value'].sum(),
                'total_addon_revenue_b': df_b[df_b['purchased_addon'] > 0]['addon_value'].sum(),
            })
        
        self.results[scenario_key] = results
        return results
    
    def run_all_tests(self, sample_size=5000):
        """
        Exécuter tous les scénarios d'A/B testing.
        
        Args:
            sample_size (int): Taille de l'échantillon par variante
            
        Returns:
            dict: Résultats de tous les tests
        """
        all_results = {}
        
        for scenario_key in self.scenarios.keys():
            print(f"🧪 Exécution du test: {self.scenarios[scenario_key].name}")
            test_data = self.simulate_test_data(scenario_key, sample_size=sample_size)
            results = self.analyze_test(scenario_key, test_data)
            all_results[scenario_key] = results
        
        return all_results
    
    def get_summary(self):
        """
        Obtenir un résumé des recommandations basées sur les résultats.
        
        Returns:
            dict: Résumé et recommandations
        """
        summary = {
            'total_tests': len(self.results),
            'significant_tests': sum(1 for r in self.results.values() if r.get('significant', False)),
            'tests': self.results
        }
        
        recommendations = []
        
        for key, result in self.results.items():
            if result.get('significant', False):
                improvement = result.get('improvement', 0)
                if improvement > 0:
                    recommendations.append({
                        'test': result['name'],
                        'recommendation': f"IMPLÉMENTER - Variant B améliore de {improvement:.1f}%",
                        'priority': 'HIGH',
                        'reason': result['description']
                    })
                else:
                    recommendations.append({
                        'test': result['name'],
                        'recommendation': f"REJETER - Variant A est meilleur ({abs(improvement):.1f}%)",
                        'priority': 'MEDIUM',
                        'reason': result['description']
                    })
            else:
                recommendations.append({
                    'test': result['name'],
                    'recommendation': "CONTINUER TEST - Pas assez de données",
                    'priority': 'LOW',
                    'reason': f"p-value: {result.get('p_value', 'N/A')}"
                })
        
        summary['recommendations'] = recommendations
        return summary
    
    def export_results(self, filepath):
        """
        Exporter les résultats en JSON.
        
        Args:
            filepath (str): Chemin du fichier de sortie
        """
        # Convertir les résultats en format sérialisable
        export_data = {}
        for key, result in self.results.items():
            export_data[key] = {k: v for k, v in result.items() if not isinstance(v, np.ndarray)}
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"✅ Résultats exportés vers: {filepath}")


if __name__ == "__main__":
    # Exemple d'utilisation
    print("=" * 80)
    print("🧪 SUITE DE TESTS A/B - E-COMMERCE DASHBOARD")
    print("=" * 80)
    
    runner = ABTestRunner()
    results = runner.run_all_tests(sample_size=5000)
    
    print("\n" + "=" * 80)
    print("📊 RÉSUMÉ DES RÉSULTATS")
    print("=" * 80)
    
    summary = runner.get_summary()
    print(f"Tests significatifs: {summary['significant_tests']}/{summary['total_tests']}")
    
    print("\n📋 RECOMMANDATIONS:")
    for rec in summary['recommendations']:
        print(f"  • {rec['test']}: {rec['recommendation']}")
    
    # Exporter les résultats
    runner.export_results('../results/ab_test_results.json')
