import requests
from app.core.config import settings

def generate_embedding(text: str):
    response = requests.post(
        f"{settings.OLLAMA_BASE_URL}/api/embeddings",
        json={
            "model": settings.OLLAMA_EMBED_MODEL,
            "prompt": text
        }
    )
    response.raise_for_status()
    return response.json()["embedding"]
