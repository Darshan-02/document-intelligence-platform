
import pytest

from app.services.text_processor import chunk_text


def test_chunk_text_returns_multiple_chunks():
    text = "A" * 1200

    chunks = chunk_text(text, chunk_size=500, chunk_overlap=100)

    assert len(chunks) == 3


def test_chunk_text_preserves_all_content():
    text = "This is a sample document for testing chunking."

    chunks = chunk_text(text, chunk_size=20, chunk_overlap=5)

    reconstructed = "".join(chunks)

    for character in set(text.replace(" ", "")):
        assert character in reconstructed


def test_chunk_text_returns_empty_list_for_empty_input():
    assert chunk_text("") == []


def test_chunk_text_rejects_invalid_chunk_size():
    with pytest.raises(ValueError):
        chunk_text("Sample text", chunk_size=0)


def test_chunk_text_rejects_negative_overlap():
    with pytest.raises(ValueError):
        chunk_text("Sample text", chunk_size=100, chunk_overlap=-1)


def test_chunk_text_rejects_overlap_equal_to_chunk_size():
    with pytest.raises(ValueError):
        chunk_text("Sample text", chunk_size=100, chunk_overlap=100)


def test_chunk_text_returns_single_chunk_for_short_text():
    text = "This is a short document."

    chunks = chunk_text(text, chunk_size=500, chunk_overlap=100)

    assert chunks == [text]
