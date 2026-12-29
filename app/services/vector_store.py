import numpy as np

from app.database import get_db_connection


def store_document_chunks(chunks: list[dict]) -> int:
    """Store document chunks and their embeddings in PostgreSQL."""

    if not chunks:
        return 0

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            for chunk in chunks:
                cursor.execute(
                    """
                    INSERT INTO document_chunks (
                        document_name,
                        chunk_id,
                        chunk_text,
                        page_number,
                        embedding
                    )
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        chunk["document_name"],
                        chunk["chunk_id"],
                        chunk["chunk_text"],
                        chunk.get("page_number"),
                        chunk["embedding"],
                    ),
                )

        connection.commit()

        return len(chunks)

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()




from psycopg.rows import dict_row


def search_similar_chunks(
    query_embedding: list[float],
    limit: int = 5
) -> list[dict]:
    """Find document chunks most similar to a query embedding."""

    if not query_embedding:
        raise ValueError("Query embedding cannot be empty.")

    if limit <= 0:
        raise ValueError("Limit must be greater than zero.")

    connection = get_db_connection()

    try:
        with connection.cursor(row_factory=dict_row) as cursor:
            query_vector = np.array(query_embedding, dtype=np.float32)
            cursor.execute(
                """
                SELECT
                    id,
                    document_name,
                    chunk_id,
                    chunk_text,
                    page_number,
                    embedding <=> %s AS distance
                FROM document_chunks
                ORDER BY embedding <=> %s
                LIMIT %s
                """,
                (query_vector, query_vector, limit),
            )

            results = cursor.fetchall()

        return results

    finally:
        connection.close()
