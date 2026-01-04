@echo off
REM Lance l'application Streamlit
REM =================================

echo.
echo ========================================
echo    🚀 Lancement du Dashboard Streamlit
echo ========================================
echo.
echo L'application s'ouvrira à: http://localhost:8501
echo.
echo Appuyez sur Ctrl+C pour arrêter
echo.

C:/Users/utilisateur/ecommerce-dashboard/.venv/Scripts/python.exe -m streamlit run app.py

pause
