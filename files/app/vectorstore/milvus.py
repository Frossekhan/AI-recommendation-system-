"""Milvus vector database adapter placeholder."""


class MilvusStore:
    def index(self, vectors, metadata):
        raise NotImplementedError("Connect Milvus indexing here for production.")

    def search(self, vector, top_k: int = 5):
        raise NotImplementedError("Connect Milvus search here for production.")

