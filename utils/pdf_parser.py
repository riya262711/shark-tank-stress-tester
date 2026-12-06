from pypdf import PdfReader

def extract_text_from_pdf(uploaded_file) -> str:
    """Extracts plain text from a Streamlit UploadedFile PDF."""
    reader = PdfReader(uploaded_file)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(pages).strip()