# ========================================
# 🚀 Lancer l'application Streamlit
# ========================================

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   🚀 Lancement du Dashboard Streamlit" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "L'application s'ouvrira à: " -NoNewline
Write-Host "http://localhost:8501" -ForegroundColor Green
Write-Host ""
Write-Host "Appuyez sur " -NoNewline
Write-Host "Ctrl+C" -ForegroundColor Yellow -NoNewline
Write-Host " pour arrêter"
Write-Host ""

# Changer vers le répertoire du projet
Set-Location "c:\Users\utilisateur\ecommerce-dashboard"

# Lancer Streamlit
& "c:/Users/utilisateur/ecommerce-dashboard/.venv/Scripts/python.exe" -m streamlit run app.py
