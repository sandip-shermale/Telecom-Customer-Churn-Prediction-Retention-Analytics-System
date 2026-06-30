# Dataset Notes

Use the cleaned telecom churn dataset and SQL output tables as the Power BI data source.

## Recommended Source Tables

- `customers`
- `customer_services`
- `customer_billing`
- `churn_predictions`
- `retention_actions`
- `vw_customer_churn_summary`

## Generated CSV Exports

The project now includes Power BI-ready CSV exports generated from the real Telco dataset:

- `powerbi/datasets/csv_exports/customers.csv`
- `powerbi/datasets/csv_exports/customer_services.csv`
- `powerbi/datasets/csv_exports/customer_billing.csv`
- `powerbi/datasets/csv_exports/churn_predictions.csv`
- `powerbi/datasets/csv_exports/retention_dashboard.csv`

Use these CSV files directly in Power BI if you do not want to connect Power BI to MySQL.

## Refresh Recommendation

- Development: manual refresh
- Final project demonstration: scheduled daily refresh

## Important Fields

- `customer_id`: Customer key
- `churn`: Actual churn label
- `churn_probability`: Model-generated churn probability
- `risk_band`: Low, Medium, High, or Critical churn risk
- `monthly_charges`: Current monthly revenue
- `total_charges`: Historical customer revenue
- `contract_type`: Customer commitment category
- `tenure_months`: Customer lifecycle duration

## Data Preparation Notes

- Keep categorical labels readable for dashboard filters.
- Use the cleaned dataset generated with the `--no-encoding` cleaning option.
- Confirm numeric fields are correctly typed before creating visuals.
- Keep churn labels consistent across all tables.
