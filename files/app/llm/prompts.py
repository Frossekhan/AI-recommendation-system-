"""Prompt templates for LLM-powered recruitment features."""

REQUIREMENT_EXTRACTION_PROMPT = """
Extract role, required skills, minimum experience in years, and minimum
communication level as JSON from this recruiter request:

{prompt}
"""

EXPLANATION_PROMPT = """
Explain why this candidate fits the job in two concise sentences. Cite matched
skills, experience, interview feedback, and any major gaps.

Requirements: {requirements}
Candidate: {candidate}
"""

INTERVIEW_QUESTION_PROMPT = """
Generate five interview questions for this candidate and role. Cover technical
depth, project experience, gaps, and communication.

Requirements: {requirements}
Candidate: {candidate}
"""

EMAIL_PROMPT = """
Write a professional recruiter email to the candidate about this role.

Candidate: {candidate}
Role: {role}
"""

