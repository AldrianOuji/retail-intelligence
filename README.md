# Retail Intelligence: End-to-End Retail Analytics & Customer Intelligence

An end-to-end retail analytics project using the **UCI Online Retail II dataset**, combining PostgreSQL, SQL, Python, machine learning, and Power BI to transform transactional data into actionable business intelligence.

**Repository:** [GitHub – Retail Intelligence](https://github.com/AldrianOuji/retail-intelligence)

---

## 1. Project Overview

Retail businesses generate large volumes of transactional data, but raw sales records alone do not provide sufficient insight into customer behaviour, product relationships, retention risks, or future revenue performance.

This project develops a retail intelligence solution that processes historical transaction data, builds analytical datasets, applies customer and product analytics, and presents business insights through an interactive Power BI dashboard.

The objective is to support better decisions around:

- Revenue and sales performance.
- Product performance and purchasing relationships.
- Customer value and segmentation.
- Customer retention and churn risk.
- Revenue forecasting and growth opportunities.

## 2. Dataset

**Source:** [UCI Machine Learning Repository – Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

The dataset contains transactions from a UK-based online retail business across two source sheets:

- Year 2009–2010
- Year 2010–2011

**Original dataset:** 1,067,371 transaction records.

The project preserves the source-sheet identity when processing transactions to avoid incorrectly merging invoice numbers that occur in both sheets.

## 3. Technical Stack

| Technology | Application |
|---|---|
| PostgreSQL | Data storage, transformation, validation and analysis |
| SQL | Data staging, cleaning, analytical views and business queries |
| Python | Data processing, feature engineering and machine learning |
| Pandas & NumPy | Data manipulation and numerical analysis |
| Scikit-learn | Customer clustering and model evaluation |
| Statsmodels | Time-series forecasting |
| Mlxtend | Market basket analysis and association rules |
| JupyterLab | Interactive development and analysis |
| Power BI | Interactive dashboards, data modelling and DAX |

## 4. Project Workflow

### Phase 1 — Data Staging

- Imported the original Excel workbook into PostgreSQL.
- Preserved source-sheet information.
- Established the raw transaction staging table.
- Profiled the source data and assessed data quality.

### Phase 2 — Data Cleaning

- Identified cancellations and negative quantities.
- Classified non-sales transaction records.
- Evaluated missing customer identifiers and descriptions.
- Identified duplicate and reversed transaction records.
- Created validation checks and cleaning audit records.
- Produced a cleaned analytical transaction dataset.

### Phase 3 — SQL Analytics

Developed analytical views and queries for:

- Revenue and sales performance.
- Product and country performance.
- Customer purchasing behaviour.
- RFM customer segmentation.
- Customer lifetime value.
- Monthly customer retention.
- Market basket analysis.
- Customer clustering.
- Revenue forecasting.

### Phase 4 — Customer and Product Intelligence

Applied analytical techniques to investigate:

- Customer recency, frequency and monetary value.
- High-value and low-value customer groups.
- Customer retention patterns and potential churn risks.
- Product combinations and association opportunities.
- Historical sales patterns and future revenue.

### Phase 5 — Forecasting and Model Evaluation

Developed and evaluated multiple forecasting approaches:

- Naive forecasting.
- Moving average forecasting.
- Simple exponential smoothing.

Models were evaluated using MAE, RMSE and MAPE, with a historical holdout period for comparison.

### Phase 6 — Power BI Dashboard

Developed an interactive Power BI report with five primary analytical pages and two supporting information pages.

## 5. Power BI Dashboard

The report is organised into five analytical areas:

| Dashboard page | Business focus |
|---|---|
| Business Pulse | Revenue, orders, customers and overall performance |
| Product Intelligence | Product performance and association opportunities |
| Customer Value | Customer segmentation, value and purchasing behaviour |
| Retention Warning System | Customer retention, returning customers and churn signals |
| Growth Opportunity Lab | Revenue trends, forecasting and growth opportunities |

### Dashboard Previews

#### 01. Business Pulse

![Business Pulse](Screenshots/01_retail-intelligence_Overview.jpg)

#### 02. Product Intelligence

![Product Intelligence](Screenshots/02_retail-intelligence_Products.jpg)

#### 03. Customer Value

![Customer Value](Screenshots/03_retail-intelligence_Customers.jpg)

#### 04. Retention Warning System

![Retention Warning System](Screenshots/04_retail-intelligence_Retention.jpg)

#### 05. Growth Opportunity Lab

![Growth Opportunity Lab](Screenshots/05_retail-intelligence_Growth.jpg)

### Supporting Dashboard Pages

#### Information & Glossary

![Information and Glossary](Screenshots/06_retail-intelligence_info&Glossary.jpg)

#### Retail KPI Guide

![Retail KPI Guide](Screenshots/07_retail-intelligence_KPI_Guide.jpg)

### Data Model

The model view illustrates the Power BI analytical data model and its table relationships.

![Power BI Data Model](Screenshots/08_data_model.jpeg)

**Interactive report:** `powerbi/retail-intelligence.pbix`

Download the PBIX file from the repository to explore the report, interact with its slicers, inspect its visuals and examine the data model in Power BI Desktop.

## 6. Verified Data Quality Results

The cleaned analytical transaction export was validated against the PostgreSQL Power BI transaction view.

| Validation | Result |
|---|---:|
| Cleaned transaction records | 1,044,844 |
| Distinct raw identifiers | 1,044,844 |
| Duplicate raw identifiers | 0 |
| Line amount mismatches | 0 |
| Missing raw identifiers | 0 |
| Missing customer identifiers | 235,287 |
| Missing descriptions | 389 |

Missing customer identifiers and descriptions were investigated rather than automatically treated as invalid transactions.

The sales-line view contains **1,015,163 records**, with an aggregated line amount of approximately **£19.46 million**.

## 7. Analytical Outputs

The repository includes prepared analytical datasets for:

- Customer features and segmentation.
- Monthly sales performance.
- Customer clustering.
- Product association opportunities.
- Forecast evaluation.
- Monthly revenue backtesting and forecasting.

These outputs support the Power BI report and provide reusable analytical results.

## 8. Repository Structure

```text
retail-intelligence/
│
├── Screenshots/
│   ├── 01_retail-intelligence_Overview.jpg
│   ├── 02_retail-intelligence_Products.jpg
│   ├── 03_retail-intelligence_Customers.jpg
│   ├── 04_retail-intelligence_Retention.jpg
│   ├── 05_retail-intelligence_Growth.jpg
│   ├── 06_retail-intelligence_info&Glossary.jpg
│   ├── 07_retail-intelligence_KPI_Guide.jpg
│   └── 08_data_model.jpeg
│
├── data/
│   └── processed/
│       ├── customer_features.csv
│       └── monthly_sales.csv
│
├── powerbi/
│   └── retail-intelligence.pbix
│
├── sql/
│   ├── staging/
│   │   └── 01_data_staging.ipynb
│   │
│   ├── cleaning/
│   │   └── 02_data_cleaning.ipynb
│   │
│   └── analysis/
│       ├── 03_data_analysis.ipynb
│       ├── 04_ml_and_forecasting.ipynb
│       ├── association_opportunities.csv
│       ├── cluster_quality_powerbi.csv
│       ├── customer_cluster_powerbi.csv
│       ├── forecast_evaluation.csv
│       ├── monthly_revenue_backtest.csv
│       ├── monthly_revenue_forecast.csv
│       └── product_association_opportunities.csv
│
├── db.py
├── .gitignore
└── README.md
```

**Note:** The original workbook, full cleaned transaction export and market basket transaction export are excluded from GitHub because of their size. The original dataset can be obtained from the UCI source linked above.

## 9. Reproducibility

To explore the project:

1. Clone the repository.
2. Install the required Python packages.
3. Set up PostgreSQL and create the project database.
4. Obtain the original dataset from UCI.
5. Configure your database connection using a local `.env` file.
6. Execute the staging, cleaning and analysis notebooks in sequence.
7. Open the Power BI report in Power BI Desktop and configure its data connection if required.

Database credentials and local environment files are intentionally excluded from version control.

## 10. Project Outcome

This project demonstrates an end-to-end analytical workflow, from raw transactional data and SQL-based data engineering to customer intelligence, machine learning, forecasting and interactive business reporting.

It combines technical implementation with business-oriented analysis to demonstrate how retail transaction data can be converted into insights that support commercial decision-making.

---

**Tools:** PostgreSQL · SQL · Python · Pandas · Scikit-learn · Statsmodels · Mlxtend · JupyterLab · Power BI
