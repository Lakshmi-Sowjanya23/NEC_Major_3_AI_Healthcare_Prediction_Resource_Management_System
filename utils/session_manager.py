"""Streamlit session-state helpers for user context."""

import streamlit as st


def initialize_session() -> None:
    """Initialize required session variables without overwriting existing values."""
    try:
        defaults = {
            "is_logged_in": False,
            "user_id": None,
            "username": None,
            "role": None,
        }
        for key, value in defaults.items():
            if key not in st.session_state:
                st.session_state[key] = value
    except (AttributeError, KeyError, TypeError, RuntimeError) as error:
        print(f"Unable to initialize session state: {error}")


def set_user_session(user_id: int, username: str, role: str) -> None:
    """Store user context and mark the current session as logged in."""
    try:
        st.session_state["user_id"] = user_id
        st.session_state["username"] = username
        st.session_state["role"] = role
        st.session_state["is_logged_in"] = True
    except (AttributeError, KeyError, TypeError, RuntimeError) as error:
        print(f"Unable to set user session: {error}")


def clear_session() -> None:
    """Reset all managed session variables to their logged-out defaults."""
    try:
        st.session_state["is_logged_in"] = False
        st.session_state["user_id"] = None
        st.session_state["username"] = None
        st.session_state["role"] = None
    except (AttributeError, KeyError, TypeError, RuntimeError) as error:
        print(f"Unable to clear session state: {error}")


def is_logged_in() -> bool:
    """Return whether the current session is marked as logged in."""
    try:
        return st.session_state.get("is_logged_in") is True
    except (AttributeError, KeyError, TypeError, RuntimeError):
        return False
