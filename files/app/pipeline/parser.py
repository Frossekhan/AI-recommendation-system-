"""Resume parsing and document-building helpers."""
from app.pipeline.cleaner import clean_text


def parse_resume_text(raw_text: str) -> dict:
    """Placeholder parser for uploaded resumes.

    Production can replace this with PDF/DOCX parsing plus OCR. The current
    version keeps the same interface and returns cleaned text for scoring.
    """
    return {"raw_text": raw_text, "clean_text": clean_text(raw_text)}


def candidate_to_text(candidate: dict) -> str:
    parts = [
        " ".join(candidate.get("skills", []) * 3),
        " ".join(candidate.get("projects", [])),
        f"{candidate.get('experience_years', 0)} years experience",
        " ".join(
            f"{key} {value}"
            for key, value in candidate.get("feedback", {}).items()
        ),
    ]
    return clean_text(" ".join(parts))


def jd_to_text(requirements: dict) -> str:
    parts = [
        requirements.get("role", ""),
        " ".join(requirements.get("skills", []) * 3),
        f"{requirements.get('experience') or ''} years experience",
        f"communication {requirements.get('communication') or ''}",
    ]
    return clean_text(" ".join(parts))

