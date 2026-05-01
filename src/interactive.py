from src.rag_pipeline import RAGSystem

rag = RAGSystem()

while True:
    q = input("\nEnter your question (type 'exit' to stop): ")

    if q.lower() == "exit":
        print("Exiting...")
        break

    results = rag.query(q)

    print("\n--- ANSWERS ---\n")

    for model, response in results.items():
        print(f"\n{model.upper()}:")
        print(response)