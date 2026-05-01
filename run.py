from src.rag_pipeline import RAGSystem
rag=RAGSystem()
while True:
    q=input("Ask: ")
    print(rag.query(q))
