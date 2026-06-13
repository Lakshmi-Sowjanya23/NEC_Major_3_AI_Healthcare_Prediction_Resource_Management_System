"""
signin_signup.py
Authentication module for AI Healthcare Prediction & Resource Management System.
Uses SQLite (users.db) + SHA-256 password hashing.
No external auth libraries, no API keys, no hardcoded credentials.
"""

import sqlite3
import hashlib
import re
import streamlit as st

# ──────────────────────────────────────────────────────────────────────────────
# DATABASE SETUP
# ──────────────────────────────────────────────────────────────────────────────

DB_PATH = "users.db"


def _get_connection() -> sqlite3.Connection:
    """Return a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row          # rows behave like dicts
    return conn


def init_db() -> None:
    """Create the users table if it does not exist."""
    conn = _get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name     TEXT    NOT NULL,
            username      TEXT    NOT NULL UNIQUE,
            email         TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL,
            role          TEXT    NOT NULL CHECK(role IN ('Patient', 'Doctor', 'Admin'))
        )
        """
    )
    conn.commit()
    conn.close()


# ──────────────────────────────────────────────────────────────────────────────
# HELPER / DATABASE FUNCTIONS  (importable from other modules if needed)
# ──────────────────────────────────────────────────────────────────────────────

def hash_password(password: str) -> str:
    """Return SHA-256 hex digest of *password*."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def username_exists(username: str) -> bool:
    """Return True if *username* already exists in the database."""
    conn = _get_connection()
    row = conn.execute(
        "SELECT id FROM users WHERE username = ?", (username.strip(),)
    ).fetchone()
    conn.close()
    return row is not None


def email_exists(email: str) -> bool:
    """Return True if *email* already exists in the database."""
    conn = _get_connection()
    row = conn.execute(
        "SELECT id FROM users WHERE email = ?", (email.strip().lower(),)
    ).fetchone()
    conn.close()
    return row is not None


def create_user(full_name: str, username: str, email: str,
                password: str, role: str) -> tuple[bool, str]:
    """
    Insert a new user.
    Returns (True, "Account created successfully.") on success,
    or (False, error_message) on failure.
    """
    try:
        conn = _get_connection()
        conn.execute(
            """
            INSERT INTO users (full_name, username, email, password_hash, role)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                full_name.strip(),
                username.strip(),
                email.strip().lower(),
                hash_password(password),
                role,
            ),
        )
        conn.commit()
        conn.close()
        return True, "Account created successfully."
    except sqlite3.IntegrityError as e:
        msg = str(e)
        if "username" in msg:
            return False, "Username is already taken."
        if "email" in msg:
            return False, "An account with this email already exists."
        return False, f"Database error: {e}"
    except Exception as e:
        return False, f"Unexpected error: {e}"


def authenticate_user(username: str, password: str,
                      role: str) -> tuple[bool, dict | str]:
    """
    Verify credentials.
    Returns (True, user_dict) on success, (False, error_message) on failure.
    """
    try:
        conn = _get_connection()
        row = conn.execute(
            """
            SELECT id, full_name, username, email, role
            FROM   users
            WHERE  username = ? AND password_hash = ? AND role = ?
            """,
            (username.strip(), hash_password(password), role),
        ).fetchone()
        conn.close()
        if row:
            return True, dict(row)
        return False, "Invalid username, password, or role."
    except Exception as e:
        return False, f"Unexpected error: {e}"


def get_user_by_username(username: str) -> dict | None:
    """Return user dict for *username*, or None if not found."""
    try:
        conn = _get_connection()
        row = conn.execute(
            "SELECT id, full_name, username, email, role FROM users WHERE username = ?",
            (username.strip(),),
        ).fetchone()
        conn.close()
        return dict(row) if row else None
    except Exception:
        return None


# ──────────────────────────────────────────────────────────────────────────────
# VALIDATION HELPERS
# ──────────────────────────────────────────────────────────────────────────────

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _valid_email(email: str) -> bool:
    return bool(_EMAIL_RE.match(email))


def _password_strength(pw: str) -> tuple[bool, str]:
    """Minimum 8 chars, at least one digit."""
    if len(pw) < 8:
        return False, "Password must be at least 8 characters."
    if not any(c.isdigit() for c in pw):
        return False, "Password must contain at least one number."
    return True, ""


# ──────────────────────────────────────────────────────────────────────────────
# CSS  (dark theme, consistent with the project)
# ──────────────────────────────────────────────────────────────────────────────

