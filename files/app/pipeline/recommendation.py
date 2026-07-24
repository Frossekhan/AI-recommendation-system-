"""End-to-end recommendation pipeline orchestration."""
from app.pipeline.business_rules import passes_business_rules
from app.pipeline.ranking import final_score, fit_label, skill_match_details
from app.pipeline.similarity import embed_and_score


def recommend(
    requirements: dict,
    candidates: list[dict],
    top_n: int = 5,
    min_skill_coverage: float = 0.30,
) -> tuple[list[dict], list[dict]]:
    similarities = embed_and_score(candidates, requirements)
    required_skill_count = len(requirements.get("skills", []))
    minimum_skill_matches = min(2, required_skill_count)

    results = []
    for candidate, similarity in zip(candidates, similarities):
        passed, reasons = passes_business_rules(candidate, requirements)
        matched, missing, skill_coverage = skill_match_details(candidate, requirements)
        enough_skill_match = (
            len(matched) >= minimum_skill_matches
            and skill_coverage >= min_skill_coverage
        )
        if passed and not enough_skill_match:
            reasons.append(
                f"Only {len(matched)}/{required_skill_count} required skills matched"
            )

        score = final_score(similarity, skill_coverage, candidate["overall_rating"])
        results.append({
            "candidate": candidate,
            "similarity": round(float(similarity), 3),
            "skill_coverage": round(float(skill_coverage), 3),
            "final_score": round(float(score), 3),
            "fit": fit_label(skill_coverage, float(similarity)),
            "passes_business_rules": passed and enough_skill_match,
            "rule_reasons": reasons,
            "matched_skills": matched,
            "missing_skills": missing,
        })

    eligible = [result for result in results if result["passes_business_rules"]]
    eligible.sort(key=lambda result: result["final_score"], reverse=True)
    return eligible[:top_n], results

