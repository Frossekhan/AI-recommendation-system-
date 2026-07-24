"""CLI and optional FastAPI entry point."""
from pathlib import Path

from app.api import candidate, recommendation, recruiter, upload
from app.pipeline.explanation import explain_candidate
from app.pipeline.extractor import extract_requirements
from app.services.recommendation_service import recommend_for_companies, recommend_from_prompt
from app.utils.helpers import format_requirements

try:
    from fastapi import FastAPI
    from fastapi.staticfiles import StaticFiles
except ImportError:  # pragma: no cover - depends on local environment
    FastAPI = None
    StaticFiles = None


def create_app():
    if FastAPI is None:
        return None

    api = FastAPI(title="Recruitment AI", version="1.0.0")
    api.include_router(candidate.router, prefix="/api", tags=["candidates"])
    api.include_router(recruiter.router, prefix="/api", tags=["recruiters"])
    api.include_router(recommendation.router, prefix="/api", tags=["recommendations"])
    api.include_router(upload.router, prefix="/api", tags=["upload"])

    frontend_dir = Path(__file__).resolve().parent.parent / "frontend"
    if frontend_dir.exists():
        api.mount("/", StaticFiles(directory=str(frontend_dir), html=True), name="frontend")
    
    # Initialize database on startup
    @api.on_event("startup")
    def startup():
        from app.database.connection import init_db
        init_db()
    
    return api


app = create_app()


def print_result_table(results: list[dict]):
    header = (
        f"{'Rank':<5} {'Candidate':<16} {'Fit':<12} {'Score':<7} "
        f"{'Skills':<8} {'Sim':<6} {'Rating':<7}"
    )
    print(header)
    print("-" * len(header))
    for rank, result in enumerate(results, start=1):
        candidate = result["candidate"]
        matched = len(result["matched_skills"])
        required = matched + len(result["missing_skills"])
        candidate_label = f"{candidate['name']} ({candidate['id']})"
        skill_label = f"{matched}/{required}"
        print(
            f"{rank:<5} {candidate_label:<16} {result['fit']:<12} "
            f"{result['final_score']:<7} {skill_label:<8} "
            f"{result['similarity']:<6} {candidate['overall_rating']}/10"
        )


def print_filtered_summary(results: list[dict], limit: int = 4):
    filtered = [result for result in results if not result["passes_business_rules"]]
    if not filtered:
        return

    print("\nFiltered candidates:")
    for result in filtered[:limit]:
        candidate = result["candidate"]
        reason = "; ".join(result["rule_reasons"]) or "Did not meet minimum criteria"
        print(f"- {candidate['name']} ({candidate['id']}): {reason}")


def print_report(title: str, requirements: dict, top: list[dict], all_results: list[dict]):
    print("=" * 78)
    print(title)
    print("-" * 78)
    print(format_requirements(requirements))
    print()

    if not top:
        print("No candidates passed the minimum rules and skill-fit threshold.")
        print_filtered_summary(all_results)
        print()
        return

    print_result_table(top)
    print()
    for rank, result in enumerate(top, start=1):
        candidate = result["candidate"]
        print(f"#{rank} {candidate['name']} ({candidate['id']})")
        print(f"    {explain_candidate(result, requirements)}")

    print_filtered_summary(all_results)
    print()


def run_demo():
    print("\n############ PART 1: Structured Company JDs -> Recommendations ############\n")
    for company_result in recommend_for_companies(top_n=3):
        company = company_result["company"]
        print_report(
            f"{company['name']} - {company['role']}",
            company_result["requirements"],
            company_result["top"],
            company_result["all_results"],
        )

    print("\n############ PART 2: Natural-Language Recruiter Prompt ############\n")
    prompt = (
        "Recommend the best candidates for our GenAI Developer role. "
        "We need strong Python, FastAPI, LangChain, RAG, Docker, and "
        "good communication skills. Experience should be at least 2 years."
    )
    requirements, top, all_results = recommend_from_prompt(prompt, top_n=3)
    print(f'HR Prompt: "{prompt}"\n')
    print_report("GenAI Developer - from natural language prompt", requirements, top, all_results)


def main():
    run_demo()


if __name__ == "__main__":
    main()

