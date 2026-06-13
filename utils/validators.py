"""Input validation helpers for healthcare application data."""

import math
import re
from numbers import Real


EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@"
    r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$"
)
PHONE_PATTERN = re.compile(r"^\d{10}$")
VALID_BLOOD_GROUPS = {"A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"}


def validate_age(age: object) -> bool:
    """Return whether age is a whole number between 0 and 120 inclusive."""
    try:
        return (
            isinstance(age, Real)
            and not isinstance(age, bool)
            and math.isfinite(float(age))
            and float(age).is_integer()
            and 0 <= age <= 120
        )
    except (TypeError, ValueError, OverflowError):
        return False


def validate_email(email: object) -> bool:
    """Return whether email has a valid, conventional address format."""
    try:
        return isinstance(email, str) and EMAIL_PATTERN.fullmatch(email) is not None
    except (TypeError, re.error):
        return False


def validate_phone(phone: object) -> bool:
    """Return whether phone is a string containing exactly 10 digits."""
    try:
        return isinstance(phone, str) and PHONE_PATTERN.fullmatch(phone) is not None
    except (TypeError, re.error):
        return False


def validate_blood_group(blood_group: object) -> bool:
    """Return whether blood_group is one of the supported blood groups."""
    try:
        return isinstance(blood_group, str) and blood_group in VALID_BLOOD_GROUPS
    except TypeError:
        return False


def validate_height(height: object) -> bool:
    """Return whether height is a positive, finite number."""
    try:
        return (
            isinstance(height, Real)
            and not isinstance(height, bool)
            and math.isfinite(float(height))
            and height > 0
        )
    except (TypeError, ValueError, OverflowError):
        return False


def validate_weight(weight: object) -> bool:
    """Return whether weight is a positive, finite number."""
    try:
        return (
            isinstance(weight, Real)
            and not isinstance(weight, bool)
            and math.isfinite(float(weight))
            and weight > 0
        )
    except (TypeError, ValueError, OverflowError):
        return False
