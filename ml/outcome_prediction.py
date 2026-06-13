"""Inference helpers for the trained patient outcome prediction model."""

from typing import Any

import joblib
import pandas as pd

from config import OUTCOME_PREDICTION_MODEL_PATH


def load_model() -> Any | None:
    """Load and return the configured outcome prediction model."""
    try:
        if not OUTCOME_PREDICTION_MODEL_PATH.is_file():
            return None
        return joblib.load(OUTCOME_PREDICTION_MODEL_PATH)
    except Exception:
        return None


def preprocess_input(input_data: dict[str, Any] | pd.DataFrame) -> pd.DataFrame | None:
    """Convert valid dictionary or DataFrame input into a single-row DataFrame."""
    try:
        if isinstance(input_data, dict):
            if not input_data:
                return None
            processed_data = pd.DataFrame([input_data])
        elif isinstance(input_data, pd.DataFrame):
            if len(input_data) != 1 or input_data.columns.empty:
                return None
            processed_data = input_data.copy()
        else:
            return None

        if processed_data.columns.has_duplicates:
            return None
        return processed_data.reset_index(drop=True)
    except (KeyError, TypeError, ValueError):
        return None


def predict_outcome(input_data: dict[str, Any] | pd.DataFrame) -> dict[str, Any]:
    """Run outcome inference and return a status with the predicted value."""
    model = load_model()
    if model is None:
        return {"status": "Model not available", "prediction": None}

    processed_data = preprocess_input(input_data)
    if processed_data is None:
        return {"status": "Invalid input", "prediction": None}

    try:
        predictions = model.predict(processed_data)
        if len(predictions) == 0:
            return {"status": "Prediction failed", "prediction": None}

        prediction = predictions[0]
        if hasattr(prediction, "item"):
            prediction = prediction.item()
        return {"status": "Success", "prediction": prediction}
    except Exception:
        return {"status": "Prediction failed", "prediction": None}
