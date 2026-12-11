from pydantic import BaseModel

class ItemData(BaseModel):
    item_id: str
    filename: str
    file_bytes: bytes