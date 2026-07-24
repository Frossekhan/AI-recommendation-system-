# Recruitment AI

Enterprise-style AI recruitment recommendation prototype with an offline demo
pipeline and production-ready module boundaries for LLMs, embeddings, vector
databases, PostgreSQL, APIs, reports, and a recruiter dashboard.

## Project Structure

```text
Recruitment-AI/
├── README.md
├── requirements.txt
├── .env
├── .gitignore
├── app/
│   ├── main.py
│   ├── config.py
│   ├── api/
│   ├── pipeline/
│   ├── llm/
│   ├── vectorstore/
│   ├── database/
│   ├── services/
│   ├── utils/
│   └── data/
├── reports/
├── docs/
├── frontend/
└── tests/
```

## Run

Offline CLI demo:

```bash
python -m app.main
```

Backward-compatible command:

```bash
python main.py
```

Optional API server:

```bash
uvicorn app.main:app --reload
```

## Current Prototype

The current runnable version uses:

- JSON files in `app/data/`
- Offline recruiter requirement extraction
- TF-IDF similarity
- Skill alias normalization
- Skill coverage scoring
- Business rules
- Ranking
- Candidate explanations

## Scoring

```text
final_score = 0.45 * cosine_similarity(candidate, job_description)
            + 0.35 * required_skill_coverage
            + 0.20 * (interview_overall_rating / 10)
```

Candidates are only ranked if they pass minimum experience, minimum
communication level, and a minimum skill-fit threshold.

## Production Upgrade Path

- Replace JSON data with PostgreSQL tables.
- Replace regex extraction with GPT-5, Claude, Gemini, or Llama.
- Replace TF-IDF with BGE-M3, OpenAI embeddings, or Gemini embeddings.
- Add FAISS, ChromaDB, Qdrant, or Milvus for vector search.
- Connect the dashboard to FastAPI endpoints.
- Generate PDF reports from ranked recommendations.

