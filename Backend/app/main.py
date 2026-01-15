from fastapi import FastAPI
from pydantic import BaseModel
from .analyzer import analyze_resume

app = FastAPI(title="AI Resume Analyzer")

class AnalyzeRequest(BaseModel):
    resume_text: str
    job_description: str

@app.post("/analyze")
def analyze(request: AnalyzeRequest):
    print("Received request:", request)
    result = analyze_resume(request.resume_text, request.job_description)
    print("Result:", result)
    return result

