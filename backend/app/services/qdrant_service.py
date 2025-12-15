from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from app.core.config import settings

client = QdrantClient(url=settings.QDRANT_URL)

VECTOR_SIZE = 768  # nomic-embed-text embedding size

def init_collection():
    collections = client.get_collections().collections
    collection_names = [c.name for c in collections]

    if settings.QDRANT_COLLECTION not in collection_names:
        client.create_collection(
            collection_name=settings.QDRANT_COLLECTION,
            vectors_config=VectorParams(
                size=VECTOR_SIZE,
                distance=Distance.COSINE
            )
        )

def upsert_vector(vector, payload, vector_id: str):
    client.upsert(
        collection_name=settings.QDRANT_COLLECTION,
        points=[
            {
                "id": vector_id,
                "vector": vector,
                "payload": payload
            }
        ]
    )
