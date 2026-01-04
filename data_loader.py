"""
📊 DATA LOADER - Utilitaires de chargement de données
Gère les fichiers CSV, Excel, les dates, les colonnes et les valeurs manquantes
"""

import pandas as pd
import streamlit as st
import re
from pathlib import Path


def to_snake_case(text):
    """
    Convertir une chaîne en snake_case
    
    Exemples:
        'VisitorID' → 'visitor_id'
        'Transaction ID' → 'transaction_id'
        'event type' → 'event_type'
    """
    # Remplacer les espaces par des underscores
    text = text.replace(' ', '_')
    
    # Insérer un underscore avant les majuscules
    text = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text)
    text = re.sub('([a-z0-9])([A-Z])', r'\1_\2', text)
    
    # Convertir en minuscules
    text = text.lower()
    
    # Nettoyer les underscores multiples
    text = re.sub('_+', '_', text)
    
    return text


def detect_date_columns(df):
    """
    Détecter automatiquement les colonnes de dates
    
    Retourne une liste des noms de colonnes qui ressemblent à des dates
    """
    date_columns = []
    
    for col in df.columns:
        # Chercher les colonnes avec "date", "time", "timestamp" dans le nom
        if any(keyword in col.lower() for keyword in ['date', 'time', 'timestamp']):
            date_columns.append(col)
        # Essayer de convertir et voir si ça marche
        elif df[col].dtype == 'object':
            try:
                pd.to_datetime(df[col], errors='coerce')
                # Si au moins 50% des valeurs peuvent être converties
                if df[col].notna().sum() > 0:
                    converted = pd.to_datetime(df[col], errors='coerce')
                    if converted.notna().sum() / len(df) > 0.5:
                        date_columns.append(col)
            except:
                pass
    
    return date_columns


def convert_date_columns(df, date_columns=None):
    """
    Convertir les colonnes spécifiées en datetime
    
    Si date_columns est None, détecte automatiquement les colonnes de dates
    """
    if df.empty:
        return df
    
    # Détecte automatiquement si pas spécifié
    if date_columns is None:
        date_columns = detect_date_columns(df)
    
    # Convertir chaque colonne
    for col in date_columns:
        if col in df.columns:
            try:
                df[col] = pd.to_datetime(df[col], errors='coerce')
                # Afficher info de conversion
                non_converted = df[col].isna().sum()
                if non_converted > 0:
                    st.warning(f" {non_converted} valeurs dans '{col}' n'ont pas pu être converties en date")
            except Exception as e:
                st.error(f" Erreur lors de la conversion de '{col}': {str(e)}")
    
    return df


def handle_missing_values(df, strategy='describe'):
    """
    Gérer les valeurs manquantes
    
    Stratégies:
    - 'describe': Afficher un rapport des valeurs manquantes
    - 'drop': Supprimer les lignes avec valeurs manquantes
    - 'forward_fill': Remplir avec la valeur précédente
    - 'mean': Remplir avec la moyenne (colonnes numériques)
    """
    missing_count = df.isnull().sum()
    
    if missing_count.sum() == 0:
        st.success("✅ Aucune valeur manquante détectée")
        return df
    
    st.warning(f"⚠️ {missing_count.sum()} valeurs manquantes détectées")
    
    with st.expander("📊 Détails des valeurs manquantes"):
        try:
            missing_df = pd.DataFrame({
                'Colonne': missing_count[missing_count > 0].index,
                'Nombre': missing_count[missing_count > 0].values.astype(int),
                'Pourcentage': (missing_count[missing_count > 0].values / len(df) * 100).round(2)
            })
            st.dataframe(missing_df.astype(str), use_container_width=True)
        except Exception as e:
            st.write(f"Impossible d'afficher les détails: {str(e)}")
    
    if strategy == 'drop':
        st.info("🗑️ Suppression des lignes avec valeurs manquantes")
        df = df.dropna()
    
    elif strategy == 'forward_fill':
        st.info("↗️ Remplissage forward fill")
        df = df.fillna(method='ffill')
    
    elif strategy == 'mean':
        st.info("📊 Remplissage avec la moyenne")
        for col in df.select_dtypes(include=['number']).columns:
            if df[col].isnull().sum() > 0:
                df[col].fillna(df[col].mean(), inplace=True)
    
    return df


