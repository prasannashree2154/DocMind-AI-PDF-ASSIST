import streamlit as st


def load_theme():
    st.markdown(
        """
        <style>
        /* ================= GLOBAL BACKGROUND ================= */
        .stApp {
            background: linear-gradient(
                rgba(79,70,229,0.75),
                rgba(147,51,234,0.75)
            );
            background-size: cover;
            background-position: center;
            color: #E5E7EB;
            font-family: 'Segoe UI', sans-serif;
        }

        /* ================= SIDEBAR ================= */
        [data-testid="stSidebar"] {
            background: rgba(30, 27, 75, 0.95);
            color: #E5E7EB;
            border-right: 1px solid rgba(255,255,255,0.08);
        }

        /* ================= HEADINGS ================= */
        h1, h2, h3, h4 {
            color: #E0E7FF;
            font-weight: 700;
        }

        /* ================= TEXT INPUTS ================= */
        input, textarea {
            background-color: rgba(15, 23, 42, 0.9) !important;
            color: #E5E7EB !important;
            border-radius: 10px !important;
            border: 1px solid rgba(255,255,255,0.15) !important;
        }

        /* ================= TEXT AREA ================= */
        .stTextArea textarea {
            background-color: rgba(15, 23, 42, 0.9) !important;
            color: #E5E7EB !important;
            border-radius: 12px !important;
        }

        /* ================= BUTTONS ================= */
        .stButton>button {
            background: linear-gradient(135deg, #4F46E5, #9333EA);
            color: #FFFFFF;
            border-radius: 12px;
            padding: 0.7em 1.4em;
            font-weight: 600;
            border: none;
            transition: all 0.25s ease;
            box-shadow: 0 8px 25px rgba(0,0,0,0.35);
        }

        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 14px 35px rgba(0,0,0,0.45);
            background: linear-gradient(135deg, #4338CA, #7E22CE);
        }

        /* ================= EXPANDERS ================= */
        .streamlit-expanderHeader {
            background-color: rgba(30, 41, 59, 0.9);
            border-radius: 10px;
            color: #E5E7EB;
        }

        /* ================= DIVIDERS ================= */
        .stDivider {
            border-top: 1px solid rgba(255,255,255,0.15);
        }

        /* ================= CREDITS ================= */
        .credits {
            color: #FACC15;
            font-weight: 700;
            font-size: 18px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


def sidebar_ui():
    """
    Sidebar layout only.
    NO save button.
    NO history logic.
    """
    st.sidebar.title("📂 Menu")
    st.sidebar.markdown("Use the app controls below")


def show_credits(credits):
    st.sidebar.markdown(
        f"<div class='credits'>💎 Credits: {credits}</div>",
        unsafe_allow_html=True
    )
