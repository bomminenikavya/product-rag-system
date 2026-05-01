from src.data_loader import load_products, to_documents
from src.vector_retriever import VectorRetriever
from src.graph_retriever import GraphRetriever
from src.hybrid_retriever import HybridRetriever
from src.prompt_builder import build_prompt
from src.llm_runner import run_llm
from src.config import LLM_MODELS
class RAGSystem:
    def __init__(self):
        docs=to_documents(load_products())
        self.v=VectorRetriever(docs)
        self.g=GraphRetriever()
        self.h=HybridRetriever(self.v,self.g)
    def query(self,q):
        ctx=self.h.retrieve(q)
        prompt=build_prompt(ctx,q)
        return {m:run_llm(m,prompt) for m in LLM_MODELS}
