import pytest

from app.services.chunk_metadata import create_document_chunks


def test_create_document_chunks():
    text = "This is a sample document for testing."

    chunks = create_document_chunks(text, "sample.pdf")

    assert len(chunks) > 0
    assert chunks[0]["chunk_id"] == 1
    assert chunks[0]["document_name"] == "sample.pdf"
    assert chunks[0]["chunk_text"] == text
    assert chunks[0]["page_number"] is None


def test_chunk_ids_are_sequential():
    text = "Document intelligence platform. " * 100

    chunks = create_document_chunks(
        text,
        "sample.pdf",
        chunk_size=100,
        chunk_overlap=20
    )

    assert len(chunks) > 1

    for index, chunk in enumerate(chunks, start=1):
        assert chunk["chunk_id"] == index


def test_document_name_in_all_chunks():
    text = "This is a test document. " * 100

    chunks = create_document_chunks(
        text,
        "report.pdf",
        chunk_size=100,
        chunk_overlap=20
    )

    for chunk in chunks:
        assert chunk["document_name"] == "report.pdf"


def test_empty_text():
    chunks = create_document_chunks("", "sample.pdf")

    assert chunks == []


def test_blank_document_name():
    with pytest.raises(ValueError):
        create_document_chunks("Sample text", "   ")


def test_empty_document_name():
    with pytest.raises(ValueError):
        create_document_chunks("Sample text", "")


def test_page_number_initially_none():
    text = "Testing page metadata."

    chunks = create_document_chunks(text, "sample.pdf")

    for chunk in chunks:
        assert chunk["page_number"] is None