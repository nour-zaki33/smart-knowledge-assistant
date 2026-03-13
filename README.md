# Smart Knowledge Assistant

A mini enterprise RAG (Retrieval-Augmented Generation) system that lets you upload documents and ask questions against your knowledge base.

## Features

- **Document ingestion**: Upload PDF and TXT files
- **Vector search**: FAISS-backed semantic search with multilingual embeddings
- **RAG pipeline**: Retrieve relevant chunks and generate answers via Gemini
- **REST API**: FastAPI endpoints for upload and Q&A

## Tech Stack

- **Web**: FastAPI, Uvicorn
- **Documents**: PyPDF2, python-docx
- **Embeddings**: sentence-transformers (paraphrase-multilingual-MiniLM-L12-v2)
- **Vector DB**: FAISS
- **LLM**: Google Gemini (gemini-1.5-flash)

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

1. Copy the example env file:
   ```bash
   cp .env.example .env
   ```

2. Set your Gemini API key in `.env`:
   ```
   GEMINI_API_KEY=your_key_here
   ```

3. Get a Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey).

## Running the App

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/upload` | Upload a PDF or TXT document |
| POST | `/ask` | Ask a question (body: `{"question": "..."}`) |

## Usage Example

1. **Upload a document**:
   ```bash
   curl -X POST "http://localhost:8000/upload" -F "file=@your_document.pdf"
   ```

2. **Ask a question**:
   ```bash
   curl -X POST "http://localhost:8000/ask" \
     -H "Content-Type: application/json" \
     -d '{"question": "What is the main topic of the document?"}'
   ```

## Project Structure

```
app/
├── main.py           # FastAPI app
├── config.py         # Settings and env vars
├── api/
│   ├── routes.py     # API routes
│   └── schemas.py    # Pydantic models
├── services/
│   ├── document_service.py  # PDF/TXT parsing, chunking
│   ├── embedding_service.py # Sentence embeddings
│   ├── vector_store.py      # FAISS index
│   ├── llm_service.py      # Gemini client
│   └── rag_service.py      # RAG pipeline
└── data/             # Uploaded files and vector store
```

## License

MIT
