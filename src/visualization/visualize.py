"""Visualization helpers for churn analytics."""

import matplotlib.pyplot as plt


def save_plot(path: str) -> None:
    """Save the current matplotlib figure."""
    plt.tight_layout()
    plt.savefig(path, dpi=300)
