import streamlit as st
import plotly.express as px

from utils.data_loader import (
    load_analysis_data,
    ASSETS_DIR
)


# 1. Configuration générale
st.set_page_config(
    page_title="ESG & Financial Risk",
    page_icon="📊",
    layout="wide"
)


# 2. Chargement du style graphique
with open(
    ASSETS_DIR / "style.css",
    encoding="utf-8"
) as css:
    st.markdown(
        f"<style>{css.read()}</style>",
        unsafe_allow_html=True
    )


# 3. Fonction de la page d'accueil
def accueil():

    df = load_analysis_data()

    # En-tête
    st.markdown(
        """
        <div class="dashboard-header">
            <h1>ESG & Financial Risk</h1>
            <p>S&P 500 | Analyse financière 2020–2025</p>
            <p>Université Paris 1 Panthéon-Sorbonne
            | Master 2 MBFA - FRIC</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("Problématique")

    st.write(
        "Le risque ESG est-il associé au risque financier "
        "et à la performance boursière des entreprises "
        "du S&P 500 ?"
    )


    # 4. Filtres interactifs
    st.sidebar.header("Filtres d'analyse")

    sectors = sorted(df["sector"].unique())

    selected_sector = st.sidebar.selectbox(
        "Secteur d'activité",
        ["Tous les secteurs"] + sectors
    )

    risk_levels = [
        "Negligible",
        "Low",
        "Medium",
        "High",
        "Severe"
    ]

    risk_labels = {
        "Tous": "Tous les niveaux",
        "Negligible": "Négligeable",
        "Low": "Faible",
        "Medium": "Modéré",
        "High": "Élevé",
        "Severe": "Sévère"
    }

    selected_level = st.sidebar.selectbox(
        "Niveau de risque ESG",
        ["Tous"] + risk_levels,
        format_func=lambda level: risk_labels[level]
    )

    df_filtered = df.copy()

    if selected_sector != "Tous les secteurs":

        df_filtered = df_filtered[
            df_filtered["sector"] == selected_sector
        ]

    if selected_level != "Tous":

        df_filtered = df_filtered[
            df_filtered["esg_risk_level"] == selected_level
        ]

    st.sidebar.divider()

    st.sidebar.caption(
        f'{len(df_filtered)} entreprises sélectionnées '
        f'sur {len(df)}'
    )

    if df_filtered.empty:

        st.warning(
            "Aucune entreprise ne correspond aux filtres."
        )

        st.stop()


    # 5. Indicateurs clés
    st.subheader("Chiffres clés")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Entreprises",
        df_filtered["ticker"].nunique()
    )

    col2.metric(
        "Secteurs",
        df_filtered["sector"].nunique()
    )

    col3.metric(
        "Risque ESG moyen",
        f'{df_filtered["esg_risk"].mean():.2f}'
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Volatilité annualisée",
        f'{df_filtered["annualized_volatility"].mean():.2%}'
    )

    col5.metric(
        "Rendement annualisé",
        f'{df_filtered["annualized_return"].mean():.2%}'
    )

    col6.metric(
        "Ratio de Sharpe moyen",
        f'{df_filtered["sharpe_ratio"].mean():.2f}'
    )

    st.caption(
        "Moyennes non pondérées des entreprises sélectionnées."
    )

    st.divider()


    # 6. Visualisations principales
    st.subheader("Panorama du risque ESG")

    left, right = st.columns(2)

    with left:

        df_levels = (
            df_filtered["esg_risk_level"]
            .value_counts()
            .reindex(risk_levels, fill_value=0)
            .rename_axis("Niveau")
            .reset_index(name="Entreprises")
        )

        df_levels["Niveau"] = (
            df_levels["Niveau"].map(risk_labels)
        )

        fig_levels = px.bar(
            df_levels,
            x="Niveau",
            y="Entreprises",
            color="Niveau",
            text="Entreprises",
            title="Répartition des niveaux de risque ESG",
            color_discrete_map={
                "Négligeable": "#047857",
                "Faible": "#10B981",
                "Modéré": "#EAB308",
                "Élevé": "#F97316",
                "Sévère": "#DC2626"
            }
        )

        fig_levels.update_layout(
            showlegend=False,
            xaxis_title=None,
            yaxis_title="Nombre d'entreprises",
            height=450
        )

        st.plotly_chart(
            fig_levels,
            use_container_width=True
        )


    with right:

        df_sector = (
            df_filtered.groupby("sector", as_index=False)
            .agg(
                esg_mean=("esg_risk", "mean"),
                effectif=("ticker", "count")
            )
            .sort_values("esg_mean")
        )

        fig_sector = px.bar(
            df_sector,
            x="esg_mean",
            y="sector",
            orientation="h",
            color="esg_mean",
            color_continuous_scale="Teal",
            text_auto=".2f",
            hover_data=["effectif"],
            title="Risque ESG moyen par secteur"
        )

        fig_sector.update_layout(
            xaxis_title="Score ESG moyen",
            yaxis_title=None,
            coloraxis_showscale=False,
            height=450
        )

        st.plotly_chart(
            fig_sector,
            use_container_width=True
        )

    st.divider()


    # 7. Principaux résultats économétriques
    st.subheader("Principaux résultats de l'étude")

    st.caption(
        "Résultats du modèle M3 sur 370 entreprises, "
        "avec contrôles financiers et sectoriels. "
        "Ces résultats ne dépendent pas des filtres."
    )

    result1, result2 = st.columns(2)

    with result1:

        st.success(
            "H1 — Risque financier : soutenue"
        )

        st.write(
            "Un risque ESG plus élevé est associé "
            "à une volatilité, un bêta et une perte "
            "maximale plus importants."
        )

    with result2:

        st.info(
            "H2 — Performance boursière : non soutenue"
        )

        st.write(
            "Aucune association statistiquement significative "
            "n'est mise en évidence avec le rendement, "
            "le ratio de Sharpe ou l'alpha."
        )

    st.caption(
        "Erreurs standards robustes HC3 et correction de Holm "
        "au seuil de 5 %."
    )


    # 8. Interprétation économique
    st.subheader(
        "Que représentent 10 points de risque ESG supplémentaires ?"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Volatilité annualisée",
        "+3,19 pts"
    )

    col2.metric(
        "Bêta",
        "+0,069"
    )

    col3.metric(
        "Perte maximale",
        "+4,36 pts"
    )

    st.caption(
        "Associations estimées par le modèle M3, "
        "à caractéristiques financières et sectorielles "
        "comparables. Ces résultats ne sont pas causaux."
    )

    st.divider()


    # 9. Sources et limites
    with st.expander("Sources et limites méthodologiques"):

        st.markdown(
            """
            **Sources de données**

            - Wikipedia : composition du S&P 500.
            - Kaggle : scores de risque ESG.
            - Yahoo Finance : données boursières et benchmark.
            - SEC EDGAR : données financières.
            - FRED : taux sans risque.

            **Limites de l'étude**

            - Date des scores ESG non documentée.
            - Risque de biais de survivance.
            - Disponibilité inégale des données comptables.
            - Analyse des associations, sans identification causale.
            """
        )

    st.divider()

    st.caption(
        "Projet Python | Master 2 MBFA - FRIC "
        "| Paris 1 Panthéon-Sorbonne"
    )


# 10. Configuration du menu de navigation
pages = [

    st.Page(
        accueil,
        title="Accueil",
        icon=":material/home:",
        default=True
    ),

    st.Page(
        "pages/01_Analyse_ESG.py",
        title="Analyse ESG",
        icon=":material/eco:"
    ),

    st.Page(
        "pages/02_Risque_Financier.py",
        title="Risque financier",
        icon=":material/monitoring:"
    ),

    st.Page(
        "pages/03_Performance_Boursiere.py",
        title="Performance boursière",
        icon=":material/trending_up:"
    ),

    st.Page(
        "pages/04_Analyse_Econometrique.py",
        title="Analyse économétrique",
        icon=":material/analytics:"
    ),

    st.Page(
        "pages/05_Comparateur.py",
        title="Comparateur",
        icon=":material/compare_arrows:"
    )

]


# 11. Exécution de la page sélectionnée
navigation = st.navigation(pages)

navigation.run()