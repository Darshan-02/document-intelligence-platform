import httpx

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:1.5b"


def generate_answer(prompt: str) -> str:
    """Generate an answer using the local Ollama model."""

    if not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    response = httpx.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        },
        timeout=120.0
    )

    response.raise_for_status()

    return response.json()["response"]