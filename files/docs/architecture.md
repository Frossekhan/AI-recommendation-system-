# Enterprise Architecture

```text
Recruiter
    |
    v
React Dashboard
    |
    v
FastAPI Backend
    |
    +--> LLM Service ---------> Requirement Extraction
    |
    +--> Embedding Engine ----> Vector Database (FAISS/Qdrant/Chroma)
    |
    +--> PostgreSQL
    |
    v
Recommendation Engine
    |
    v
Business Rules
    |
    v
Ranking Engine
    |
    v
AI Explanation
    |
    v
Top Candidates
```

The current code runs offline with JSON data, regex-style extraction, and
TF-IDF similarity. The module boundaries are ready for PostgreSQL, LLM
providers, sentence embeddings, and vector databases.