_CSS = """
<style>
/* ── root / page ───────────────────────────────────────────── */
html, body, [data-testid="stAppViewContainer"] {
    background: #0d1117;
    color: #e6edf3;
    font-family: 'Segoe UI', system-ui, sans-serif;
}

/* hide default Streamlit header & footer */
header[data-testid="stHeader"],
footer { visibility: hidden; }

/* ── auth card ─────────────────────────────────────────────── */
.auth-wrapper {
    display: flex;
    justify-content: center;
    align-items: flex-start;
    padding: 3rem 1rem 2rem;
}
.auth-card {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 14px;
    padding: 2.4rem 2.2rem 2rem;
    width: 100%;
    max-width: 480px;
    box-shadow: 0 8px 40px rgba(0,0,0,0.55);
}

/* ── hero header ────────────────────────────────────────────── */
.auth-hero {
    text-align: center;
    margin-bottom: 1.8rem;
}
.auth-hero .icon {
    font-size: 3rem;
    line-height: 1;
}
.auth-hero h1 {
    font-size: 1.55rem;
    font-weight: 700;
    color: #e6edf3;
    margin: 0.4rem 0 0.15rem;
    letter-spacing: -0.3px;
}
.auth-hero p {
    font-size: 0.83rem;
    color: #8b949e;
    margin: 0;
}

/* ── tab styling ─────────────────────────────────────────────── */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background: #0d1117;
    border-radius: 8px;
    padding: 3px;
    gap: 4px;
    border-bottom: none !important;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    background: transparent;
    border-radius: 6px;
    color: #8b949e;
    font-weight: 500;
    font-size: 0.9rem;
    padding: 0.45rem 1.4rem;
    border: none !important;
    flex: 1;
    justify-content: center;
}
[data-testid="stTabs"] [aria-selected="true"] {
    background: #21262d !important;
    color: #58a6ff !important;
}

/* ── form inputs ─────────────────────────────────────────────── */
[data-testid="stTextInput"] input,
[data-testid="stSelectbox"] > div > div {
    background: #0d1117 !important;
    border: 1px solid #30363d !important;
    border-radius: 8px !important;
    color: #e6edf3 !important;
    font-size: 0.9rem !important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stSelectbox"] > div > div:focus-within {
    border-color: #388bfd !important;
    box-shadow: 0 0 0 3px rgba(56,139,253,0.18) !important;
}
[data-testid="stTextInput"] label,
[data-testid="stSelectbox"] label {
    color: #8b949e !important;
    font-size: 0.8rem !important;
    font-weight: 500 !important;
    margin-bottom: 2px !important;
}

/* ── primary button ─────────────────────────────────────────── */
[data-testid="stButton"] > button[kind="primary"] {
    background: #238636 !important;
    border: 1px solid #2ea043 !important;
    color: #ffffff !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.5rem 1rem !important;
    width: 100%;
    transition: background 0.15s;
}
[data-testid="stButton"] > button[kind="primary"]:hover {
    background: #2ea043 !important;
}

/* ── role badge hint ────────────────────────────────────────── */
.role-hint {
    display: flex;
    gap: 0.5rem;
    margin-bottom: 0.8rem;
    flex-wrap: wrap;
}
.role-chip {
    font-size: 0.75rem;
    background: #21262d;
    border: 1px solid #30363d;
    border-radius: 20px;
    padding: 2px 10px;
    color: #8b949e;
}

/* ── divider ────────────────────────────────────────────────── */
.auth-divider {
    border: none;
    border-top: 1px solid #21262d;
    margin: 1.2rem 0;
}

/* ── password strength bar ──────────────────────────────────── */
.strength-bar-wrap {
    height: 4px;
    border-radius: 2px;
    background: #21262d;
    margin-top: 4px;
    overflow: hidden;
}
.strength-bar {
    height: 100%;
    border-radius: 2px;
    transition: width 0.3s, background 0.3s;
}
</style>
"""


def _strength_color(pw: str) -> tuple[int, str, str]:
    """Return (score 0-3, hex_color, label) for a password."""
    score = 0
    if len(pw) >= 8:   score += 1
    if any(c.isdigit() for c in pw): score += 1
    if any(c in "!@#$%^&*()_+-=[]{}|;':\",./<>?" for c in pw): score += 1
    colors = {0: "#da3633", 1: "#d29922", 2: "#388bfd", 3: "#238636"}
    labels = {0: "Weak", 1: "Fair", 2: "Good", 3: "Strong"}
    return score, colors.get(score, "#da3633"), labels.get(score, "Weak")


# ──────────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ──────────────────────────────────────────────────────────────────────────────

