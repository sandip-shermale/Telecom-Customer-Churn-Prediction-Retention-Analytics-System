# SQL

Database scripts for storing telecom customer records and generating churn analytics.

- `schema/`: MySQL database and table creation scripts for customers, services, billing, churn predictions, and retention actions.
- `queries/`: 30 professional analysis queries for churn analysis, customer segmentation, revenue analysis, and retention strategy.
- `views/`: Reusable SQL views for dashboard-ready datasets.
- `stored_procedures/`: Optional database procedures for repeated analysis or ETL steps.

Recommended execution order:

1. Run `schema/create_tables.sql`.
2. Load cleaned telecom churn data into `customers`, `customer_services`, and `customer_billing`.
3. Load model prediction outputs into `churn_predictions`.
4. Run `views/vw_customer_churn_summary.sql`.
5. Run `queries/telecom_churn_analytics_queries.sql` section by section.
