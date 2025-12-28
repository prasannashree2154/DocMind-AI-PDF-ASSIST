import streamlit as st
from credits import deduct_credits

def upload_pdf():
    pdf = st.file_uploader("📄 Upload PDF", type=["pdf"])
    if pdf:
        deduct_credits()
    return pdf
