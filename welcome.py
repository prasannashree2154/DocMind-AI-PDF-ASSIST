import streamlit as st

def render():
    # ---------- CSS ----------
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #4f46e5, #9333ea);
    }

    .center-wrapper {
        display: flex;
        justify-content: center;
        align-items: center;
        height: 90vh;
    }

    .center-card {
        background-color: #020617; /* black block */
        padding: 55px 70px;
        border-radius: 22px;
        width: 520px;
        text-align: center;
        box-shadow: 0 25px 60px rgba(0,0,0,0.6);
        animation: fadeScale 0.9s ease-out;
    }

    .card-title {
        font-size: 40px;
        font-weight: 800;
        color: #FFFFFF;
        margin-bottom: 12px;
        animation: slideDown 0.8s ease-out;
    }

    .card-title span {
        color: #a78bfa;
    }

    .card-desc {
        font-size: 18px;
        color: #c7d2fe;
        margin-bottom: 30px;
        line-height: 1.6;
        animation: fadeIn 1.2s ease-out;
    }

    .start-btn button {
        background-color: #7c3aed;
        color: #ffffff;
        font-size: 17px;
        padding: 14px 42px;
        border-radius: 14px;
        border: none;
        cursor: pointer;
        transition: all 0.3s ease;
        animation: bounceIn 1.3s ease-out;
    }

    .start-btn button:hover {
        background-color: #6d28d9;
        transform: translateY(-3px);
        box-shadow: 0 14px 30px rgba(0,0,0,0.5);
    }

    @keyframes fadeScale {
        from { opacity: 0; transform: scale(0.92); }
        to { opacity: 1; transform: scale(1); }
    }

    @keyframes slideDown {
        from { opacity: 0; transform: translateY(-18px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }

    @keyframes bounceIn {
        0% { opacity: 0; transform: translateY(12px); }
        60% { opacity: 1; transform: translateY(-4px); }
        100% { transform: translateY(0); }
    }
    </style>
    """, unsafe_allow_html=True)

    # ---------- UI ----------
    st.markdown("""
    <div class="center-wrapper">
        <div class="center-card">
            <div class="card-title">
                Welcome to <span>DocMind</span>
            </div>
            <div class="card-desc">
                Chat smarter with your PDFs
            </div>
    """, unsafe_allow_html=True)

    # 🔘 BUTTON (INSIDE SAME BLOCK)
    st.markdown('<div class="start-btn">', unsafe_allow_html=True)
    if st.button("🚀 Get Started"):
        st.session_state.screen = "auth"
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)
