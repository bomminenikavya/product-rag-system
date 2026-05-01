from sentence_transformers import SentenceTransformer
from src.config import EMBED_MODEL
model=SentenceTransformer(EMBED_MODEL)
def encode(texts):
    return model.encode(texts)
