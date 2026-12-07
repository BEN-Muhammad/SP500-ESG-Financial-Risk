"""
Chargement des données du dashboard ESG.
Les chemins sont définis relativement au projet.
"""

from pathlib import Path

import pandas as pd
import streamlit as st


# Répertoires du projet
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "DATA"
FEATURES_DIR = DATA_DIR / "features"

REPORT_DIR = PROJECT_ROOT / "REPORT"
TABLES_DIR = REPORT_DIR / "tables"

ASSETS_DIR = PROJECT_ROOT / "DASHBOARD" / "assets"


@st.cache_data
def load_analysis_data():
    """Charge la base principale des entreprises."""

    return pd.read_csv(
        FEATURES_DIR / "analysis_dataset.csv",
        dtype={"cik": str}
    )


@st.cache_data
def load_daily_returns():
    """Charge les rendements boursiers journaliers."""

    return pd.read_csv(
        FEATURES_DIR / "daily_returns.csv",
        parse_dates=["date"]
    )


@st.cache_data
def load_report_table(name):
    """Charge un tableau de résultats."""

    return pd.read_csv(
        TABLES_DIR / f"{name}.csv"
    )