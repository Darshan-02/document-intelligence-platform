
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_upload_txt_file():
    response = client.post(
        "/upload",
        files={
            "file": (
                "sample.txt",
                b"This is an automated upload test.",
                "text/plain"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["filename"] == "sample.txt"
    assert data["character_count"] == 33
    assert data["extracted_text"] == "This is an automated upload test."


def test_upload_unsupported_file():
    response = client.post(
        "/upload",
        files={
            "file": (
                "sample.jpg",
                b"fake image content",
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 400


def test_upload_empty_file():
    response = client.post(
        "/upload",
        files={
            "file": (
                "empty.txt",
                b"",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400


def test_upload_file_too_large():
    large_content = b"A" * (10 * 1024 * 1024 + 1)

    response = client.post(
        "/upload",
        files={
            "file": (
                "large.txt",
                large_content,
                "text/plain"
            )
        }
    )

    assert response.status_code == 413
