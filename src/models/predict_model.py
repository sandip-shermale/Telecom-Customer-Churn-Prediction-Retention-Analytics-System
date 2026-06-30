"""Prediction helpers for customer churn risk scoring."""


def predict_churn(model, features):
    """Generate churn predictions using a trained model."""
    return model.predict(features)
