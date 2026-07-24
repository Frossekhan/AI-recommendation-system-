"""
Sample data for the AI Recruitment Recommendation System.
10 Candidates x 5 Companies, as described in the project scenario.
"""

CANDIDATES = [
    {
        "id": "C01", "name": "John",
        "skills": ["Python", "FastAPI", "LLM", "LangChain", "RAG", "Docker"],
        "experience_years": 2,
        "projects": ["AI Chatbot", "Document QA System"],
        "feedback": {"communication": "Excellent", "problem_solving": "Good",
                     "coding": "Excellent", "leadership": "Average"},
        "overall_rating": 9,
    },
    {
        "id": "C02", "name": "Priya",
        "skills": ["Python", "Machine Learning", "TensorFlow", "GenAI", "Data Science", "Scikit-learn"],
        "experience_years": 3,
        "projects": ["Fraud Detection Model", "Recommendation Engine"],
        "feedback": {"communication": "Good", "problem_solving": "Excellent",
                     "coding": "Excellent", "leadership": "Good"},
        "overall_rating": 9,
    },
    {
        "id": "C03", "name": "Arjun",
        "skills": ["Java", "Spring Boot", "Microservices", "REST API", "MySQL"],
        "experience_years": 4,
        "projects": ["Payment Gateway Service", "Inventory Microservice"],
        "feedback": {"communication": "Good", "problem_solving": "Good",
                     "coding": "Excellent", "leadership": "Good"},
        "overall_rating": 8,
    },
    {
        "id": "C04", "name": "Sneha",
        "skills": ["Java", "Spring", "Hibernate", "Microservices", "Kafka"],
        "experience_years": 2,
        "projects": ["Order Management System", "Event-Driven Pipeline"],
        "feedback": {"communication": "Average", "problem_solving": "Good",
                     "coding": "Good", "leadership": "Average"},
        "overall_rating": 7,
    },
    {
        "id": "C05", "name": "Rahul",
        "skills": ["React", "Node.js", "MongoDB", "Express", "JavaScript"],
        "experience_years": 3,
        "projects": ["E-commerce Storefront", "Real-time Chat App"],
        "feedback": {"communication": "Excellent", "problem_solving": "Good",
                     "coding": "Good", "leadership": "Average"},
        "overall_rating": 8,
    },
    {
        "id": "C06", "name": "Divya",
        "skills": ["React", "Redux", "Node.js", "MongoDB", "GraphQL"],
        "experience_years": 1,
        "projects": ["Portfolio CMS", "Task Tracker App"],
        "feedback": {"communication": "Good", "problem_solving": "Average",
                     "coding": "Good", "leadership": "Average"},
        "overall_rating": 6,
    },
    {
        "id": "C07", "name": "Karthik",
        "skills": ["SQL", "Power BI", "Data Analyst", "Excel", "Tableau"],
        "experience_years": 3,
        "projects": ["Sales Dashboard", "Customer Churn Analysis"],
        "feedback": {"communication": "Good", "problem_solving": "Good",
                     "coding": "Average", "leadership": "Good"},
        "overall_rating": 8,
    },
    {
        "id": "C08", "name": "Meena",
        "skills": ["Python", "SQL", "Power BI", "Data Visualization", "Statistics"],
        "experience_years": 2,
        "projects": ["Marketing Analytics Report", "KPI Dashboard"],
        "feedback": {"communication": "Excellent", "problem_solving": "Good",
                     "coding": "Average", "leadership": "Average"},
        "overall_rating": 8,
    },
    {
        "id": "C09", "name": "Vikram",
        "skills": ["Docker", "Kubernetes", "DevOps", "AWS", "Jenkins", "CI/CD"],
        "experience_years": 4,
        "projects": ["CI/CD Pipeline Automation", "Multi-cluster K8s Setup"],
        "feedback": {"communication": "Good", "problem_solving": "Excellent",
                     "coding": "Good", "leadership": "Excellent"},
        "overall_rating": 9,
    },
    {
        "id": "C10", "name": "Anita",
        "skills": ["Kubernetes", "Docker", "Terraform", "AWS", "DevOps"],
        "experience_years": 2,
        "projects": ["Infrastructure as Code Migration", "Auto-scaling Setup"],
        "feedback": {"communication": "Good", "problem_solving": "Good",
                     "coding": "Good", "leadership": "Average"},
        "overall_rating": 7,
    },
]

COMPANIES = [
    {
        "id": "COA", "name": "Company A",
        "role": "GenAI Developer",
        "required_skills": ["Python", "Gen AI", "Machine Learning", "FastAPI", "LangChain", "RAG", "Docker"],
        "min_experience": 2,
        "min_communication": "Good",
    },
    {
        "id": "COB", "name": "Company B",
        "role": "Java Backend Developer",
        "required_skills": ["Java", "Spring Boot", "Microservices"],
        "min_experience": 2,
        "min_communication": "Good",
    },
    {
        "id": "COC", "name": "Company C",
        "role": "Full Stack Developer",
        "required_skills": ["React", "Node.js", "MongoDB"],
        "min_experience": 2,
        "min_communication": "Good",
    },
    {
        "id": "COD", "name": "Company D",
        "role": "Data Analyst",
        "required_skills": ["SQL", "Power BI", "Data Analyst"],
        "min_experience": 2,
        "min_communication": "Average",
    },
    {
        "id": "COE", "name": "Company E",
        "role": "DevOps Engineer",
        "required_skills": ["DevOps", "Docker", "Kubernetes"],
        "min_experience": 2,
        "min_communication": "Average",
    },
]

# Vocabulary used by the NL requirement extractor to recognize skills
# mentioned in a free-text recruiter prompt.
SKILL_VOCAB = sorted({s for c in COMPANIES for s in c["required_skills"]} |
                      {s for c in CANDIDATES for s in c["skills"]})

RATING_ORDER = {"Average": 1, "Good": 2, "Excellent": 3}
