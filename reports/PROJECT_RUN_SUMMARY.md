# Project Run Summary

The real Telco Customer Churn dataset has been added and processed.

## Dataset

- Raw dataset: `data/raw/telecom_customer_churn.csv`
- Cleaned dataset: `data/processed/telecom_customer_churn_cleaned.csv`
- Rows after cleaning: 7,043
- Columns after cleaning: 37
- Missing values after cleaning: 0
- Duplicate rows after cleaning: 0
- Churned customers: 1,869
- Retained customers: 5,174
- Churn rate: 26.54%

## EDA

EDA charts were generated using Matplotlib and Seaborn.

- Figures folder: `reports/figures/eda/`
- Business insights report: `reports/eda_business_insights.md`

## Model Comparison

Models trained:

- Logistic Regression
- Decision Tree
- Random Forest

Best model by F1-score:

- Random Forest

Model results:

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Random Forest | 0.7594 | 0.5311 | 0.7995 | 0.6382 | 0.8460 |
| Logistic Regression | 0.7346 | 0.5000 | 0.7968 | 0.6144 | 0.8473 |
| Decision Tree | 0.7367 | 0.5026 | 0.7834 | 0.6123 | 0.8299 |

## Power BI Ready Exports

Power BI CSV exports were created at:

`powerbi/datasets/csv_exports/`

Files:

- `customers.csv`
- `customer_services.csv`
- `customer_billing.csv`
- `churn_predictions.csv`
- `retention_dashboard.csv`

Risk band distribution from Random Forest predictions:

- Low: 3,735
- Medium: 1,136
- High: 1,353
- Critical: 819

## SQL

The MySQL schema and 30 professional SQL analysis queries are ready in:

- `sql/schema/create_tables.sql`
- `sql/queries/telecom_churn_analytics_queries.sql`
- `sql/views/vw_customer_churn_summary.sql`
