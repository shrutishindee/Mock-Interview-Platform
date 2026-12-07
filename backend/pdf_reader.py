from pypdf import PdfReader


class PdfReadError(Exception):
    pass


def read_pdf_text(path: str) -> str:
    """Return the text of a PDF. Raises PdfReadError if it can't be read or has no text."""
    try:
        reader = PdfReader(path)
        text = "\n".join((page.extract_text() or "") for page in reader.pages).strip()
    except Exception as e:
        raise PdfReadError(f"Could not read PDF: {e}") from e
    if not text:
        raise PdfReadError("No text found in PDF (it may be a scanned image).")
    return text
