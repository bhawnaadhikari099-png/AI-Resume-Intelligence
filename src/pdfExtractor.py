import pymupdf
from pathlib import Path


def extract_pdf_text(pdf_path: Path) -> str:

    if not pdf_path.is_file():
        raise FileNotFoundError("Resume PDF not found")

    resume_text = ""

    with pymupdf.open(pdf_path) as document:

        for page in document:
            resume_text += page.get_text() + "\n"

    if not resume_text.strip():
        raise ValueError("No text found in resume")

    return resume_text