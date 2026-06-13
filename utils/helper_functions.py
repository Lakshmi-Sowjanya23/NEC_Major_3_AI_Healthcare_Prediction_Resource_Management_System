"""General calculation and formatting helpers for the healthcare system."""

import math
from numbers import Real


def calculate_bmi(weight: object, height: object) -> float | None:
    """Calculate BMI from kilograms and centimeters, rounded to two decimals."""
    try:
        if any(isinstance(value, bool) for value in (weight, height)):
            return None
        if not all(isinstance(value, Real) for value in (weight, height)):
            return None
        if not all(math.isfinite(float(value)) for value in (weight, height)):
            return None
        if weight <= 0 or height <= 0:
            return None

        height_in_meters = float(height) / 100
        return round(float(weight) / height_in_meters**2, 2)
    except (TypeError, ValueError, OverflowError, ZeroDivisionError):
        return None


def risk_level(score: object) -> str | None:
    """Return Low, Moderate, or High for a valid score from 0 to 100."""
    try:
        if isinstance(score, bool) or not isinstance(score, Real):
            return None
        if not math.isfinite(float(score)) or not 0 <= score <= 100:
            return None
        if score < 40:
            return "Low"
        if score < 70:
            return "Moderate"
        return "High"
    except (TypeError, ValueError, OverflowError):
        return None


def format_percentage(value: object) -> str | None:
    """Format a finite numeric value as a percentage with two decimal places."""
    try:
        if isinstance(value, bool) or not isinstance(value, Real):
            return None
        if not math.isfinite(float(value)):
            return None
        return f"{float(value):.2f}%"
    except (TypeError, ValueError, OverflowError):
        return None
