
import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Clean extracted document text.

    Preserves paragraph structure while removing
    unnecessary whitespace and formatting noise.
    """

    if not text:
        return ""

    # Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Remove null characters
    text = text.replace("\x00", "")

    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Replace tabs and repeated spaces with a single space
    text = re.sub(r"[^\S\n]+", " ", text)

    # Remove spaces at the beginning and end of each line
    lines = [line.strip() for line in text.split("\n")]

    text = "\n".join(lines)

    # Replace three or more consecutive newlines with two
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()



def chunk_text(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 100
) -> list[str]:
    """
    Divide text into smaller chunks with overlapping content.

    Args:
        text: Input document text.
        chunk_size: Maximum target size of each chunk in characters.
        chunk_overlap: Number of characters shared between chunks.

    Returns:
        A list of text chunks.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if chunk_overlap < 0:
        raise ValueError("Chunk overlap cannot be negative.")

    if chunk_overlap >= chunk_size:
        raise ValueError("Chunk overlap must be smaller than chunk size.")

    if not text or not text.strip():
        return []

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:

        end = min(start + chunk_size, text_length)

        # Prefer ending at a whitespace boundary.
        if end < text_length:
            boundary = text.rfind(" ", start, end)

            # Avoid creating very small chunks.
            if boundary > start + int(chunk_size * 0.8):
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == text_length:
            break

        next_start = end - chunk_overlap

        # Move forward to the next whitespace boundary.
        boundary = text.find(" ", next_start, end)

        if boundary != -1:
            next_start = boundary + 1

        # Ensure the algorithm always makes progress.
        start = max(start + 1, next_start)

    return chunks
