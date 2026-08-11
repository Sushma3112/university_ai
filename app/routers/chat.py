from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.auth import get_current_user
from app.rag import ask_question


router = APIRouter()


class ChatRequest(BaseModel):
    question: str


@router.post("/")
def chat(
    request: ChatRequest,
    current_user: str = Depends(get_current_user)
):
    answer = ask_question(request.question)

    return {
        "user": current_user,
        "question": request.question,
        "answer": answer
    }