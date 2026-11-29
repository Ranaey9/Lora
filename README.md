# LORA – Local Offline Retrieval Assistant

A completely offline Q&A assistant powered by Microsoft Foundry Local that provides cited answers from your knowledge base documents.

Developed as part of the Microsoft Türkiye CSU Summer School 2026 program.  
Developed by: **Rana** (Software Engineering Student)

## What Does It Do?

It scans the lecture notes (Markdown and `.txt` files) stored on your computer, finds the paragraphs semantically closest to your question, and feeds them to a local language model to generate a cited answer. No internet connection is required — the model, database, and all computations run locally on your machine.

Example:

```
Question: What is the difference between a list and a tuple in Python?

Answer: While a list is a mutable data structure, a tuple is an immutable data 
structure. Lists are defined using square brackets [], whereas tuples are defined 
using parentheses (). Because tuples are immutable, they are faster and can be 
used as dictionary keys.
(Source: veri_yapilari.md)
```

## How Does It Work? (RAG Architecture)

1. **Ingestion** (`ingestion.py`): `.md`/`.txt` files in the `docs/` folder are split into paragraphs, converted into vectors using the `sentence-transformers` embedding model (`all-MiniLM-L6-v2`), and saved to an SQLite database (`database/rag_store.db`).

2. **Retrieve** (`retrieval.py`): The user's question is also vectorized using the same model, and the top 3 most relevant paragraphs in the database are retrieved via cosine similarity.

3. **Threshold Check**: If the highest similarity score is below `MIN_SIMILARITY_THRESHOLD` (0.1), the results are filtered out (hallucination prevention).

4. **Augment + Generate** (`llm.py`): The relevant paragraphs, along with a system prompt, are passed to the Phi-3.5 Mini model via Foundry Local; the model generates an answer strictly based on this context and cites the source file.

```
User → Browser (index.html)
         ↓ HTTP POST /api/chat
       Flask Server (app.py)
         ↓
       Retrieval (retrieval.py)
         ↓ query → embedding → cosine similarity
       SQLite Database (rag_store.db)
         ↓ most relevant chunks
       LLM (llm.py)
         ↓ system prompt + context + question
       Foundry Local SDK → Phi-3.5 Mini
         ↓
       Response + Source Citations → Browser
```

## Installation and Usage

Requirements: macOS or Windows, Python 3.10+, ~8 GB free disk space (for models), 16 GB+ RAM recommended.

```bash
# Install dependencies
pip install -r requirements.txt

# Install Foundry Local (macOS)
brew install microsoft/foundry-local/foundry-local
# Windows: winget install Microsoft.FoundryLocal

# 1) Build the knowledge base (processes documents in the docs/ folder)
python main.py ingest

# 2) Start the web interface
python main.py serve

# Or start the CLI chat mode
python main.py chat
```

Models are downloaded automatically on the first run (one-time setup). To use your own notes, simply place your `.md`/`.txt` files into the `docs/` folder and re-run `python main.py ingest`.

## Files

| File | Description |
|------|-------------|
| `config.py` | Central configuration (model names, chunk size, port, etc.) |
| `ingestion.py` | Document reading, YAML front-matter parsing, chunking, vectorization |
| `retrieval.py` | Query vectorization, cosine similarity calculation, result ranking |
| `llm.py` | Foundry Local LLM integration (automatic GPU→CPU fallback) |
| `app.py` | Flask web server and REST API (`/api/chat`, `/api/status`, `/api/upload`) |
| `main.py` | CLI entry point (`ingest` / `chat` / `serve` / `status` commands) |
| `templates/index.html` | Premium glassmorphism web interface |
| `docs/` | Knowledge base documents (7 Markdown files) |
| `requirements.txt` | Python dependencies |

## Test Results and Design Decisions

- **Model Selection**: Phi-3.5 Mini produces acceptable response quality in Turkish. While smaller models offer faster speeds, quality drops (small model = speed vs. large model = quality trade-off).
- **Embedding Model**: `all-MiniLM-L6-v2` (sentence-transformers) runs completely locally and offline. It generates 384-dimensional vectors and shows sufficient performance on Turkish texts.
- **Hallucination Prevention**: Thanks to the similarity score threshold, the bot honestly states when information is unavailable rather than fabricating answers on topics missing from the knowledge base.
- **GPU/CPU Fallback**: The model first attempts to load on the GPU; if VRAM is insufficient, it automatically falls back to the CPU without requiring user intervention.
- **Web Interface**: Supports uploading new documents at runtime, allowing the knowledge base to be expanded without needing to re-run `python main.py ingest`.

## References

- [Microsoft Learn — Get started with Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started)
- [Microsoft Learn — Tutorial: Build a RAG application](https://learn.microsoft.com/en-us/azure/foundry-local/tutorials/tutorial-build-rag-app)
- [Foundry Local SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Sentence-Transformers Documentation](https://www.sbert.net/)
