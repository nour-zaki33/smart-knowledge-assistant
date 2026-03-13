import faiss
import numpy as np
import pickle
from pathlib import Path
from app.config import VECTOR_STORE_PATH


class VectorStore:

    def __init__(self):

        self.index_path = VECTOR_STORE_PATH / "faiss.index"
        self.meta_path = VECTOR_STORE_PATH / "metadata.pkl"

        self.dimension = 384

        if self.index_path.exists():

            self.index = faiss.read_index(str(self.index_path))

            with open(self.meta_path, "rb") as f:
                self.metadata = pickle.load(f)

        else:

            self.index = faiss.IndexFlatL2(self.dimension)
            self.metadata = []

    def add_documents(self, embeddings, documents, metadatas):

        vectors = np.array(embeddings).astype("float32")

        self.index.add(vectors)

        for doc, meta in zip(documents, metadatas):
            self.metadata.append({
                "document": doc,
                "metadata": meta
            })

        faiss.write_index(self.index, str(self.index_path))

        with open(self.meta_path, "wb") as f:
            pickle.dump(self.metadata, f)

    def search(self, query_embedding, k=5):

        vector = np.array([query_embedding]).astype("float32")

        distances, indices = self.index.search(vector, k)

        results_docs = []
        results_meta = []

        for idx in indices[0]:

            if idx < len(self.metadata):

                results_docs.append(self.metadata[idx]["document"])
                results_meta.append(self.metadata[idx]["metadata"])

        return {
            "documents": results_docs,
            "metadatas": results_meta
        }