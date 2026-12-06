# Dictionnaire des variables

Base principale : `DATA/features/analysis_dataset.csv`

Échantillon : 395 entreprises, 11 secteurs, 26 variables.

## Identification

| Variable | Description |
|---|---|
| ticker | Symbole boursier |
| cik | Identifiant SEC EDGAR |
| company | Nom de l'entreprise |
| sector | Secteur GICS |
| industry | Sous-industrie GICS |

## Indicateurs ESG

| Variable | Description |
|---|---|
| esg_risk | Score global de risque ESG |
| environment_risk | Score de risque environnemental |
| social_risk | Score de risque social |
| governance_risk | Score de risque de gouvernance |
| controversy_score | Score de controverse |
| esg_risk_level | Catégorie de risque ESG |

Un score de risque ESG élevé traduit une exposition plus importante au risque ESG non maîtrisé.

## Performance boursière

| Variable | Description |
|---|---|
| cumulative_return | Rendement cumulé 2020-2025 |
| n_returns | Nombre de rendements journaliers |
| annualized_return | Rendement annualisé géométrique |

## Risque financier

| Variable | Description |
|---|---|
| daily_volatility | Volatilité journalière |
| annualized_volatility | Volatilité annualisée |
| beta | Sensibilité au marché |
| max_drawdown | Perte maximale historique, exprimée négativement |

## Performance ajustée au risque

| Variable | Description |
|---|---|
| mean_excess_return | Rendement excédentaire journalier moyen |
| excess_volatility | Écart-type des rendements excédentaires journaliers |
| sharpe_ratio | Ratio de Sharpe annualisé |
| annualized_alpha | Alpha de Jensen annualisé |

## Fondamentaux financiers

| Variable | Description |
|---|---|
| roa | Rentabilité moyenne des actifs |
| roe | Rentabilité moyenne des capitaux propres |
| leverage | Ratio moyen des passifs sur les actifs |
| firm_size | Moyenne du logarithme naturel des actifs totaux en dollars |

Les ratios comptables sont calculés sur les exercices disponibles entre 2020 et 2025.

## Conventions et limites

- Les rendements et ratios financiers sont exprimés en décimales.
- L'annualisation repose sur 252 séances boursières.
- Les données manquantes ne sont pas imputées.
- La date des scores ESG n'est pas précisément établie.
- La sélection rétrospective des entreprises introduit un risque de biais de survivance.
- L'étude porte sur des associations statistiques et non sur des relations causales.