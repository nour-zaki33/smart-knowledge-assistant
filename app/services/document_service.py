import uuid
from pathlib import Path
from app.config import CHUNK_SIZE, CHUNK_OVERLAP, DATA_DIR
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore
import PyPDF2


class DocumentService:

    def __init__(self):
        self.embedder = EmbeddingService()
        self.vector_store = VectorStore()

    def read_pdf(self, file_path):

        reader = PyPDF2.PdfReader(file_path)
        text = ""

        for page in reader.pages:
            text += page.extract_text()

        return text

    def read_txt(self, file_path):

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    def chunk_text(self, text):

        chunks = []
        start = 0

        while start < len(text):

            end = start + CHUNK_SIZE
            chunk = text[start:end]

            chunks.append(chunk)

            start += CHUNK_SIZE - CHUNK_OVERLAP

        return chunks

    def process_document(self, file_path: Path):

        if file_path.suffix == ".pdf":
            text = self.read_pdf(file_path)

        elif file_path.suffix == ".txt":
            text = self.read_txt(file_path)

        else:
            raise ValueError("Unsupported file type")

        chunks = self.chunk_text(text)

        embeddings = self.embedder.embed_documents(chunks)

        ids = [str(uuid.uuid4()) for _ in chunks]

        metadatas = [{"source": file_path.name} for _ in chunks]

        self.vector_store.add_documents(
            ids=ids,
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadatas
        )