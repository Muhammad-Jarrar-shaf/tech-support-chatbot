from fastapi import APIRouter
from pydantic import BaseModel

from app.chatbot.predictor import get_response


router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(request: ChatRequest):
    return get_response(request.message)


@router.get("/health")
def health():
    return {"status": "ok"}