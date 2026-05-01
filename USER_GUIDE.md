# User Guide – Product Knowledge RAG System

## 1. Overview
This project implements a Retrieval-Augmented Generation (RAG) system to answer product-related queries using hybrid retrieval and language models. The system improves answer accuracy by retrieving relevant external data before generating responses, reducing hallucination and improving reliability.

## 2. Features
- Hybrid Retrieval (FAISS + Neo4j)
- Multiple LLMs (Llama-3, Mistral-7B, Phi-3)
- Interactive query system
- Evaluation metrics (accuracy, hallucination, completeness)
- Supports factual, comparison, and reasoning queries

## 3. System Components
- Vector Database (FAISS): Stores embeddings for semantic search  
- Knowledge Graph (Neo4j): Stores relationships between products  
- Hybrid Retriever: Combines vector and graph results  
- LLM Models: Generate final responses  
- Evaluator: Measures performance  

## 4. Requirements
- Python 3.9+
- Ollama installed
- Neo4j running locally

## 5. Installation
Step 1: Clone the repository
```
git clone https://github.com/your-username/product-rag-system.git
cd final-rag-project
```

Step 2: Install dependencies
```
pip install -r requirements.txt
```

## 6. Running the Project
Step 1: Start Ollama
```
ollama serve
```

Step 2: Run Interactive Mode
```
python -m src.interactive
```

Step 3: Ask Questions
Example:
```
Enter your question: What are ingredients in Nutella?
```

## 7. Example Output
```
Enter your question: What are ingredients in Nutella?

--- ANSWERS ---

PHI:
The ingredients in Nutella are sugar, hazelnuts, and cocoa.
```

## 8. Running Evaluation
```
python -m experiments.run_experiments
```

Results will be saved in:
```
results/results.json
```

## 9. Configuration
Edit:
```
src/config.py
```

Example:
```
LLM_MODELS = ["phi"]
```

For multiple models:
```
LLM_MODELS = ["mistral:7b", "phi"]
```

## 10. Project Structure
```
final-rag-project/
│
├── src/              # Core RAG system
├── experiments/      # Evaluation scripts
├── data/             # Dataset
├── results/          # Output results
├── slides/           # Presentation slides
│
├── README.md
├── USER_GUIDE.md
```

## 11. Models Used
- Llama-3 → Strong reasoning capability  
- Mistral-7B → Balanced performance  
- Phi-3 → Lightweight and efficient  

## 12. Limitations
- Retrieval may include noisy or irrelevant data  
- Smaller models have limited reasoning ability  
- Performance depends on hardware capacity  
- Evaluation is done on a limited dataset  

## 13. Future Improvements
- Improve retrieval filtering and ranking  
- Expand dataset for better coverage  
- Use larger models with better hardware  
- Build a user-friendly interface  
- Improve evaluation metrics  

## 14. Conclusion
This project demonstrates how combining retrieval with generation improves the accuracy and reliability of AI systems. The hybrid RAG approach enables better handling of domain-specific queries and reduces hallucination in language models.

## 15. Author
Kavya Bommineni