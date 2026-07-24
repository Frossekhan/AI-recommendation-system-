"""
Extract Hiring Requirements step of the pipeline.

In production this call would go to an LLM (GPT / Gemini / Claude) with a
prompt like:

    "Extract role, required skills, minimum experience (years), and minimum
    communication level as JSON from this recruiter request: {prompt}"

Here we implement a lightweight, dependency-free stand-in so the full
pipeline runs offline. Swap `extract_requirements()` for a real LLM call
(see README) without touching the rest of the pipeline.
"""
import re
from data import SKILL_VOCAB

ROLE_PATTERNS = [
    r"for (?:our |a |the )?([A-Za-z0-9 /+.]+?) role",
    r"hiring (?:a |an )?([A-Za-z0-9 /+.]+?)(?:\.|,|$)",
    r"looking for (?:a |an )?([A-Za-z0-9 /+.]+?)(?:\.|,|with)",
]

COMM_LEVELS = ["Excellent", "Good", "Average"]

ROLE_ACRONYMS = {
    "genai": "GenAI",
    "ai": "AI",
    "llm": "LLM",
    "api": "API",
}


def _find_skills(text: str):
    found = []
    lower = text.lower()
    for skill in SKILL_VOCAB:
        if skill.lower() in lower and skill not in found:
            found.append(skill)
    return found


def _find_experience(text: str):
    m = re.search(r"(\d+)\+?\s*year", text, re.IGNORECASE)
    return int(m.group(1)) if m else None


def _find_communication(text: str):
    for level in COMM_LEVELS:
        if level.lower() in text.lower():
            return level
    if "communication" in text.lower():
        return "Good"  # sensible default when mentioned but unqualified
    return None


def _find_role(text: str):
    for pattern in ROLE_PATTERNS:
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            return _format_role(m.group(1).strip())
    return "Unspecified Role"


def _format_role(role: str) -> str:
    words = []
    for word in role.split():
        key = word.lower()
        words.append(ROLE_ACRONYMS.get(key, word.capitalize()))
    return " ".join(words)


def extract_requirements(prompt: str) -> dict:
    """Turn a recruiter's natural-language prompt into a structured dict."""
    return {
        "role": _find_role(prompt),
        "skills": _find_skills(prompt),
        "experience": _find_experience(prompt),
        "communication": _find_communication(prompt),
        "raw_prompt": prompt,
    }


if __name__ == "__main__":
    sample = ("Recommend the best candidates for our GenAI Developer role. "
              "We need strong Python, FastAPI, LangChain, RAG, Docker, and "
              "good communication skills. Experience should be at least 2 years.")
    import json
    print(json.dumps(extract_requirements(sample), indent=2))
