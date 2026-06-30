# Source Code

Reusable Python modules for data preparation, feature engineering, modeling, visualization, and helper functions.

- `data/`: Data loading, validation, cleaning, and preprocessing scripts.
- `features/`: Feature engineering logic for customer tenure, billing behavior, service usage, and contract patterns.
- `models/`: Training, prediction, evaluation, and model persistence scripts.
- `visualization/`: Charting helpers for EDA, dashboard support, and report figures.
- `utils/`: Shared configuration, logging, and utility functions.

## Data Cleaning Pipeline

The main production cleaning pipeline is available at `src/data/preprocess.py`.

Example usage:

```bash
python src/data/preprocess.py --input data/raw/telecom_customer_churn.csv --output data/processed/telecom_customer_churn_cleaned.csv
```

Use `--no-encoding` when preparing data for EDA or Power BI and you want to keep categorical labels readable.

Recommended EDA-friendly cleaning command:

```bash
python src/data/preprocess.py --input data/raw/telecom_customer_churn.csv --output data/processed/telecom_customer_churn_cleaned.csv --no-encoding
```

## EDA Pipeline

The churn EDA generator is available at `src/visualization/eda_analysis.py`.

Example usage from the project root:

```bash
python src/visualization/eda_analysis.py --input data/processed/telecom_customer_churn_cleaned.csv --figures-dir reports/figures/eda --report reports/eda_business_insights.md
```

It creates Matplotlib and Seaborn visualizations and writes business insights for each chart.

Install dependencies first if needed:

```bash
pip install -r requirements.txt
```

## Model Training Pipeline

The model comparison pipeline is available at `src/models/train_model.py`.

Example usage from the project root:

```bash
python src/models/train_model.py --input data/processed/telecom_customer_churn_cleaned.csv
```

It trains Logistic Regression, Decision Tree, and Random Forest models, then saves trained `.joblib` files, comparison metrics, and a business-readable model report.
