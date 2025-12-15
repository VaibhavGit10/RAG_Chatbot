import uuid
import tempfile
from fastapi import APIRouter, UploadFile, File
from app.services.pdf_loader import load_pdf
from app.services.chunker import chunk_text
from app.services.embedding_service import generate_embedding
from app.services.qdrant_service import init_collection, upsert_vector

router = APIRouter()

@router.post("/ingest")
async def ingest_pdf(files: list[UploadFile] = File(...)):
    init_collection()
    total_chunks = 0

    for file in files:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:
            temp.write(await file.read())
            temp_path = temp.name

        pages = load_pdf(temp_path)

        for page in pages:
            chunks = chunk_text(page["text"])

            for chunk in chunks:
                vector = generate_embedding(chunk)
                payload = {
                    "pdf_name": file.filename,
                    "page": page["page"],
                    "text": chunk
                }
                upsert_vector(
                    vector=vector,
                    payload=payload,
                    vector_id=str(uuid.uuid4())
                )
                total_chunks += 1

    return {
        "status": "success",
        "chunks_indexed": total_chunks
    }
