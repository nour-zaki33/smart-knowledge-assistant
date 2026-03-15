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
        pages_text = []

        for page_num, page in enumerate(reader.pages, start=1):
            text = page.extract_text()
            if text:
                pages_text.append((page_num, text))

        return pages_text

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

        metadatas = []
        all_chunks = []

        if file_path.suffix == ".pdf":
            pages_text = self.read_pdf(file_path)

            for page_num, text in pages_text:
                chunks = self.chunk_text(text)
                for chunk in chunks:
                    all_chunks.append(chunk)
                    metadatas.append({
                        "source": file_path.name,
                        "page": page_num,
                        "chunk_text": chunk
                    })

        elif file_path.suffix == ".txt":
            text = self.read_txt(file_path)
            chunks = self.chunk_text(text)
            for chunk in chunks:
                all_chunks.append(chunk)
                metadatas.append({
                    "source": file_path.name,
                    "page": None,
                    "chunk_text": chunk
                })

        else:
            raise ValueError("Unsupported file type")

        embeddings = self.embedder.embed_documents(all_chunks)

        self.vector_store.add_documents(
            embeddings=embeddings,
            documents=all_chunks,
            metadatas=metadatas
        )