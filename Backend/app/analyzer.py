from typing import Dict, List
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity
from .preprocessing import build_tfidf_vectors, clean_text
from .skills_loader import load_skills

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SKILLS_FILE = DATA_DIR / "skills.csv"
ALL_SKILLS = load_skills(SKILLS_FILE)

def extract_skills(text: str) -> List[str]:
    text_clean = clean_text(text)
    found = []
    for skill in ALL_SKILLS:
        if skill.lower() in text_clean:
            found.append(skill)
    return sorted(set(found))

def analyze_resume(resume: str, job_desc: str) -> Dict:
    vectors, _ = build_tfidf_vectors(resume, job_desc)
    resume_vec = vectors[0]
    job_vec = vectors[1]
    similarity = cosine_similarity(resume_vec, job_vec)[0][0]
    score = round(float(similarity) * 100, 2)

    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job_desc)

    missing_skills = sorted(set(job_skills) - set(resume_skills))
    matched_skills = sorted(set(resume_skills) & set(job_skills))

    return {
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
    }
