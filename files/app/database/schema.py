"""PostgreSQL schema for the production database."""

POSTGRES_SCHEMA = """
CREATE TABLE candidates (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    skills TEXT[] NOT NULL,
    experience_years INTEGER NOT NULL,
    resume_text TEXT
);

CREATE TABLE companies (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    required_skills TEXT[] NOT NULL,
    min_experience INTEGER NOT NULL,
    min_communication TEXT NOT NULL
);

CREATE TABLE recruiters (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    company_id TEXT REFERENCES companies(id)
);

CREATE TABLE interview_reports (
    candidate_id TEXT PRIMARY KEY REFERENCES candidates(id),
    communication TEXT NOT NULL,
    problem_solving TEXT NOT NULL,
    coding TEXT NOT NULL,
    leadership TEXT NOT NULL,
    overall_rating INTEGER NOT NULL
);

CREATE TABLE recommendation_history (
    id TEXT PRIMARY KEY,
    recruiter_id TEXT REFERENCES recruiters(id),
    company_id TEXT REFERENCES companies(id),
    candidate_id TEXT REFERENCES candidates(id),
    score NUMERIC NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE logs (
    id TEXT PRIMARY KEY,
    level TEXT NOT NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);
"""

