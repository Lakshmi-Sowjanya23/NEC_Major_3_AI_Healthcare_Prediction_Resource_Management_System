"""Secure bcrypt password hashing and verification helpers."""

import bcrypt


def hash_password(password: str) -> str:
    """Return a secure bcrypt hash for a valid plain-text password."""
    try:
        if not isinstance(password, str) or not password:
            raise ValueError("Password must be a non-empty string.")

        password_bytes = password.encode("utf-8")
        return bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode("utf-8")
    except (TypeError, ValueError, UnicodeError) as error:
        print(f"Unable to hash password: {error}")
        return ""


def verify_password(password: str, hashed_password: str) -> bool:
    """Return whether a plain-text password matches a stored bcrypt hash."""
    try:
        if not isinstance(password, str) or not password:
            return False
        if not isinstance(hashed_password, str) or not hashed_password:
            return False

        return bcrypt.checkpw(
            password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )
    except (TypeError, ValueError, UnicodeError):
        return False
