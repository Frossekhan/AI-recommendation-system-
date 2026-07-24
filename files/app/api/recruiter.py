"""Recruiter API routes."""
from app.api._compat import APIRouter
from app.services.recruiter_service import load_companies


router = APIRouter()


@router.get("/companies")
def companies() -> list[dict]:
    return load_companies()

