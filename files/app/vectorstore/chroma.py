"""ChromaDB vector database adapter placeholder."""


class ChromaStore:
    def index(self, documents: list[str], metadata: list[dict]):
        raise NotImplementedError("Connect ChromaDB indexing here for production.")

    def search(self, query: str, top_k: int = 5):
        raise NotImplementedError("Connect ChromaDB search here for production.")

