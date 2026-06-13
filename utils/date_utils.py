"""Date and time formatting helpers for the healthcare system."""

from datetime import date, datetime

from config import DATE_FORMAT, TIME_FORMAT


def current_date() -> str | None:
    """Return today's local date formatted with the configured date format."""
    try:
        return date.today().strftime(DATE_FORMAT)
    except (TypeError, ValueError, OverflowError):
        return None


def current_time() -> str | None:
    """Return the current local time formatted with the configured time format."""
    try:
        return datetime.now().strftime(TIME_FORMAT)
    except (TypeError, ValueError, OverflowError):
        return None


def format_date(date_obj: date | datetime) -> str | None:
    """Return a date or datetime formatted with the configured date format."""
    try:
        if not isinstance(date_obj, date):
            return None
        return date_obj.strftime(DATE_FORMAT)
    except (TypeError, ValueError, OverflowError):
        return None
