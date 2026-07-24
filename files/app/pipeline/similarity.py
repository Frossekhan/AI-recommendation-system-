"""Similarity scoring helpers."""
from sklearn.metrics.pairwise import cosine_similarity

from app.pipeline.embedding import TfidfEmbeddingModel
from app.pipeline.parser import candidate_to_text, jd_to_text


def embed_and_score(candidates: list[dict], requirements: dict) -> list[float]:
    jd_text = jd_to_text(requirements)
    docs = [candidate_to_text(candidate) for candidate in candidates] + [jd_text]
    matrix = TfidfEmbeddingModel().fit_transform(docs)
    candidate_vectors, jd_vector = matrix[:-1], matrix[-1]
    return cosine_similarity(candidate_vectors, jd_vector).flatten().tolist()

