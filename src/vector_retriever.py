import faiss,numpy as np
from src.embedder import encode
from src.config import TOP_K
class VectorRetriever:
    def __init__(self,docs):
        self.docs=docs
        self.emb=encode(docs)
        self.index=faiss.IndexFlatL2(len(self.emb[0]))
        self.index.add(np.array(self.emb))
    def search(self,q):
        _,I=self.index.search(np.array(encode([q])),TOP_K)
        return [self.docs[i] for i in I[0]]
