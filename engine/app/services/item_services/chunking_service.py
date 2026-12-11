
import os
import json
from app.core.config import DEV_CACHE_FILE_PATH, MODEL_URL
import re
from app.services.api_app import APIClient
from app.ml.routes.item_services.nlp import nlp
client = APIClient(MODEL_URL)


def clean_text(text):

    # remove excessive whitespace/newlines
    text = re.sub(r"\n+", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()

def chunk_item(pages, max_words=100, overlap_words=20):
    chunks = []
    j=0
    for page_data in pages:
        sentences = page_data["sentences"]

        current_chunk = []
        current_word_count = 0

        i = 0
        while i < len(sentences):
            sentence = sentences[i]
            words = sentence.split()
            word_count = len(words)

            # add sentence
            current_chunk.append(sentence)
            current_word_count += word_count

            # if limit reached → save chunk
            if current_word_count >= max_words:
                chunks.append({
                    "page": page_data["page"],
                    "text": " ".join(current_chunk),
                    "chunk_id": j
                })

                # 🔁 overlap logic
                overlap_chunk = []
                overlap_count = 0

                # take sentences from end until overlap_words reached
                for s in reversed(current_chunk):
                    w = len(s.split())
                    overlap_chunk.insert(0, s)
                    overlap_count += w
                    if overlap_count >= overlap_words:
                        break

                current_chunk = overlap_chunk
                current_word_count = overlap_count

            i += 1

        # leftover
        if current_chunk:
            chunks.append({
                "page": page_data["page"],
                "text": " ".join(current_chunk),
                "chunk_id": j
            })
    j+=1
    return chunks
def save_chunks(chunks):
    os.makedirs("cache", exist_ok=True)
    
    # path = f"{CACHE_DIR}/{DEV_CACHE_FILE}"
    # else:
        # path = f"cache/item"
    with open(DEV_CACHE_FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)


    return DEV_CACHE_FILE_PATH

def is_valid_chunk(text):
    
    if len(text.strip()) < 30:
        return False

    # mostly bullet junk
    if len(re.sub(r"[^a-zA-Z]", "", text)) < 20:
        return False

    return True

def load_chunks():
    # path = f"{CACHE_DIR}/{DEV_CACHE_FILE}"

    with open(DEV_CACHE_FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

# def getPages(pages_raw):
#     return client.post("/nlp", json={"pages_raw": pages_raw})["pages"]
    

# def get_chunks(item_id,file_bytes):
    
#     if USE_CACHE:
#         chunks = load_chunks()
#     else:

#         # convert file bytes to stream
#         file_stream = BytesIO(file_bytes)
#         reader=PdfReader(file_stream)

#         pages=reader.pages
#         pages=getPages(pages)


#         # Chunking
#         chunks = chunk_item(pages)

#         save_chunks(chunks)
#     return chunks


def get_chunks(item_id, file_bytes):
    response = nlp(file_bytes)
    # response = client.post_file("/nlp", file_bytes)
    pages= response["pages"]


    chunks= chunk_item(pages)
    return chunks