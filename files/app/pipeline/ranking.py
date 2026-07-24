"""Candidate ranking and skill gap logic."""
from app.pipeline.cleaner import normalize_skill


def skill_match_details(candidate: dict, requirements: dict) -> tuple[list[str], list[str], float]:
    required = requirements.get("skills", [])
    candidate_skill_map = {
        normalize_skill(skill): skill
        for skill in candidate.get("skills", [])
    }

    matched = []
    missing = []
    for required_skill in required:
        normalized = normalize_skill(required_skill)
        if normalized in candidate_skill_map:
            matched.append(required_skill)
        else:
            missing.append(required_skill)

    coverage = len(matched) / len(required) if required else 1.0
    return matched, missing, coverage


def fit_label(skill_coverage: float, similarity: float) -> str:
    if skill_coverage == 1.0 and similarity >= 0.35:
        return "Strong Fit"
    if skill_coverage >= 0.75 and similarity >= 0.45:
        return "Strong Fit"
    if skill_coverage >= 0.50:
        return "Good Fit"
    if skill_coverage >= 0.30:
        return "Partial Fit"
    return "Weak Fit"


def final_score(
    similarity: float,
    skill_coverage: float,
    rating: int,
    sim_weight: float = 0.45,
    skill_weight: float = 0.35,
    rating_weight: float = 0.20,
) -> float:
    return (
        sim_weight * similarity
        + skill_weight * skill_coverage
        + rating_weight * (rating / 10)
    )

