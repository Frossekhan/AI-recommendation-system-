"""SQLAlchemy ORM models for PostgreSQL."""
from datetime import datetime
from sqlalchemy import (
    Column,
    String,
    Integer,
    Float,
    Text,
    DateTime,
    ForeignKey,
    Enum as SQLEnum,
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import enum

Base = declarative_base()


class CommunicationLevel(str, enum.Enum):
    AVERAGE = "Average"
    GOOD = "Good"
    EXCELLENT = "Excellent"


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True)
    phone = Column(String)
    skills = Column(Text, nullable=False)  # JSON string
    experience_years = Column(Integer, default=0)
    resume_text = Column(Text)
    resume_file_path = Column(String)
    github_url = Column(String)
    linkedin_url = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    interview_reports = relationship("InterviewReport", back_populates="candidate")
    recommendations = relationship("RecommendationHistory", back_populates="candidate")


class Company(Base):
    __tablename__ = "companies"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    website = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    recruiters = relationship("Recruiter", back_populates="company")
    job_descriptions = relationship("JobDescription", back_populates="company")
    recommendations = relationship("RecommendationHistory", back_populates="company")


class Recruiter(Base):
    __tablename__ = "recruiters"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    company = relationship("Company", back_populates="recruiters")
    recommendations = relationship("RecommendationHistory", back_populates="recruiter")


class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id = Column(String, primary_key=True)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    role = Column(String, nullable=False)
    description_text = Column(Text, nullable=False)
    required_skills = Column(Text, nullable=False)  # JSON string
    min_experience = Column(Integer, default=0)
    min_communication = Column(SQLEnum(CommunicationLevel), default=CommunicationLevel.GOOD)
    salary_range = Column(String)
    location = Column(String)
    jd_file_path = Column(String)  # Path to uploaded JD file
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    company = relationship("Company", back_populates="job_descriptions")
    recommendations = relationship("RecommendationHistory", back_populates="job_description")


class InterviewReport(Base):
    __tablename__ = "interview_reports"

    id = Column(String, primary_key=True)
    candidate_id = Column(String, ForeignKey("candidates.id"), nullable=False)
    interviewer_id = Column(String)
    communication = Column(SQLEnum(CommunicationLevel), nullable=False)
    problem_solving = Column(SQLEnum(CommunicationLevel), nullable=False)
    coding = Column(SQLEnum(CommunicationLevel), nullable=False)
    leadership = Column(SQLEnum(CommunicationLevel), nullable=False)
    overall_rating = Column(Integer, nullable=False)  # 1-10
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    candidate = relationship("Candidate", back_populates="interview_reports")


class RecommendationHistory(Base):
    __tablename__ = "recommendation_history"

    id = Column(String, primary_key=True)
    recruiter_id = Column(String, ForeignKey("recruiters.id"), nullable=False)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    job_description_id = Column(String, ForeignKey("job_descriptions.id"), nullable=False)
    candidate_id = Column(String, ForeignKey("candidates.id"), nullable=False)
    score = Column(Float, nullable=False)
    fit_label = Column(String, nullable=False)
    matched_skills = Column(Text)  # JSON string
    missing_skills = Column(Text)  # JSON string
    explanation = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    recruiter = relationship("Recruiter", back_populates="recommendations")
    company = relationship("Company", back_populates="recommendations")
    job_description = relationship("JobDescription", back_populates="recommendations")
    candidate = relationship("Candidate", back_populates="recommendations")


class LogEntry(Base):
    __tablename__ = "logs"

    id = Column(String, primary_key=True)
    level = Column(String, nullable=False)  # INFO, WARNING, ERROR
    message = Column(Text, nullable=False)
    source = Column(String)  # e.g., "resume_parser", "jd_extractor", "api"
    created_at = Column(DateTime, default=datetime.utcnow)