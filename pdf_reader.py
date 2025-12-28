# pdf_reader.py
import fitz  # PyMuPDF


def extract_pages(pdf_path: str):
    """
    Extract text page-wise from a PDF file path
    """
    doc = fitz.open(pdf_path)
    pages = {}

    for i, page in enumerate(doc):
        text = page.get_text().strip()
        pages[i + 1] = text if text else "⚠️ No readable text on this page."

    doc.close()
    return pages
