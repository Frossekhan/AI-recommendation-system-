"""Recruiter and company requirement service."""
import json
from pathlib import Path

from app.config import DATA_DIR


def load_companies(path: Path = DATA_DIR / "companies.json") -> list[dict]:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def company_to_requirements(company: dict) -> dict:
    return {
        "role": company["role"],
        "skills": company["required_skills"],
        "experience": company["min_experience"],
        "communication": company["min_communication"],
    }

