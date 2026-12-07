import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import (
    load_analysis_data,
    load_daily_returns,
    ASSETS_DIR
)


# 1. Configuration de la page
st.set_page_config(
    page_title="Comparateur d'entreprises",
    page_icon="🔎",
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
df = load_analysis_data().copy()

df_daily = load_daily_returns()


# 4. En-tête
st.markdown(
    """
    <div class="dashboard-header">
        <h1>Comparateur d'entreprises</h1>
        <p>Analyse comparative ESG, risque et performance</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write(
    "Sélectionnez plusieurs entreprises pour comparer "
    "leurs caractéristiques ESG, leurs risques financiers "
    "et leurs performances boursières."
)


# 5. Sélection des entreprises
st.sidebar.header("Paramètres de comparaison")

company_labels = {
    row["ticker"]: f'{row["company"]} ({row["ticker"]})'
    for _, row in df.iterrows()
}

default_tickers = [
    ticker for ticker in ["AAPL", "MSFT", "NVDA"]
    if ticker in company_labels
]

selected_tickers = st.sidebar.multiselect(
    "Entreprises à comparer",
    options=sorted(company_labels.keys()),
    default=default_tickers,
    format_func=lambda ticker: company_labels[ticker],
    max_selections=5
)

if len(selected_tickers) < 2:

    st.info(
        "Sélectionnez au moins deux entreprises "
        "pour effectuer une comparaison."
    )

    st.stop()

df_selected = df[
    df["ticker"].isin(selected_tickers)
].copy()


# Couleurs identiques pour chaque entreprise
palette = [
    "#2563EB",
    "#0D9488",
    "#DC2626",
    "#9333EA",
    "#EA580C"
]

company_colors = dict(
    zip(selected_tickers, palette)
)

company_colors["S&P 500 TR"] = "#64748B"


# 6. Présentation des entreprises
st.subheader("Entreprises sélectionnées")

columns = st.columns(len(selected_tickers))

for column, ticker in zip(columns, selected_tickers):

    company = df_selected[
        df_selected["ticker"] == ticker
    ].iloc[0]

    with column:

        st.metric(
            ticker,
            f'{company["esg_risk"]:.2f}',
            help="Score de risque ESG"
        )

        st.markdown(f'**{company["company"]}**')

        st.caption(company["sector"])

        st.caption(
            f'Risque ESG : {company["esg_risk_level"]}'
        )

st.divider()


# 7. Comparaison ESG
st.subheader("Comparaison des risques ESG")

left, right = st.columns(2)

with left:

    fig_esg = px.bar(
        df_selected,
        x="ticker",
        y="esg_risk",
        color="ticker",
        color_discrete_map=company_colors,
        text_auto=".2f",
        title="Score de risque ESG global"
    )

    fig_esg.update_layout(
        xaxis_title=None,
        yaxis_title="Score ESG",
        showlegend=False
    )

    st.plotly_chart(
        fig_esg,
        use_container_width=True
    )

with right:

    df_dimensions = df_selected.melt(
        id_vars=["ticker"],
        value_vars=[
            "environment_risk",
            "social_risk",
            "governance_risk"
        ],
        var_name="Dimension",
        value_name="Score"
    )

    df_dimensions["Dimension"] = (
        df_dimensions["Dimension"].replace({
            "environment_risk": "Environnement",
            "social_risk": "Social",
            "governance_risk": "Gouvernance"
        })
    )

    fig_dimensions = px.bar(
        df_dimensions,
        x="Dimension",
        y="Score",
        color="ticker",
        color_discrete_map=company_colors,
        barmode="group",
        text_auto=".2f",
        title="Comparaison des dimensions E, S et G"
    )

    fig_dimensions.update_layout(
        xaxis_title=None,
        yaxis_title="Score de risque",
        legend_title="Entreprise"
    )

    st.plotly_chart(
        fig_dimensions,
        use_container_width=True
    )

st.caption(
    "Un score ESG élevé correspond à un risque "
    "extra-financier plus important."
)

st.divider()


# 8. Comparaison du risque financier
st.subheader("Comparaison des risques financiers")

df_selected["volatility_pct"] = (
    df_selected["annualized_volatility"] * 100
)

df_selected["drawdown_loss_pct"] = (
    -df_selected["max_drawdown"] * 100
)

risk_indicators = {
    "Volatilité annualisée (%)": "volatility_pct",
    "Bêta": "beta",
    "Perte maximale (%)": "drawdown_loss_pct"
}

columns = st.columns(3)

for column, (label, variable) in zip(
    columns,
    risk_indicators.items()
):

    with column:

        fig_risk = px.bar(
            df_selected,
            x="ticker",
            y=variable,
            color="ticker",
            color_discrete_map=company_colors,
            text_auto=".2f",
            title=label
        )

        fig_risk.update_layout(
            showlegend=False,
            xaxis_title=None,
            yaxis_title=label
        )

        st.plotly_chart(
            fig_risk,
            use_container_width=True
        )

st.divider()


# 9. Comparaison des performances
st.subheader("Comparaison des performances boursières")

df_selected["return_pct"] = (
    df_selected["annualized_return"] * 100
)

df_selected["alpha_pct"] = (
    df_selected["annualized_alpha"] * 100
)

performance_indicators = {
    "Rendement annualisé (%)": "return_pct",
    "Ratio de Sharpe": "sharpe_ratio",
    "Alpha annualisé (%)": "alpha_pct"
}

columns = st.columns(3)

for column, (label, variable) in zip(
    columns,
    performance_indicators.items()
):

    with column:

        fig_performance = px.bar(
            df_selected,
            x="ticker",
            y=variable,
            color="ticker",
            color_discrete_map=company_colors,
            text_auto=".2f",
            title=label
        )

        fig_performance.update_layout(
            showlegend=False,
            xaxis_title=None,
            yaxis_title=label
        )

        st.plotly_chart(
            fig_performance,
            use_container_width=True
        )

st.divider()


# 10. Evolution boursière en base 100
st.subheader("Évolution boursière comparée")

st.write(
    "Comparaison de l'évolution d'un investissement "
    "initial de 100 dans chaque entreprise et "
    "dans l'indice S&P 500 Total Return."
)

min_date = df_daily["date"].min().date()
max_date = df_daily["date"].max().date()

selected_period = st.slider(
    "Période de comparaison",
    min_value=min_date,
    max_value=max_date,
    value=(min_date, max_date),
    format="DD/MM/YYYY"
)

# Choix de l'échelle de visualisation
scale = st.radio(
    "Échelle de visualisation",
    ["Linéaire", "Logarithmique"],
    horizontal=True
)

start_date = pd.Timestamp(selected_period[0])
end_date = pd.Timestamp(selected_period[1])

df_evolution = df_daily[
    df_daily["ticker"].isin(selected_tickers)
    & df_daily["date"].between(
        start_date,
        end_date
    )
].copy()

df_evolution = df_evolution.sort_values(
    ["ticker", "date"]
)

if df_evolution.empty:

    st.warning(
        "Aucune donnée boursière disponible "
        "sur cette période."
    )

else:

    # Normalisation des cours en base 100
    df_evolution["base_100"] = (
        df_evolution.groupby("ticker")["adjusted_close"]
        .transform(lambda x: x / x.iloc[0] * 100)
    )

    # Construction du benchmark
    df_benchmark = (
        df_evolution[["date", "benchmark"]]
        .drop_duplicates(subset="date")
        .sort_values("date")
        .copy()
    )

    df_benchmark["base_100"] = (
        df_benchmark["benchmark"]
        / df_benchmark["benchmark"].iloc[0]
        * 100
    )

    df_benchmark["ticker"] = "S&P 500 TR"

    # Regroupement des séries
    df_chart = pd.concat(
        [
            df_evolution[
                ["date", "ticker", "base_100"]
            ],
            df_benchmark[
                ["date", "ticker", "base_100"]
            ]
        ],
        ignore_index=True
    )

    # Construction du graphique
    fig_evolution = px.line(
        df_chart,
        x="date",
        y="base_100",
        color="ticker",
        color_discrete_map=company_colors,
        title="Évolution des investissements en base 100"
    )

    fig_evolution.update_traces(
        line=dict(width=2)
    )

    fig_evolution.update_traces(
        selector=dict(name="S&P 500 TR"),
        line=dict(
            color="#64748B",
            dash="dash",
            width=3
        )
    )

    fig_evolution.update_layout(
        xaxis_title=None,
        yaxis_title="Valeur de l'investissement",
        legend_title="Actif",
        hovermode="x unified",
        yaxis_type=(
            "log"
            if scale == "Logarithmique"
            else "linear"
        ),
        height=550
    )

    st.plotly_chart(
        fig_evolution,
        use_container_width=True
    )

st.caption(
    "L'échelle logarithmique facilite la comparaison "
    "des évolutions relatives entre les entreprises."
)

st.caption(
    "La période sélectionnée modifie uniquement "
    "le graphique d'évolution boursière. "
    "Les autres indicateurs restent calculés "
    "sur la période complète 2020–2025."
)

st.divider()


# 11. Tableau comparatif
st.subheader("Tableau comparatif des entreprises")

df_comparison = df_selected[
    [
        "ticker",
        "company",
        "sector",
        "esg_risk",
        "environment_risk",
        "social_risk",
        "governance_risk",
        "volatility_pct",
        "beta",
        "drawdown_loss_pct",
        "return_pct",
        "sharpe_ratio",
        "alpha_pct",
        "roa",
        "roe",
        "leverage"
    ]
].copy()

df_comparison["roa"] *= 100
df_comparison["roe"] *= 100
df_comparison["leverage"] *= 100

df_comparison.columns = [
    "Ticker",
    "Entreprise",
    "Secteur",
    "Score ESG",
    "Environnement",
    "Social",
    "Gouvernance",
    "Volatilité (%)",
    "Bêta",
    "Perte maximale (%)",
    "Rendement annualisé (%)",
    "Sharpe",
    "Alpha (%)",
    "ROA (%)",
    "ROE (%)",
    "Passifs / Actifs (%)"
]

st.dataframe(
    df_comparison.round(2),
    hide_index=True,
    use_container_width=True
)

st.caption(
    "Les ratios comptables correspondent aux moyennes "
    "des années disponibles sur la période étudiée. "
    "Les valeurs manquantes ne sont pas imputées."
)


# 12. Export du tableau
csv = df_comparison.round(4).to_csv(
    index=False,
    sep=";",
    decimal=","
).encode("utf-8-sig")

st.download_button(
    label="Télécharger la comparaison (CSV)",
    data=csv,
    file_name="comparaison_entreprises_esg.csv",
    mime="text/csv"
)

st.divider()


# 13. Précautions d'interprétation
st.subheader("Précautions d'interprétation")

st.markdown(
    """
    - Les performances passées ne garantissent pas
      les performances futures.
    - Les scores ESG ne constituent pas à eux seuls
      une recommandation d'investissement.
    - Les comparaisons reposent sur des données historiques
      et des scores ESG dont la date n'est pas documentée.
    """
)

st.caption(
    "Sources : Kaggle, Yahoo Finance, SEC EDGAR, "
    "FRED et calculs des auteurs."
)