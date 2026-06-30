# Power BI Data Model

## Recommended Tables

- `customers`
- `customer_services`
- `customer_billing`
- `churn_predictions`
- `retention_actions`
- `vw_customer_churn_summary`

## Relationships

Use a star-style model with `customers` as the central dimension.

| From Table | From Column | To Table | To Column | Cardinality |
|---|---|---|---|---|
| customers | customer_id | customer_services | customer_id | One-to-one |
| customers | customer_id | customer_billing | customer_id | One-to-one |
| customers | customer_id | churn_predictions | customer_id | One-to-many |
| customers | customer_id | retention_actions | customer_id | One-to-many |

## Recommended Import Mode

Use Import mode for MCA project submission and dashboard performance.

## Data Preparation Notes

- Keep categorical labels readable for Power BI.
- Use the cleaned CSV generated with `--no-encoding`.
- Convert churn values to `0/1` or `Churned/Retained` consistently.
- Use decimal data type for `monthly_charges`, `total_charges`, `churn_probability`, and `offer_value`.
- Use whole number data type for `tenure_months`, `senior_citizen`, `partner`, `dependents`, and `churn`.
