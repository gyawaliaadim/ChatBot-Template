from fastapi import APIRouter
from pydantic import BaseModel
from app.ml.loader import get_embedder

router = APIRouter()

class ChatRequest(BaseModel):
    text: str

def embed(req: ChatRequest):
    
    model = get_embedder()

    vectors = model.encode(
        req.text,
        normalize_embeddings=True
    )

    return {
        "embedding": vectors.tolist()
    }