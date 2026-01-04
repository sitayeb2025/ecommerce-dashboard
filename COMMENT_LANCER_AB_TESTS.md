# 🚀 COMMENT LANCER LES TESTS A/B

## 📑 Table des matières
- [Option 1: PowerShell](#option-1-powershell-recommandé--windows)
- [Option 2: Batch](#option-2-batch-windows)
- [Option 3: Terminal](#option-3-terminaligne-de-commande)
- [Option 4: Dashboard](#option-4-dashboard-streamlit)
- [Résultats générés](#-résultats-générés)
- [Résumé rapide](#-résumé-rapide)
- [Prochaines étapes](#-prochaines-étapes)

---

## Option 1: PowerShell (Recommandé - Windows)
```
Double-cliquez sur:  run_ab_tests.ps1
```
Le script lance automatiquement tout.

## Option 2: Batch (Windows)
```
Double-cliquez sur:  run_ab_tests.bat
```

## Option 3: Terminal/Ligne de commande
```bash
cd C:\Users\utilisateur\ecommerce-dashboard
python scripts/run_ab_tests.py
```

## Option 4: Dashboard Streamlit
```bash
streamlit run app.py
# Puis naviguez à la section "Tests A/B"
```

---

## 📊 Résultats générés

Après exécution, consultez:

1. **Rapport complet:** `results/AB_TEST_RAPPORT.md`
2. **Données JSON:** `results/ab_test_results.json`
3. **Tableau CSV:** `results/ab_test_executive_summary.csv`

---

## ⚡ Résumé rapide

- **Temps d'exécution:** ~1-2 minutes
- **Tests lancés:** 4 (Design, Pricing, CTA, Recommendations)
- **Résultats:** 4 fichiers créés automatiquement
- **Visualisation:** Dashboard Streamlit ou rapport Markdown

## 💡 Prochaines étapes

1. ✅ Exécuter les tests
2. ✅ Consulter le rapport
3. ✅ Analyser les recommandations
4. ✅ Implémenter les changements validés

---

## 🔗 Navigation rapide
[⬆ Retour en haut](#-comment-lancer-les-tests-ab)

**Guide complet:** Voir `docs/README_AB_TESTING.md`
