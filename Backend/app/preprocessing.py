import re
from typing import List
from sklearn.feature_extraction.text import TfidfVectorizer

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def build_tfidf_vectors(resume: str, job_desc: str):
    resume_clean = clean_text(resume)
    job_clean = clean_text(job_desc)
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_clean, job_clean])
    return vectors, vectorizer
