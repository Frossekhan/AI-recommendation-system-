"""Embedding model adapters."""
from sklearn.feature_extraction.text import TfidfVectorizer


class TfidfEmbeddingModel:
    """Offline embedding stand-in used by the prototype."""

    def __init__(self):
        self.vectorizer = TfidfVectorizer()

    def fit_transform(self, documents: list[str]):
        return self.vectorizer.fit_transform(documents)


class ExternalEmbeddingModel:
    """Placeholder for BGE-M3, OpenAI, Gemini, or other embedding providers."""

    def __init__(self, provider: str):
        self.provider = provider

    def fit_transform(self, documents: list[str]):
        raise NotImplementedError(
            f"{self.provider} embeddings are configured as a production adapter. "
            "Use TfidfEmbeddingModel for the offline demo."
        )

