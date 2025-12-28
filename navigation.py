import streamlit as st

def page_selector(pages: dict):
    """
    Args:
        pages (dict): {page_label: page_text}

    Returns:
        selected_page (str)
        page_text (str)
    """
    st.sidebar.title("📄 Page Navigation")

    selected_page = st.sidebar.selectbox(
        "Select Page",
        list(pages.keys())
    )

    st.markdown(f"### Viewing: {selected_page}")
    st.text_area(
        "Page Content",
        pages[selected_page],
        height=300
    )

    return selected_page, pages[selected_page]
