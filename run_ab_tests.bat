@echo off
REM Script de lancement des tests A/B pour Windows
REM Exécute la suite complète de tests A/B et génère les résultats

echo.
echo ============================================================================
echo               🧪 LANCEMENT DES TESTS A/B - E-COMMERCE DASHBOARD
echo ============================================================================
echo.

REM Vérifier si le dossier venv existe
if not exist ".venv" (
    echo ❌ Erreur: L'environnement virtuel n'est pas trouvé
    echo.
    echo Veuillez d'abord configurer l'environnement virtuel:
    echo   python -m venv .venv
    echo   .\.venv\Scripts\pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

REM Activer l'environnement virtuel
echo 🔧 Activation de l'environnement virtuel...
call .\.venv\Scripts\activate.bat

REM Vérifier les dépendances
echo 📦 Vérification des dépendances...
python -m pip install scipy scikit-learn tabulate -q

REM Exécuter les tests
echo.
echo 🚀 Démarrage des tests A/B...
echo.

python scripts\run_ab_tests.py

REM Générer le rapport
echo.
echo 📄 Génération du rapport...
echo.

python scripts\generate_report.py

REM Afficher le chemin des résultats
echo.
echo ============================================================================
echo ✅ TESTS TERMINÉS
echo ============================================================================
echo.
echo 📊 Résultats disponibles dans: results\
echo.
echo    • ab_test_results.json - Résultats bruts en JSON
echo    • ab_test_summary.csv - Résumé détaillé en CSV
echo    • ab_test_executive_summary.csv - Résumé exécutif
echo    • AB_TEST_RAPPORT.md - Rapport complet en Markdown
echo.
echo 💡 Conseil: Ouvrez results\AB_TEST_RAPPORT.md pour consulter le rapport complet
echo.
echo ============================================================================
echo.

pause
