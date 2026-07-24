"""Database table models.

These dataclasses mirror the PostgreSQL tables planned for production.
"""
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Candidate:
    id: str
    name: str
    skills: list[str]
    experience_years: int
    resume_text: str | None = None


@dataclass
class Company:
    id: str
    name: str
    role: str
    required_skills: list[str]
    min_experience: int
    min_communication: str


@dataclass
class Recruiter:
    id: str
    name: str
    email: str
    company_id: str


@dataclass
class InterviewReport:
    candidate_id: str
    communication: str
    problem_solving: str
    coding: str
    leadership: str
    overall_rating: int


@dataclass
class RecommendationHistory:
    id: str
    recruiter_id: str
    company_id: str
    candidate_id: str
    score: float
    created_at: datetime


@dataclass
class LogEntry:
    id: str
    level: str
    message: str
    created_at: datetime

