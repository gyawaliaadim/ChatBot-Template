
from app.models.item_models import ItemData
from app.services.item_services.chunking_service import get_chunks
from app.services.db_service import store_data_in_db
from app.services.item_services.embedding_service import get_embeddings
import time

def process_item(item_data:ItemData):
    
    item_id, filename, file_bytes = item_data.item_id, item_data.filename, item_data.file_bytes

    chunks = get_chunks(item_id,file_bytes)
    print("Got chunks, generating embeddings...")
   
    embedding_matrix = get_embeddings(chunks)
  
    data = [
      
  {
    "page": chunks[i]["page"],
    "text": chunks[i]["text"],
    "embedding": embedding_matrix[i]
  }
  for i in range(len(chunks))
]
    print("Connected embeddings and data")
    store_data_in_db(item_id,filename,data,file_bytes)
    print("Stored data in database")
