import streamlit as st
import plotly.express as px

from utils.data_loader import (
    load_analysis_data,
    ASSETS_DIR
)


# 1. Configuration de la page
st.set_page_config(
    page_title="Performance boursière",
    page_icon="📈",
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


# 3. Chargement et préparation des données
df = load_analysis_data().copy()

df["return_pct"] = df["annualized_return"] * 100
df["alpha_pct"] = df["annualized_alpha"] * 100
df["cumulative_pct"] = df["cumulative_return"] * 100


# 4. En-tête
st.markdown(
    """
    <div class="dashboard-header">
        <h1>Analyse de la performance boursière</h1>
        <p>Rendement, ratio de Sharpe et alpha | 2020–2025</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write(
    "Cette page analyse la performance boursière "
    "des entreprises du S&P 500 et sa relation "
    "avec les scores de risque ESG."
)


# 5. Filtre sectoriel
st.sidebar.header("Filtres de performance")

sectors = sorted(df["sector"].unique())

selected_sector = st.sidebar.selectbox(
    "Secteur d'activité",
    ["Tous les secteurs"] + sectors
)

if selected_sector == "Tous les secteurs":
    df_filtered = df.copy()
else:
    df_filtered = df[
        df["sector"] == selected_sector
    ].copy()


# 6. Indicateurs clés
st.subheader("Indicateurs de performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Rendement cumulé moyen",
    f'{df_filtered["cumulative_pct"].mean():.2f}%'
)

col2.metric(
    "Rendement annualisé moyen",
    f'{df_filtered["return_pct"].mean():.2f}%'
)

col3.metric(
    "Ratio de Sharpe moyen",
    f'{df_filtered["sharpe_ratio"].mean():.2f}'
)

col4.metric(
    "Alpha annualisé moyen",
    f'{df_filtered["alpha_pct"].mean():.2f}%'
)

st.caption(
    "Moyennes non pondérées des entreprises sélectionnées."
)

with st.expander("Comprendre les indicateurs"):

    st.markdown(
        """
        - **Rendement cumulé :** performance totale
          sur la période étudiée.
        - **Rendement annualisé :** taux de croissance
          annuel équivalent de l'investissement.
        - **Ratio de Sharpe :** rendement excédentaire
          obtenu par unité de risque.
        - **Alpha de Jensen :** performance excédentaire
          par rapport à celle attendue selon le MEDAF.
        """
    )

st.divider()


# 7. Distribution des performances
st.subheader("Distribution des performances boursières")

indicators = {
    "Rendement annualisé (%)": "return_pct",
    "Ratio de Sharpe": "sharpe_ratio",
    "Alpha annualisé (%)": "alpha_pct"
}

selected_indicator = st.selectbox(
    "Indicateur à analyser",
    list(indicators.keys())
)

variable = indicators[selected_indicator]

fig_distribution = px.histogram(
    df_filtered,
    x=variable,
    nbins=25,
    color_discrete_sequence=["#0D9488"],
    title=f"Distribution : {selected_indicator}"
)

fig_distribution.add_vline(
    x=df_filtered[variable].mean(),
    line_dash="dash",
    line_color="#DC2626",
    annotation_text="Moyenne"
)

fig_distribution.update_layout(
    xaxis_title=selected_indicator,
    yaxis_title="Nombre d'entreprises",
    bargap=0.05
)

st.plotly_chart(
    fig_distribution,
    use_container_width=True
)

st.divider()


# 8. Comparaison sectorielle
st.subheader("Performance boursière par secteur")

st.caption(
    "Comparaison des 11 secteurs sur l'échantillon complet."
)

df_sector = (
    df.groupby("sector", as_index=False)
    .agg(
        performance_mean=(variable, "mean"),
        effectif=("ticker", "count")
    )
    .sort_values("performance_mean")
)

fig_sector = px.bar(
    df_sector,
    x="performance_mean",
    y="sector",
    orientation="h",
    color="performance_mean",
    color_continuous_scale="Teal",
    text_auto=".2f",
    hover_data=["effectif"],
    title=f"{selected_indicator} par secteur"
)

fig_sector.update_layout(
    xaxis_title=selected_indicator,
    yaxis_title=None,
    coloraxis_showscale=False,
    height=500
)

st.plotly_chart(
    fig_sector,
    use_container_width=True
)

st.divider()


# 9. Relation entre risque ESG et performance
st.subheader("Relation entre ESG et performance boursière")

fig_scatter = px.scatter(
    df_filtered,
    x="esg_risk",
    y=variable,
    color="sector",
    hover_name="company",
    hover_data=["ticker"],
    title=f"Risque ESG et {selected_indicator}"
)

fig_scatter.update_layout(
    xaxis_title="Score de risque ESG",
    yaxis_title=selected_indicator,
    legend_title="Secteur",
    height=550
)

fig_scatter.update_traces(
    marker=dict(size=9, opacity=0.75)
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True
)


# Corrélations descriptives
pearson = df_filtered["esg_risk"].corr(
    df_filtered[variable],
    method="pearson"
)

spearman = df_filtered["esg_risk"].corr(
    df_filtered[variable],
    method="spearman"
)

col1, col2 = st.columns(2)

col1.metric(
    "Corrélation de Pearson",
    f"{pearson:.3f}"
)

col2.metric(
    "Corrélation de Spearman",
    f"{spearman:.3f}"
)

st.caption(
    "Corrélations descriptives calculées sur les entreprises "
    "sélectionnées, sans contrôle des autres variables."
)

st.divider()


# 10. Relation entre risque et rendement
st.subheader("Couple risque-rendement")

fig_risk_return = px.scatter(
    df_filtered,
    x="annualized_volatility",
    y="annualized_return",
    color="sector",
    hover_name="company",
    hover_data=[
        "ticker",
        "esg_risk",
        "sharpe_ratio"
    ],
    title="Volatilité et rendement annualisés"
)

fig_risk_return.update_layout(
    xaxis_title="Volatilité annualisée",
    yaxis_title="Rendement annualisé",
    legend_title="Secteur",
    height=550
)

fig_risk_return.update_xaxes(
    tickformat=".0%"
)

fig_risk_return.update_yaxes(
    tickformat=".0%"
)

fig_risk_return.update_traces(
    marker=dict(size=9, opacity=0.75)
)

st.plotly_chart(
    fig_risk_return,
    use_container_width=True
)

st.divider()


# 11. Classement des entreprises
st.subheader("Classement des entreprises")

ranking = st.radio(
    "Type de classement",
    [
        "Meilleures performances",
        "Performances les plus faibles"
    ],
    horizontal=True
)

ascending = ranking == "Performances les plus faibles"

df_ranking = (
    df_filtered[
        [
            "ticker",
            "company",
            "sector",
            "esg_risk",
            variable
        ]
    ]
    .sort_values(
        variable,
        ascending=ascending
    )
    .head(10)
)

df_ranking.columns = [
    "Ticker",
    "Entreprise",
    "Secteur",
    "Score ESG",
    selected_indicator
]

st.dataframe(
    df_ranking,
    hide_index=True,
    use_container_width=True
)

st.divider()


# 12. Synthèse
st.subheader("Principaux enseignements")

st.caption(
    "Résultats établis sur l'échantillon complet."
)

st.markdown(
    """
    - Le secteur technologique présente le rendement
      annualisé moyen et le ratio de Sharpe moyen
      les plus élevés.
    - Le secteur énergétique présente l'alpha moyen
      le plus important.
    - Les corrélations entre le risque ESG et les
      indicateurs de performance restent faibles.
    - Les résultats économétriques ne mettent pas
      en évidence d'association statistiquement
      significative entre le risque ESG et la
      performance boursière.
    """
)

st.caption(
    "Sources : Yahoo Finance, FRED et calculs des auteurs."
)