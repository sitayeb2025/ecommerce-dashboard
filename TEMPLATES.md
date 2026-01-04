# 📖 TEMPLATES - Commencez à partir de ces exemples

Utilisez ces templates pour ajouter rapidement des graphiques et fonctionnalités à votre app.

---

## 🎨 Template 1: Graphique en courbe simple

Copier-coller ce code dans `app.py`:

```python
st.subheader("📈 Votre titre ici")

# Préparer les données
my_data = events_filtered.groupby('colonne').size()

# Afficher le graphique
st.line_chart(my_data, use_container_width=True)
```

**Résultat**: Graphique en courbe

---

## 📊 Template 2: Graphique en barres

```python
st.subheader("📊 Votre titre ici")

# Préparer les données
my_data = events_filtered['colonne'].value_counts().head(10)

# Afficher le graphique
st.bar_chart(my_data, use_container_width=True)
```

**Résultat**: Top 10 des valeurs

---

## 🎯 Template 3: KPI personnalisé

```python
col1, col2 = st.columns(2)

with col1:
    total = events_filtered['colonne'].count()
    st.metric("Mon KPI", f"{total:,}")

with col2:
    unique = events_filtered['colonne'].nunique()
    st.metric("KPI unique", f"{unique:,}")
```

**Résultat**: 2 métriques côte à côte

---

## 🔍 Template 4: Filtre personnalisé

```python
st.sidebar.subheader("Mes filtres")

# Filtre simple (sélection)
selected_item = st.sidebar.selectbox(
    "Choisir un produit",
    events_filtered['itemid'].unique()
)

# Appliquer le filtre
my_filtered = events_filtered[events_filtered['itemid'] == selected_item]
```

**Résultat**: Nouveau filtre dans la sidebar

---

## 📈 Template 5: Combinaison: Filtre + Graphique

```python
# FILTRE
st.sidebar.subheader("📊 Analyse")
selected_day = st.sidebar.slider("Jour du mois", 1, 31, 15)

# FILTRER
filtered_by_day = events_filtered[
    events_filtered['timestamp'].dt.day == selected_day
]

# AFFICHER
st.subheader(f"Ventes du jour {selected_day}")
daily_data = filtered_by_day.groupby('itemid').size()
st.bar_chart(daily_data)
```

**Résultat**: Filtre + graphique interactif

---

## 💾 Template 6: Afficher un tableau personnalisé

```python
st.subheader("🗂️ Données brutes")

# Sélectionner les colonnes à afficher
columns_to_show = ['timestamp', 'visitorid', 'itemid']
display_data = events_filtered[columns_to_show].head(20)

# Afficher
st.dataframe(display_data, use_container_width=True)

# Afficher le compte
st.caption(f"Affichage de 20 lignes sur {len(events_filtered):,} total")
```

**Résultat**: Tableau propre et centré

---

## 📌 Template 7: Ajouter une section avec titre

```python
st.markdown("---")  # Ligne de séparation
st.header("🏆 Ma nouvelle section")
st.markdown("Description de ma section")

# Ici votre code...
```

**Résultat**: Nouvelle section bien organisée

---

## 🎛️ Template 8: 3 colonnes pour layout

```python
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Métrique 1", "100")

with col2:
    st.metric("Métrique 2", "200")

with col3:
    st.metric("Métrique 3", "300")
```

**Résultat**: 3 KPIs côte à côte

---

## 📊 Template 9: Comparaison avant/après filtre

```python
# Avant filtre
total_before = len(events)
unique_before = events['visitorid'].nunique()

# Après filtre
total_after = len(events_filtered)
unique_after = events_filtered['visitorid'].nunique()

# Afficher
col1, col2 = st.columns(2)

with col1:
    st.metric("Avant filtre", f"{total_before:,}")

with col2:
    st.metric("Après filtre", f"{total_after:,}", 
              delta=f"{total_after - total_before:,}")
```

**Résultat**: Comparaison avec delta

---

## 🔄 Template 10: Graphique qui change selon le filtre

