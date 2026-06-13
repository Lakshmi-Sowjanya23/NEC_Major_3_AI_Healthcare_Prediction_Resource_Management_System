"""Feature engineering helpers for healthcare datasets."""

import pandas as pd

from utils.helper_functions import calculate_bmi


def calculate_bmi_feature(df: pd.DataFrame) -> pd.DataFrame | None:
    """Return a copy of the DataFrame with a BMI feature added."""
    try:
        if not isinstance(df, pd.DataFrame):
            return None
        if not {"weight", "height"}.issubset(df.columns):
            return None

        engineered_df = df.copy()
        engineered_df["BMI"] = [
            calculate_bmi(weight, height)
            for weight, height in zip(
                engineered_df["weight"], engineered_df["height"], strict=True
            )
        ]
        return engineered_df
    except (KeyError, TypeError, ValueError, OverflowError):
        return None


def create_risk_features(df: pd.DataFrame) -> pd.DataFrame | None:
    """Return a copy with binary age and BMI risk features added."""
    try:
        if not isinstance(df, pd.DataFrame):
            return None
        if not {"age", "BMI"}.issubset(df.columns):
            return None

        engineered_df = df.copy()
        numeric_age = pd.to_numeric(engineered_df["age"], errors="coerce")
        numeric_bmi = pd.to_numeric(engineered_df["BMI"], errors="coerce")
        engineered_df["age_risk"] = numeric_age.ge(60).fillna(False).astype(int)
        engineered_df["bmi_risk"] = numeric_bmi.ge(25).fillna(False).astype(int)
        return engineered_df
    except (KeyError, TypeError, ValueError, OverflowError):
        return None


def feature_engineering(df: pd.DataFrame) -> pd.DataFrame | None:
    """Apply BMI calculation and risk-feature creation to a DataFrame copy."""
    try:
        bmi_df = calculate_bmi_feature(df)
        if bmi_df is None:
            return None
        return create_risk_features(bmi_df)
    except (KeyError, TypeError, ValueError, OverflowError):
        return None
