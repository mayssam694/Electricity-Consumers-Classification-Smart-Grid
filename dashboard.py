# dashboard.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# -----------------------------
# 1. Fonctions de chargement des données
# -----------------------------

@st.cache_data
def load_aggregated_data():
    """Charge les données finales de l'analyse K-Means (déjà classifiées)."""
    df = pd.read_csv(r"C:\Users\mabro\OneDrive\Desktop\Smart Grid Systems\dataset\dataset\dashboard_data.csv")
    
    # Renommer la colonne de cluster pour compatibilité
    if 'KMeans_Cluster' in df.columns:
        df = df.rename(columns={'KMeans_Cluster': 'cluster_label'})
    
    # Calculer la consommation journalière (pour les alertes)
    df['mean_daily'] = df['total_kwh'] / 730  # ~2 ans de données
    
    return df

@st.cache_data
def load_time_series(lclid):
    return pd.DataFrame()

# -----------------------------
# 2. Chargement initial
# -----------------------------
try:
    df = load_aggregated_data()
except Exception as e:
    st.error(f"❌ Erreur lors du chargement des données : {e}")
    st.stop()

# -----------------------------
# 3. Configuration Streamlit
# -----------------------------
st.set_page_config(page_title="Smart Grid Dashboard", layout="wide")
st.title("📉 Dashboard Smart Grid : Profilage & Tarification Dynamique")
st.markdown("Basé sur le dataset Low Carbon London (LCL) – 1025 compteurs résidentiels")

# Sidebar – Navigation
st.sidebar.header("Navigation")
view_mode = st.sidebar.radio(
    "Choisissez une vue",
    ["📊 Vue générale par cluster", "🔍 Analyse individuelle par compteur", "🧩 Comparaison inter-clusters"]
)

# -----------------------------
# 4. Vue : Générale par cluster
# -----------------------------
if view_mode == "📊 Vue générale par cluster":
    st.header("Vue d'ensemble par cluster")
    
    cluster_id = st.selectbox(
        "Sélectionnez un cluster",
        sorted(df['cluster_label'].unique()),
        format_func=lambda x: f"Cluster {x}"
    )
    
    df_cluster = df[df['cluster_label'] == cluster_id]
    profil_type = df_cluster['profil'].mode()[0]
    
    st.subheader(f"Profil estimé : {profil_type}")
    st.write(f"Nombre de compteurs : {len(df_cluster)}")
    
    # KPIs → UTILISER 'facture_too' AU LIEU DE 'facture_dynamique'
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Facture moyenne (£)", f"£{df_cluster['facture_too'].mean():.2f}")
    col2.metric("Heure de pointe", f"{df_cluster['peak_hour'].mean():.1f}h")
    col3.metric("Weekend Ratio", f"{df_cluster['weekend_ratio'].mean():.2f}")
    col4.metric("Facteur de charge", f"{df_cluster['load_factor'].mean():.3f}")
    
    # Économie potentielle
    econ_moy = df_cluster['economie_potentielle'].mean()
    if econ_moy > 0:
        st.success(f"💰 Économie moyenne possible avec tarification dynamique : £{econ_moy:.2f}")
    else:
        st.warning(f"⚠️ Coût supplémentaire moyen : £{-econ_moy:.2f}")

    # Alertes
    alert_compteurs = df_cluster[df_cluster['crest_factor'] > 8]
    if len(alert_compteurs) > 0:
        st.warning(f"⚠️ {len(alert_compteurs)} compteurs avec pics extrêmes (facteur de crête > 8)")

    facture_elevée = df_cluster[df_cluster['facture_too'] > df_cluster['facture_too'].quantile(0.9)]
    if len(facture_elevée) > 0:
        st.error(f"❗ {len(facture_elevée)} compteurs avec facture très élevée")

    surcout = df_cluster[df_cluster['economie_potentielle'] < 0]
    if len(surcout) > 0:
        st.info(f"💡 {len(surcout)} compteurs paient plus avec ToU → peut-être ajuster leur profil")
    
    # Visualisations
    st.subheader("Distribution des caractéristiques")
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    sns.histplot(df_cluster['total_kwh'], kde=True, ax=axes[0,0])
    axes[0,0].set_title("Consommation totale (kWh)")
    sns.histplot(df_cluster['peak_hour'], kde=True, ax=axes[0,1], bins=24)
    axes[0,1].set_title("Heure de pointe")
    sns.histplot(df_cluster['weekend_ratio'], kde=True, ax=axes[1,0])
    axes[1,0].set_title("Weekend Ratio")
    sns.histplot(df_cluster['crest_factor'], kde=True, ax=axes[1,1])
    axes[1,1].set_title("Facteur de crête")
    plt.tight_layout()
    st.pyplot(fig)

# -----------------------------
# 5. Vue : Analyse individuelle
# -----------------------------
elif view_mode == "🔍 Analyse individuelle par compteur":
    st.header("Profil détaillé d'un compteur")
    
    lclid = st.selectbox("Choisir un compteur", sorted(df['LCLid'].unique()))
    row = df[df['LCLid'] == lclid].iloc[0]
    
    st.subheader(f"Compteur : {lclid} | Cluster {row['cluster_label']} – {row['profil']}")
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Facture ToU (£)", f"£{row['facture_too']:.2f}")  # ✅ 'facture_too'
    col2.metric("Heure pic", f"{row['peak_hour']:.1f}h")
    col3.metric("Load factor", f"{row['load_factor']:.3f}")
    col4.metric("Crest factor", f"{row['crest_factor']:.2f}")
    
    econ = row['economie_potentielle']
    if econ > 0:
        st.success(f"✅ Économie potentielle : £{econ:.2f} avec tarification dynamique")
    else:
        st.error(f"❌ Surcoût potentiel : £{-econ:.2f}")
    
    # Alertes
    if row['crest_factor'] > 8:
        st.warning("⚠️ Pic de consommation extrême détecté")
    if row['load_factor'] < 0.2:
        st.warning("⚡ Faible facteur de charge → usage inefficace")
    if row['mean_daily'] < df['mean_daily'].quantile(0.1):
        st.info("🏠 Consommation très basse → logement peu occupé")
    
    st.subheader("Série temporelle de consommation")
    st.info("⚠️ Les séries temporelles brutes ne sont pas chargées dans cette version.")

# -----------------------------
# 6. Vue : Comparaison inter-clusters
# -----------------------------
elif view_mode == "🧩 Comparaison inter-clusters":
    st.header("Comparaison statistique entre clusters")
    
    metric_options = {
        'Consommation totale (kWh)': 'total_kwh',
        'Facteur de charge': 'load_factor',
        'Heure de pointe': 'peak_hour',
        'Variabilité': 'variability',
        'Facteur de crête': 'crest_factor',
        'Économie potentielle (£)': 'economie_potentielle'
    }
    
    metric_label = st.selectbox("Métrique à comparer", list(metric_options.keys()))
    metric_col = metric_options[metric_label]
    
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.boxplot(data=df, x='cluster_label', y=metric_col, ax=ax, palette="Set2")
    ax.set_title(f"Comparaison de '{metric_label}' entre clusters")
    ax.set_xlabel("Cluster")
    st.pyplot(fig)

# -----------------------------
# 7. Footer
# -----------------------------
st.markdown("---")
st.caption("Dashboard Smart Grid – Projet de classification des consommateurs | Données : Low Carbon London (LCL)")