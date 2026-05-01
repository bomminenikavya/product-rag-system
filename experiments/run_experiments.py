from src.rag_pipeline import RAGSystem
from src.evaluator import evaluate_response
from src.questions import questions
import json,os
rag=RAGSystem()
results=[]
for item in questions:
    outputs=rag.query(item["q"])
    model_results={}
    for m,r in outputs.items():
        model_results[m]={"response":r,"scores":evaluate_response(r,item["keywords"])}
    results.append({"question":item["q"],"type":item["type"],"results":model_results})
os.makedirs("results",exist_ok=True)
json.dump(results,open("results/results.json","w"),indent=2)
print("Done")
