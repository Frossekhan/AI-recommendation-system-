"""Upload endpoints for resumes and job descriptions."""
from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Optional
import json
from pathlib import Path
import uuid

from app.api._compat import APIRouter as BaseRouter
from app.services.resume_parser import resume_parser
from app.services.jd_parser import jd_parser
from app.database.connection import get_db_context
from app.database.sql_models import Candidate, JobDescription, Company
from datetime import datetime

router = BaseRouter()


@router.post("/upload/resume")
async def upload_resume(file: UploadFile = File(...)):
    """Upload and parse a resume (PDF or DOCX)."""
    # Validate file type
    allowed_types = ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"]
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are allowed")

    # Save uploaded file
    upload_dir = Path("uploads/resumes")
    upload_dir.mkdir(parents=True, exist_ok=True)
    
    file_id = str(uuid.uuid4())
    file_extension = Path(file.filename).suffix
    file_path = upload_dir / f"{file_id}{file_extension}"
    
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    try:
        # Parse resume
        parsed_data = resume_parser.parse_file(str(file_path))
        
        # Save to database
        with get_db_context() as db:
            candidate = Candidate(
                id=f"C{file_id[:8]}",
                name=parsed_data["name"],
                email=parsed_data["email"],
                phone=parsed_data["phone"],
                skills=json.dumps(parsed_data["skills"]),
                experience_years=parsed_data["experience_years"],
                resume_text=parsed_data["resume_text"],
                resume_file_path=str(file_path),
                github_url=parsed_data.get("github_url"),
                linkedin_url=parsed_data.get("linkedin_url")
            )
            db.add(candidate)
            db.commit()
            db.refresh(candidate)
            
            return {
                "success": True,
                "candidate_id": candidate.id,
                "name": candidate.name,
                "email": candidate.email,
                "skills": parsed_data["skills"],
                "experience_years": candidate.experience_years,
                "message": "Resume uploaded and parsed successfully"
            }
    except Exception as e:
        # Clean up file on error
        if file_path.exists():
            file_path.unlink()
        raise HTTPException(status_code=500, detail=f"Error parsing resume: {str(e)}")


@router.post("/upload/jd")
async def upload_job_description(
    file: Optional[UploadFile] = File(None),
    text: Optional[str] = None,
    company_name: str = "Default Company"
):
    """Upload job description as file or text."""
    jd_text = text
    
    # If file uploaded, extract text
    if file:
        allowed_types = ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "text/plain"]
        if file.content_type not in allowed_types:
            raise HTTPException(status_code=400, detail="Only PDF, DOCX, and TXT files are allowed")
        
        upload_dir = Path("uploads/job_descriptions")
        upload_dir.mkdir(parents=True, exist_ok=True)
        
        file_id = str(uuid.uuid4())
        file_extension = Path(file.filename).suffix if file.filename else ".txt"
        file_path = upload_dir / f"{file_id}{file_extension}"
        
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Extract text based on file type
        if file.content_type == "application/pdf":
            import pdfplumber
            with pdfplumber.open(file_path) as pdf:
                jd_text = "\n".join([page.extract_text() or "" for page in pdf.pages])
        elif file.content_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            from docx import Document
            doc = Document(file_path)
            jd_text = "\n".join([p.text for p in doc.paragraphs])
        else:
            jd_text = file_path.read_text()
    elif not jd_text:
        raise HTTPException(status_code=400, detail="Either file or text must be provided")
    
    # Parse JD
    parsed_jd = jd_parser.parse_text(jd_text)
    
    # Save to database
    with get_db_context() as db:
        # Get or create company
        company = db.query(Company).filter(Company.name == company_name).first()
        if not company:
            company = Company(
                id=f"CO{str(uuid.uuid4())[:8]}",
                name=company_name
            )
            db.add(company)
            db.commit()
            db.refresh(company)
        
        # Create job description
        jd = JobDescription(
            id=f"JD{str(uuid.uuid4())[:8]}",
            company_id=company.id,
            role=parsed_jd["role"],
            description_text=parsed_jd["description_text"],
            required_skills=json.dumps(parsed_jd["skills"]),
            min_experience=parsed_jd["min_experience"],
            min_communication=parsed_jd["min_communication"],
            salary_range=parsed_jd.get("salary_range"),
            location=parsed_jd.get("location"),
            jd_file_path=str(file_path) if file else None
        )
        db.add(jd)
        db.commit()
        db.refresh(jd)
        
        return {
            "success": True,
            "jd_id": jd.id,
            "company_id": company.id,
            "role": jd.role,
            "skills": parsed_jd["skills"],
            "min_experience": jd.min_experience,
            "min_communication": jd.min_communication,
            "message": "Job description uploaded successfully"
        }


@router.get("/companies")
def get_companies():
    """Get all companies."""
    with get_db_context() as db:
        companies = db.query(Company).all()
        return [
            {
                "id": c.id,
                "name": c.name,
                "description": c.description,
                "website": c.website
            }
            for c in companies
        ]


@router.get("/job-descriptions")
def get_job_descriptions(company_id: Optional[str] = None):
    """Get all job descriptions, optionally filtered by company."""
    with get_db_context() as db:
        query = db.query(JobDescription)
        if company_id:
            query = query.filter(JobDescription.company_id == company_id)
        jds = query.all()
        
        return [
            {
                "id": jd.id,
                "company_id": jd.company_id,
                "role": jd.role,
                "required_skills": json.loads(jd.required_skills),
                "min_experience": jd.min_experience,
                "min_communication": jd.min_communication,
                "salary_range": jd.salary_range,
                "location": jd.location,
                "created_at": jd.created_at.isoformat()
            }
            for jd in jds
        ]