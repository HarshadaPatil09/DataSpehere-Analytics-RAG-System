import os
from pypdf import PdfReader
import docx  
def extract_text_from_file(file_path: str) -> str:
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extract_text_from_pdf(file_path)

    if ext == ".txt":
        return extract_text_from_txt(file_path)

    if ext == ".md":
        return extract_text_from_markdown(file_path)

    if ext == ".docx":
        return extract_text_from_docx(file_path)

    raise ValueError(f"Unsupported file format: {ext}")

def extract_text_from_pdf(file_path: str) -> str:
    try:
        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""
            text += "\n"

        return text.strip()

    except Exception as e:
        raise ValueError(f"PDF extraction failed: {str(e)}")


def extract_text_from_txt(file_path: str) -> str:
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read().strip()
    except Exception as e:
        raise ValueError(f"TXT extraction failed: {str(e)}")


def extract_text_from_markdown(file_path: str) -> str:
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
            return content.strip()
    except Exception as e:
        raise ValueError(f"Markdown extraction failed: {str(e)}")


def extract_text_from_docx(file_path: str) -> str:
    try:
        document = docx.Document(file_path)
        text = "\n".join([para.text for para in document.paragraphs])
        return text.strip()
    except Exception as e:
        raise ValueError(f"DOCX extraction failed: {str(e)}")
