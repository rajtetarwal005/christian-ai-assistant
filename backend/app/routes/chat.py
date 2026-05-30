from fastapi import APIRouter
from pydantic import BaseModel

from backend.app.services.chat_service import (
    generate_answer
)

router = APIRouter()


class ChatRequest(BaseModel):
    conversation_id: str
    question: str


@router.post("/chat")
def chat(request: ChatRequest):

    result = generate_answer(
        request.conversation_id,
        request.question
    )

    return result