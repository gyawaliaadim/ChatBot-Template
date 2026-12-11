from fastapi import APIRouter, HTTPException
from requests import Session
from app.core.database import SessionLocal
from app.models.db import Message
from app.models.schemas import ChatRequest, ChatResponse
from app.services.chat_services.chat_service import chat

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/", response_model=ChatResponse)
def chat_docs(request: ChatRequest):
    try:

        chat(request)
        return ChatResponse(
            
            status="success"
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/")
def get_chat():
    return {"Status":"Ok"}
@router.get("/{item_id}")
def get_chat_history(item_id: str):
    db: Session = SessionLocal()

    try:
        messages = (
            db.query(Message)
            .filter(Message.item_id == item_id)
            .order_by(Message.created_at.asc())  # important for chat order
            .all()
        )

        return [
            {
                "id": msg.id,
                "role": msg.role,
                "content": msg.content,
                "created_at": msg.created_at,
                "contexts": msg.contexts
            }
            for msg in messages
        ]

    finally:
        db.close()