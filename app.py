import streamlit as st
import tempfile
from welcome import render as welcome_render

# ✅ FIXED AUTH IMPORT
from auth import render as auth_render

from ui_components import load_theme, sidebar_ui, show_credits
from credits import init_credits, has_credits, deduct_credits
from pdf_uploader import upload_pdf
from pdf_reader import extract_pages
from navigation import page_selector
from qa_engine import ask_question
from auto_question_generator import generate_all_questions_from_page

# ✅ HISTORY IMPORTS (DO NOT CHANGE)
from qa_history_manager import (
    save_button,
    history_sidebar_ui,
    view_saved_histories
)

# ✅ WEAK AREA DETECTOR IMPORT
from weak_area_detector import WeakAreaDetector


# ==================================================
# 🔀 SCREEN ROUTING
# ==================================================
if "screen" not in st.session_state:
    st.session_state.screen = "welcome"

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False


# ==================================================
# 🌟 WELCOME SCREEN
# ==================================================
if st.session_state.screen == "welcome":
    st.set_page_config(page_title="DocMind", layout="wide")
    welcome_render()
    st.stop()


# ==================================================
# 🔐 AUTH SCREEN (FIXED)
# ==================================================
if st.session_state.screen == "auth":
    st.set_page_config(page_title="DocMind", layout="centered")
    auth_render()
    st.stop()


# ==================================================
# 🚀 MAIN APP (AUTHENTICATED)
# ==================================================
st.set_page_config(page_title="DocMind", layout="wide")
st.title("DocMind")

load_theme()
init_credits()

# ✅ WEAK AREA DETECTOR INIT
if "weak_detector" not in st.session_state:
    st.session_state.weak_detector = WeakAreaDetector()

# ---------------- CREDIT CHECK ----------------
if not has_credits():
    st.error("❌ No credits left. Please recharge.")
    st.stop()

show_credits(st.session_state.credits)

# ---------------- SIDEBAR ----------------
if st.sidebar.button("Logout"):
    st.session_state.clear()
    st.session_state.screen = "welcome"
    st.rerun()

sidebar_ui()

# ---------------- PDF UPLOAD ----------------
uploaded_file = upload_pdf()
if not uploaded_file:
    st.info("⬆️ Upload a PDF to start")
    st.stop()

# ---------------- DEDUCT CREDIT ONLY ONCE ----------------
if "uploaded_once" not in st.session_state:
    deduct_credits()
    st.session_state.uploaded_once = True
    st.success(
        f"File uploaded ✅ Credits deducted ({st.session_state.credits} left)."
    )

# ---------------- SAVE PDF TO TEMP FILE ----------------
if "pdf_path" not in st.session_state:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.getbuffer())
        st.session_state.pdf_path = tmp.name

pdf_path = st.session_state.pdf_path

# ---------------- PDF PROCESSING ----------------
if "pages" not in st.session_state:
    st.session_state.pages = extract_pages(pdf_path)

pages = st.session_state.pages


# ==================================================
# 📄 PAGE NAVIGATION
# ==================================================
selected_page, page_text = page_selector(pages)


# ==================================================
# ❓ PAGE Q&A
# ==================================================
st.subheader(" ❓ Ask a Question")

if "page_qa" not in st.session_state:
    st.session_state.page_qa = {}

question = st.text_input(
    "Type your question",
    key=f"question_{selected_page}"
)

if question:
    with st.spinner("Searching answer from PDF..."):
        answer = ask_question(page_text, question)

    st.success(answer)

    # ✅ WEAK AREA LOGGING
    st.session_state.weak_detector.log_interaction(
        topic=f"Page {selected_page}",
        confidence_score=50,
        time_spent_seconds=60
    )

    st.session_state.page_qa.setdefault(selected_page, []).append({
        "question": question,
        "answer": answer
    })


# ==================================================
# 🧠 AUTO-GENERATED IMPORTANT QUESTIONS
# ==================================================
st.divider()
st.subheader("Auto-Generated Important Questions")

if st.button("Generate Important Questions", key=f"gen_questions_{selected_page}"):
    with st.spinner("Analyzing selected page..."):
        try:
            questions = generate_all_questions_from_page(page_text)
            st.markdown(questions)

            st.session_state.page_qa.setdefault(selected_page, [])

            for q in questions.split("\n"):
                if q.strip():
                    st.session_state.page_qa[selected_page].append({
                        "question": q,
                        "answer": ""
                    })
        except Exception as e:
            st.error(f"❌ Failed to generate questions: {e}")


# ==================================================
# 💾 SAVE CURRENT PAGE
# ==================================================
if selected_page in st.session_state.page_qa:
    save_button(
        pdf_name=uploaded_file.name,
        page_number=selected_page,
        qa_list=st.session_state.page_qa[selected_page]
    )


# ==================================================
# 📉 WEAK AREA DETECTOR DASHBOARD
# ==================================================
st.divider()
st.subheader("📉 Weak Area Detector")

weak_areas = st.session_state.weak_detector.detect_weak_areas()

if not weak_areas:
    st.info("✅ No weak areas detected yet. Keep learning!")
else:
    for area in weak_areas:
        st.warning(
            f"📌 **{area['topic']}**  \n"
            f"📉 Weakness Score: **{area['weakness_score']}%**  \n"
            f"👉 Suggestion: {area['suggestion']}"
        )


# ==================================================
# 📂 VIEW SAVED HISTORY
# ==================================================
selected_history_pdf = history_sidebar_ui()

if selected_history_pdf:
    view_saved_histories(selected_history_pdf)
