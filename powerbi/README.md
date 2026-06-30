# Power BI

Contains dashboard and reporting assets for churn monitoring and retention analytics.

- `dashboards/`: Power BI report files and dashboard design specifications.
- `datasets/`: Data model notes, DAX measures, and source table documentation.
- `exports/`: Exported dashboard images, PDFs, or screenshots for reports and presentations.
- `theme/`: Power BI theme JSON for a consistent professional visual style.

## Dashboard Pages

The dashboard design contains five pages:

1. Executive Summary
2. Customer Analysis
3. Churn Analysis
4. Revenue Analysis
5. Retention Dashboard

## Build Files

- Use `dashboards/dashboard_design_specification.md` as the dashboard blueprint.
- Use `datasets/dax_measures.md` to create Power BI measures and calculated columns.
- Use `datasets/data_model.md` to create relationships between tables.
- Import `theme/telecom_churn_theme.json` from Power BI Desktop to apply the visual style.

## Recommended Build Order

1. Load cleaned customer, service, billing, prediction, and retention data.
2. Create table relationships using `datasets/data_model.md`.
3. Add DAX measures from `datasets/dax_measures.md`.
4. Apply the Power BI theme.
5. Build the five report pages from the dashboard specification.
6. Export final screenshots or PDF to `exports/`.
