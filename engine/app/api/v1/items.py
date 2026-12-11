from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import Response
import uuid
from app.models.item_models import ItemData
from app.services.item_services.item_service import process_item
from app.core.config import USE_CACHE, DEV_DOC_ID
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.db import ITEM


router = APIRouter(prefix="/items", tags=["ITEMs"])
print("Hello")

@router.post("/")
async def upload_item(file: UploadFile = File(...)):
    try:
        # 🔑 generate unique item id
        # if USE_CACHE:
            # item_id=DEV_DOC_ID
        # else:
        item_id = str(uuid.uuid4())
            
        # 📄 read file bytes
        contents = await file.read()

        # 🚀 process ITEM (delegate to service layer)
        item_data: ItemData=ItemData(
            
            file_bytes=contents,
            item_id=item_id,
            filename=file.filename
        )
        print("Processing ITEM...")
        process_item(item_data)

        return {
            "item_id": item_id,
            "filename": file.filename,
            "status": "processed"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



import traceback

@router.get("/")
def get_items():
    db: Session = SessionLocal()
    print("Fetching ITEMS from database...")

    try:
        items = db.query(ITEM).all()
        print(f"Successfully fetched {len(items)} items")
        

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        db.close()


    return [
        {
            "item_id": item.item_id,
            "filename": item.filename
        }
        for item in items
    ]

import base64
from fastapi import HTTPException

@router.get("/{item_id}")
def get_item(item_id: str):
    db: Session = SessionLocal()
    try:
        doc = db.query(ITEM).filter(ITEM.item_id == item_id).first()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()

    if not doc:
        raise HTTPException(status_code=404, detail="ITEM not found")

    return {
        "item_id": doc.item_id,
        "filename": doc.filename
    }

@router.delete("/{item_id}")
def delete_item(item_id: str):
    db: Session = SessionLocal()

    doc = db.query(ITEM).filter(
        ITEM.item_id == item_id
    ).first()

    if not doc:
        db.close()
        raise HTTPException(status_code=404, detail="ITEM not found")

    db.delete(doc)
    db.commit()
    db.close()

    return {"status": "deleted", "item_id": item_id}


@router.get("/{item_id}/download")
def download_item(item_id: str):
    db: Session = SessionLocal()
    doc = db.query(ITEM).filter(ITEM.item_id == item_id).first()
    db.close()

    if not doc:
        raise HTTPException(status_code=404, detail="ITEM not found")

    return Response(
        content=doc.file_bytes,
        media_type="application/item",
        headers={
            "Content-Disposition": f'inline; filename="{doc.filename}"'
        }
    )