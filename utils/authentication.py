"""User registration, login, and logout orchestration helpers."""

from database.queries import get_user_by_username, insert_user
from utils.password_hashing import hash_password, verify_password
from utils.session_manager import clear_session, set_user_session


def register_user(username: str, email: str, password: str, role: str) -> bool:
    """Hash a password, store the user, and report whether registration succeeded."""
    try:
        values = (username, email, password, role)
        if not all(isinstance(value, str) and value.strip() for value in values):
            return False
        if role not in {"patient", "doctor", "admin"}:
            return False

        hashed_password = hash_password(password)
        if not hashed_password:
            return False

        user_id = insert_user(username.strip(), email.strip(), hashed_password, role)
        return user_id is not None
    except (KeyError, TypeError, ValueError, RuntimeError):
        return False


def login_user(username: str, password: str):
    """Verify user credentials, create a session, and return the user record."""
    try:
        if not isinstance(username, str) or not username.strip():
            return None
        if not isinstance(password, str) or not password:
            return None

        user = get_user_by_username(username.strip())
        if user is None or not verify_password(password, user["password"]):
            return None

        set_user_session(user["id"], user["username"], user["role"])
        return user
    except (IndexError, KeyError, TypeError, ValueError, RuntimeError):
        return None


def logout_user() -> bool:
    """Clear the current user session and report completion."""
    try:
        clear_session()
        return True
    except (AttributeError, KeyError, TypeError, RuntimeError):
        return False
