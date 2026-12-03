# Documentation des sources de données

## 1. Composition du S&P 500

- **Source :** Wikipedia
- **Lien :** https://en.wikipedia.org/wiki/List_of_S%26P_500_companies
- **Fichier :** `sp500_companies.csv`
- **Collecte :** automatisée avec Python.
- **Granularité :** titre boursier.
- **Utilité :** identification des entreprises, des tickers et des secteurs d'activité.
- **Statut :** à collecter.

Le document `sp500_wikipedia_original.pdf` est conservé comme référence documentaire historique.

## 2. Scores de risque ESG

- **Source :** Kaggle — S&P 500 ESG Risk Ratings.
- **Lien :** https://www.kaggle.com/datasets/pritish509/s-and-p-500-esg-risk-ratings
- **Fichier :** `esg_ratings.csv`
- **Collecte :** téléchargement manuel.
- **Granularité :** entreprise ou titre identifié par son ticker.
- **Utilité :** mesure du risque ESG global et de ses composantes environnementale, sociale et de gouvernance.
- **Statut :** disponible.

## 3. Historiques boursiers

- **Source :** Yahoo Finance.
- **Lien :** https://finance.yahoo.com/
- **Fichier :** `stock_prices.csv`
- **Collecte :** automatisée avec la bibliothèque Python yfinance.
- **Fréquence :** quotidienne.
- **Période envisagée :** 2020-2025.
- **Utilité :** calcul des rendements, de la volatilité et des indicateurs de risque boursier.
- **Statut :** à collecter.

## 4. Fondamentaux financiers

- **Sources envisagées :** SEC EDGAR et Yahoo Finance.
- **Lien :** https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- **Fichier :** `financial_fundamentals.csv`
- **Collecte :** automatisée avec Python.
- **Fréquence envisagée :** annuelle.
- **Utilité :** analyse de la rentabilité, de l'endettement, de la taille et de la structure financière des entreprises.
- **Statut :** à collecter.

## 5. Indice de référence du marché

- **Source :** Yahoo Finance.
- **Fichier :** `market_benchmark.csv`
- **Collecte :** automatisée avec yfinance.
- **Fréquence :** quotidienne.
- **Utilité :** mesure de la performance relative et du risque systématique des entreprises.
- **Statut :** à collecter.

## 6. Taux sans risque

- **Source :** Federal Reserve Economic Data (FRED).
- **Lien :** https://fred.stlouisfed.org/series/DGS3MO
- **Identifiant :** DGS3MO.
- **Fichier :** `risk_free_rate.csv`
- **Collecte :** téléchargement manuel.
- **Fréquence :** quotidienne.
- **Utilité :** calcul des rendements excédentaires et des indicateurs de performance ajustée au risque.
- **Statut :** disponible.

## 7. Précautions méthodologiques

Les données originales sont conservées dans le dossier DATA/raw, sans modification.

La cohérence temporelle, la représentativité de l'échantillon, les valeurs manquantes et les biais de sélection feront l'objet d'un audit spécifique.

La période définitive de l'étude sera déterminée après vérification de la date de référence des scores ESG.

Les conditions d'utilisation et de redistribution des données seront vérifiées avant leur publication.