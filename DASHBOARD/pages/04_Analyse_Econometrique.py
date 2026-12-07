import streamlit as st
import plotly.express as px

from utils.data_loader import (
    load_report_table,
    ASSETS_DIR
)


# 1. Configuration de la page
st.set_page_config(
    page_title="Analyse économétrique",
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


# 3. Chargement des résultats économétriques
df_models = load_report_table(
    "regression_results"
)

df_main = load_report_table(
    "main_regression_results"
)

df_standardized = load_report_table(
    "standardized_coefficients"
)

df_effects = load_report_table(
    "economic_effects"
)

df_hypotheses = load_report_table(
    "hypotheses_results"
)

df_cook = load_report_table(
    "robustness_cook"
)

df_winsor = load_report_table(
    "robustness_winsor"
)

df_roa = load_report_table(
    "robustness_no_roa"
)


# 4. En-tête
st.markdown(
    """
    <div class="dashboard-header">
        <h1>Analyse économétrique</h1>
        <p>Régressions multivariées, significativité
        et robustesse des résultats</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write(
    "Cette analyse étudie les associations entre "
    "le risque ESG, le risque financier et la "
    "performance boursière, en tenant compte "
    "des caractéristiques financières et sectorielles."
)


# 5. Indicateurs clés
st.subheader("Cadre de l'analyse")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Entreprises",
    int(df_main["Observations"].iloc[0])
)

col2.metric(
    "Modèles estimés",
    len(df_models)
)

col3.metric(
    "Variables expliquées",
    df_main["Indicateur"].nunique()
)

col4.metric(
    "Seuil de significativité",
    "5 %"
)

st.caption(
    "Les résultats principaux reposent sur un "
    "échantillon commun de 370 entreprises."
)

st.divider()


# 6. Présentation des modèles
st.subheader("Spécifications économétriques")

tab1, tab2, tab3 = st.tabs(
    ["Modèle M1", "Modèle M2", "Modèle M3"]
)

with tab1:

    st.markdown("**Régression simple**")

    st.latex(
        r"Y_i = \alpha + \beta ESG_i + \varepsilon_i"
    )

    st.write(
        "Association brute entre le risque ESG "
        "et chaque indicateur financier."
    )

with tab2:

    st.markdown("**Contrôles financiers**")

    st.latex(
        r"Y_i = \alpha + \beta ESG_i"
        r" + \gamma_1 Taille_i"
        r" + \gamma_2 ROA_i + \varepsilon_i"
    )

    st.write(
        "Prise en compte de la taille et "
        "de la rentabilité économique des entreprises."
    )

with tab3:

    st.markdown("**Contrôles financiers et sectoriels**")

    st.latex(
        r"Y_i = \alpha + \beta ESG_i"
        r" + \gamma_1 Taille_i"
        r" + \gamma_2 ROA_i"
        r" + \sum_s \delta_s D_{is}"
        r" + \varepsilon_i"
    )

    st.write(
        "Le modèle M3 constitue notre spécification "
        "principale. Il intègre également "
        "les effets fixes sectoriels."
    )

st.caption(
    "Estimations par les moindres carrés ordinaires "
    "avec erreurs standards robustes HC3."
)

st.divider()


# 7. Résultats principaux
st.subheader("Résultats du modèle principal M3")

df_plot = df_standardized.copy()

df_plot["Erreur supérieure"] = (
    df_plot["IC supérieur"]
    - df_plot["Coefficient standardisé"]
)

df_plot["Erreur inférieure"] = (
    df_plot["Coefficient standardisé"]
    - df_plot["IC inférieur"]
)

df_plot["Significativité"] = (
    df_plot["P-value ajustée"]
    .apply(
        lambda p: "Significatif"
        if p < 0.05
        else "Non significatif"
    )
)

fig_coefficients = px.scatter(
    df_plot,
    x="Coefficient standardisé",
    y="Indicateur",
    color="Significativité",
    error_x="Erreur supérieure",
    error_x_minus="Erreur inférieure",
    hover_data=[
        "IC inférieur",
        "IC supérieur",
        "P-value ajustée"
    ],
    color_discrete_map={
        "Significatif": "#0D9488",
        "Non significatif": "#94A3B8"
    },
    title="Coefficients ESG standardisés"
)

fig_coefficients.add_vline(
    x=0,
    line_dash="dash",
    line_color="#64748B"
)

fig_coefficients.update_traces(
    marker=dict(size=13)
)

fig_coefficients.update_layout(
    xaxis_title="Coefficient standardisé",
    yaxis_title=None,
    legend_title=None,
    height=450
)

fig_coefficients.update_yaxes(
    autorange="reversed"
)

st.plotly_chart(
    fig_coefficients,
    use_container_width=True
)

st.caption(
    "Intervalles de confiance individuels à 95 %. "
    "La significativité des coefficients est déterminée "
    "après correction de Holm."
)

st.dataframe(
    df_main[
        [
            "Indicateur",
            "Coefficient ESG",
            "P-value ajustée",
            "R²",
            "Observations"
        ]
    ].round(6),
    hide_index=True,
    use_container_width=True
)

st.divider()


# 8. Comparaison des modèles
st.subheader("Comparaison des modèles M1, M2 et M3")

selected_indicator = st.selectbox(
    "Variable expliquée",
    df_models["Indicateur"].unique()
)

df_comparison = df_models[
    df_models["Indicateur"] == selected_indicator
].copy()

df_comparison["Erreur supérieure"] = (
    df_comparison["IC supérieur"]
    - df_comparison["Coefficient ESG"]
)

df_comparison["Erreur inférieure"] = (
    df_comparison["Coefficient ESG"]
    - df_comparison["IC inférieur"]
)

left, right = st.columns(2)

with left:

    fig_models = px.scatter(
        df_comparison,
        x="Modèle",
        y="Coefficient ESG",
        error_y="Erreur supérieure",
        error_y_minus="Erreur inférieure",
        color="Modèle",
        title="Évolution du coefficient ESG"
    )

    fig_models.add_hline(
        y=0,
        line_dash="dash",
        line_color="#64748B"
    )

    fig_models.update_traces(
        marker=dict(size=13)
    )

    fig_models.update_layout(
        showlegend=False
    )

    st.plotly_chart(
        fig_models,
        use_container_width=True
    )

with right:

    fig_r2 = px.bar(
        df_comparison,
        x="Modèle",
        y="R²",
        text_auto=".3f",
        color_discrete_sequence=["#0D9488"],
        title="Pouvoir explicatif des modèles"
    )

    fig_r2.update_layout(
        yaxis_range=[0, 1]
    )

    st.plotly_chart(
        fig_r2,
        use_container_width=True
    )

st.caption(
    "Le R² mesure le pouvoir explicatif du modèle "
    "dans son ensemble, et non celui du seul risque ESG."
)

st.divider()


# 9. Interprétation économique
st.subheader("Interprétation économique des résultats")

st.write(
    "Variation estimée des indicateurs financiers "
    "associée à une augmentation de 10 points "
    "du score de risque ESG, toutes choses égales "
    "par ailleurs dans le modèle M3."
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

st.dataframe(
    df_effects.round(4),
    hide_index=True,
    use_container_width=True
)

st.caption(
    "Ces variations correspondent à des associations "
    "estimées et non à des effets causaux."
)

st.divider()


# 10. Tests de robustesse
st.subheader("Robustesse des résultats")

st.write(
    "Les résultats principaux sont comparés "
    "à plusieurs spécifications alternatives."
)

tab_cook, tab_winsor, tab_roa = st.tabs(
    [
        "Distance de Cook",
        "Winsorisation",
        "Sans ROA"
    ]
)

with tab_cook:

    st.markdown(
        "**Exclusion des observations influentes**"
    )

    st.write(
        "Les régressions sont réestimées après "
        "exclusion des observations identifiées "
        "par la distance de Cook."
    )

    st.dataframe(
        df_cook.round(6),
        hide_index=True,
        use_container_width=True
    )

with tab_winsor:

    st.markdown(
        "**Winsorisation aux seuils de 1 % et 99 %**"
    )

    st.write(
        "Cette méthode limite l'influence "
        "des valeurs extrêmes."
    )

    st.dataframe(
        df_winsor.round(6),
        hide_index=True,
        use_container_width=True
    )

with tab_roa:

    st.markdown(
        "**Régressions sans contrôle du ROA**"
    )

    st.write(
        "Les modèles alternatifs permettent "
        "d'évaluer la sensibilité des résultats "
        "à la disponibilité des données comptables."
    )

    st.dataframe(
        df_roa.round(6),
        hide_index=True,
        use_container_width=True
    )

st.success(
    "Les associations positives entre le risque ESG "
    "et les trois indicateurs de risque financier "
    "restent significatives dans les analyses de robustesse."
)

st.divider()


# 11. Validation des hypothèses
st.subheader("Validation des hypothèses")

st.dataframe(
    df_hypotheses.round(6),
    hide_index=True,
    use_container_width=True
)

left, right = st.columns(2)

with left:

    st.success(
        "H1 — Risque financier : soutenue"
    )

    st.write(
        "Un risque ESG plus élevé est associé "
        "à une volatilité, un bêta et une perte "
        "maximale plus importants, après contrôle "
        "des caractéristiques financières et sectorielles."
    )

with right:

    st.info(
        "H2 — Performance boursière : non soutenue"
    )

    st.write(
        "Aucune association statistiquement "
        "significative n'est mise en évidence "
        "avec le rendement, le ratio de Sharpe "
        "ou l'alpha."
    )

st.divider()


# 12. Limites méthodologiques
with st.expander("Limites de l'analyse économétrique"):

    st.markdown(
        """
        - Analyse en coupe transversale.
        - Date des scores ESG non documentée.
        - Risque de biais de survivance.
        - Risque de variables omises et d'endogénéité.
        - Disponibilité inégale des données comptables.
        - Absence d'identification causale.
        - Les erreurs standards HC3 ne corrigent pas
          nécessairement la dépendance entre entreprises.
        """
    )

st.caption(
    "Source : notebook 06_econometric_analysis.ipynb "
    "| Calculs des auteurs."
)