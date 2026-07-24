"""FAISS vector database adapter placeholder."""


class FaissStore:
    def index(self, vectors, metadata):
        raise NotImplementedError("Connect FAISS indexing here for production.")

    def search(self, vector, top_k: int = 5):
        raise NotImplementedError("Connect FAISS search here for production.")

