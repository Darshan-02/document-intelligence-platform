import pytest

from app.services.embedding_service import (
    generate_embedding,
    generate_batch_embeddings,
    embed_document_chunks,
)


def test_generate_embedding():
    vector = generate_embedding("Python is a programming language.")

    assert len(vector) == 384
    assert all(isinstance(value, float) for value in vector)


def test_generate_embedding_rejects_blank_text():
    with pytest.raises(ValueError):
        generate_embedding("   ")


def test_generate_batch_embeddings():
    texts = [
        "Python is a programming language.",
        "Machine learning is a branch of AI.",
        "The weather is sunny today.",
    ]

    vectors = generate_batch_embeddings(texts)

    assert len(vectors) == 3
    assert all(len(vector) == 384 for vector in vectors)


def test_batch_embeddings_empty_list():
    assert generate_batch_embeddings([]) == []


def test_batch_embeddings_rejects_blank_text():
    with pytest.raises(ValueError):
        generate_batch_embeddings(["Valid text", " "])


def test_embed_document_chunks():
    chunks = [
        {
            "chunk_id": 1,
            "document_name": "sample.pdf",
            "chunk_text": "Python is a programming language.",
            "page_number": None,
        }
    ]

    result = embed_document_chunks(chunks)

    assert len(result) == 1
    assert result[0]["chunk_id"] == 1
    assert result[0]["document_name"] == "sample.pdf"
    assert result[0]["chunk_text"] == chunks[0]["chunk_text"]
    assert result[0]["page_number"] is None
    assert len(result[0]["embedding"]) == 384
    assert "embedding" not in chunks[0]


def test_embed_document_chunks_empty_list():
    assert embed_document_chunks([]) == []