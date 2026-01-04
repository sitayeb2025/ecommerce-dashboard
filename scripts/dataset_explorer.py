"""
📚 MODULE DE VISUALISATION DES JEUX DE DONNÉES
==============================================

Ce module fournit des utilitaires pour afficher et explorer les jeux de données
du projet e-commerce dans Streamlit.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


class DatasetExplorer:
    """Classe pour explorer et visualiser les jeux de données."""
    
    def __init__(self):
        """Initialiser l'explorateur de données."""
        self.datasets = {}
    
    def display_dataset_overview(self, name, df, description=""):
        """
        Afficher un aperçu complet d'un dataset.
        
        Args:
            name (str): Nom du dataset
            df (pd.DataFrame): Le dataframe
            description (str): Description du dataset
        """
        st.subheader(f"📊 {name}")
        
        if description:
            st.write(description)
        
        # Statistiques principales
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📋 Lignes", f"{len(df):,}")
        with col2:
            st.metric("📏 Colonnes", len(df.columns))
        with col3:
            memory = df.memory_usage(deep=True).sum() / 1024**2
            st.metric("💾 Taille", f"{memory:.2f} MB")
        with col4:
            missing = df.isnull().sum().sum()
            st.metric("⚠️ Valeurs manquantes", missing)
        
        # Onglets d'exploration
        tab1, tab2, tab3, tab4 = st.tabs(["👀 Aperçu", "📈 Types", "📊 Stats", "🔍 Détails"])
        
        with tab1:
            st.write("**Premières lignes:**")
            st.dataframe(df.head(10), use_container_width=True)
        
        with tab2:
            st.write("**Types de données:**")
            type_info = pd.DataFrame({
                'Colonne': df.columns,
                'Type': df.dtypes.astype(str),
                'Non-null': df.count(),
                'Null': df.isnull().sum()
            })
            st.dataframe(type_info, use_container_width=True)
        
        with tab3:
            st.write("**Statistiques numériques:**")
            numeric_stats = df.describe().T
            st.dataframe(numeric_stats, use_container_width=True)
        
        with tab4:
            st.write("**Informations détaillées par colonne:**")
            for col in df.columns:
                with st.expander(f"🔹 {col}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Type:** {df[col].dtype}")
                        st.write(f"**Non-null:** {df[col].count()}/{len(df)}")
                        st.write(f"**Unique:** {df[col].nunique()}")
                    with col2:
                        if df[col].dtype in ['int64', 'float64']:
                            st.write(f"**Min:** {df[col].min()}")
                            st.write(f"**Max:** {df[col].max()}")
                            st.write(f"**Mean:** {df[col].mean():.2f}")
    
    def display_dataset_distributions(self, df, numeric_cols=None):
        """
        Afficher les distributions des colonnes numériques.
        
        Args:
            df (pd.DataFrame): Le dataframe
            numeric_cols (list): Colonnes numériques à visualiser
        """
        if numeric_cols is None:
            numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns[:5]
        
        st.subheader("📈 Distributions des données")
        
        cols = st.columns(min(3, len(numeric_cols)))
        
        for idx, col in enumerate(numeric_cols):
            with cols[idx % len(cols)]:
                fig = px.histogram(
                    df, x=col,
                    title=f"Distribution: {col}",
                    nbins=30,
                    color_discrete_sequence=['#667eea']
                )
                fig.update_layout(
                    height=300,
                    showlegend=False,
                    template='plotly_white'
                )
                st.plotly_chart(fig, use_container_width=True)
    
    def display_correlations(self, df):
        """
        Afficher une matrice de corrélation.
        
        Args:
            df (pd.DataFrame): Le dataframe
        """
        numeric_df = df.select_dtypes(include=['int64', 'float64'])
        
        if len(numeric_df.columns) > 1:
            st.subheader("🔗 Matrice de corrélation")
            
            corr = numeric_df.corr()
            
            fig = px.imshow(
                corr,
                labels=dict(color="Corrélation"),
                x=corr.columns,
                y=corr.columns,
                color_continuous_scale="RdBu_r",
                zmin=-1, zmax=1,
                title="Corrélations entre colonnes numériques"
            )
            fig.update_layout(height=500, width=600)
            st.plotly_chart(fig, use_container_width=True)
    
    def display_categorical_analysis(self, df, categorical_cols=None):
        """
        Afficher l'analyse des colonnes catégorielles.
        
        Args:
            df (pd.DataFrame): Le dataframe
            categorical_cols (list): Colonnes catégorielles à analyser
        """
        if categorical_cols is None:
            categorical_cols = df.select_dtypes(include=['object']).columns[:3]
        
        st.subheader("🏷️ Analyse des catégories")
        
        for col in categorical_cols:
            with st.expander(f"📊 {col}"):
                value_counts = df[col].value_counts().head(10)
                
                fig = px.bar(
                    x=value_counts.values,
                    y=value_counts.index,
                    orientation='h',
                    title=f"Top 10 valeurs: {col}",
                    labels={'x': 'Nombre', 'y': col},
                    color_discrete_sequence=['#ff7f0e']
                )
                fig.update_layout(height=300, template='plotly_white')
                st.plotly_chart(fig, use_container_width=True)
                
                st.write(f"**Total de valeurs uniques:** {df[col].nunique()}")
    
    def display_missing_values(self, df):
        """
        Afficher l'analyse des valeurs manquantes.
        
        Args:
            df (pd.DataFrame): Le dataframe
        """
        missing = df.isnull().sum()
        missing_pct = (df.isnull().sum() / len(df)) * 100
        
        missing_df = pd.DataFrame({
            'Colonne': missing.index,
            'Valeurs manquantes': missing.values,
            'Pourcentage': missing_pct.values
        }).sort_values('Valeurs manquantes', ascending=False)
        
        missing_df = missing_df[missing_df['Valeurs manquantes'] > 0]
        
        if len(missing_df) > 0:
            st.subheader("⚠️ Valeurs manquantes")
            
            fig = px.bar(
                missing_df,
                x='Colonne',
                y='Pourcentage',
                title="Pourcentage de valeurs manquantes par colonne",
                color_discrete_sequence=['#ff6b6b']
            )
            fig.update_layout(height=300, template='plotly_white')
            st.plotly_chart(fig, use_container_width=True)
            
            st.dataframe(missing_df, use_container_width=True)
        else:
            st.success("✅ Aucune valeur manquante détectée!")
    
    def display_data_quality_report(self, df, name="Dataset"):
        """
        Afficher un rapport complet de qualité des données.
        
        Args:
            df (pd.DataFrame): Le dataframe
            name (str): Nom du dataset
        """
        st.subheader(f"🎯 Rapport de qualité: {name}")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            completeness = (1 - df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100
            st.metric("✅ Complétude", f"{completeness:.1f}%")
        
        with col2:
            uniqueness = 1 - (df.duplicated().sum() / len(df))
            st.metric("🔄 Unicité", f"{uniqueness*100:.1f}%")
        
        with col3:
            st.metric("📊 Validité", "À vérifier manuellement")
        
        # Rapport détaillé
        with st.expander("📋 Détails du rapport"):
            st.write("**Duplication:**")
            duplicates = df.duplicated().sum()
            st.write(f"- Lignes dupliquées: {duplicates}")
            
            st.write("**Valeurs manquantes:**")
            missing_total = df.isnull().sum().sum()
            st.write(f"- Total: {missing_total} ({(missing_total/(len(df)*len(df.columns))*100):.2f}%)")
            
            st.write("**Colonnes vides:**")
            empty_cols = df.columns[df.isnull().all()].tolist()
            if empty_cols:
                st.write(f"- {', '.join(empty_cols)}")
            else:
                st.write("- Aucune")


if __name__ == "__main__":
    # Test l'explorateur
    explorer = DatasetExplorer()
    st.write("Module de visualisation des datasets chargé avec succès!")
