import streamlit as st

# Configuration
POINTS_PER_USER = 50      # Starting credits
POINTS_PER_UPLOAD = 1     # Deducted per file upload

def init_credits():
    """Initialize credits if not already in session."""
    if "credits" not in st.session_state:
        st.session_state.credits = POINTS_PER_USER

def deduct_credits():
    """Deduct points for a PDF upload."""
    if st.session_state.credits >= POINTS_PER_UPLOAD:
        st.session_state.credits -= POINTS_PER_UPLOAD

def show_credits():
    """Show credits in sidebar."""
    st.sidebar.metric("💳 Credits Left", st.session_state.credits)

def has_credits():
    """Check if user has enough credits."""
    return st.session_state.credits >= POINTS_PER_UPLOAD
