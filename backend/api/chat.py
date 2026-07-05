from fastapi import APIRouter
from pydantic import BaseModel

from services.rag_chain import ask_rag

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class ChatRequest(BaseModel):
    question: str


@router.post("/")
def chat(request: ChatRequest):

    result = ask_rag(request.question)

    return result