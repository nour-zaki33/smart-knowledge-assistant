import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "app" / "data"
VECTOR_STORE_PATH = DATA_DIR / "vector_store"

# Create directories if not exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
VECTOR_STORE_PATH.mkdir(parents=True, exist_ok=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY","")
GEMINI_MODEL = "gemini-1.5-flash"

# Embeddings
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# App
APP_TITLE = "Smart Knowledge Assistant"
MAX_RETRIEVED_CHUNKS = 5