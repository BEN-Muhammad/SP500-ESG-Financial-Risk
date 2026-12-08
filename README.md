
# ESG Risk, Financial Risk and Stock Market Performance — S&P 500

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Econometrics](https://img.shields.io/badge/Econometrics-Statsmodels-blue)
![ESG](https://img.shields.io/badge/Finance-ESG-2E8B57)
![Status](https://img.shields.io/badge/Status-Dashboard_Deployed-success)

## 1. Présentation du projet

Ce projet collectif s'inscrit dans le cadre du Master 2 Monnaie, Banque, Finance, Assurance (MBFA) — parcours FRIC de l'Université Paris 1 Panthéon-Sorbonne.

Il propose une analyse empirique des relations entre le risque ESG, le risque financier et la performance boursière des entreprises du S&P 500.

À la croisée de la finance responsable, de la finance quantitative, de l'économétrie et de la Data Science, cette étude repose sur une démarche allant de la collecte des données à la restitution interactive des résultats.

## 2. Dashboard interactif

[![Accéder au dashboard](https://img.shields.io/badge/Accéder_au_dashboard-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://sp500-esg-financial-risk.streamlit.app/)

Le dashboard permet d'explorer les données ESG et financières, d'analyser les disparités sectorielles, de consulter les résultats économétriques et de comparer les entreprises.

## 3. Problématique

**Le risque ESG est-il associé au risque financier et à la performance boursière des entreprises du S&P 500 ?**

Deux hypothèses principales structurent notre démarche :

- **H1 :** Un risque ESG élevé est associé à un risque financier plus important.
- **H2 :** Un risque ESG élevé est associé à une performance boursière plus faible.

## 4. Objectifs

- Analyser les caractéristiques des risques ESG.
- Construire des indicateurs de risque et de performance financière.
- Étudier les disparités sectorielles.
- Tester statistiquement et économétriquement les relations entre les dimensions ESG et financières.
- Évaluer la robustesse des résultats.
- Développer un dashboard interactif.
- Formuler des recommandations à destination des investisseurs et des gestionnaires de risques.

## 5. Le projet en quelques chiffres

| Indicateur | Valeur |
|---|---:|
| Entreprises étudiées | 395 |
| Secteurs d'activité | 11 |
| Période d'analyse boursière | 2020–2025 |
| Séances boursières | 1 508 |
| Observations entreprise-date | 595 660 |
| Variables de la base d'analyse | 26 |
| Entreprises dans le modèle principal | 370 |
| Régressions économétriques principales | 18 |
| Notebooks Python | 6 |
| Modules du dashboard | 6 |

## 6. Sources de données

| Données | Source |
|---|---|
| Composition du S&P 500 | [Wikipedia](https://en.wikipedia.org/wiki/List_of_S%26P_500_companies) |
| Scores de risque ESG | [Kaggle](https://www.kaggle.com/datasets/pritish509/s-and-p-500-esg-risk-ratings) |
| Historiques boursiers | [Yahoo Finance](https://finance.yahoo.com/) |
| Fondamentaux financiers | [SEC EDGAR](https://www.sec.gov/edgar) |
| Indice de référence S&P 500 Total Return | Yahoo Finance |
| Taux sans risque à 3 mois | [FRED — DGS3MO](https://fred.stlouisfed.org/series/DGS3MO) |

La documentation des sources et des variables est disponible dans le dossier `DATA/`.

## 7. Méthodologie

### 7.1 Collecte et préparation des données

- Collecte des données auprès de différentes sources.
- Audit des valeurs manquantes, des doublons et de la cohérence temporelle.
- Nettoyage et harmonisation des identifiants.
- Rapprochement des données ESG, boursières et comptables.
- Construction d'un modèle de données en constellation.
- Constitution d'une base d'analyse de 395 entreprises.

### 7.2 Construction des indicateurs

| Dimension | Indicateurs |
|---|---|
| Risque ESG | Score global, environnement, social, gouvernance, controverses |
| Risque financier | Volatilité annualisée, bêta, maximum drawdown |
| Performance boursière | Rendement cumulé, rendement annualisé, ratio de Sharpe, alpha |
| Fondamentaux financiers | ROA, ROE, endettement relatif, taille de l'entreprise |

### 7.3 Analyse exploratoire

- Statistiques descriptives.
- Analyse des distributions.
- Comparaisons sectorielles.
- Visualisation des relations entre les indicateurs ESG et financiers.
- Analyse des corrélations de Pearson et de Spearman.

### 7.4 Analyse statistique et économétrique

- Tests de corrélation de Pearson et de Spearman.
- Tests de Kruskal-Wallis.
- Tests post-hoc de Mann-Whitney.
- Régressions linéaires multiples.
- Introduction progressive des variables de contrôle.
- Prise en compte des effets fixes sectoriels.
- Erreurs standards robustes HC3.
- Correction de Holm pour les comparaisons multiples.

### 7.5 Diagnostics et tests de robustesse

- Test de Breusch-Pagan.
- Analyse de la multicolinéarité (VIF).
- Identification des observations influentes par la distance de Cook.
- Winsorisation aux seuils de 1 % et 99 %.
- Estimations alternatives sans le ROA.
- Comparaison des résultats sur différents échantillons.

## 8. Principaux résultats

### 8.1 Risque ESG et risque financier

Après contrôle de la taille des entreprises, de leur rentabilité économique et de leur secteur d'activité, le risque ESG présente une association positive et statistiquement significative avec les trois indicateurs de risque financier étudiés.

Une augmentation de 10 points du score de risque ESG est associée aux variations suivantes :

| Indicateur | Variation estimée | P-value ajustée (Holm) |
|---|---:|---:|
| Volatilité annualisée | +3,19 points de pourcentage | 0,000032 |
| Bêta | +0,069 | 0,011572 |
| Ampleur du maximum drawdown | +4,36 points de pourcentage | 0,000619 |

Ces résultats restent globalement stables dans les différentes analyses de robustesse.

### 8.2 Risque ESG et performance boursière

Les résultats ne mettent pas en évidence d'association statistiquement significative entre le risque ESG et :

- Le rendement annualisé.
- Le ratio de Sharpe.
- L'alpha annualisé.

### 8.3 Confrontation aux hypothèses

| Hypothèse | Résultat |
|---|---|
| H1 — Risque ESG et risque financier | Soutenue par les résultats |
| H2 — Risque ESG et performance boursière | Non soutenue par les résultats |

Les résultats suggèrent que le risque ESG constitue une dimension complémentaire de l'analyse du risque financier, sans pour autant permettre de conclure à une relation causale ou à une capacité de prédiction des rendements boursiers.

## 9. Fonctionnalités du dashboard

L'application a été développée avec Streamlit et Plotly.

Elle comprend six modules :

| Module | Fonctionnalités |
|---|---|
| Accueil | Présentation du projet, indicateurs clés et synthèse des résultats |
| Analyse ESG | Distribution des scores, dimensions ESG et comparaisons sectorielles |
| Risque financier | Volatilité, bêta et maximum drawdown |
| Performance boursière | Rendements, ratio de Sharpe et alpha |
| Analyse économétrique | Régressions, coefficients, intervalles de confiance et robustesse |
| Comparateur | Comparaison interactive des entreprises et évolution des cours |

Le dashboard intègre également des filtres sectoriels, des graphiques interactifs et des fonctionnalités d'export.

**Accès :** https://sp500-esg-financial-risk.streamlit.app/

## 10. Technologies utilisées

| Domaine | Technologies |
|---|---|
| Programmation | Python 3.12 |
| Environnement | VS Code, Jupyter Notebook |
| Collecte | Requests, yfinance, BeautifulSoup |
| Traitement des données | Pandas, NumPy |
| Statistiques et économétrie | SciPy, Statsmodels |
| Visualisation | Matplotlib, Seaborn, Plotly |
| Application interactive | Streamlit |
| Versionnement | Git, GitHub |
| Déploiement | Streamlit Community Cloud |

## 11. Organisation du projet

```text
SP500-ESG-Financial-Risk/
│
├── DATA/
│   ├── raw/
│   ├── references/
│   ├── processed/
│   ├── integrated/
│   ├── features/
│   ├── sources.md
│   └── data_dictionary.md
│
├── PIPELINE/
│   ├── 01_data_collection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_data_integration.ipynb
│   ├── 04_feature_engineering.ipynb
│   ├── 05_exploratory_data_analysis.ipynb
│   └── 06_econometric_analysis.ipynb
│
├── DASHBOARD/
│   ├── app.py
│   ├── pages/
│   ├── utils/
│   └── assets/
│
├── REPORT/
│   ├── figures/
│   └── tables/
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 12. Installation et exécution locale

### Prérequis

- Python 3.12
- Git
- Visual Studio Code (recommandé)

### 12.1 Cloner le dépôt

```bash
git clone https://github.com/BEN-Muhammad/SP500-ESG-Financial-Risk.git
cd SP500-ESG-Financial-Risk
```

### 12.2 Créer un environnement virtuel

Sous Windows (PowerShell) :

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 12.3 Installer les dépendances

```bash
python -m pip install -r requirements.txt
```

### 12.4 Reproduire les analyses

Exécuter les six notebooks du dossier `PIPELINE/` dans leur ordre numérique.

Certaines données brutes doivent être récupérées manuellement auprès des sources documentées dans `DATA/sources.md`.

Les données intermédiaires et finales sont générées progressivement par les notebooks.

Pour générer le fichier boursier optimisé utilisé par le dashboard après exécution du pipeline :

```bash
python -c "import pandas as pd; df = pd.read_csv('DATA/features/daily_returns.csv', usecols=['date', 'ticker', 'adjusted_close', 'benchmark']); df.to_csv('DATA/features/dashboard_market.csv', index=False)"
```

### 12.5 Lancer le dashboard

```bash
python -m streamlit run DASHBOARD/app.py
```

L'application sera accessible à l'adresse :

http://localhost:8501

Les fichiers de données nécessaires au dashboard et les tables de résultats doivent être présents dans leurs dossiers respectifs.

## 13. Limites méthodologiques

- Utilisation d'une composition du S&P 500 observée postérieurement à la période d'analyse, susceptible d'introduire un biais de survivance et de sélection.
- Absence d'historique longitudinal des scores ESG et de date précise d'observation de ces scores.
- Disponibilité inégale des données comptables.
- Sensibilité potentielle des résultats aux méthodologies de notation ESG.
- Analyse principalement transversale et rétrospective.
- Absence d'identification causale.

Les résultats doivent donc être interprétés comme des associations statistiques et non comme des relations de causalité.

## 14. Perspectives de recherche

- Intégration de données ESG historiques.
- Modélisation économétrique sur données de panel.
- Analyse de la relation entre les dimensions environnementale, sociale et de gouvernance et le risque financier.
- Comparaison de différentes méthodologies de notation ESG.
- Développement de modèles prédictifs de risque financier par Machine Learning.
- Extension de l'étude à d'autres marchés financiers.

## 15. Cadre académique

**Université Paris 1 Panthéon-Sorbonne**

Master 2 Monnaie, Banque, Finance, Assurance — parcours FRIC

Année universitaire 2026–2027

Projet académique collectif.

Les données utilisées restent soumises aux conditions d'utilisation de leurs fournisseurs respectifs.

Les résultats présentés ne constituent pas des recommandations personnalisées d'investissement.

## 16. Statut du projet

- [x] Collecte des données
- [x] Nettoyage et transformation
- [x] Intégration des données
- [x] Construction des indicateurs
- [x] Analyse exploratoire
- [x] Analyse statistique et économétrique
- [x] Tests de robustesse
- [x] Développement du dashboard
- [x] Déploiement sur Streamlit Cloud
- [ ] Finalisation du rapport académique

---

**Finance • ESG • Data Science • Econometrics**
