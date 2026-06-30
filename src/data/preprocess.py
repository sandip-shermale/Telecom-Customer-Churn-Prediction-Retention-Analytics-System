"""Production data cleaning pipeline for telecom customer churn data.

The pipeline is designed for the widely used Telco Customer Churn dataset, but
it also works with similar telecom datasets after basic column normalization.
Only pandas and NumPy are required.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class CleaningConfig:
    """Configuration values used by the cleaning pipeline."""

    target_column: str = "churn"
    id_columns: tuple[str, ...] = ("customer_id",)
    outlier_iqr_multiplier: float = 1.5
    encode_categoricals: bool = True
    drop_first_encoded_level: bool = True
    missing_value_tokens: tuple[str, ...] = (
        "",
        " ",
        "NA",
        "N/A",
        "NULL",
        "null",
        "None",
        "none",
        "?",
        "-",
    )
    numeric_impute_strategy: str = "median"
    categorical_impute_value: str = "Unknown"
    yes_no_columns: tuple[str, ...] = field(
        default_factory=lambda: (
            "partner",
            "dependents",
            "phone_service",
            "paperless_billing",
            "churn",
        )
    )


class TelecomChurnCleaningPipeline:
    """Clean, validate, engineer, and encode telecom churn data."""

    def __init__(self, config: CleaningConfig | None = None) -> None:
        self.config = config or CleaningConfig()
        self.outlier_bounds_: dict[str, tuple[float, float]] = {}
        self.numeric_impute_values_: dict[str, float] = {}
        self.categorical_impute_values_: dict[str, str] = {}
        self.encoded_columns_: list[str] = []

    def fit_transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """Run the complete cleaning pipeline on a raw DataFrame."""
        cleaned = self._standardize_column_names(df)
        cleaned = self._apply_canonical_column_names(cleaned)
        cleaned = self._normalize_missing_values(cleaned)
        cleaned = self._remove_duplicates(cleaned)
        cleaned = self._correct_data_types(cleaned)
        cleaned = self._handle_missing_values(cleaned)
        cleaned = self._engineer_features(cleaned)
        cleaned = self._detect_outliers(cleaned)

        if self.config.encode_categoricals:
            cleaned = self._encode_categorical_columns(cleaned)

        return cleaned

    def load_clean_save(self, input_path: str | Path, output_path: str | Path) -> pd.DataFrame:
        """Load a CSV file, clean it, save the result, and return the DataFrame."""
        input_path = Path(input_path)
        output_path = Path(output_path)

        raw = pd.read_csv(input_path)
        cleaned = self.fit_transform(raw)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        cleaned.to_csv(output_path, index=False)
        return cleaned

    def _standardize_column_names(self, df: pd.DataFrame) -> pd.DataFrame:
        """Convert column names to predictable snake_case names."""
        cleaned = df.copy()
        cleaned.columns = (
            cleaned.columns.str.strip()
            .str.replace(r"[^0-9a-zA-Z]+", "_", regex=True)
            .str.strip("_")
            .str.lower()
        )
        return cleaned

    def _apply_canonical_column_names(self, df: pd.DataFrame) -> pd.DataFrame:
        """Map common Telco dataset column names to project-standard names."""
        rename_map = {
            "customerid": "customer_id",
            "seniorcitizen": "senior_citizen",
            "phoneservice": "phone_service",
            "multiplelines": "multiple_lines",
            "internetservice": "internet_service",
            "onlinesecurity": "online_security",
            "onlinebackup": "online_backup",
            "deviceprotection": "device_protection",
            "techsupport": "tech_support",
            "streamingtv": "streaming_tv",
            "streamingmovies": "streaming_movies",
            "paperlessbilling": "paperless_billing",
            "paymentmethod": "payment_method",
            "monthlycharges": "monthly_charges",
            "totalcharges": "total_charges",
        }
        return df.rename(columns=rename_map)

    def _normalize_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Replace common missing-value tokens with proper NaN values."""
        cleaned = df.copy()
        return cleaned.replace(list(self.config.missing_value_tokens), np.nan)

    def _remove_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate rows and duplicate customer IDs when available."""
        cleaned = df.drop_duplicates().copy()

        for column in self.config.id_columns:
            if column in cleaned.columns:
                cleaned = cleaned.drop_duplicates(subset=column, keep="first")

        return cleaned.reset_index(drop=True)

    def _correct_data_types(self, df: pd.DataFrame) -> pd.DataFrame:
        """Correct numeric, binary, and category-like columns."""
        cleaned = df.copy()

        # TotalCharges is often stored as text because some new customers have
        # blank values. Convert safely and let imputation handle invalid values.
        for column in self._existing_columns(cleaned, ("tenure", "monthly_charges", "total_charges")):
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

        if "senior_citizen" in cleaned.columns:
            cleaned["senior_citizen"] = pd.to_numeric(
                cleaned["senior_citizen"], errors="coerce"
            ).astype("Int64")

        for column in self._existing_columns(cleaned, self.config.yes_no_columns):
            cleaned[column] = (
                cleaned[column]
                .astype("string")
                .str.strip()
                .str.lower()
                .map({"yes": 1, "no": 0})
                .astype("Int64")
            )

        object_columns = cleaned.select_dtypes(include=["object", "string"]).columns
        for column in object_columns:
            cleaned[column] = cleaned[column].astype("string").str.strip()

        return cleaned

    def _handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Fill missing numeric and categorical values with stable defaults."""
        cleaned = df.copy()
        numeric_columns = cleaned.select_dtypes(include=[np.number, "Int64"]).columns
        categorical_columns = cleaned.select_dtypes(include=["object", "string", "category"]).columns

        for column in numeric_columns:
            if column in self.config.id_columns:
                continue

            if self.config.numeric_impute_strategy == "mean":
                fill_value = float(cleaned[column].mean())
            else:
                fill_value = float(cleaned[column].median())

            if np.isnan(fill_value):
                fill_value = 0.0

            self.numeric_impute_values_[column] = fill_value
            cleaned[column] = cleaned[column].fillna(fill_value)

        for column in categorical_columns:
            if column in self.config.id_columns:
                continue

            self.categorical_impute_values_[column] = self.config.categorical_impute_value
            cleaned[column] = cleaned[column].fillna(self.config.categorical_impute_value)

        return cleaned

    def _engineer_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create churn-specific analytical features."""
        cleaned = df.copy()

        if "tenure" in cleaned.columns:
            cleaned["tenure_group"] = pd.cut(
                cleaned["tenure"],
                bins=[-np.inf, 12, 24, 48, 60, np.inf],
                labels=[
                    "0_12_months",
                    "13_24_months",
                    "25_48_months",
                    "49_60_months",
                    "60_plus_months",
                ],
            ).astype("string")

            cleaned["is_new_customer"] = (cleaned["tenure"] <= 6).astype(int)
            cleaned["is_long_term_customer"] = (cleaned["tenure"] >= 48).astype(int)

        if {"monthly_charges", "tenure"}.issubset(cleaned.columns):
            cleaned["estimated_total_charges"] = cleaned["monthly_charges"] * cleaned["tenure"]

        if {"total_charges", "tenure"}.issubset(cleaned.columns):
            cleaned["avg_charges_per_month"] = np.where(
                cleaned["tenure"] > 0,
                cleaned["total_charges"] / cleaned["tenure"],
                cleaned["total_charges"],
            )

        if {"total_charges", "monthly_charges"}.issubset(cleaned.columns):
            cleaned["high_value_customer"] = (
                cleaned["total_charges"] >= cleaned["total_charges"].quantile(0.75)
            ).astype(int)
            cleaned["monthly_to_total_charge_ratio"] = np.where(
                cleaned["total_charges"] > 0,
                cleaned["monthly_charges"] / cleaned["total_charges"],
                0,
            )

        service_columns = [
            column
            for column in (
                "phone_service",
                "multiple_lines",
                "internet_service",
                "online_security",
                "online_backup",
                "device_protection",
                "tech_support",
                "streaming_tv",
                "streaming_movies",
            )
            if column in cleaned.columns
        ]
        if service_columns:
            cleaned["service_count"] = cleaned[service_columns].apply(
                lambda row: self._count_active_services(row), axis=1
            )

        return cleaned

    def _detect_outliers(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add IQR-based outlier flags for numeric columns."""
        cleaned = df.copy()
        numeric_columns = cleaned.select_dtypes(include=[np.number]).columns

        for column in numeric_columns:
            if column in self.config.id_columns or column == self.config.target_column:
                continue
            if cleaned[column].nunique(dropna=True) <= 2:
                continue

            q1 = cleaned[column].quantile(0.25)
            q3 = cleaned[column].quantile(0.75)
            iqr = q3 - q1

            if pd.isna(iqr) or iqr == 0:
                continue

            lower = q1 - self.config.outlier_iqr_multiplier * iqr
            upper = q3 + self.config.outlier_iqr_multiplier * iqr
            self.outlier_bounds_[column] = (float(lower), float(upper))
            cleaned[f"{column}_is_outlier"] = (
                (cleaned[column] < lower) | (cleaned[column] > upper)
            ).astype(int)

        outlier_flag_columns = [column for column in cleaned.columns if column.endswith("_is_outlier")]
        if outlier_flag_columns:
            cleaned["outlier_count"] = cleaned[outlier_flag_columns].sum(axis=1)

        return cleaned

    def _encode_categorical_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        """One-hot encode non-ID categorical columns for model readiness."""
        categorical_columns = [
            column
            for column in df.select_dtypes(include=["object", "string", "category"]).columns
            if column not in self.config.id_columns
        ]

        if not categorical_columns:
            self.encoded_columns_ = list(df.columns)
            return df

        encoded = pd.get_dummies(
            df,
            columns=categorical_columns,
            drop_first=self.config.drop_first_encoded_level,
            dtype=int,
        )
        self.encoded_columns_ = list(encoded.columns)
        return encoded

    @staticmethod
    def _existing_columns(df: pd.DataFrame, columns: Iterable[str]) -> list[str]:
        """Return the subset of columns that exists in a DataFrame."""
        return [column for column in columns if column in df.columns]

    @staticmethod
    def _count_active_services(row: pd.Series) -> int:
        """Count services that indicate active usage."""
        active_values = {1, "yes", "dsl", "fiber optic", "fiber_optic"}
        count = 0

        for value in row:
            normalized = str(value).strip().lower().replace(" ", "_")
            if value in active_values or normalized in active_values:
                count += 1

        return count


def clean_customer_data(df: pd.DataFrame) -> pd.DataFrame:
    """Convenience wrapper for cleaning an in-memory customer DataFrame."""
    return TelecomChurnCleaningPipeline().fit_transform(df)


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for CSV cleaning."""
    parser = argparse.ArgumentParser(
        description="Clean the Telecom Customer Churn dataset using pandas and NumPy."
    )
    parser.add_argument("--input", required=True, help="Path to the raw telecom churn CSV file.")
    parser.add_argument("--output", required=True, help="Path where the cleaned CSV file should be saved.")
    parser.add_argument(
        "--no-encoding",
        action="store_true",
        help="Keep categorical columns unencoded for EDA or dashboard use.",
    )
    return parser.parse_args()


def main() -> None:
    """Run the cleaning pipeline from the command line."""
    args = parse_args()
    config = CleaningConfig(encode_categoricals=not args.no_encoding)
    pipeline = TelecomChurnCleaningPipeline(config=config)
    cleaned = pipeline.load_clean_save(args.input, args.output)

    print(f"Cleaned rows: {cleaned.shape[0]}")
    print(f"Cleaned columns: {cleaned.shape[1]}")
    print(f"Saved cleaned dataset to: {args.output}")


if __name__ == "__main__":
    main()
