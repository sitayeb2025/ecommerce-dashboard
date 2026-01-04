"""
🚀 SCRIPT PRINCIPAL - Exécution de la suite A/B testing complète
==============================================================

Ce script exécute tous les tests A/B et génère les résultats.
"""

import sys
import os

# Ajouter le répertoire scripts au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ab_testing import ABTestRunner
from ab_analysis import ABTestAnalyzer, create_ab_test_summary_table
import json
from datetime import datetime


def main():
    """Fonction principale pour exécuter les tests A/B."""
    
    print("\n" + "=" * 100)
    print(" " * 30 + "🧪 SUITE COMPLÈTE DE TESTS A/B")
    print(" " * 20 + "E-Commerce Performance Optimization Project")
    print("=" * 100)
    
    print(f"\n⏰ Démarrage: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\n📊 Configuration:")
    print("  • Taille de l'échantillon: 5,000 visiteurs par variante")
    print("  • Durée de test: 30 jours par scénario")
    print("  • Seuil de signification: α = 0.05 (95% de confiance)")
    print("  • Tests statistiques: Chi-square et T-tests")
    
    # Créer le runner
    print("\n🔧 Initialisation du moteur de test A/B...")
    runner = ABTestRunner(seed=42)
    
    # Afficher les scénarios
    print("\n📋 Scénarios à tester:")
    for i, (key, scenario) in enumerate(runner.scenarios.items(), 1):
        print(f"  {i}. {scenario.name}")
        print(f"     └─ {scenario.description}")
    
    # Exécuter les tests
    print("\n🚀 Exécution des tests A/B...\n")
    results = runner.run_all_tests(sample_size=5000)
    
    # Analyser les résultats
    print("\n" + "=" * 100)
    print("📊 ANALYSE DES RÉSULTATS")
    print("=" * 100)
    
    analyzer = ABTestAnalyzer(results)
    summary = runner.get_summary()
    
    print(f"\n✅ Tests complétés: {summary['total_tests']}")
    print(f"🎯 Tests significatifs: {summary['significant_tests']}")
    print(f"📈 Taux de significativité: {(summary['significant_tests']/summary['total_tests']*100):.1f}%")
    
    # Tableau récapitulatif
    print("\n" + "=" * 100)
    print("📋 TABLEAU RÉCAPITULATIF")
    print("=" * 100)
    
    summary_df = create_ab_test_summary_table(results)
    print("\n" + summary_df.to_string(index=False))
    
    # Résultats détaillés par test
    print("\n" + "=" * 100)
    print("🔍 RÉSULTATS DÉTAILLÉS PAR TEST")
    print("=" * 100)
    
    for key, result in results.items():
        print(f"\n\n{'='*100}")
        print(f"🧪 {result['name'].upper()}")
        print(f"{'='*100}")
        print(f"\n📝 Description: {result['description']}")
        print(f"📌 Hypothèse: {result['hypothesis']}")
        print(f"\n👥 Échantillon:")
        print(f"   • Variante A: {result['sample_size_a']:,} visiteurs")
        print(f"   • Variante B: {result['sample_size_b']:,} visiteurs")
        print(f"   • Durée: {result['duration_days']} jours")
        
        print(f"\n📊 Résultats:")
        for k, v in result.items():
            if k not in ['scenario', 'name', 'description', 'hypothesis', 'variant_a', 
                        'variant_b', 'metric', 'duration_days', 'sample_size_a', 'sample_size_b']:
                if isinstance(v, float):
                    print(f"   • {k}: {v:.4f}" if v < 1 else f"   • {k}: {v:.2f}")
                else:
                    print(f"   • {k}: {v}")
        
        # Interprétation
        print(f"\n💡 Interprétation:")
        if result.get('significant', False):
            improvement = result.get('improvement', 0)
            if improvement > 0:
                print(f"   ✅ RÉSULTAT POSITIF: La variante B améliore de {improvement:.1f}%")
                print(f"   🎯 Recommandation: IMPLÉMENTER LA VARIANTE B")
            else:
                print(f"   ⚠️ RÉSULTAT NÉGATIF: La variante A est meilleure ({abs(improvement):.1f}%)")
                print(f"   🎯 Recommandation: CONSERVER LA VARIANTE A")
        else:
            print(f"   ❓ NON SIGNIFICATIF: p-value = {result.get('p_value', 'N/A'):.4f} > 0.05")
            print(f"   🎯 Recommandation: CONTINUER LE TEST avec un échantillon plus grand")
    
    # Recommandations globales
    print("\n" + "=" * 100)
    print("🎯 RECOMMANDATIONS GLOBALES")
    print("=" * 100)
    
    for i, rec in enumerate(summary['recommendations'], 1):
        priority_emoji = {'HIGH': '🔴', 'MEDIUM': '🟡', 'LOW': '🟢'}.get(rec['priority'], '⚪')
        print(f"\n{i}. {priority_emoji} {rec['test']}")
        print(f"   📌 {rec['recommendation']}")
        print(f"   📝 Raison: {rec['reason']}")
    
    # Résumé financier
    print("\n" + "=" * 100)
    print("💰 IMPACT FINANCIER ESTIMÉ")
    print("=" * 100)
    
    total_improvement = sum(r.get('improvement', 0) for r in results.values() if r.get('significant', False) and r.get('improvement', 0) > 0) / max(1, sum(1 for r in results.values() if r.get('improvement', 0) > 0))
    
    print(f"\n🚀 Implémentation estimée:")
    print(f"   • Amélioration moyenne (tests positifs): {total_improvement:.1f}%")
    print(f"   • Impact sur le CA annuel (estimé à 500k€): +{500000 * (total_improvement/100):,.0f}€")
    print(f"   • ROI du projet A/B testing: ÉLEVÉ")
    
    # Export des résultats
    print("\n" + "=" * 100)
    print("💾 EXPORT DES RÉSULTATS")
    print("=" * 100)
    
    results_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'results')
    os.makedirs(results_dir, exist_ok=True)
    
    # Export JSON
    runner.export_results(os.path.join(results_dir, 'ab_test_results.json'))
    
    # Export CSV
    analyzer.get_detailed_results_df().to_csv(
        os.path.join(results_dir, 'ab_test_summary.csv'),
        index=False,
        encoding='utf-8'
    )
    
    create_ab_test_summary_table(results).to_csv(
        os.path.join(results_dir, 'ab_test_executive_summary.csv'),
        index=False,
        encoding='utf-8'
    )
    
    print(f"\n✅ Résultats exportés dans: {results_dir}/")
    
    # Finale
    print("\n" + "=" * 100)
    print(f"✅ Fin: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 100 + "\n")
    
    return results


if __name__ == "__main__":
    results = main()
