# auth.py
import streamlit as st
import sqlite3
import hashlib

# ================= DATABASE =================
conn = sqlite3.connect("users.db", check_same_thread=False)
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password TEXT
)
""")
conn.commit()

# ================= UTIL =================
def _hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

# ================= THEME =================
def _auth_theme():
    st.markdown("""
    <style>
    header {visibility: hidden;}

    .stApp {
        background: linear-gradient(rgba(79,70,229,0.85), rgba(147,51,234,0.85));
        color: #FFFFFF;
    }

    /* TOP LEFT TITLE */
    .top-title {
        padding: 18px 0 8px 40px;
        font-size: 34px;
        font-weight: 900;
        color: #FFFFFF;
        letter-spacing: 0.5px;
    }

    .divider {
        height: 2px;
        background: rgba(255,255,255,0.25);
        margin: 14px 0 34px;
    }

    .center {
        display: flex;
        justify-content: center;
    }

    .form {
        width: 250px;
    }

    label {
        color: #FFFFFF !important;
        font-weight: 700 !important;
        font-size: 14px !important;
    }

    input {
        background: #111827 !important;
        color: #FFFFFF !important;
        height: 38px !important;
        padding: 6px 10px !important;
        border-radius: 10px !important;
        font-size: 14px !important;
        font-weight: 600 !important;
    }

    [data-testid="stTextInput"] {
        max-width: 250px;
        margin: auto;
    }

    /* MEDIUM SIZE BUTTONS */
    .stButton > button {
        width: 100%;
        background: #FFFFFF !important;
        color: #4F46E5 !important;
        font-weight: 800 !important;
        font-size: 15px !important;
        border-radius: 10px !important;
        margin-top: 14px;
        padding: 12px 16px !important;
        transition: all 0.25s ease;
    }

    .stButton > button:hover {
        background: #020617 !important;
        color: #FFFFFF !important;
        transform: translateY(-2px);
        box-shadow: 0 10px 22px rgba(0,0,0,0.45);
    }
    </style>
    """, unsafe_allow_html=True)

# ================= LOGIN =================
def _login_ui():
    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")

    if st.button("Login"):
        c.execute(
            "SELECT 1 FROM users WHERE username=? AND password=?",
            (username, _hash(password))
        )
        if c.fetchone():
            st.session_state.authenticated = True
            st.session_state.user = username
            st.session_state.screen = "app"
            st.rerun()
        else:
            st.error("Invalid username or password")

# ================= SIGNUP =================
def _signup_ui():
    username = st.text_input("Username", key="signup_user")
    password = st.text_input("Password", type="password", key="signup_pass")

    if st.button("Create Account"):
        try:
            c.execute(
                "INSERT INTO users VALUES (?, ?)",
                (username, _hash(password))
            )
            conn.commit()
            st.success("Account created. Please login.")
            st.session_state.auth_tab = "login"
        except sqlite3.IntegrityError:
            st.error("Username already exists")

# ================= RENDER =================
def render():
    _auth_theme()

    if "auth_tab" not in st.session_state:
        st.session_state.auth_tab = "login"

    # Top-left DocMind
    st.markdown('<div class="top-title">DocMind</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("Login", key="tab_login"):
            st.session_state.auth_tab = "login"

    with col2:
        if st.button("Sign Up", key="tab_signup"):
            st.session_state.auth_tab = "signup"

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    st.markdown('<div class="center"><div class="form">', unsafe_allow_html=True)
    if st.session_state.auth_tab == "login":
        _login_ui()
    else:
        _signup_ui()
    st.markdown('</div></div>', unsafe_allow_html=True)
