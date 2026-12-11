from functools import lru_cache
# import spacy
# from sentence_transformers import SentenceTransformer

@lru_cache(maxsize=1)
def get_embedder():
    # print("Loading embedder...")
    # return SentenceTransformer("nomic-ai/nomic-embed-text-v1.5")
    return True
@lru_cache(maxsize=1)
def get_nlp():
    print("Loading spacy...")
    # return spacy.load("en_core_web_sm")
    return True

def get_model():
    return {
        "embedder": get_embedder(),
        "nlp": get_nlp()
    }