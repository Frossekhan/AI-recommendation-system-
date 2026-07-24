"""Qdrant vector database adapter placeholder."""


class QdrantStore:
    def index(self, vectors, metadata):
        raise NotImplementedError("Connect Qdrant indexing here for production.")

    def search(self, vector, top_k: int = 5):
        raise NotImplementedError("Connect Qdrant search here for production.")

