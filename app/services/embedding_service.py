from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"

_model = None


def get_embedding_model():
    """Load the embedding model only when needed."""
    global _model

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def generate_embedding(text: str) -> list[float]:
    """Generate an embedding for a single text."""

    if not text.strip():
        raise ValueError("Text cannot be empty.")

    model = get_embedding_model()

    embedding = model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding.tolist()


def generate_batch_embeddings(
    texts: list[str]
) -> list[list[float]]:
    """Generate embeddings for multiple text chunks."""

    if not texts:
        return []

    if any(not text.strip() for text in texts):
        raise ValueError("Text cannot be empty.")

    model = get_embedding_model()

    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    )

    return embeddings.tolist()


def embed_document_chunks(chunks: list[dict]) -> list[dict]:
    """Generate embeddings while preserving chunk metadata."""

    if not chunks:
        return []

    texts = [chunk["chunk_text"] for chunk in chunks]

    embeddings = generate_batch_embeddings(texts)

    return [
        {
            **chunk,
            "embedding": embedding
        }
        for chunk, embedding in zip(chunks, embeddings)
    ]