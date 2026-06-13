"""
ml/resource_forecasting.py

Resource forecasting module for the AI-Powered Healthcare Prediction &
Resource Management System. Provides functions to load a pre-trained
forecasting model and generate resource predictions from input data.
"""

import logging
import os

import joblib
import pandas as pd

from config import RESOURCE_FORECASTING_MODEL_PATH

# ---------------------------------------------------------------------------
# Module-level logger
# ---------------------------------------------------------------------------
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Public functions
# ---------------------------------------------------------------------------

def load_model():
    """Load the resource forecasting model from disk.

    Uses ``RESOURCE_FORECASTING_MODEL_PATH`` (imported from ``config.py``) as
    the path to the serialised ``joblib`` / pickle model file.

    Returns
    -------
    object or None
        The deserialised model object if loading succeeds, otherwise ``None``.
        ``None`` is also returned when the model file does not exist so that
        callers can handle the missing-model case gracefully without catching
        exceptions themselves.

    Examples
    --------
    >>> model = load_model()
    >>> if model is None:
    ...     print("Model unavailable.")
    """
    if not os.path.isfile(RESOURCE_FORECASTING_MODEL_PATH):
        logger.warning(
            "Resource forecasting model file not found at '%s'.",
            RESOURCE_FORECASTING_MODEL_PATH,
        )
        return None

    try:
        model = joblib.load(RESOURCE_FORECASTING_MODEL_PATH)
        logger.info(
            "Resource forecasting model loaded successfully from '%s'.",
            RESOURCE_FORECASTING_MODEL_PATH,
        )
        return model
    except Exception as exc:  # noqa: BLE001
        logger.error(
            "Failed to load resource forecasting model from '%s': %s",
            RESOURCE_FORECASTING_MODEL_PATH,
            exc,
        )
        return None


def preprocess_input(input_data):
    """Convert raw input into a single-row DataFrame ready for prediction.

    Accepts either a plain Python dictionary or an existing
    :class:`pandas.DataFrame`.  When a DataFrame with multiple rows is
    supplied, only the **first row** is retained so that the downstream
    prediction step always operates on exactly one sample.

    Parameters
    ----------
    input_data : dict or pandas.DataFrame
        Raw feature data.  Keys (dict) or column names (DataFrame) must
        correspond to the features expected by the forecasting model.

    Returns
    -------
    pandas.DataFrame or None
        A single-row DataFrame suitable for passing directly to
        ``model.predict()``, or ``None`` if preprocessing fails (e.g. the
        input type is unsupported or the data cannot be converted).

    Examples
    --------
    >>> df = preprocess_input({"beds_available": 120, "icu_load": 0.75})
    >>> df.shape
    (1, 2)
    """
    try:
        if isinstance(input_data, dict):
            processed = pd.DataFrame([input_data])

        elif isinstance(input_data, pd.DataFrame):
            if input_data.empty:
                logger.error("preprocess_input received an empty DataFrame.")
                return None
            # Keep only the first row; reset index for a clean 0-based index.
            processed = input_data.iloc[:1].reset_index(drop=True)

        else:
            logger.error(
                "preprocess_input expected a dict or DataFrame, got %s.",
                type(input_data).__name__,
            )
            return None

        logger.debug("Input preprocessed successfully. Shape: %s.", processed.shape)
        return processed

    except Exception as exc:  # noqa: BLE001
        logger.error("Unexpected error during input preprocessing: %s", exc)
        return None


def forecast_resources(input_data):
    """Generate a resource forecast for the supplied input data.

    This is the primary entry point for the forecasting pipeline.  It
    orchestrates model loading, input preprocessing, and prediction in a
    single call and always returns a well-structured dictionary so that
    callers never need to handle raw exceptions.

    Parameters
    ----------
    input_data : dict or pandas.DataFrame
        Feature data to feed into the forecasting model.  See
        :func:`preprocess_input` for accepted types.

    Returns
    -------
    dict
        A result dictionary with two keys:

        * ``"status"`` (:class:`str`) – ``"Success"`` on a successful
          prediction, ``"Model not available"`` when the model could not be
          loaded, or a short error description for other failure modes.
        * ``"forecast"`` – The scalar predicted value on success, or
          ``None`` on any failure.

    Examples
    --------
    >>> result = forecast_resources({"beds_available": 120, "icu_load": 0.75})
    >>> result["status"]
    'Success'
    >>> isinstance(result["forecast"], (int, float))
    True
    """
    # ------------------------------------------------------------------
    # 1. Load model
    # ------------------------------------------------------------------
    model = load_model()
    if model is None:
        logger.warning("forecast_resources: model unavailable, returning early.")
        return {"status": "Model not available", "forecast": None}

    # ------------------------------------------------------------------
    # 2. Preprocess input
    # ------------------------------------------------------------------
    processed = preprocess_input(input_data)
    if processed is None:
        logger.error("forecast_resources: input preprocessing failed.")
        return {"status": "Input preprocessing failed", "forecast": None}

    # ------------------------------------------------------------------
    # 3. Predict
    # ------------------------------------------------------------------
    try:
        raw_prediction = model.predict(processed)

        # Convert numpy arrays / sequences to a plain Python scalar where
        # possible so that the result is JSON-serialisable out of the box.
        if hasattr(raw_prediction, "__len__") and len(raw_prediction) >= 1:
            forecast_value = raw_prediction[0]
        else:
            forecast_value = raw_prediction

        # Unwrap numpy scalar types (e.g. np.float64) to native Python types.
        if hasattr(forecast_value, "item"):
            forecast_value = forecast_value.item()

        logger.info("forecast_resources: prediction successful. forecast=%s", forecast_value)
        return {"status": "Success", "forecast": forecast_value}

    except Exception as exc:  # noqa: BLE001
        logger.error("forecast_resources: prediction failed: %s", exc)
        return {"status": f"Prediction error: {exc}", "forecast": None}