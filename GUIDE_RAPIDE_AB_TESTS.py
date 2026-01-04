"""
GUIDE ULTRA-RAPIDE: LANCER LES TESTS A/B
==========================================
"""

# 3 FAÇONS RAPIDES DE LANCER LES TESTS

OPTION_1 = """
OPTION 1: Fichier PowerShell (Windows - RECOMMANDE)
───────────────────────────────────────────────────
Simplement double-cliquez sur:  run_ab_tests.ps1

Avantages:
  - Activation automatique du venv
  - Installation auto des dependances
  - Affichage formaté des résultats
  - Option pour ouvrir le rapport automatiquement
"""

OPTION_2 = """
OPTION 2: Fichier Batch (Windows)
──────────────────────────────────
Simplement double-cliquez sur:  run_ab_tests.bat

Avantages:
  - Compatible Windows natif
  - Aucune configuration nécessaire
  - Résultats visibles directement
"""

OPTION_3 = """
OPTION 3: Terminal / Ligne de commande
────────────────────────────────────────
cd C:\\Users\\utilisateur\\ecommerce-dashboard
python scripts\\run_ab_tests.py

Ou avec le venv activé:
.\\venv\\Scripts\\Activate
python scripts\\run_ab_tests.py
"""

# ÉTAPES APRÈS LANCEMENT

ETAPES = """
LES TESTS VONT AUTOMATIQUEMENT:

1. Exécuter 4 tests A/B avec 5,000 visiteurs chacun
2. Calculer les statistiques et p-values
3. Générer 4 fichiers de résultats:
   - ab_test_results.json
   - ab_test_summary.csv
   - ab_test_executive_summary.csv
   - AB_TEST_RAPPORT.md

4. Afficher l'analyse complète dans le terminal
"""

# CONSULTER LES RÉSULTATS

CONSULTATION = """
OPTION A: Dans le Terminal (pendant l'exécution)
─────────────────────────────────────────────────
- Les résultats s'affichent directement
- Voir le résumé, les recommandations
- Impact financier estimé

OPTION B: Ouvrir le Rapport Markdown
────────────────────────────────────
Fichier:  results\\AB_TEST_RAPPORT.md
Actions:
  - Clic droit -> Ouvrir avec -> Editeur
  - Ou double-clic (ouverture par défaut)

OPTION C: Ouvrir dans Excel
───────────────────────────
Fichiers:
  - results\\ab_test_summary.csv
  - results\\ab_test_executive_summary.csv

OPTION D: Visualiser dans le Dashboard Streamlit
─────────────────────────────────────────────────
Commandes:
  streamlit run app.py
Navigation:
  1. http://localhost:8501
  2. Section "Tests A/B"
"""

# CE QUE SIGNIFIENT LES RÉSULTATS

INTERPRETATION = """
SIMPLE:

SIGNIFICATIF + Amelioration Positive
-> IMPLÉMENTER LA VARIANTE B
-> Impact estimé: +€€€

SIGNIFICATIF + Amelioration Négative
-> CONSERVER LA VARIANTE A
-> Variante B ne fonctionne pas mieux

NON SIGNIFICATIF
-> CONTINUER LE TEST
-> Besoin de plus de données
"""

STRUCTURE = """
Après l'exécution, voici ce qui est créé:

results/
├── ab_test_results.json              <- Données brutes
├── ab_test_summary.csv               <- Tableau détaillé
├── ab_test_executive_summary.csv     <- Résumé exécutif
└── AB_TEST_RAPPORT.md                <- Rapport complet

scripts/
├── run_ab_tests.py      <- À EXÉCUTER (logique)
├── ab_testing.py        <- Module principal
├── ab_analysis.py       <- Module d'analyse
└── generate_report.py   <- Génération du rapport

run_ab_tests.ps1      <- Lance automatiquement tout
run_ab_tests.bat      <- Alternative Windows
"""

RESUME = """
EN 30 SECONDES:

1. Double-cliquez:        run_ab_tests.ps1
2. Attendez 30-60 secondes
3. Regardez les résultats dans le terminal
4. Consultez:             results\\AB_TEST_RAPPORT.md

C'EST TOUT! 🎉
"""

if __name__ == "__main__":
    print("\n" + "="*80)
    print(" " * 20 + "GUIDE ULTRA-RAPIDE - A/B TESTING")
    print("="*80)
    
    print("\n" + "🚀 POUR LANCER LES TESTS:\n")
    print("   Option 1 (Recommandé): Double-cliquez sur run_ab_tests.ps1")
    print("   Option 2:              Double-cliquez sur run_ab_tests.bat")
    print("   Option 3:              python scripts\\run_ab_tests.py")
    print("   Option 4:              streamlit run app.py -> Section Tests A/B")
    
    print("\n" + "📊 RÉSULTATS:\n")
    print("   Les fichiers seront créés dans: results\\")
    print("   - Rapport complet: results\\AB_TEST_RAPPORT.md")
    print("   - Données JSON: results\\ab_test_results.json")
    print("   - Tableau CSV: results\\ab_test_executive_summary.csv")
    
    print("\n" + "💡 CONSEIL:\n")
    print("   Ouvrez le rapport Markdown pour une analyse détaillée")
    print("   Fichier: results\\AB_TEST_RAPPORT.md")
    
    print("\n" + "="*80 + "\n")