def _init_session() -> None:
    defaults = {
        "logged_in": False,
        "role": "",
        "user": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def logout() -> None:
    """Clear auth session state and rerun."""
    st.session_state.logged_in = False
    st.session_state.role = ""
    st.session_state.user = None
    st.rerun()


# ──────────────────────────────────────────────────────────────────────────────
# SIGN-IN TAB
# ──────────────────────────────────────────────────────────────────────────────

def _sign_in_tab() -> None:
    role = st.selectbox(
        "Role",
        options=["Patient", "Doctor", "Admin"],
        key="si_role",
        format_func=lambda r: {"Patient": "🧑‍🦯  Patient",
                                "Doctor":  "👨‍⚕️  Doctor",
                                "Admin":   "🛡️  Admin"}[r],
    )

    username = st.text_input("Username", key="si_username",
                             placeholder="your_username")
    password = st.text_input("Password", type="password", key="si_password",
                             placeholder="••••••••")

    st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)

    if st.button("Login", key="btn_login", type="primary"):
        if not username or not password:
            st.error("Please fill in all fields.")
            return

        ok, result = authenticate_user(username, password, role)
        if ok:
            st.session_state.logged_in = True
            st.session_state.role = result["role"]
            st.session_state.user = result
            st.success(f"Welcome back, {result['full_name']}! Redirecting…")
            st.rerun()
        else:
            st.error(result)


# ──────────────────────────────────────────────────────────────────────────────
# SIGN-UP TAB
# ──────────────────────────────────────────────────────────────────────────────

def _sign_up_tab() -> None:
    full_name = st.text_input("Full Name", key="su_name",
                              placeholder="Dr. Jane Smith")
    username  = st.text_input("Username", key="su_username",
                              placeholder="jane_smith")
    email     = st.text_input("Email", key="su_email",
                              placeholder="jane@hospital.org")

    col1, col2 = st.columns(2)
    with col1:
        password = st.text_input("Password", type="password", key="su_pw",
                                 placeholder="Min 8 chars")
    with col2:
        confirm  = st.text_input("Confirm Password", type="password",
                                 key="su_pw2", placeholder="Repeat password")

    # Live password strength indicator
    if password:
        score, color, label = _strength_color(password)
        pct = int((score / 3) * 100)
        st.markdown(
            f"""
            <div style="font-size:0.75rem; color:#8b949e;
                        display:flex; justify-content:space-between;
                        margin-bottom:2px;">
                <span>Password strength</span><span style="color:{color}">{label}</span>
            </div>
            <div class="strength-bar-wrap">
                <div class="strength-bar"
                     style="width:{pct}%; background:{color};"></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    role = st.selectbox(
        "Role",
        options=["Patient", "Doctor", "Admin"],
        key="su_role",
        format_func=lambda r: {"Patient": "🧑‍🦯  Patient",
                                "Doctor":  "👨‍⚕️  Doctor",
                                "Admin":   "🛡️  Admin"}[r],
    )

    st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)

    if st.button("Create Account", key="btn_signup", type="primary"):
        # ── field presence ──
        if not all([full_name, username, email, password, confirm]):
            st.error("All fields are required.")
            return

        # ── email format ──
        if not _valid_email(email):
            st.error("Enter a valid email address.")
            return

        # ── password strength ──
        strong, reason = _password_strength(password)
        if not strong:
            st.warning(reason)
            return

        # ── password match ──
        if password != confirm:
            st.error("Passwords do not match.")
            return

        # ── duplicate checks ──
        if username_exists(username):
            st.error("That username is already taken. Choose another.")
            return
        if email_exists(email):
            st.error("An account with this email already exists. Try signing in.")
            return

        # ── create ──
        ok, msg = create_user(full_name, username, email, password, role)
        if ok:
            st.success(f"✅ {msg}  Please sign in with your new credentials.")
        else:
            st.error(msg)


# ──────────────────────────────────────────────────────────────────────────────
# PUBLIC ENTRY POINT  (called from app.py)
# ──────────────────────────────────────────────────────────────────────────────

def authentication_page() -> None:
    """
    Render the full Sign In / Sign Up UI.
    If the user is already logged in this function returns immediately;
    app.py is responsible for showing the correct dashboard afterwards.
    """
    _init_session()

    if st.session_state.logged_in:
        return          # already authenticated — let app.py handle routing

    # Ensure DB table exists on first run
    init_db()

    # Inject dark-theme CSS
    st.markdown(_CSS, unsafe_allow_html=True)

    # ── centred card ──────────────────────────────────────────────────────────
    _, mid, _ = st.columns([1, 1.6, 1])
    with mid:
        # Hero
        st.markdown(
            """
            <div class="auth-hero">
                <div class="icon">🏥</div>
                <h1>AI Healthcare System</h1>
                <p>Prediction &amp; Resource Management</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        tab_in, tab_up = st.tabs(["🔑  Sign In", "✨  Sign Up"])

        with tab_in:
            st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
            try:
                _sign_in_tab()
            except Exception as e:
                st.error(f"Sign-in error: {e}")

        with tab_up:
            st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
            try:
                _sign_up_tab()
            except Exception as e:
                st.error(f"Sign-up error: {e}")