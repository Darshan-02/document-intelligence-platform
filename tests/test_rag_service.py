import pytest

import app.services.rag_service as rag_service


def test_retrieve_relevant_chunks_success(monkeypatch):
    """Test successful retrieval of relevant document chunks."""

    mock_embedding = [0.1, 0.2, 0.3]

    mock_chunks = [
        {
            "document_name": "sample.pdf",
            "chunk_id": 1,
            "chunk_text": "Sample document content.",
            "page_number": None,
            "distance": 0.25
        }
    ]

    monkeypatch.setattr(
        rag_service,
        "generate_embedding",
        lambda question: mock_embedding
    )

    monkeypatch.setattr(
        rag_service,
        "search_similar_chunks",
        lambda query_embedding, limit: mock_chunks
    )

    result = rag_service.retrieve_relevant_chunks(
        "What is this document about?"
    )

    assert result == mock_chunks


def test_retrieve_relevant_chunks_empty_question():
    """Test that an empty question raises a ValueError."""

    with pytest.raises(ValueError, match="Question cannot be empty."):
        rag_service.retrieve_relevant_chunks("")


def test_answer_question_success(monkeypatch):
    """Test answer generation using retrieved document context."""

    mock_chunks = [
        {
            "document_name": "sample.pdf",
            "chunk_id": 1,
            "chunk_text": "This document explains PDF formatting.",
            "page_number": None,
            "distance": 0.25
        }
    ]

    monkeypatch.setattr(
        rag_service,
        "retrieve_relevant_chunks",
        lambda question, limit: mock_chunks
    )

    monkeypatch.setattr(
        rag_service,
        "generate_answer",
        lambda prompt: "The document explains PDF formatting."
    )

    result = rag_service.answer_question(
        "What is this document about?"
    )

    assert result["answer"] == "The document explains PDF formatting."

    assert result["sources"] == [
        {
            "document_name": "sample.pdf",
            "chunk_id": 1,
            "page_number": None
        }
    ]


def test_answer_question_no_relevant_chunks(monkeypatch):
    """Test behaviour when no relevant chunks are found."""

    monkeypatch.setattr(
        rag_service,
        "retrieve_relevant_chunks",
        lambda question, limit: []
    )

    result = rag_service.answer_question("What is this document about?")

    assert result["answer"] == "No relevant information found in the documents."
    assert result["sources"] == []