#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Script PowerShell pour lancer les tests A/B du projet e-commerce

.DESCRIPTION
    Ce script automatise l'exécution de la suite complète de tests A/B,
    la génération des résultats et du rapport.

.EXAMPLE
    .\run_ab_tests.ps1
#>

# Configuration
$ErrorActionPreference = "Stop"
$VenvPath = ".\.venv"
$ScriptsPath = "scripts"
$ResultsPath = "results"

# Afficher le banneau
Write-Host ""
Write-Host "=" * 100
Write-Host " " * 35 + "🧪 LANCEMENT DES TESTS A/B"
Write-Host " " * 20 + "E-Commerce Performance Optimization Project"
Write-Host "=" * 100
Write-Host ""

# Vérifier l'environnement virtuel
if (-not (Test-Path $VenvPath)) {
    Write-Host "❌ Erreur: L'environnement virtuel n'est pas trouvé" -ForegroundColor Red
    Write-Host ""
    Write-Host "Veuillez d'abord configurer l'environnement virtuel:" -ForegroundColor Yellow
    Write-Host "  python -m venv .venv" -ForegroundColor Gray
    Write-Host "  .\.venv\Scripts\Activate" -ForegroundColor Gray
    Write-Host "  pip install -r requirements.txt" -ForegroundColor Gray
    Write-Host ""
    exit 1
}

# Activer l'environnement virtuel
Write-Host "🔧 Activation de l'environnement virtuel..." -ForegroundColor Cyan
& "$VenvPath\Scripts\Activate.ps1"

# Vérifier et installer les dépendances
Write-Host "📦 Vérification des dépendances..." -ForegroundColor Cyan
python -m pip install scipy scikit-learn tabulate -q 2>$null

# Créer le dossier results s'il n'existe pas
if (-not (Test-Path $ResultsPath)) {
    New-Item -ItemType Directory -Path $ResultsPath | Out-Null
}

# Exécuter les tests A/B
Write-Host ""
Write-Host "🚀 Démarrage des tests A/B..." -ForegroundColor Green
Write-Host ""

python "$ScriptsPath\run_ab_tests.py"

# Générer le rapport
Write-Host ""
Write-Host "📄 Génération du rapport..." -ForegroundColor Cyan
Write-Host ""

python "$ScriptsPath\generate_report.py"

# Afficher le résumé final
Write-Host ""
Write-Host "=" * 100
Write-Host "✅ TESTS TERMINÉS AVEC SUCCÈS" -ForegroundColor Green
Write-Host "=" * 100
Write-Host ""

Write-Host "📊 Résultats disponibles dans: $ResultsPath\" -ForegroundColor Green
Write-Host ""
Write-Host "  • ab_test_results.json          - Résultats bruts en JSON"
Write-Host "  • ab_test_summary.csv           - Résumé détaillé en CSV"
Write-Host "  • ab_test_executive_summary.csv - Résumé exécutif"
Write-Host "  • AB_TEST_RAPPORT.md            - Rapport complet en Markdown"
Write-Host ""

Write-Host "💡 Conseil:" -ForegroundColor Yellow
Write-Host "   Ouvrez le rapport pour consulter l'analyse détaillée:" -ForegroundColor Gray
Write-Host "   notepad $ResultsPath\AB_TEST_RAPPORT.md" -ForegroundColor Gray
Write-Host ""

Write-Host "🎯 Prochaines étapes:" -ForegroundColor Cyan
Write-Host "   1. Consulter le rapport des résultats" -ForegroundColor Gray
Write-Host "   2. Analyser les recommandations" -ForegroundColor Gray
Write-Host "   3. Implémenter les changements validés" -ForegroundColor Gray
Write-Host "   4. Monitorer les métriques en production" -ForegroundColor Gray
Write-Host ""
Write-Host "=" * 100
Write-Host ""

# Demander si ouvrir le rapport
$response = Read-Host "Voulez-vous ouvrir le rapport maintenant? (Y/n)"
if ($response -ne 'n' -and $response -ne 'N') {
    if (Test-Path "$ResultsPath\AB_TEST_RAPPORT.md") {
        Start-Process "$ResultsPath\AB_TEST_RAPPORT.md"
    }
}
