"""Resume parsing service for PDF and DOCX files."""
import re
import json
from pathlib import Path
from typing import Optional
import pdfplumber
from docx import Document


class ResumeParser:
    """Parse resumes from PDF or DOCX format."""

    def __init__(self):
        self.skill_keywords = [
            "python", "java", "javascript", "react", "node.js", "sql", "mongodb",
            "docker", "kubernetes", "aws", "azure", "gcp", "fastapi", "django",
            "flask", "spring boot", "microservices", "rest api", "graphql",
            "machine learning", "deep learning", "nlp", "computer vision",
            "tensorflow", "pytorch", "langchain", "rag", "llm", "genai",
            "data science", "data analyst", "power bi", "tableau", "excel",
            "git", "ci/cd", "jenkins", "terraform", "devops", "agile",
            "scrum", "project management", "communication", "leadership"
        ]

    def parse_file(self, file_path: str) -> dict:
        """Parse resume from PDF or DOCX file."""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Resume file not found: {file_path}")

        if path.suffix.lower() == ".pdf":
            text = self._extract_pdf_text(file_path)
        elif path.suffix.lower() in [".docx", ".doc"]:
            text = self._extract_docx_text(file_path)
        else:
            raise ValueError(f"Unsupported file format: {path.suffix}")

        return self._extract_info(text)

    def _extract_pdf_text(self, file_path: str) -> str:
        """Extract text from PDF using pdfplumber."""
        text_parts = []
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
        return "\n".join(text_parts)

    def _extract_docx_text(self, file_path: str) -> str:
        """Extract text from DOCX using python-docx."""
        doc = Document(file_path)
        text_parts = []
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text_parts.append(paragraph.text)
        return "\n".join(text_parts)

    def _extract_info(self, text: str) -> dict:
        """Extract structured information from resume text."""
        text_lower = text.lower()

        # Extract name (usually first line or first few words)
        lines = text.strip().split("\n")
        name = lines[0].strip() if lines else "Unknown"
        # Clean up name - remove common resume headers
        name = re.sub(r"(resume|cv|curriculum vitae)", "", name, flags=re.IGNORECASE).strip()

        # Extract email
        email_match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
        email = email_match.group(0) if email_match else None

        # Extract phone
        phone_match = re.search(r"[\+]?[(]?[0-9]{1,3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}", text)
        phone = phone_match.group(0) if phone_match else None

        # Extract skills
        found_skills = []
        for skill in self.skill_keywords:
            if skill in text_lower:
                found_skills.append(skill.title())

        # Extract experience years
        exp_match = re.search(r"(\d+)\+?\s*(?:years?|yrs?)\s*(?:of\s*)?experience", text_lower)
        experience_years = int(exp_match.group(1)) if exp_match else 0

        # Extract GitHub URL
        github_match = re.search(r"github\.com/([a-zA-Z0-9_-]+)", text)
        github_url = f"https://github.com/{github_match.group(1)}" if github_match else None

        # Extract LinkedIn URL
        linkedin_match = re.search(r"linkedin\.com/in/([a-zA-Z0-9_-]+)", text)
        linkedin_url = f"https://linkedin.com/in/{linkedin_match.group(1)}" if linkedin_match else None

        return {
            "name": name,
            "email": email,
            "phone": phone,
            "skills": found_skills,
            "experience_years": experience_years,
            "resume_text": text,
            "github_url": github_url,
            "linkedin_url": linkedin_url
        }

    def parse_text(self, text: str) -> dict:
        """Parse resume from plain text."""
        return self._extract_info(text)


# Global parser instance
resume_parser = ResumeParser()