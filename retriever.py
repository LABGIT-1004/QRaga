import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class FAISSIndex:
    def __init__(self, faiss_index, metadata):
        self.index = faiss_index
        self.metadata = metadata

    def similarity_search(self, query_embedding, k=3):
        D, I = self.index.search(query_embedding, k)  # D: distances, I: indices
        results = []
        for idx in I[0]:
            if idx < len(self.metadata):  # Safety check
                results.append(self.metadata[idx])
        return results

def create_index(documents):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    texts = [doc["text"] for doc in documents]
    metadata = [{"filename": doc["filename"], "text": doc["text"]} for doc in documents]

    # Generate embeddings
    embeddings_matrix = model.encode(texts)
    embeddings_matrix = np.array(embeddings_matrix).astype("float32")

    # Create FAISS index
    index = faiss.IndexFlatL2(embeddings_matrix.shape[1])
    index.add(embeddings_matrix)

    # Return a FAISSIndex object that contains both the index and metadata
    return FAISSIndex(index, metadata)

def retrieve_documents(query, faiss_index, k=3):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")
    results = faiss_index.similarity_search(query_embedding, k=k)
    return results
