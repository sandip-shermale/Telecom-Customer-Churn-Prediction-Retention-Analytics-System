"""Feature engineering utilities for telecom customer churn analysis."""

import pandas as pd


def add_tenure_group(df: pd.DataFrame, tenure_column: str = "tenure") -> pd.DataFrame:
    """Add customer tenure bands for analysis and reporting."""
    result = df.copy()
    result["tenure_group"] = pd.cut(
        result[tenure_column],
        bins=[-1, 12, 24, 48, 72],
        labels=["0-12 months", "13-24 months", "25-48 months", "49-72 months"],
    )
    return result
