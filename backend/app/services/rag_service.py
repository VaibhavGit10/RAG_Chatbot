import requests
from qdrant_client import QdrantClient
from app.core.config import settings
from app.services.embedding_service import generate_embedding

client = QdrantClient(url=settings.QDRANT_URL)

def retrieve_context(question: str, top_k: int = 5):
    print(f"🔍 Retrieving context for: {question}")

    query_vector = generate_embedding(question)
    print("✅ Embedding generated")

    results = client.query_points(
        collection_name=settings.QDRANT_COLLECTION,
        query=query_vector,
        limit=top_k,
        with_payload=True
    )

    context_chunks = []
    sources = []

    for point in results.points:
        payload = point.payload
        context_chunks.append(payload["text"])
        sources.append({
            "pdf": payload["pdf_name"],
            "page": payload["page"]
        })

    return "\n\n".join(context_chunks), sources


def generate_answer(context: str, question: str):
    prompt = f"""
You are a helpful assistant.
Answer ONLY using the provided context.
If the answer is not found in the context, say:
"I could not find this information in the uploaded document."

Context:
{context}

Question:
{question}
"""

    response = requests.post(
        f"{settings.OLLAMA_BASE_URL}/api/generate",
        json={
            "model": settings.OLLAMA_CHAT_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    response.raise_for_status()
    return response.json()["response"]
