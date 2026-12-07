import streamlit as st
import plotly.express as px

from utils.data_loader import (
    load_analysis_data,
    ASSETS_DIR
)


# 1. Configuration de la page
st.set_page_config(
    page_title="Risque financier",
    page_icon="📉",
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

df["volatility_pct"] = (
    df["annualized_volatility"] * 100
)

df["drawdown_loss_pct"] = (
    -df["max_drawdown"] * 100
)


# 4. En-tête
st.markdown(
    """
    <div class="dashboard-header">
        <h1>Analyse du risque financier</h1>
        <p>Volatilité, bêta et perte maximale | 2020–2025</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write(
    "Cette page étudie les différentes dimensions "
    "du risque financier et leurs relations "
    "avec les scores de risque ESG."
)


# 5. Filtre sectoriel
st.sidebar.header("Filtres financiers")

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
st.subheader("Indicateurs de risque financier")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Entreprises",
    df_filtered["ticker"].nunique()
)

col2.metric(
    "Volatilité annualisée",
    f'{df_filtered["volatility_pct"].mean():.2f}%'
)

col3.metric(
    "Bêta moyen",
    f'{df_filtered["beta"].mean():.2f}'
)

col4.metric(
    "Perte maximale moyenne",
    f'{df_filtered["drawdown_loss_pct"].mean():.2f}%'
)

st.caption(
    "Moyennes non pondérées des entreprises sélectionnées."
)

with st.expander("Comprendre les indicateurs"):

    st.markdown(
        """
        - **Volatilité annualisée :** mesure l'amplitude
          des fluctuations des rendements boursiers.
        - **Bêta :** mesure la sensibilité des rendements
          d'une entreprise aux variations du marché.
        - **Perte maximale :** mesure la plus forte baisse
          observée entre un sommet et un creux ultérieur.
        """
    )

st.divider()


# 7. Sélection de l'indicateur
st.subheader("Distribution du risque financier")

indicators = {
    "Volatilité annualisée (%)": "volatility_pct",
    "Bêta": "beta",
    "Perte maximale (%)": "drawdown_loss_pct"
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
st.subheader("Comparaison sectorielle")

st.caption(
    "Comparaison des 11 secteurs sur l'échantillon complet."
)

df_sector = (
    df.groupby("sector", as_index=False)
    .agg(
        risk_mean=(variable, "mean"),
        effectif=("ticker", "count")
    )
    .sort_values("risk_mean")
)

fig_sector = px.bar(
    df_sector,
    x="risk_mean",
    y="sector",
    orientation="h",
    color="risk_mean",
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


# 9. Relation entre ESG et risque financier
st.subheader("Relation entre ESG et risque financier")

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


# 10. Classement des entreprises
st.subheader("Classement des entreprises")

ranking = st.radio(
    "Type de classement",
    [
        "Risques les plus élevés",
        "Risques les plus faibles"
    ],
    horizontal=True
)

ascending = ranking == "Risques les plus faibles"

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


# 11. Synthèse
st.subheader("Principaux enseignements")

st.caption(
    "Résultats établis sur l'échantillon complet."
)

st.markdown(
    """
    - Le secteur énergétique présente la volatilité
      moyenne et la perte maximale moyenne les plus élevées.
    - Le secteur technologique présente le bêta moyen
      le plus important.
    - Les corrélations simples entre le risque ESG
      et les indicateurs financiers restent faibles.
    - L'analyse économétrique permet d'approfondir
      ces relations en tenant compte des caractéristiques
      financières et sectorielles.
    """
)

st.caption(
    "Sources : Yahoo Finance, FRED et calculs des auteurs."
)