@st.cache_data
def load_csv(file_path, sep=';', encoding='utf-8'):
    """
    Charger un fichier CSV avec cache
    
    Args:
        file_path: Chemin vers le fichier CSV
        sep: Séparateur (';', ',', '\t', etc.)
        encoding: Encodage du fichier
    
    Returns:
        DataFrame pandas
    """
    try:
        # Optimisation: utiliser des types de données optimisés et charger en chunks si possible
        # Déterminer les colonnes et types optimisés pour les gros fichiers
        df = pd.read_csv(
            file_path, 
            sep=sep, 
            encoding=encoding,
            low_memory=False  # Éviter les avertissements
        )
        return df
    except UnicodeDecodeError:
        # Essayer avec un autre encodage
        try:
            df = pd.read_csv(
                file_path, 
                sep=sep, 
                encoding='latin-1',
                low_memory=False
            )
            return df
        except Exception as e:
            st.error(f"❌ Erreur de chargement CSV: {str(e)}")
            return None
    except Exception as e:
        st.error(f"❌ Erreur de chargement CSV: {str(e)}")
        return None


@st.cache_data
def load_excel(file_path, sheet_name=0):
    """
    Charger un fichier Excel avec cache
    
    Args:
        file_path: Chemin vers le fichier Excel
        sheet_name: Numéro ou nom de la feuille
    
    Returns:
        DataFrame pandas
    """
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        return df
    except Exception as e:
        st.error(f"❌ Erreur de chargement Excel: {str(e)}")
        return None


@st.cache_data
def load_data(file_path, file_type=None, sep=';', date_columns=None, rename_to_snake=True, missing_strategy=None):
    """
    Fonction principale de chargement de données
    
    Gère automatiquement:
    - Détection du type de fichier (CSV, Excel)
    - Conversion des colonnes de dates
    - Renommage en snake_case
    - Gestion des valeurs manquantes
    
    Args:
        file_path: Chemin vers le fichier
        file_type: Type du fichier ('csv', 'excel', None=auto-détection)
        sep: Séparateur (pour CSV)
        date_columns: Liste des colonnes à convertir en dates (None=auto-détection)
        rename_to_snake: Renommer les colonnes en snake_case?
        missing_strategy: Stratégie pour les valeurs manquantes (None, 'drop', 'forward_fill', 'mean')
    
    Returns:
        DataFrame pandas ou None si erreur
    """
    
    # Auto-détection du type de fichier
    if file_type is None:
        if file_path.endswith('.csv'):
            file_type = 'csv'
        elif file_path.endswith(('.xlsx', '.xls')):
            file_type = 'excel'
        else:
            st.error(f"❌ Type de fichier non reconnu: {file_path}")
            return None
    
    # Charger le fichier
    if file_type.lower() == 'csv':
        df = load_csv(file_path, sep=sep)
    elif file_type.lower() in ['excel', 'xlsx', 'xls']:
        df = load_excel(file_path)
    else:
        st.error(f"❌ Type de fichier non supporté: {file_type}")
        return None
    
    if df is None or df.empty:
        st.error("❌ Le fichier est vide ou n'a pas pu être chargé")
        return None
    
    # Renommer les colonnes en snake_case
    if rename_to_snake:
        st.info(f"🔄 Renommage des colonnes en snake_case")
        old_names = df.columns.tolist()
        new_names = [to_snake_case(col) for col in old_names]
        df.columns = new_names
        
        # Afficher les changements
        if old_names != new_names:
            with st.expander("📋 Voir les changements de noms"):
                rename_df = pd.DataFrame({
                    'Ancien nom': old_names,
                    'Nouveau nom': new_names
                })
                st.dataframe(rename_df, use_container_width=True)
    
    # Convertir les colonnes de dates
    df = convert_date_columns(df, date_columns)
    
    # Gérer les valeurs manquantes
    if missing_strategy:
        df = handle_missing_values(df, strategy=missing_strategy)
    
    return df


