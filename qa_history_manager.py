import os
import json
from datetime import datetime
import streamlit as st

# ===============================
# CONFIG
# ===============================
HISTORY_DIR = "saved_chats"
os.makedirs(HISTORY_DIR, exist_ok=True)


# ===============================
# SAVE BUTTON (ONLY SAVES ON CLICK)
# ===============================
def save_button(pdf_name: str, page_number: int, qa_list: list):
    """
    Saves ONLY when user clicks this button.
    Saves: PDF name, page number, date & time, and Q&A of THAT PAGE ONLY.
    """

    if st.button("💾 Save Current Page", key=f"save_{pdf_name}_{page_number}"):

        if not qa_list:
            st.warning("Nothing to save on this page.")
            return

        timestamp = datetime.now()
        time_str = timestamp.strftime("%Y-%m-%d %H:%M:%S")

        data = {
            "pdf_name": pdf_name,
            "page_number": page_number,
            "saved_time": time_str,
            "qa": qa_list
        }

        filename = f"{pdf_name.replace('.pdf','')}_page_{page_number}_{timestamp.strftime('%Y%m%d_%H%M%S')}.json"
        filepath = os.path.join(HISTORY_DIR, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        st.success("✅ Page history saved")


# ===============================
# HISTORY DROPDOWN (PDF + PAGE + TIME)
# ===============================
def history_sidebar_ui():
    """
    Sidebar dropdown:
    Shows → PDF_NAME | Page X | Date Time
    """

    files = sorted(
        [f for f in os.listdir(HISTORY_DIR) if f.endswith(".json")],
        reverse=True
    )

    if not files:
        st.sidebar.info("No history yet")
        return None

    display_map = {}

    for file in files:
        path = os.path.join(HISTORY_DIR, file)
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)

            label = (
                f"{data['pdf_name']} | "
                f"Page {data['page_number']} | "
                f"{data['saved_time']}"
            )
            display_map[label] = file

        except Exception:
            continue

    selected = st.sidebar.selectbox(
        "Saved History",
        ["None"] + list(display_map.keys())
    )

    if selected == "None":
        return None

    return display_map[selected]


# ===============================
# VIEW SAVED HISTORY
# ===============================
def view_saved_histories(filename: str):
    """
    Displays saved Q&A for selected history item
    """

    path = os.path.join(HISTORY_DIR, filename)

    if not os.path.exists(path):
        st.error("Saved file not found")
        return

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    st.subheader("📂 Saved Page History")
    st.markdown(
        f"""
        **PDF:** {data['pdf_name']}  
        **Page:** {data['page_number']}  
        **Saved at:** {data['saved_time']}
        """
    )

    st.divider()

    for i, qa in enumerate(data["qa"], 1):
        st.markdown(f"**Q{i}:** {qa['question']}")
        if qa["answer"]:
            st.markdown(f"**A:** {qa['answer']}")
        st.divider()
