from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore
from app.services.llm_service import LLMService
from app.config import MAX_RETRIEVED_CHUNKS


class RAGService:

    def __init__(self):

        self.embedder = EmbeddingService()
        self.vector_store = VectorStore()
        self.llm = LLMService()

    def ask(self, question: str):

        query_embedding = self.embedder.embed_text(question)

        results = self.vector_store.search(
            query_embedding,
            MAX_RETRIEVED_CHUNKS
        )

        context = "\n".join(results["documents"])

        answer = self.llm.generate_answer(question, context)

        return {
            "answer": answer,
            "sources": results["metadatas"]
        }