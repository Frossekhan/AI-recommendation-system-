"""Candidate data access service."""
import json
from pathlib import Path

from app.config import DATA_DIR


def load_candidates(path: Path = DATA_DIR / "candidates.json") -> list[dict]:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def search_candidates(query: str, candidates: list[dict] | None = None) -> list[dict]:
    candidates = candidates or load_candidates()
    needle = query.lower().strip()
    if not needle:
        return candidates

    return [
        candidate
        for candidate in candidates
        if needle in candidate["name"].lower()
        or any(needle in skill.lower() for skill in candidate.get("skills", []))
    ]

