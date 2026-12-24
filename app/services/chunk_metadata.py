
from app.services.text_processor import clean_text, chunk_text


def create_document_chunks(
    text: str,
    document_name: str,
    chunk_size: int = 500,
    chunk_overlap: int = 100
) -> list[dict]:
    """Clean and split text, then attach source metadata to each chunk."""

    if not document_name.strip():
        raise ValueError("Document name cannot be empty.")

    cleaned_text = clean_text(text)

    chunks = chunk_text(
        cleaned_text,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    return [
        {
            "chunk_id": index,
            "document_name": document_name,
            "chunk_text": chunk,
            "page_number": None
        }
        for index, chunk in enumerate(chunks, start=1)
    ]
