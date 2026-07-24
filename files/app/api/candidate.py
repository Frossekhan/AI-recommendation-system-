"""Candidate API routes."""
from app.api._compat import APIRouter
from app.services.candidate_service import load_candidates, search_candidates


router = APIRouter()


@router.get("/candidates")
def candidates() -> list[dict]:
    return load_candidates()


@router.get("/candidates/search")
def candidate_search(query: str = "") -> list[dict]:
    return search_candidates(query)


@router.get("/data/candidates")
def get_candidates_data() -> list[dict]:
    return load_candidates()

