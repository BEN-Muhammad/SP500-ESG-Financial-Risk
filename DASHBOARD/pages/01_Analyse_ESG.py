import streamlit as st
import plotly.express as px

from utils.data_loader import (
    load_analysis_data,
    ASSETS_DIR
)


# 1. Configuration de la page
st.set_page_config(
    page_title="Analyse ESG",
    page_icon="🌱",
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


# 3. Chargement des données
df = load_analysis_data()


# 4. En-tête
st.markdown(
    """
    <div class="dashboard-header">
        <h1>Analyse du risque ESG</h1>
        <p>Distribution des scores et comparaison sectorielle</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write(
    "Cette page analyse les différences de risque ESG "
    "entre les entreprises et les secteurs du S&P 500. "
    "Un score élevé correspond à un risque ESG plus important."
)


# 5. Filtre sectoriel
st.sidebar.header("Filtres ESG")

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
st.subheader("Indicateurs ESG")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Entreprises",
    df_filtered["ticker"].nunique()
)

col2.metric(
    "Risque ESG moyen",
    f'{df_filtered["esg_risk"].mean():.2f}'
)

col3.metric(
    "Risque ESG médian",
    f'{df_filtered["esg_risk"].median():.2f}'
)

high_risk = df_filtered["esg_risk_level"].isin(
    ["High", "Severe"]
).mean()

col4.metric(
    "Risque élevé ou sévère",
    f"{high_risk:.2%}"
)

st.divider()


# 7. Distribution des scores ESG
st.subheader("Distribution du risque ESG")

left, right = st.columns(2)

with left:

    fig_hist = px.histogram(
        df_filtered,
        x="esg_risk",
        nbins=25,
        title="Distribution des scores ESG",
        color_discrete_sequence=["#0D9488"]
    )

    fig_hist.add_vline(
        x=df_filtered["esg_risk"].mean(),
        line_dash="dash",
        line_color="#DC2626",
        annotation_text="Moyenne"
    )

    fig_hist.update_layout(
        xaxis_title="Score de risque ESG",
        yaxis_title="Nombre d'entreprises",
        bargap=0.05
    )

    st.plotly_chart(
        fig_hist,
        use_container_width=True
    )


with right:

    df_levels = (
        df_filtered["esg_risk_level"]
        .value_counts()
        .rename_axis("Niveau")
        .reset_index(name="Effectif")
    )

    fig_levels = px.pie(
        df_levels,
        names="Niveau",
        values="Effectif",
        hole=0.55,
        title="Répartition des niveaux de risque",
        color="Niveau",
        color_discrete_map={
            "Negligible": "#047857",
            "Low": "#10B981",
            "Medium": "#EAB308",
            "High": "#F97316",
            "Severe": "#DC2626"
        }
    )

    fig_levels.update_traces(
        textinfo="percent+label"
    )

    st.plotly_chart(
        fig_levels,
        use_container_width=True
    )

st.divider()


# 8. Analyse sectorielle
st.subheader("Comparaison sectorielle")

st.caption(
    "Comparaison des 11 secteurs sur l'échantillon complet."
)

df_sector = (
    df.groupby("sector", as_index=False)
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
    title="Score de risque ESG moyen par secteur"
)

fig_sector.update_layout(
    xaxis_title="Score ESG moyen",
    yaxis_title=None,
    coloraxis_showscale=False,
    height=500
)

st.plotly_chart(
    fig_sector,
    use_container_width=True
)

st.divider()


# 9. Analyse des dimensions E, S et G
st.subheader("Décomposition du risque ESG")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Risque environnemental",
    f'{df_filtered["environment_risk"].mean():.2f}'
)

col2.metric(
    "Risque social",
    f'{df_filtered["social_risk"].mean():.2f}'
)

col3.metric(
    "Risque de gouvernance",
    f'{df_filtered["governance_risk"].mean():.2f}'
)

df_dimensions = (
    df.groupby("sector")[
        [
            "environment_risk",
            "social_risk",
            "governance_risk"
        ]
    ]
    .mean()
)

df_dimensions.columns = [
    "Environnement",
    "Social",
    "Gouvernance"
]

fig_heatmap = px.imshow(
    df_dimensions,
    text_auto=".2f",
    aspect="auto",
    color_continuous_scale="YlOrRd",
    title="Dimensions ESG par secteur"
)

fig_heatmap.update_layout(
    xaxis_title=None,
    yaxis_title=None,
    height=500,
    coloraxis_colorbar_title="Risque"
)

st.plotly_chart(
    fig_heatmap,
    use_container_width=True
)

st.divider()


# 10. Classement des entreprises
st.subheader("Classement des entreprises")

ranking = st.radio(
    "Type de classement",
    [
        "Risques ESG les plus élevés",
        "Risques ESG les plus faibles"
    ],
    horizontal=True
)

ascending = ranking == "Risques ESG les plus faibles"

df_ranking = (
    df_filtered[
        [
            "ticker",
            "company",
            "sector",
            "esg_risk",
            "esg_risk_level"
        ]
    ]
    .sort_values(
        "esg_risk",
        ascending=ascending
    )
    .head(10)
)

df_ranking.columns = [
    "Ticker",
    "Entreprise",
    "Secteur",
    "Score ESG",
    "Niveau de risque"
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
    "Constats établis sur l'échantillon complet."
)

st.markdown(
    """
    - Les risques ESG sont principalement faibles ou modérés.
    - Le secteur énergétique présente le risque ESG moyen
      le plus élevé.
    - Le secteur immobilier présente le risque ESG moyen
      le plus faible.
    - Les dimensions environnementale, sociale et de
      gouvernance présentent des profils sectoriels différents.
    """
)

st.caption(
    "Source : base ESG issue de Kaggle. "
    "La date d'évaluation des scores n'est pas documentée."
)