def display_data_info(df, title="📊 Informations sur les données"):
    """
    Afficher des informations détaillées sur le DataFrame
    """
    st.subheader(title)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Lignes", f"{len(df):,}")
    
    with col2:
        st.metric("Colonnes", len(df.columns))
    
    with col3:
        missing = df.isnull().sum().sum()
        st.metric("Valeurs manquantes", missing)
    
    with col4:
        memory = df.memory_usage(deep=True).sum() / 1024**2
        st.metric("Taille en mémoire", f"{memory:.2f} MB")
    
    # Types de colonnes
    st.write("**Types de colonnes:**")
    type_counts = df.dtypes.value_counts()
    st.bar_chart(type_counts)
    
    # Statistiques détaillées
    with st.expander("📈 Statistiques complètes"):
        # Convertir les statistiques en types simples pour éviter les erreurs Arrow
        try:
            stats_df = df.describe().astype(str)
            st.dataframe(stats_df, use_container_width=True)
        except Exception as e:
            st.write("Impossible d'afficher les statistiques complètes")


def preview_data(df, rows=5, title="👀 Aperçu des données"):
    """
    Afficher un aperçu du DataFrame
    """
    st.subheader(title)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        try:
            # Convertir les types problématiques en string pour éviter les erreurs Arrow
            display_df = df.head(rows).astype(str)
            st.dataframe(display_df, use_container_width=True)
        except Exception as e:
            st.write(f"Impossible d'afficher le tableau: {str(e)}")
    
    with col2:
        st.caption(f"Affichage de {rows} premières lignes")
        if st.button("🔄 Actualiser", key=f"refresh_{title}"):
            st.rerun()

@st.cache_data
def load_all_datasets():
    """
    Charger tous les datasets du dashboard
    Optimisé avec indicateurs de progression et caching amélioré
    
    Returns:
        tuple: (events, categories, item_properties)
    """
    # Créer un placeholder pour afficher la progression
    progress_placeholder = st.empty()
    
    try:
        # Charger Events
        progress_placeholder.info("⏳ Chargement des transactions (Events)...")
        events = load_data('data/cleaning/events_donnees_nettoyees.csv', sep=';')
        
        # Charger Catégories
        progress_placeholder.info("⏳ Chargement des catégories...")
        categories = load_data('data/cleaning/category_tree_donnees_nettoyees.csv', sep=';')
        
        # Charger Item Properties (optimisé pour gros fichier)
        progress_placeholder.info("⏳ Chargement des propriétés produits (peut prendre du temps)...")
        item_properties = load_data('data/cleaning/item_properties_donnees_nettoyees.csv', sep=';')
        
        # Succès
        progress_placeholder.success("✅ Données chargées avec succès!")
        
        # Clear le message après 2 secondes
        import time
        time.sleep(1)
        progress_placeholder.empty()
        
        return events, categories, item_properties
    
    except Exception as e:
        progress_placeholder.error(f"❌ Erreur lors du chargement: {str(e)}")
        raise


@st.cache_data
def load_events_only():
    """Charger uniquement les données Events (pour optimisation par page)"""
    return load_data('data/cleaning/events_donnees_nettoyees.csv', sep=';')


@st.cache_data
def load_categories_only():
    """Charger uniquement les catégories (pour optimisation par page)"""
    return load_data('data/cleaning/category_tree_donnees_nettoyees.csv', sep=';')


@st.cache_data
def load_item_properties_only():
    """Charger uniquement les propriétés produits (pour optimisation par page)"""
    return load_data('data/cleaning/item_properties_donnees_nettoyees.csv', sep=';')