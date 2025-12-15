from fastapi import APIRouter
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.rag_service import retrieve_context, generate_answer

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    context, sources = retrieve_context(request.question)
    answer = generate_answer(context, request.question)

    return {
        "answer": answer,
        "sources": sources
    }
