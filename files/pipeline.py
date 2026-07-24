"""
Core recommendation pipeline:

Resume Loader -> Interview Report Loader -> Resume Parsing -> Text Cleaning
-> Embedding Model -> Candidate/JD Embeddings -> Similarity Calculation
-> Candidate Ranking -> Business Rules -> Top Recommended Candidates
-> LLM Explanation
"""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from data import CANDIDATES, RATING_ORDER


SKILL_ALIASES = {
    "genai": "genai",
    "gen ai": "genai",
    "generative ai": "genai",
    "llm": "genai",
    "large language model": "genai",
    "large language models": "genai",
    "spring": "spring boot",
    "springboot": "spring boot",
    "nodejs": "node.js",
    "node": "node.js",
    "k8s": "kubernetes",
}


# ---------- Text cleaning / resume parsing ----------

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9+.\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalize_skill(skill: str) -> str:
    """Normalize equivalent skill names before matching."""
    cleaned = clean_text(skill).replace("+", "plus")
    compact = cleaned.replace(" ", "")
    return SKILL_ALIASES.get(cleaned) or SKILL_ALIASES.get(compact) or cleaned


def skill_match_details(candidate: dict, requirements: dict) -> tuple:
    """Return matched skills, missing skills, and skill coverage ratio."""
    required = requirements.get("skills", [])
    candidate_skill_map = {
        normalize_skill(skill): skill
        for skill in candidate.get("skills", [])
    }

    matched = []
    missing = []
    for required_skill in required:
        normalized = normalize_skill(required_skill)
        if normalized in candidate_skill_map:
            matched.append(required_skill)
        else:
            missing.append(required_skill)

    coverage = len(matched) / len(required) if required else 1.0
    return matched, missing, coverage


def candidate_to_text(candidate: dict) -> str:
    """Flatten a candidate's resume + projects + feedback into one document
    for embedding. This is the 'Resume Parsing / Text Cleaning' step."""
    parts = [
        " ".join(candidate["skills"] * 3),   # weight skills highest
        " ".join(candidate["projects"]),
        f"{candidate['experience_years']} years experience",
        " ".join(f"{k} {v}" for k, v in candidate["feedback"].items()),
    ]
    return clean_text(" ".join(parts))


def jd_to_text(requirements: dict) -> str:
    """Flatten structured hiring requirements (role + skills + experience +
    communication) into a document comparable to candidate text."""
    parts = [
        requirements.get("role", ""),
        " ".join(requirements.get("skills", []) * 3),
        f"{requirements.get('experience') or ''} years experience",
        f"communication {requirements.get('communication') or ''}",
    ]
    return clean_text(" ".join(parts))


# ---------- Embedding + similarity ----------

def embed_and_score(candidates: list, jd_text: str):
    """TF-IDF stands in for a sentence-transformer/OpenAI embedding model —
    same interface (fit a shared vector space, cosine-similarity it), fully
    offline. Swap in `SentenceTransformer('all-MiniLM-L6-v2')` if a real
    embedding model/API is available."""
    docs = [candidate_to_text(c) for c in candidates] + [jd_text]
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(docs)
    candidate_vectors, jd_vector = matrix[:-1], matrix[-1]
    sims = cosine_similarity(candidate_vectors, jd_vector).flatten()
    return sims


# ---------- Business rules ----------

def passes_business_rules(candidate: dict, requirements: dict) -> tuple:
    """Returns (passes: bool, reasons: list[str])."""
    reasons = []
    ok = True

    min_exp = requirements.get("experience")
    if min_exp is not None and candidate["experience_years"] < min_exp:
        ok = False
        reasons.append(
            f"Experience {candidate['experience_years']}y < required {min_exp}y")

    min_comm = requirements.get("communication")
    if min_comm:
        cand_comm = candidate["feedback"]["communication"]
        if RATING_ORDER.get(cand_comm, 0) < RATING_ORDER.get(min_comm, 0):
            ok = False
            reasons.append(
                f"Communication '{cand_comm}' below required '{min_comm}'")

    return ok, reasons


# ---------- Ranking + explanation ----------

def fit_label(skill_coverage: float, similarity: float) -> str:
    if skill_coverage == 1.0 and similarity >= 0.35:
        return "Strong Fit"
    if skill_coverage >= 0.75 and similarity >= 0.45:
        return "Strong Fit"
    if skill_coverage >= 0.50:
        return "Good Fit"
    if skill_coverage >= 0.30:
        return "Partial Fit"
    return "Weak Fit"


def recommend(requirements: dict, candidates: list = None, top_n: int = 5,
              sim_weight: float = 0.45, skill_weight: float = 0.35,
              rating_weight: float = 0.20, min_skill_coverage: float = 0.30):
    candidates = candidates or CANDIDATES
    jd_text = jd_to_text(requirements)
    sims = embed_and_score(candidates, jd_text)

    results = []
    for cand, sim in zip(candidates, sims):
        passed, reasons = passes_business_rules(cand, requirements)
        norm_rating = cand["overall_rating"] / 10
        matched_skills, missing_skills, skill_coverage = skill_match_details(
            cand, requirements)
        required_skill_count = len(requirements.get("skills", []))
        minimum_skill_matches = min(2, required_skill_count)
        final_score = (
            sim_weight * sim
            + skill_weight * skill_coverage
            + rating_weight * norm_rating
        )
        has_enough_skill_match = (
            len(matched_skills) >= minimum_skill_matches
            and skill_coverage >= min_skill_coverage
        )
        results.append({
            "candidate": cand,
            "similarity": round(float(sim), 3),
            "skill_coverage": round(float(skill_coverage), 3),
            "final_score": round(float(final_score), 3),
            "fit": fit_label(skill_coverage, float(sim)),
            "passes_business_rules": passed and has_enough_skill_match,
            "rule_reasons": reasons,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
        })
        if passed and not has_enough_skill_match:
            results[-1]["rule_reasons"].append(
                f"Only {len(matched_skills)}/{len(requirements.get('skills', []))} required skills matched"
            )

    eligible = [r for r in results if r["passes_business_rules"]]
    eligible.sort(key=lambda r: r["final_score"], reverse=True)
    return eligible[:top_n], results


# ---------- LLM Explanation (templated stand-in) ----------

def explain(result: dict, requirements: dict) -> str:
    """Generates the human-readable justification. In production this is an
    LLM call: 'Explain in 2 sentences why this candidate fits the JD, citing
    matched skills, experience, and interview feedback.' Templated here so
    the pipeline runs without external API access."""
    c = result["candidate"]
    role = requirements.get("role", "the role")
    skill_str = ", ".join(result["matched_skills"]) or "no required skills"
    fb = c["feedback"]
    sentence1 = (f"{c['name']} is a {result['fit'].lower()} for {role}: "
                 f"{len(result['matched_skills'])}/{len(requirements.get('skills', []))} "
                 f"required skills matched ({skill_str}).")
    sentence2 = (f"They bring {c['experience_years']} years of experience, "
                 f"{fb['communication'].lower()} communication, "
                 f"{fb['problem_solving'].lower()} problem-solving, and an interview "
                 f"rating of {c['overall_rating']}/10.")
    extra = ""
    if result["missing_skills"]:
        extra = f" Gaps to probe in interview: {', '.join(result['missing_skills'])}."
    return sentence1 + " " + sentence2 + extra
