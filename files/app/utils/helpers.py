"""Small formatting helpers used by CLI and reports."""


def format_requirements(requirements: dict) -> str:
    skills = ", ".join(requirements.get("skills", [])) or "Not specified"
    experience = requirements.get("experience")
    experience_text = f"{experience} years" if experience is not None else "Not specified"
    return (
        f"Role: {requirements.get('role', 'Unspecified Role')}\n"
        f"Skills: {skills}\n"
        f"Minimum experience: {experience_text}\n"
        f"Communication: {requirements.get('communication') or 'Not specified'}"
    )


def public_result(result: dict) -> dict:
    candidate = result["candidate"]
    return {
        "candidate_id": candidate["id"],
        "candidate_name": candidate["name"],
        "fit": result["fit"],
        "score": result["final_score"],
        "similarity": result["similarity"],
        "skill_coverage": result["skill_coverage"],
        "matched_skills": result["matched_skills"],
        "missing_skills": result["missing_skills"],
        "rating": candidate["overall_rating"],
    }

