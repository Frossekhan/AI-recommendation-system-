"""Recommendation API routes."""
from app.api._compat import APIRouter
from app.pipeline.explanation import explain_candidate
from app.services.recommendation_service import recommend_from_prompt
from app.utils.helpers import public_result


router = APIRouter()


@router.post("/recommendations/from-prompt")
def recommendations_from_prompt(payload: dict) -> dict:
    prompt = payload.get("prompt", "")
    requirements, top, _all_results = recommend_from_prompt(prompt)
    return {
        "requirements": requirements,
        "recommendations": [
            {
                **public_result(result),
                "explanation": explain_candidate(result, requirements),
            }
            for result in top
        ],
    }