```python
st.subheader("Ventes par statut de client")

# Filtre
period = st.sidebar.slider("Nombre de jours", 1, 30, 7)

# Calculer
filtered = events_filtered[
    events_filtered['timestamp'] > 
    (events_filtered['timestamp'].max() - pd.Timedelta(days=period))
]

# Afficher
data = filtered.groupby('itemid').size().sort_values(ascending=False).head(10)
st.bar_chart(data)
```

**Résultat**: Graphique dynamique selon filtre

---

## 💡 Template 11: Ajouter un info/warning/success

```python
st.info("💡 Ceci est un info")
st.warning("⚠️ Ceci est un avertissement")
st.error("❌ Ceci est une erreur")
st.success("✅ Ceci est un succès")
```

**Résultat**: Boîtes colorées pour communiquer

---

## 🧮 Template 12: Calculer des statistiques

```python
st.subheader("📊 Statistiques")

# Compter
count = len(events_filtered)

# Moyenne
avg = events_filtered['itemid'].nunique()

# Min/Max
transactions_per_visitor = events_filtered.groupby('visitorid').size()
min_trans = transactions_per_visitor.min()
max_trans = transactions_per_visitor.max()

# Afficher
st.write(f"Nombre de transactions: {count:,}")
st.write(f"Produits uniques: {avg:,}")
st.write(f"Min/Max transactions par client: {min_trans} / {max_trans}")
```

**Résultat**: Statistiques descriptives

---

## 🎨 Template 13: Personnaliser les couleurs

```python
import plotly.express as px

st.subheader("Graphique personnalisé avec Plotly")

# Préparer les données
data = events_filtered.groupby('itemid').size().head(5)

# Créer avec Plotly
fig = px.bar(data, title="Top 5 Produits",
             color=data.values,
             color_continuous_scale='viridis')

# Afficher
st.plotly_chart(fig, use_container_width=True)
```

**Résultat**: Graphique coloré et professionnel

---

## 📱 Template 14: Layout responsive

```python
# Pour les petits écrans
if st.session_state.get('mobile', False):
    col = st.columns(1)  # 1 colonne
else:
    col = st.columns(2)  # 2 colonnes

with col[0]:
    st.metric("Métrique 1", "100")

if not st.session_state.get('mobile', False):
    with col[1]:
        st.metric("Métrique 2", "200")
```

**Résultat**: Adapté à la taille de l'écran

---

## 🔌 Template 15: Exporter les données

```python
import csv

st.subheader("Télécharger les données")

# Préparer les données
csv = events_filtered.to_csv(index=False)

# Bouton de téléchargement
st.download_button(
    label="Télécharger en CSV",
    data=csv,
    file_name="events.csv",
    mime="text/csv"
)
```

**Résultat**: Bouton pour télécharger les données

---

## 📝 Comment utiliser ces templates

1. **Copier** le code du template
2. **Coller** dans `app.py` (à la bonne section)
3. **Adapter** les noms de colonnes à vos données
4. **Sauvegarder** (Ctrl+S)
5. **Rerun** l'app (Ctrl+Enter)
6. **Ajuster** si nécessaire

---

## 🎯 Où coller dans app.py?

```python
# Les KPIs vont dans la section "5️⃣ SECTION KPI"

# Les graphiques vont dans la section "6️⃣ SECTION GRAPHIQUES"

# Les filtres vont dans la section "4️⃣ SECTION FILTRES"

# Les nouveaux titres/sections vont n'importe où
# (mais logiquement dans l'ordre)
```

---

## ✨ Tips

- Utilisez `st.subheader()` pour créer des sections
- Utilisez `st.caption()` pour les petits textes
- Utilisez `st.markdown("---")` pour les séparations
- Utilisez `use_container_width=True` pour les graphiques pleins largeur

---

## 🚀 Prêt?

Continuez avec [TUTORIAL_STREAMLIT.md](TUTORIAL_STREAMLIT.md) pour en apprendre plus!

Bon développement! 💙
