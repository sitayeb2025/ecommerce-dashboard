"""
💡 EXEMPLES D'UTILISATION - data_loader.py

Ce fichier montre différentes façons d'utiliser le data_loader
Vous pouvez copier-coller ces exemples dans votre code
"""

import streamlit as st
import pandas as pd
from data_loader import (
    load_data, 
    to_snake_case,
    detect_date_columns,
    convert_date_columns,
    handle_missing_values,
    display_data_info,
    preview_data
)

# ============================================================================
# EXEMPLE 1: Chargement simple
# ============================================================================

def example_1_simple_loading():
    """
    Cas d'usage: Charger un fichier CSV basique
    """
    st.header("Exemple 1: Chargement simple")
    
    # Charger
    df = load_data('data/my_file.csv')
    
    if df is not None:
        st.success("✅ Fichier chargé avec succès")
        st.dataframe(df.head())
    else:
        st.error("❌ Erreur lors du chargement")


# ============================================================================
# EXEMPLE 2: Chargement avec exploration
# ============================================================================

def example_2_loading_with_exploration():
    """
    Cas d'usage: Charger ET explorer les données
    """
    st.header("Exemple 2: Chargement avec exploration")
    
    # Charger
    df = load_data('data/transactions.csv', sep=';')
    
    if df is not None:
        # Afficher les infos détaillées
        display_data_info(df, "📊 Données de transactions")
        
        # Afficher un aperçu
        preview_data(df, rows=20)


# ============================================================================
# EXEMPLE 3: Charger Excel
# ============================================================================

def example_3_load_excel():
    """
    Cas d'usage: Charger un fichier Excel
    """
    st.header("Exemple 3: Charger Excel")
    
    # Charger un fichier Excel
    df = load_data(
        'data/sales.xlsx',
        file_type='excel'  # Spécifier le type
    )
    
    if df is not None:
        st.success(f"✅ {len(df):,} lignes chargées")
        display_data_info(df)


# ============================================================================
# EXEMPLE 4: Gestion des dates
# ============================================================================

def example_4_date_handling():
    """
    Cas d'usage: Charger et convertir les colonnes de dates
    """
    st.header("Exemple 4: Gestion des dates")
    
    # Option 1: Auto-détection
    df1 = load_data('data/events.csv')
    st.write("**Option 1: Auto-détection (timestamps detectés automatiquement)**")
    st.dataframe(df1.dtypes)
    
    # Option 2: Spécifier les colonnes
    df2 = load_data(
        'data/events.csv',
        date_columns=['timestamp', 'created_at', 'updated_at']
    )
    st.write("**Option 2: Colonnes spécifiées explicitement**")
    st.dataframe(df2.dtypes)
    
    # Filtrer par date
    if 'timestamp' in df2.columns:
        min_date = df2['timestamp'].min()
        max_date = df2['timestamp'].max()
        st.write(f"Période: {min_date} à {max_date}")


# ============================================================================
# EXEMPLE 5: Renommage en snake_case
# ============================================================================

def example_5_snake_case():
    """
    Cas d'usage: Convertir les noms de colonnes
    """
    st.header("Exemple 5: Renommage en snake_case")
    
    # Sans conversion
    df1 = load_data('data/file.csv', rename_to_snake=False)
    st.write("**Avant: Noms originaux**")
    st.write(df1.columns.tolist())
    
    # Avec conversion
    df2 = load_data('data/file.csv', rename_to_snake=True)
    st.write("**Après: Convertis en snake_case**")
    st.write(df2.columns.tolist())


# ============================================================================
# EXEMPLE 6: Gestion des valeurs manquantes
# ============================================================================

def example_6_missing_values():
    """
    Cas d'usage: Traiter les valeurs manquantes
    """
    st.header("Exemple 6: Valeurs manquantes")
    
    st.subheader("Option 1: Afficher et rien faire")
    df1 = load_data('data/messy.csv', missing_strategy=None)
    
    st.subheader("Option 2: Supprimer les lignes vides")
    df2 = load_data('data/messy.csv', missing_strategy='drop')
    st.write(f"Avant: {len(df1)} lignes → Après: {len(df2)} lignes")
    
    st.subheader("Option 3: Forward fill")
    df3 = load_data('data/messy.csv', missing_strategy='forward_fill')
    st.write(f"Valeurs remplacées avec la valeur précédente")
    
    st.subheader("Option 4: Moyenne")
    df4 = load_data('data/messy.csv', missing_strategy='mean')
    st.write(f"Colonnes numériques remplies avec la moyenne")


# ============================================================================
# EXEMPLE 7: Conversion manuelle
# ============================================================================

