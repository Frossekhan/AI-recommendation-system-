"""Text and skill normalization helpers."""
import re


SKILL_ALIASES = {
    "genai": "genai",
    "gen ai": "genai",
    "generative ai": "genai",
    "llm": "genai",
    "large language model": "genai",
    "large language models": "genai",
    "spring": "spring boot",
    "springboot": "spring boot",
    "node": "node.js",
    "nodejs": "node.js",
    "k8s": "kubernetes",
}


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9+.\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def normalize_skill(skill: str) -> str:
    cleaned = clean_text(skill).replace("+", "plus")
    compact = cleaned.replace(" ", "")
    return SKILL_ALIASES.get(cleaned) or SKILL_ALIASES.get(compact) or cleaned

