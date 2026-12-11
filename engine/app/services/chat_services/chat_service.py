

from app.models.schemas import ChatRequest
from app.services.api_app import APIClient
from app.services.chat_services.llm_service import call_llm
from app.core.config import MODEL_URL
from app.services.db_service import get_chunks_from_db, store_message
import numpy as np
from app.ml.routes.chat_services.embed import embed
from app.ml.routes.chat_services.rank import rank

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

client = APIClient(MODEL_URL)

def chat(req: ChatRequest):
    print("Generating embedding...")
    store_message(req.item_id, "user", req.question)

    chat_embedding = embed({"text": req.question})["embedding"]
    # chat_embedding = client.post('/embedChat', data = {"text": req.question})["embedding"]
    chunks = get_chunks_from_db(req.item_id)

    results = []

    for chunk in chunks:
        score = cosine_similarity(chat_embedding, chunk.embedding)
        # print("score",score)
        results.append({
            "text": chunk.text,
            "page": chunk.page,
            "chunk_id": chunk.id,
            "score": score
        })
    # sort highest similarity first
    results = sorted(results, key=lambda x: x["score"], reverse=True)
    top_k = results[:15]   # NOT 3, use 5
    chunks_to_rank = [{"text": c["text"], "chunk_id": c["chunk_id"], "page": c["page"]} for c in top_k]
    # print("Top chunks before ranking:", chunks_to_rank[0:1])
    data={
    "question": req.question,
    "chunks": chunks_to_rank
}
    # ranked = client.post('/rank', data = data)["ranked_chunks"]
    ranked = rank(data)["ranked_chunks"]
    top_chunks = [c["text"] for c in ranked]
    # print("Top chunks:", top_chunks)
    context = "\n\n".join(top_chunks)
    prompt = f"""
You are an AI assistant.
Answer the question using ONLY the provided context.
If the answer is not in the context, respond with: “I don’t know.”
Do not guess or add extra information.
Be short, direct, and factual.

Context:
{context}

Question:
{req.question}

Answer:
"""
    top_chunks_to_store = [
    {
        "chunk_id": c["chunk_id"],
        "page": c["page"],
        "score": c["score"]
    }
    for c in ranked[:3]
]

    response = call_llm(prompt)
    print("Storing assistant response in DB...")
    store_message(req.item_id, "assistant", response["response"], contexts=top_chunks_to_store

                  )

    return True
    