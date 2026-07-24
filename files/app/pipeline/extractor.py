"""Requirement extraction from recruiter prompts."""
import re

from app.services.candidate_service import load_candidates
from app.services.recruiter_service import load_companies


ROLE_PATTERNS = [
    r"for (?:our |a |the )?([A-Za-z0-9 /+.]+?) role",
    r"hiring (?:a |an )?([A-Za-z0-9 /+.]+?)(?:\.|,|$)",
    r"looking for (?:a |an )?([A-Za-z0-9 /+.]+?)(?:\.|,|with)",
]
COMM_LEVELS = ["Excellent", "Good", "Average"]
ROLE_ACRONYMS = {"genai": "GenAI", "ai": "AI", "llm": "LLM", "api": "API"}


def skill_vocab() -> list[str]:
    companies = load_companies()
    candidates = load_candidates()
    skills = {skill for company in companies for skill in company["required_skills"]}
    skills.update(skill for candidate in candidates for skill in candidate["skills"])
    return sorted(skills)


def find_skills(text: str) -> list[str]:
    found = []
    lower = text.lower()
    for skill in skill_vocab():
        if skill.lower() in lower and skill not in found:
            found.append(skill)
    return found


def find_experience(text: str) -> int | None:
    match = re.search(r"(\d+)\+?\s*year", text, re.IGNORECASE)
    return int(match.group(1)) if match else None


def find_communication(text: str) -> str | None:
    for level in COMM_LEVELS:
        if level.lower() in text.lower():
            return level
    if "communication" in text.lower():
        return "Good"
    return None


def format_role(role: str) -> str:
    words = []
    for word in role.split():
        key = word.lower()
        words.append(ROLE_ACRONYMS.get(key, word.capitalize()))
    return " ".join(words)


def find_role(text: str) -> str:
    for pattern in ROLE_PATTERNS:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return format_role(match.group(1).strip())
    return "Unspecified Role"


def extract_requirements(prompt: str) -> dict:
    return {
        "role": find_role(prompt),
        "skills": find_skills(prompt),
        "experience": find_experience(prompt),
        "communication": find_communication(prompt),
        "raw_prompt": prompt,
    }

