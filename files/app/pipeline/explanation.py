"""Human-readable and LLM-upgradeable recommendation explanations."""


def explain_candidate(result: dict, requirements: dict) -> str:
    candidate = result["candidate"]
    role = requirements.get("role", "the role")
    matched = result["matched_skills"]
    required_count = len(requirements.get("skills", []))
    skill_str = ", ".join(matched) or "no required skills"
    feedback = candidate["feedback"]

    explanation = (
        f"{candidate['name']} is a {result['fit'].lower()} for {role}: "
        f"{len(matched)}/{required_count} required skills matched ({skill_str}). "
        f"They bring {candidate['experience_years']} years of experience, "
        f"{feedback['communication'].lower()} communication, "
        f"{feedback['problem_solving'].lower()} problem-solving, and an interview "
        f"rating of {candidate['overall_rating']}/10."
    )
    if result["missing_skills"]:
        explanation += (
            " Gaps to probe in interview: "
            + ", ".join(result["missing_skills"])
            + "."
        )
    return explanation

