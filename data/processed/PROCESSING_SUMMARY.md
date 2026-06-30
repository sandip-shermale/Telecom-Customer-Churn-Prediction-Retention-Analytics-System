# Processing Summary

Input file:

`data/raw/telecom_customer_churn.csv`

Cleaned output:

`data/processed/telecom_customer_churn_cleaned.csv`

## Cleaning Results

- Rows after cleaning: 7,043
- Columns after cleaning: 37
- Missing values after cleaning: 0
- Duplicate rows after cleaning: 0
- Retained customers: 5,174
- Churned customers: 1,869
- Churn rate: 26.54%

## Cleaning Steps Applied

- Standardized column names
- Converted common missing-value tokens to null values
- Removed duplicate records
- Corrected data types
- Imputed missing numeric and categorical values
- Engineered churn-analysis features
- Added outlier detection flags
- Preserved readable categorical labels for EDA and Power BI
