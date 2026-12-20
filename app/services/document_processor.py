
from pathlib import Path

from pypdf import PdfReader
from docx import Document


def extract_text(file_path: str) -> str:
    """
    Extract text from PDF, DOCX, or TXT documents.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = path.suffix.lower()

    if extension == ".pdf":
        reader = PdfReader(str(path))

        extracted_text = []

        for page in reader.pages:
            text = page.extract_text()

            if text:
                extracted_text.append(text)

        return "\n".join(extracted_text)

    elif extension == ".docx":
        document = Document(str(path))

        extracted_text = []

        for paragraph in document.paragraphs:
            if paragraph.text.strip():
                extracted_text.append(paragraph.text)

        return "\n".join(extracted_text)

    elif extension == ".txt":
        return path.read_text(encoding="utf-8")

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )
