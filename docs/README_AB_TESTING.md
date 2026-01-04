# 🧪 A/B TESTING - GUIDE D'UTILISATION

## 📌 Vue d'ensemble

Cette implémentation de A/B testing permet d'optimiser les performances du site e-commerce en testant différentes variantes de design, tarification, positionnement et recommandations.

## 🚀 Lancement Rapide

### Option 1: PowerShell (Recommandé)
```powershell
.\run_ab_tests.ps1
```

### Option 2: Batch (Windows)
```cmd
run_ab_tests.bat
```

### Option 3: Terminal (Tous systèmes)
```bash
python scripts/run_ab_tests.py
```

### Option 4: Dashboard Streamlit
```bash
streamlit run app.py
# Puis accédez à la section "🧪 Tests A/B"
```

## 📊 Tests Implémentés

### 1. 🎨 Design de Page Produit
- **Variante A:** Layout simple avec liste des produits
- **Variante B:** Nouvelle galerie avec détails améliorés
- **Métrique:** Taux de conversion (%)
- **Hypothèse:** Un meilleur design augmente la conversion de 10%

### 2. 💰 Stratégie de Tarification
- **Variante A:** Prix standard (baseline)
- **Variante B:** Tarification dynamique avec réductions
- **Métrique:** Panier moyen (€)
- **Hypothèse:** La tarification dynamique augmente la valeur des paniers

### 3. 🖱️ Position du Bouton d'Achat
- **Variante A:** Bouton en bas de page
- **Variante B:** Bouton flottant + sticky en haut
- **Métrique:** Taux de clics CTA (%)
- **Hypothèse:** Un bouton visible augmente les clics de 15%

### 4. 📦 Produits Recommandés
- **Variante A:** Sans recommandations
- **Variante B:** Avec recommandations personnalisées
- **Métrique:** Taux d'achat supplémentaire (%)
- **Hypothèse:** Les recommandations augmentent les ventes croisées de 8%

## 📈 Configuration des Tests

| Paramètre | Valeur |
|-----------|--------|
| **Taille d'échantillon** | 5,000 visiteurs par variante |
| **Durée du test** | 30 jours |
| **Seuil de signification (α)** | 0.05 (confiance 95%) |
| **Test statistique** | Chi-square (proportions), T-tests (moyennes) |

## 📁 Structure des Fichiers

```
scripts/
├── run_ab_tests.py      # Script principal d'exécution
├── ab_testing.py        # Moteur de tests A/B
├── ab_analysis.py       # Analyse et visualisation
└── generate_report.py   # Générateur de rapport

results/
├── ab_test_results.json              # Résultats bruts
├── ab_test_summary.csv               # Résumé détaillé
├── ab_test_executive_summary.csv     # Résumé exécutif
└── AB_TEST_RAPPORT.md                # Rapport complet
```

## 📊 Résultats Générés

### 1. **ab_test_results.json**
Format JSON avec tous les résultats détaillés.
Utilité: Intégration avec d'autres outils, analyses futures.

```json
{
  "design": {
    "name": "Design de Page Produit",
    "conversion_rate_a": 2.78,
    "conversion_rate_b": 3.64,
    "improvement": 30.94,
    "p_value": 0.0172,
    "significant": true
  }
}
```

### 2. **ab_test_summary.csv**
Tableau détaillé ouvert dans Excel/Sheets pour comparaison rapide.

### 3. **ab_test_executive_summary.csv**
Résumé pour présentation aux stakeholders.

### 4. **AB_TEST_RAPPORT.md**
Rapport complet en Markdown avec:
- Résumé exécutif
- Méthodologie statistique
- Résultats détaillés par test
- Recommandations d'implémentation
- Impact financier estimé
- Prochaines étapes

## 🎯 Interprétation des Résultats

### ✅ Résultat Significatif (p < 0.05)
- L'amélioration est statistiquement validée
- Confiance: 95%
- **Action:** Implémenter si amélioration > 0%

### ❌ Résultat Non Significatif (p ≥ 0.05)
- Le résultat pourrait être dû au hasard
- **Action:** Continuer le test ou augmenter l'échantillon

### 📈 Amélioration Positive (%)
- La variante B surpasse la variante A
- **Action:** IMPLÉMENTER

### 📉 Amélioration Négative (%)
- La variante A surpasse la variante B
- **Action:** CONSERVER A ou rejeter B

## 💰 Impact Financier

Exemple d'impact estimé (CA annuel: 500k€):

| Test | Amélioration | Impact CA |
|------|-------------|-----------|
| Design | 30.9% | +154,500€ |
| Pricing | 15.6% | +78,000€ |
| CTA | 11.9% | +59,500€ |
| Recommendations | 12.9% | +64,500€ |
| **TOTAL** | **17.8%** | **+89,000€** |

## 🔧 Dépannage

### ❌ "ModuleNotFoundError: scipy"
```bash
python -m pip install scipy
```

### ❌ "Aucun fichier de résultats trouvé"
Assurez-vous que `run_ab_tests.py` a été exécuté avec succès.

### ❌ "streamlit command not found"
```bash
python -m pip install streamlit
```

### ❌ Les tests prennent trop longtemps
Réduisez la taille d'échantillon dans `run_ab_tests.py`:
```python
results = runner.run_all_tests(sample_size=1000)
```

## 📚 Classes Principales

### ABTestScenario
Représente un scénario d'A/B test avec:
- Nom et description
- Variantes A et B
- Métrique mesurée
- Hypothèse

### ABTestRunner
Exécute et analyse les tests A/B:
- Génère les données simulées
- Effectue les tests statistiques
- Exporte les résultats

### ABTestAnalyzer
Analyse et visualise les résultats:
- Crée des graphiques comparatifs
- Génère des tableaux de synthèse
- Produit un rapport en Markdown

## 🔄 Workflow Type

1. **Exécution:** `python scripts/run_ab_tests.py`
2. **Génération:** Résultats créés dans `results/`
3. **Rapport:** `AB_TEST_RAPPORT.md` généré automatiquement
4. **Visualisation:** Résultats affichés dans Streamlit
5. **Implémentation:** Changements validés en production
6. **Monitoring:** Suivi des métriques en temps réel

## 💡 Bonnes Pratiques

✅ **À faire:**
- Définir la taille d'effet attendue avant le test
- Documenter toutes les hypothèses
- Conserver l'historique des tests
- Partager les résultats avec l'équipe
- Itérer rapidement sur les améliorations

❌ **À éviter:**
- Arrêter un test trop tôt
- Modifier le test en cours d'exécution
- Oublier de documenter les résultats
- Négliger les effets secondaires
- Tester trop de variantes simultanément

## 🎓 Ressources

- **Fichier:** `docs/GUIDE_AB_TESTING.md` - Guide détaillé
- **Rapport:** `results/AB_TEST_RAPPORT.md` - Analyse complète
- **Code:** `scripts/` - Implémentation Python
- **Dashboard:** `app.py` - Visualisation Streamlit

## 📞 Support

Pour toute question sur les tests A/B:
1. Consultez la documentation dans `docs/`
2. Vérifiez le rapport généré `results/AB_TEST_RAPPORT.md`
3. Inspectez le code dans `scripts/`

---

**Dernière mise à jour:** janvier 2026
**Version:** 1.0
**Statut:** ✅ Production
