from fastapi import FastAPI
from app.api import health, ingest, chat

app = FastAPI(
    title="PDF RAG Chatbot",
    description="Upload PDFs and chat with them using OpenAI + Qdrant",
    version="1.0.0"
)

app.include_router(health.router)
app.include_router(ingest.router)
app.include_router(chat.router)

@app.get("/")
def root():
    return {"message": "Backend is running"}