def example_7_manual_conversion():
    """
    Cas d'usage: Utiliser les fonctions de conversion séparément
    """
    st.header("Exemple 7: Conversions manuelles")
    
    # Charger sans transformations
    df = load_data('data/raw.csv', rename_to_snake=False)
    
    st.write("**Étape 1: Données brutes**")
    st.dataframe(df.head())
    
    # Convertir manuellement le nom
    st.write("**Étape 2: Convertir les noms**")
    df.columns = [to_snake_case(col) for col in df.columns]
    st.dataframe(df.head())
    
    # Détector les dates
    date_cols = detect_date_columns(df)
    st.write(f"**Étape 3: Dates détectées: {date_cols}**")
    
    # Convertir les dates
    df = convert_date_columns(df, date_cols)
    st.write("**Étape 4: Dates converties**")
    st.dataframe(df.dtypes)


# ============================================================================
# EXEMPLE 8: Pipeline complet
# ============================================================================

def example_8_complete_pipeline():
    """
    Cas d'usage: Pipeline complet de nettoyage
    """
    st.header("Exemple 8: Pipeline complet")
    
    # Charger avec toutes les transformations
    df = load_data(
        'data/dirty_sales.csv',
        file_type='csv',
        sep=';',
        rename_to_snake=True,
        date_columns=['sale_date', 'delivery_date'],
        missing_strategy='drop'
    )
    
    if df is not None:
        st.success("✅ Pipeline complet exécuté")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Lignes", len(df))
        with col2:
            st.metric("Colonnes", len(df.columns))
        with col3:
            st.metric("Valeurs manquantes", df.isnull().sum().sum())
        
        display_data_info(df)
        preview_data(df)


# ============================================================================
# EXEMPLE 9: Charger plusieurs fichiers
# ============================================================================

def example_9_multiple_files():
    """
    Cas d'usage: Charger et combiner plusieurs fichiers
    """
    st.header("Exemple 9: Plusieurs fichiers")
    
    # Charger plusieurs fichiers
    events = load_data('data/events.csv', sep=';')
    users = load_data('data/users.csv', sep=';')
    products = load_data('data/products.csv', sep=';')
    
    if events is not None and users is not None and products is not None:
        st.success(f"✅ Fichiers chargés:")
        st.write(f"- events: {len(events):,} lignes")
        st.write(f"- users: {len(users):,} lignes")
        st.write(f"- products: {len(products):,} lignes")
        
        # Fusionner les données
        if 'user_id' in events.columns and 'id' in users.columns:
            merged = events.merge(users, left_on='user_id', right_on='id', how='left')
            st.write(f"\n**Après fusion events ⨝ users: {len(merged):,} lignes**")


# ============================================================================
# EXEMPLE 10: Filtrage après chargement
# ============================================================================

def example_10_filtering():
    """
    Cas d'usage: Charger et filtrer les données
    """
    st.header("Exemple 10: Filtrage")
    
    # Charger les données
    df = load_data('data/transactions.csv', sep=';', date_columns=['timestamp'])
    
    if df is not None:
        st.write(f"**Total: {len(df):,} transactions**")
        
        # Filtrer par date
        if 'timestamp' in df.columns:
            min_date = df['timestamp'].min()
            max_date = df['timestamp'].max()
            
            date_range = st.date_input("Sélectionner une période", value=(min_date, max_date))
            
            if len(date_range) == 2:
                filtered = df[
                    (df['timestamp'].dt.date >= date_range[0]) &
                    (df['timestamp'].dt.date <= date_range[1])
                ]
                st.write(f"**Après filtrage: {len(filtered):,} transactions**")
                preview_data(filtered)


# ============================================================================
# MENU PRINCIPAL
# ============================================================================

if __name__ == "__main__":
    st.set_page_config(page_title="Data Loader Examples", layout="wide")
    
    st.title("💡 Exemples d'utilisation - data_loader")
    st.markdown("""
        Ce fichier contient 10 exemples d'utilisation du data_loader.
        
        Adaptez ces exemples à votre cas d'usage!
    """)
    
    # Menu des exemples
    examples = {
        "1️⃣ Chargement simple": example_1_simple_loading,
        "2️⃣ Chargement + exploration": example_2_loading_with_exploration,
        "3️⃣ Charger Excel": example_3_load_excel,
        "4️⃣ Gestion des dates": example_4_date_handling,
        "5️⃣ Renommage snake_case": example_5_snake_case,
        "6️⃣ Valeurs manquantes": example_6_missing_values,
        "7️⃣ Conversions manuelles": example_7_manual_conversion,
        "8️⃣ Pipeline complet": example_8_complete_pipeline,
        "9️⃣ Plusieurs fichiers": example_9_multiple_files,
        "🔟 Filtrage": example_10_filtering,
    }
    
    selected = st.sidebar.radio("Choisir un exemple:", list(examples.keys()))
    
    st.markdown("---")
    examples[selected]()
    
    st.markdown("---")
    st.info("""
        💡 **Conseil**: Copiez les fonctions qui vous intéressent dans votre code!
        
        Consultez [GUIDE_DATA_LOADER.md](GUIDE_DATA_LOADER.md) pour plus de détails.
    """)
