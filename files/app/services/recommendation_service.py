"""Recommendation service used by CLI and API layers."""
from app.pipeline.extractor import extract_requirements
from app.pipeline.recommendation import recommend
from app.services.candidate_service import load_candidates
from app.services.recruiter_service import company_to_requirements, load_companies


def recommend_for_requirements(requirements: dict, top_n: int = 3) -> tuple[list[dict], list[dict]]:
    candidates = load_candidates()
    return recommend(requirements, candidates, top_n=top_n)


def recommend_from_prompt(prompt: str, top_n: int = 3) -> tuple[dict, list[dict], list[dict]]:
    requirements = extract_requirements(prompt)
    top, all_results = recommend_for_requirements(requirements, top_n=top_n)
    return requirements, top, all_results


def recommend_for_companies(top_n: int = 3) -> list[dict]:
    companies = load_companies()
    output = []
    for company in companies:
        requirements = company_to_requirements(company)
        top, all_results = recommend_for_requirements(requirements, top_n=top_n)
        output.append({
            "company": company,
            "requirements": requirements,
            "top": top,
            "all_results": all_results,
        })
    return output

