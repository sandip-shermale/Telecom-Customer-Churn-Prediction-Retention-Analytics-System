"""Train and compare churn prediction models.

Models included:
- Logistic Regression
- Decision Tree
- Random Forest

The script expects a cleaned telecom churn CSV where the target column is
`churn`. It can handle both readable churn labels such as Yes/No and encoded
binary values such as 1/0.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier


@dataclass(frozen=True)
class ModelTrainingConfig:
    """Configuration for model training and evaluation."""

    input_path: Path
    models_dir: Path
    metrics_path: Path
    report_path: Path
    target_column: str = "churn"
    customer_id_column: str = "customer_id"
    test_size: float = 0.2
    random_state: int = 42


class ChurnModelTrainer:
    """Train, evaluate, compare, and save churn prediction models."""

    def __init__(self, config: ModelTrainingConfig) -> None:
        self.config = config
        self.models: dict[str, Pipeline] = {}
        self.metrics: list[dict[str, float | str]] = []
        self.reports: dict[str, str] = {}
        self.confusion_matrices: dict[str, np.ndarray] = {}

    def run(self) -> pd.DataFrame:
        """Execute the complete model training workflow."""
        self._prepare_output_dirs()
        df = self._load_dataset()
        x, y = self._split_features_target(df)

        x_train, x_test, y_train, y_test = train_test_split(
            x,
            y,
            test_size=self.config.test_size,
            random_state=self.config.random_state,
            stratify=y,
        )

        self.models = self._build_models(x_train)

        for model_name, model in self.models.items():
            model.fit(x_train, y_train)
            self._evaluate_model(model_name, model, x_test, y_test)
            self._save_model(model_name, model)

        metrics_df = self._save_metrics()
        self._write_report(metrics_df)
        return metrics_df

    def _prepare_output_dirs(self) -> None:
        self.config.models_dir.mkdir(parents=True, exist_ok=True)
        self.config.metrics_path.parent.mkdir(parents=True, exist_ok=True)
        self.config.report_path.parent.mkdir(parents=True, exist_ok=True)

    def _load_dataset(self) -> pd.DataFrame:
        if not self.config.input_path.exists():
            raise FileNotFoundError(f"Cleaned dataset not found: {self.config.input_path}")

        df = pd.read_csv(self.config.input_path)
        df.columns = [column.strip().lower() for column in df.columns]

        if self.config.target_column not in df.columns:
            raise ValueError(f"Target column '{self.config.target_column}' was not found.")

        return df

    def _split_features_target(self, df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
        target = self._normalize_target(df[self.config.target_column])
        features = df.drop(columns=[self.config.target_column])

        if self.config.customer_id_column in features.columns:
            features = features.drop(columns=[self.config.customer_id_column])

        # Remove columns that are direct leakage from the target.
        leakage_columns = [
            column
            for column in features.columns
            if column in {"churn_yes", "churn_no"} or column.startswith("churn_")
        ]
        if leakage_columns:
            features = features.drop(columns=leakage_columns)

        return features, target

    def _normalize_target(self, target: pd.Series) -> pd.Series:
        """Convert churn labels to binary 1/0 values."""
        if pd.api.types.is_numeric_dtype(target):
            return target.astype(int)

        normalized = target.astype(str).str.strip().str.lower()
        mapped = normalized.map(
            {
                "yes": 1,
                "y": 1,
                "true": 1,
                "1": 1,
                "churn": 1,
                "no": 0,
                "n": 0,
                "false": 0,
                "0": 0,
                "not churn": 0,
            }
        )

        if mapped.isna().any():
            unknown_values = sorted(normalized[mapped.isna()].unique().tolist())
            raise ValueError(f"Unknown churn labels found: {unknown_values}")

        return mapped.astype(int)

    def _build_models(self, x_train: pd.DataFrame) -> dict[str, Pipeline]:
        numeric_features = x_train.select_dtypes(include=[np.number]).columns.tolist()
        categorical_features = x_train.select_dtypes(include=["object", "string", "category"]).columns.tolist()

        logistic_preprocessor = self._build_preprocessor(
            numeric_features=numeric_features,
            categorical_features=categorical_features,
            scale_numeric=True,
        )
        tree_preprocessor = self._build_preprocessor(
            numeric_features=numeric_features,
            categorical_features=categorical_features,
            scale_numeric=False,
        )

        return {
            "Logistic Regression": Pipeline(
                steps=[
                    ("preprocessor", logistic_preprocessor),
                    (
                        "model",
                        LogisticRegression(
                            max_iter=1000,
                            class_weight="balanced",
                            random_state=self.config.random_state,
                        ),
                    ),
                ]
            ),
            "Decision Tree": Pipeline(
                steps=[
                    ("preprocessor", tree_preprocessor),
                    (
                        "model",
                        DecisionTreeClassifier(
                            max_depth=6,
                            min_samples_leaf=20,
                            class_weight="balanced",
                            random_state=self.config.random_state,
                        ),
                    ),
                ]
            ),
            "Random Forest": Pipeline(
                steps=[
                    ("preprocessor", tree_preprocessor),
                    (
                        "model",
                        RandomForestClassifier(
                            n_estimators=300,
                            max_depth=10,
                            min_samples_leaf=10,
                            class_weight="balanced",
                            random_state=self.config.random_state,
                            n_jobs=-1,
                        ),
                    ),
                ]
            ),
        }

    def _build_preprocessor(
        self,
        numeric_features: list[str],
        categorical_features: list[str],
        scale_numeric: bool,
    ) -> ColumnTransformer:
        numeric_steps: list[tuple[str, object]] = [("imputer", SimpleImputer(strategy="median"))]
        if scale_numeric:
            numeric_steps.append(("scaler", StandardScaler()))

        numeric_pipeline = Pipeline(steps=numeric_steps)
        categorical_pipeline = Pipeline(
            steps=[
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OneHotEncoder(handle_unknown="ignore")),
            ]
        )

        return ColumnTransformer(
            transformers=[
                ("numeric", numeric_pipeline, numeric_features),
                ("categorical", categorical_pipeline, categorical_features),
            ],
            remainder="drop",
        )

    def _evaluate_model(
        self,
        model_name: str,
        model: Pipeline,
        x_test: pd.DataFrame,
        y_test: pd.Series,
    ) -> None:
        y_pred = model.predict(x_test)
        y_probability = self._predict_positive_probability(model, x_test)

        roc_auc = roc_auc_score(y_test, y_probability) if y_probability is not None else np.nan

        self.metrics.append(
            {
                "model": model_name,
                "accuracy": accuracy_score(y_test, y_pred),
                "precision": precision_score(y_test, y_pred, zero_division=0),
                "recall": recall_score(y_test, y_pred, zero_division=0),
                "f1_score": f1_score(y_test, y_pred, zero_division=0),
                "roc_auc": roc_auc,
            }
        )
        self.reports[model_name] = classification_report(y_test, y_pred, zero_division=0)
        self.confusion_matrices[model_name] = confusion_matrix(y_test, y_pred)

    def _predict_positive_probability(self, model: Pipeline, x_test: pd.DataFrame) -> np.ndarray | None:
        if not hasattr(model, "predict_proba"):
            return None

        probability = model.predict_proba(x_test)
        if probability.shape[1] < 2:
            return None

        return probability[:, 1]

    def _save_model(self, model_name: str, model: Pipeline) -> None:
        safe_name = model_name.lower().replace(" ", "_")
        joblib.dump(model, self.config.models_dir / f"{safe_name}.joblib")

    def _save_metrics(self) -> pd.DataFrame:
        metrics_df = pd.DataFrame(self.metrics).sort_values("f1_score", ascending=False)
        metrics_df.to_csv(self.config.metrics_path, index=False)
        return metrics_df

    def _write_report(self, metrics_df: pd.DataFrame) -> None:
        best_model = metrics_df.iloc[0]
        lines = [
            "# Churn Prediction Model Comparison",
            "",
            "## Models Compared",
            "",
            "- Logistic Regression",
            "- Decision Tree",
            "- Random Forest",
            "",
            "## Metric Summary",
            "",
            self._metrics_to_markdown(metrics_df),
            "",
            "## Best Model",
            "",
            (
                f"The best model by F1-score is **{best_model['model']}** with "
                f"F1-score **{best_model['f1_score']:.4f}**, recall "
                f"**{best_model['recall']:.4f}**, precision **{best_model['precision']:.4f}**, "
                f"and ROC-AUC **{best_model['roc_auc']:.4f}**."
            ),
            "",
            "## Business Interpretation",
            "",
            "- Accuracy shows overall correctness, but churn projects should not rely on accuracy alone because churned customers are often the minority class.",
            "- Recall is important because it measures how many actual churn customers are found. Higher recall means fewer at-risk customers are missed.",
            "- Precision matters because it shows how many predicted churn customers are truly at risk. Higher precision reduces unnecessary retention offers.",
            "- F1-score balances precision and recall, making it a practical model-selection metric for retention campaigns.",
            "- ROC-AUC measures how well the model separates churners from non-churners across thresholds.",
            "",
            "## Model-Specific Explanation",
            "",
            "- Logistic Regression is usually the most interpretable baseline. It is useful when the business needs a simple, explainable churn-risk model.",
            "- Decision Tree is easy to explain through rules, but it can overfit if not restricted. It helps identify clear customer segments.",
            "- Random Forest usually performs better on mixed telecom behavior patterns because it combines many trees and reduces overfitting.",
            "",
            "## Classification Reports",
            "",
        ]

        for model_name, report in self.reports.items():
            matrix = self.confusion_matrices[model_name]
            lines.extend(
                [
                    f"### {model_name}",
                    "",
                    "Classification report:",
                    "",
                    "```text",
                    report,
                    "```",
                    "",
                    "Confusion matrix:",
                    "",
                    "```text",
                    str(matrix),
                    "```",
                    "",
                ]
            )

        self.config.report_path.write_text("\n".join(lines), encoding="utf-8")

    @staticmethod
    def _metrics_to_markdown(metrics_df: pd.DataFrame) -> str:
        """Convert metrics to a Markdown table without optional dependencies."""
        headers = metrics_df.columns.tolist()
        rows = []

        for _, row in metrics_df.iterrows():
            formatted_row = []
            for header in headers:
                value = row[header]
                if isinstance(value, float):
                    formatted_row.append(f"{value:.4f}")
                else:
                    formatted_row.append(str(value))
            rows.append(formatted_row)

        header_line = "| " + " | ".join(headers) + " |"
        separator_line = "| " + " | ".join(["---"] * len(headers)) + " |"
        row_lines = ["| " + " | ".join(row) + " |" for row in rows]
        return "\n".join([header_line, separator_line, *row_lines])


def train_model(input_path: str | Path) -> pd.DataFrame:
    """Convenience function for training all churn models."""
    project_root = Path(__file__).resolve().parents[2]
    config = ModelTrainingConfig(
        input_path=Path(input_path),
        models_dir=project_root / "models",
        metrics_path=project_root / "reports" / "model_evaluation" / "model_metrics.csv",
        report_path=project_root / "reports" / "model_evaluation" / "model_comparison_report.md",
    )
    return ChurnModelTrainer(config).run()


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for model training."""
    parser = argparse.ArgumentParser(description="Train and compare telecom churn prediction models.")
    parser.add_argument(
        "--input",
        default="data/processed/telecom_customer_churn_cleaned.csv",
        help="Path to the cleaned telecom churn CSV.",
    )
    parser.add_argument(
        "--models-dir",
        default="models",
        help="Directory where trained model files will be saved.",
    )
    parser.add_argument(
        "--metrics",
        default="reports/model_evaluation/model_metrics.csv",
        help="CSV path for model comparison metrics.",
    )
    parser.add_argument(
        "--report",
        default="reports/model_evaluation/model_comparison_report.md",
        help="Markdown path for the model comparison report.",
    )
    return parser.parse_args()


def main() -> None:
    """Run model training and comparison from the command line."""
    args = parse_args()
    config = ModelTrainingConfig(
        input_path=Path(args.input),
        models_dir=Path(args.models_dir),
        metrics_path=Path(args.metrics),
        report_path=Path(args.report),
    )
    metrics_df = ChurnModelTrainer(config).run()
    print(metrics_df.to_string(index=False))
    print(f"Saved trained models to: {config.models_dir}")
    print(f"Saved metrics to: {config.metrics_path}")
    print(f"Saved report to: {config.report_path}")


if __name__ == "__main__":
    main()
