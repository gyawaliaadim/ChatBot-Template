from app.core.database import SessionLocal
from app.models.db import ITEM, Chunk, Message
from sqlalchemy.orm import Session

def store_message(item_id: str, role: str, content: str, contexts: list[dict] | None = None):
    db = SessionLocal()
    try:
        msg = Message(
            item_id=item_id,
            role=role,
            content=content,
            contexts=contexts or []
        )

        db.add(msg)
        db.commit()
        db.refresh(msg)   # 🔥 important

        return msg

    finally:
        db.close()
def store_data_in_db(item_id: str, filename: str, data: list, file_bytes: bytes):
    db = SessionLocal()

    try:
        # 1. store item metadata
        doc = Item(
            item_id=item_id,
            filename=filename,
            file_bytes=file_bytes
        )

        db.add(doc)

        # 2. store chunks
        for i, chunk in enumerate(data):

            embedding= chunk["embedding"]
            # ensure it's JSON serializable (safety step)
            if hasattr(embedding, "tolist"):
                embedding = embedding.tolist()
            chunk_row = Chunk(
                item_id=item_id,
                chunk_index=i,
                page=chunk["page"],
                text=chunk["text"],
                embedding=chunk["embedding"]   # ✅ FIXED HERE
            )
            db.add(chunk_row)

        db.commit()

    except Exception as e:
        db.rollback()
        raise e

    finally:
        db.close()

def get_chunks_from_db(item_id: str):
    db = SessionLocal()
    try:
        chunks = db.query(Chunk).filter(Chunk.item_id == item_id).all()
        
        
        return chunks
    except Exception as e:
        raise e
    finally:
        db.close()