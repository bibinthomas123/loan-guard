"""
extractor.py — Extract plain text from PDF, DOCX, TXT uploads.
"""
import io
import streamlit as st


def extract_text(uploaded_file) -> str:
    name = uploaded_file.name.lower()
    raw  = uploaded_file.read()
    if name.endswith(".pdf"):
        return _pdf(raw)
    elif name.endswith(".docx"):
        return _docx(raw)
    return raw.decode("utf-8", errors="replace")


def _pdf(raw: bytes) -> str:
    try:
        import pdfplumber
        with pdfplumber.open(io.BytesIO(raw)) as pdf:
            pages = [p.extract_text() or "" for p in pdf.pages]
        return "\n\n".join(pages)
    except Exception as e:
        st.error(f"PDF error: {e}")
        return ""


def _docx(raw: bytes) -> str:
    try:
        from docx import Document
        doc = Document(io.BytesIO(raw))
        return "\n\n".join(p.text for p in doc.paragraphs if p.text.strip())
    except Exception as e:
        st.error(f"DOCX error: {e}")
        return ""