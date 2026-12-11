from pydantic import BaseModel

class ChatRequest(BaseModel):
    item_id:str
    question:str
    


class ChatResponse(BaseModel):
    pass
