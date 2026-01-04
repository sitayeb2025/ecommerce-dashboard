# 🚀 QUICKSTART - Démarrage rapide en 5 minutes

## Étape 1️⃣ : Vérifier que Streamlit est installé

```bash
python -c "import streamlit; print(streamlit.__version__)"
```

**Vous devez voir**: `1.52.2` ou similaire (version de Streamlit)

Si vous voyez une erreur, installez Streamlit:
```bash
pip install -r requirements.txt
```

---

## Étape 2️⃣ : Lancer l'application

### Option A: Avec PowerShell (Recommandé Windows)
```bash
.\run.ps1
```

### Option B: Avec Command Prompt
```bash
run.bat
```

### Option C: Manuel
```bash
streamlit run app.py
```

---

## Étape 3️⃣ : Accédez au dashboard

Votre navigateur devrait s'ouvrir automatiquement sur:
```
http://localhost:8501
```

Si ce n'est pas le cas, ouvrez manuellement ce lien.

---

## Étape 4️⃣ : Explorez!

✅ Utilisez les **filtres** à gauche  
✅ Consultez les **KPIs** en haut  
✅ Analysez les **graphiques**  
✅ Cochez "Afficher les données brutes"

---

## Étape 5️⃣ : Modifier le code (Mode développement)

Ouvrez `app.py` dans VS Code et modifiez-le. L'app se **recharge automatiquement**!

**Exemple**: Changez le titre
```python
st.title("📊 Mon Dashboard E-Commerce")  # Modifiez ceci
```

Cliquez sur "Rerun" ou Ctrl+Enter dans le navigateur.

---

## ⚠️ Dépannage rapide

### L'app dit "No module named 'streamlit'"
```bash
pip install streamlit pandas numpy
```

### L'app charge indéfiniment
Attendez 10-15 secondes, c'est normal la première fois.

### Les graphiques ne s'affichent pas
Vérifiez que les fichiers CSV sont dans `data/cleaning/`

### Je veux arrêter l'app
Appuyez sur **Ctrl+C** dans le terminal.

---

## 📚 Prochaines étapes

Une fois l'app lancée:

1. **Lire** → [TUTORIAL_STREAMLIT.md](TUTORIAL_STREAMLIT.md) pour comprendre le code
2. **Améliorer** → Ajoutez vos propres graphiques
3. **Planifier** → Consultez [PLAN_DEVELOPPEMENT.md](PLAN_DEVELOPPEMENT.md)

---

## 💡 Tips & Tricks

### 🔄 Recharger les données
Si vous modifiez les CSV, videz le cache:
- Redémarrez Streamlit (Ctrl+C puis `streamlit run app.py`)

### 🌐 Accéder depuis un autre ordinateur
Lancez avec:
```bash
streamlit run app.py --server.address=0.0.0.0
```
Puis accédez depuis un autre PC sur: `http://[VOTRE_IP]:8501`

### 📊 Augmenter la taille du cache
Modifiez `app.py`:
```python
@st.cache_data(ttl=3600)  # Cache pendant 1 heure
def load_data():
    ...
```

---

## ✅ Vérification

L'app fonctionne si vous voyez:

- ✅ Titre "📊 E-Commerce Dashboard"
- ✅ Filtres à gauche (date)
- ✅ 4 KPIs (Transactions, Clients, Produits, Transactions/Jour)
- ✅ 2 graphiques (Transactions par jour, Top produits)
- ✅ Option "Afficher les données brutes"
- ✅ Footer avec la date/heure actuelle

---

## 🎯 Maintenant quoi?

**Vous êtes prêt!** 🚀

Consultez le [README_APP.md](README_APP.md) pour approfondir.

Besoin d'aide? Lisez le [TUTORIAL_STREAMLIT.md](TUTORIAL_STREAMLIT.md).

**Bon dashboard! 🎉**
