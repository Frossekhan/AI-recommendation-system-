"""Job Description parser using LLM or regex extraction."""
import re
import json
from typing import Optional


class JDParser:
    """Extract structured data from job descriptions."""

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

    def parse_text(self, text: str) -> dict:
        """Extract structured information from JD text."""
        text_lower = text.lower()

        # Extract role/title
        role_patterns = [
            r"(?:hiring|looking for|seeking|position:|role:)\s+([A-Za-z0-9\s+/.-]+?)(?:\n|,|\.|;|$)",
            r"^([A-Za-z0-9\s+/.-]+?)\s*(?:position|role|job)\s*(?:available|opening|opportunity)?",
        ]
        role = "Custom Role"
        for pattern in role_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
            if match:
                role = match.group(1).strip()
                break

        # Extract skills
        found_skills = []
        for skill in self.skill_keywords:
            if skill in text_lower:
                found_skills.append(skill.title())

        # Extract experience requirement
        exp_match = re.search(r"(\d+)\+?\s*(?:years?|yrs?)\s*(?:of\s*)?(?:experience|exp)", text_lower)
        min_experience = int(exp_match.group(1)) if exp_match else 0

        # Extract communication requirement
        communication = None
        if "excellent communication" in text_lower or "outstanding communication" in text_lower:
            communication = "Excellent"
        elif "good communication" in text_lower or "strong communication" in text_lower:
            communication = "Good"
        elif "average communication" in text_lower or "basic communication" in text_lower:
            communication = "Average"
        elif "communication" in text_lower:
            communication = "Good"  # Default if mentioned

        # Extract salary range
        salary_match = re.search(r"\$?(\d{1,3}(?:,\d{3})*)\s*-\s*\$?(\d{1,3}(?:,\d{3})*)\s*(?:per\s*year|annually|/year)?", text)
        salary_range = None
        if salary_match:
            salary_range = f"${salary_match.group(1)} - ${salary_match.group(2)}"

        # Extract location
        location_match = re.search(r"(?:location|based in|office in|remote from)[:\s]+([A-Za-z\s,]+?)(?:\n|\.|;|$)", text, re.IGNORECASE)
        location = location_match.group(1).strip() if location_match else None

        return {
            "role": role,
            "skills": found_skills,
            "min_experience": min_experience,
            "min_communication": communication or "Good",
            "salary_range": salary_range,
            "location": location,
            "description_text": text
        }

    def parse_with_llm(self, text: str, llm_client=None) -> dict:
        """Parse JD using LLM for better extraction (optional)."""
        if llm_client is None:
            return self.parse_text(text)

        prompt = f"""Extract structured information from this job description:
{text}

Return JSON with:
- role: job title
- skills: array of required skills
- min_experience: minimum years of experience (number)
- min_communication: "Excellent", "Good", or "Average"
- salary_range: salary range if mentioned
- location: job location if mentioned
"""

        try:
            response = llm_client.generate(prompt)
            # Parse LLM response
            json_match = re.search(r"\{.*\}", response, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group(0))
                data["description_text"] = text
                return data
        except Exception:
            pass

        return self.parse_text(text)


# Global parser instance
jd_parser = JDParser()