# 🎓 TUTORIEL STREAMLIT - GUIDE COMPLET POUR DÉBUTANTS

## Bienvenue dans l'univers Streamlit ! 👋

Vous venez de **Tableau** et vous êtes nouveau dans le monde de la **data science**?  
Ce guide vous explique tout de façon simple.

---

## 📚 Table des matières

1. [Qu'est-ce que Streamlit?](#quest-ce-que-streamlit)
2. [Comment ça marche?](#comment-ça-marche)
3. [Structure du code](#structure-du-code)
4. [Explication ligne par ligne](#explication-ligne-par-ligne)
5. [Ajouter vos propres graphiques](#ajouter-vos-propres-graphiques)
6. [Conseils pratiques](#conseils-pratiques)

---

## Qu'est-ce que Streamlit?

### Tableau vs Streamlit

| Aspect | Tableau | Streamlit |
|--------|---------|-----------|
| **Type** | Software de BI | Librairie Python |
| **Installation** | Complexe, payante | Simple, gratuite |
| **Code** | Interface graphique | Script Python |
| **Flexibilité** | Limitée | Illimitée |
| **Apprentissage** | Interface visuelle | Programmer en Python |
| **Coût** | Cher | Gratuit |

### Analogie énergétique

Imaginez vous travailliez dans l'**énergie**:
- **Tableau** = Panneau de contrôle pré-construit et figé
- **Streamlit** = Construire votre propre panneau avec des briques (code Python)

**Avantage Streamlit**: Vous pouvez ajouter ce que vous voulez! 🎨

---

## Comment ça marche?

### Flux d'exécution simple

```
1. Lancer l'app  ➜  streamlit run app.py
    ↓
2. Streamlit exécute le code du haut au bas
    ↓
3. Affiche les résultats dans le navigateur
    ↓
4. Vous modifiez le code
    ↓
5. Rafraîchissement automatique
```

### Exemple ultra-simple

```python
import streamlit as st

# Afficher un titre
st.title("Hello World!")

# Afficher du texte
st.write("Ceci est mon premier dashboard")

# Afficher un nombre
st.metric("Ventes", "1000€")
```

**Résultat**: 
- Titre "Hello World!" en gros
- Texte "Ceci est mon premier dashboard"
- Une métrique "1000€"

---

## Structure du code

Voici la structure de `app.py`:

```python
# 1️⃣ IMPORTS
import streamlit as st
import pandas as pd

# 2️⃣ CONFIGURATION PAGE
st.set_page_config(page_title="Dashboard")

# 3️⃣ CHARGER LES DONNÉES
@st.cache_data
def load_data():
    df = pd.read_csv('data.csv')
    return df

data = load_data()

# 4️⃣ FILTRES (SIDEBAR)
st.sidebar.header("Filtres")
selected = st.sidebar.selectbox("Choisir", data.columns)

# 5️⃣ KPI
st.header("KPIs")
st.metric("Métrique", "123")

# 6️⃣ GRAPHIQUES
st.header("Graphiques")
st.line_chart(data)

# 7️⃣ DONNÉES
st.header("Données")
st.dataframe(data)
```

---

## Explication ligne par ligne

### 🔹 Configuration de page

```python
st.set_page_config(
    page_title="E-Commerce Dashboard",      # Titre dans l'onglet du navigateur
    page_icon="📊",                         # Icône dans l'onglet
    layout="wide"                           # Utiliser toute la largeur (pas "centered")
)
```

**Pourquoi?** 
- `page_title`: C'est ce que vous voyez dans l'onglet Chrome/Firefox
- `layout="wide"`: Donne plus de place aux graphiques

### 🔹 Charger les données

```python
@st.cache_data  # Cache = mémoriser pour éviter de recharger
def load_data():
    events = pd.read_csv('data.csv', sep=';')  # sep=';' car vos CSV utilisent ;
    events['timestamp'] = pd.to_datetime(events['timestamp'])  # Convertir en dates
    return events

events = load_data()
```

**Pourquoi?**
- `@st.cache_data`: Première exécution = charge 1 fois, puis utilise la version en mémoire
- `sep=';'`: Vos fichiers utilisent `;` comme séparateur (pas `,`)
- `pd.to_datetime()`: Convertit les dates (ex: "2015-06-02" devient une véritable date)

### 🔹 Filtres dans la sidebar

```python
st.sidebar.header("🔍 Filtres")  # Titre de la section

date_range = st.sidebar.date_input(
    "Sélectionner une période",                # Label du filtre
    value=(min_date, max_date)                 # Valeur par défaut
)

events_filtered = events[
    (events['timestamp'].dt.date >= date_range[0]) &
    (events['timestamp'].dt.date <= date_range[1])
]
```

**Expliqué simplement**:
- `st.sidebar` = affiche dans la barre à gauche
- `date_input` = widget pour sélectionner des dates
- Les 2 lignes `events[...]` = filtrer les données entre les 2 dates choisies

### 🔹 Afficher les KPIs

```python
col1, col2, col3 = st.columns(3)  # Créer 3 colonnes

with col1:  # Dans la première colonne
    total = len(events_filtered)
    st.metric(
        label="Transactions",         # Titre
        value=f"{total:,}"           # Valeur (avec séparateurs de milliers)
    )
```

**À retenir**:
- `st.columns(3)` = diviser l'écran en 3 parties égales
- `with col1:` = tout ce qui suit va dans la colonne 1
- `st.metric()` = affiche un gros nombre avec titre

### 🔹 Afficher les graphiques

```python
# Préparer les données
daily_sales = events_filtered.groupby(
    events_filtered['timestamp'].dt.date
).size()

# Afficher le graphique
st.line_chart(daily_sales)
```

**Simple**:
- `groupby().size()` = compter par date (transactions par jour)
- `st.line_chart()` = affiche un graphique en courbe

### 🔹 Afficher un tableau

```python
if st.checkbox("Afficher les données brutes"):  # Checkbox = case à cocher
    st.dataframe(events_filtered.head(20))      # Affiche 20 premières lignes
```

**Utile**:
- `st.checkbox()` = pour afficher/masquer sur demande
- `.head(20)` = les 20 premières lignes
- `st.dataframe()` = affiche le tableau de façon élégante

---

## Ajouter vos propres graphiques

### Exemple 1: Top produits (Bar chart)

```python
st.subheader("🏆 Produits les plus vendus")

top_products = events_filtered['itemid'].value_counts().head(10)
st.bar_chart(top_products)
```

### Exemple 2: Ventes par catégorie (Pie chart)

```python
st.subheader("📊 Ventes par catégorie")

category_sales = events_filtered.groupby('category').size()
st.bar_chart(category_sales)  # Streamlit fait aussi des pie charts
```

### Exemple 3: Heatmap des ventes

```python
import plotly.express as px

st.subheader("🔥 Heatmap")

# Préparer les données
heatmap_data = events_filtered.groupby(
    [events_filtered['timestamp'].dt.date, 'itemid']
).size().unstack(fill_value=0)

# Afficher avec Plotly (plus beau que Streamlit natif)
fig = px.imshow(heatmap_data, labels=dict(color="Ventes"))
st.plotly_chart(fig)
```

---

## Widgets disponibles

### 🔹 Entrée utilisateur

```python
# Texte
name = st.text_input("Votre nom?")

# Nombre
age = st.number_input("Votre âge?", min_value=0)

# Sélection simple
choice = st.selectbox("Choisir:", ['Option A', 'Option B'])

# Sélection multiple
choices = st.multiselect("Choisir plusieurs:", ['A', 'B', 'C'])

# Slider
value = st.slider("Choisir une valeur", 0, 100)

# Checkbox
agreed = st.checkbox("J'accepte")

# Date
date = st.date_input("Choisir une date")
```

### 🔹 Affichage

```python
st.title("Titre grande police")              # H1
st.header("Titre moyen")                     # H2
st.subheader("Petit titre")                  # H3
st.write("Texte normal")                     # Paragraphe
st.markdown("**Texte gras**")                # Markdown
st.info("💡 Info")                           # Boîte bleue
st.warning("⚠️ Attention")                   # Boîte orange
st.error("❌ Erreur")                        # Boîte rouge
st.success("✅ Succès")                      # Boîte verte
```

### 🔹 Graphiques

```python
st.line_chart(data)                          # Courbe
st.bar_chart(data)                           # Barres
st.area_chart(data)                          # Aire
st.dataframe(data)                           # Tableau
st.metric("Métrique", 123)                   # Gros nombre
st.write(data)                               # Afficher n'importe quoi
```

---

## Conseils pratiques

### ✅ Bonnes pratiques

```python
# ✅ BON : Cacher la charge
@st.cache_data
def load_data():
    return pd.read_csv('data.csv')

# ❌ MAUVAIS : Recharger à chaque fois
def load_data():
    return pd.read_csv('data.csv')  # Lent!
```

### ✅ Organiser le code

```python
# Toujours : Config → Charge → Filtres → Affichage
st.set_page_config(...)           # 1. Configuration
events = load_data()              # 2. Charger données
selected = st.sidebar.selectbox() # 3. Filtres
st.metric(...)                    # 4. Affichage
```

### ✅ Nommer vos variables clairement

```python
# ✅ BON
events_filtered = events[events['date'] > '2025-01-01']

# ❌ MAUVAIS (confus)
df = df[df['d'] > '2025-01-01']
```

### ✅ Ajouter des commentaires

```python
# Charger les données
events = pd.read_csv('events.csv', sep=';')

# Filtrer par date
events = events[events['date'] > '2025-01-01']
```

---

## Dépannage

### Q: L'app dit "Streamlit is running" mais rien ne s'affiche

**Réponse**: L'app est en cours de chargement. Attendez 5-10 secondes.

### Q: Mon graphique ne s'affiche pas

**Réponse**: Vérifiez que les données ne sont pas vides
```python
st.write(len(data))  # Doit afficher > 0
```

### Q: Je modifie le code mais l'app ne change pas

**Réponse**: 
- Cliquez sur "Rerun" en haut (ou Ctrl+Enter)
- Sinon arrêtez (Ctrl+C) et relancez `streamlit run app.py`

### Q: Comment accéder aux données de mon filtre?

**Réponse**:
```python
selected_date = st.sidebar.date_input("Date?")
filtered = events[events['date'] == selected_date]
# selected_date contient la date choisie par l'utilisateur
```

---

## Ressources

- 📖 [Doc Streamlit officielle](https://docs.streamlit.io/)
- 🎬 [Tutos Streamlit YouTube](https://www.youtube.com/results?search_query=streamlit+tutorial)
- 📚 [Pandas cheatsheet](https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf)
- 💬 [Communauté Streamlit](https://discuss.streamlit.io/)

---

## Prochaines étapes

1. ✅ **Lancez l'app** : `streamlit run app.py`
2. ✅ **Jouez avec les filtres**
3. ✅ **Modifiez un graphique**
4. ✅ **Ajoutez votre propre widget**
5. ✅ **Partagez avec l'équipe**

**Bon apprentissage ! 🚀**
