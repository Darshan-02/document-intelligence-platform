from unittest.mock import Mock

import pytest

import app.services.llm_service as llm_service


def test_generate_answer_success(monkeypatch):
    """Test successful answer generation using a mocked Ollama response."""

    mock_response = Mock()
    mock_response.json.return_value = {
        "response": "Machine learning is a branch of AI."
    }

    mock_post = Mock(return_value=mock_response)

    monkeypatch.setattr(llm_service.httpx, "post", mock_post)

    result = llm_service.generate_answer("What is machine learning?")

    assert result == "Machine learning is a branch of AI."

    mock_post.assert_called_once()


def test_generate_answer_empty_prompt():
    """Test that an empty prompt raises a ValueError."""

    with pytest.raises(ValueError, match="Prompt cannot be empty."):
        llm_service.generate_answer("")


def test_generate_answer_api_error(monkeypatch):
    """Test that HTTP errors are propagated."""

    mock_response = Mock()
    mock_response.raise_for_status.side_effect = (
        llm_service.httpx.HTTPStatusError(
            "Server error",
            request=Mock(),
            response=Mock()
        )
    )

    mock_post = Mock(return_value=mock_response)

    monkeypatch.setattr(llm_service.httpx, "post", mock_post)

    with pytest.raises(llm_service.httpx.HTTPStatusError):
        llm_service.generate_answer("What is AI?")