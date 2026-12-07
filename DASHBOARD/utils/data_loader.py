from pathlib import Path
import pandas as pd
import streamlit as st


# 1. Chemins relatifs du projet
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "DATA"
FEATURES_DIR = DATA_DIR / "features"

REPORT_DIR = PROJECT_ROOT / "REPORT"
TABLES_DIR = REPORT_DIR / "tables"

ASSETS_DIR = PROJECT_ROOT / "DASHBOARD" / "assets"


# 2. Chargement de la base d'analyse
@st.cache_data
def load_analysis_data():

    return pd.read_csv(
        FEATURES_DIR / "analysis_dataset.csv",
        dtype={"cik": str}
    )


# 3. Chargement des données boursières optimisées
@st.cache_data
def load_daily_returns():

    return pd.read_csv(
        FEATURES_DIR / "dashboard_market.csv",
        parse_dates=["date"]
    )


# 4. Chargement des résultats statistiques
@st.cache_data
def load_report_table(name):

    return pd.read_csv(
        TABLES_DIR / f"{name}.csv"
    )