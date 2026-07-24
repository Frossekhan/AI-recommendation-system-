"""Application configuration."""
from dataclasses import dataclass
import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = PROJECT_ROOT / "reports"


@dataclass(frozen=True)
class Settings:
    app_env: str = os.getenv("APP_ENV", "development")
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql://user:password@localhost:5432/recruitment_ai",
    )
    llm_provider: str = os.getenv("LLM_PROVIDER", "offline")
    embedding_provider: str = os.getenv("EMBEDDING_PROVIDER", "tfidf")
    vectorstore_provider: str = os.getenv("VECTORSTORE_PROVIDER", "memory")


settings = Settings()

