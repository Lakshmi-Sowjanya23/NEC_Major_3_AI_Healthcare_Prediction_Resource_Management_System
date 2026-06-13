"""Inference helpers for the trained hospital bed forecasting model."""

from typing import Any

import joblib
import pandas as pd

from config import BED_FORECASTING_MODEL_PATH


def load_model() -> Any | None:
    """Load and return the configured bed forecasting model."""
    try:
        if not BED_FORECASTING_MODEL_PATH.is_file():
            return None
        return joblib.load(BED_FORECASTING_MODEL_PATH)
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


def forecast_bed_demand(input_data: dict[str, Any] | pd.DataFrame) -> dict[str, Any]:
    """Forecast bed demand and return a status with the predicted value."""
    model = load_model()
    if model is None:
        return {"status": "Model not available", "forecast": None}

    processed_data = preprocess_input(input_data)
    if processed_data is None:
        return {"status": "Invalid input", "forecast": None}

    try:
        forecasts = model.predict(processed_data)
        if len(forecasts) == 0:
            return {"status": "Forecast failed", "forecast": None}

        forecast = forecasts[0]
        if hasattr(forecast, "item"):
            forecast = forecast.item()
        return {"status": "Success", "forecast": forecast}
    except Exception:
        return {"status": "Forecast failed", "forecast": None}
