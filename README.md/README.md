A full‑stack AI application that analyzes a resume against a job description, extracts skills, computes similarity using TF‑IDF + cosine similarity, and visualizes results with an interactive Streamlit UI.
Resume vs Job Description Similarity
Uses TF‑IDF + cosine similarity to compute a match score.

✔ Skill Extraction
Reads from a custom skills.csv file and detects skills in both texts.

✔ Matched & Missing Skills
Highlights strengths and gaps clearly.

✔ Interactive Frontend
Streamlit UI with score cards, badges, and charts.

✔ FastAPI Backend
Clean, modular API with /analyze endpoint.

🛠 Installation & Setup
You only need one virtual environment at the project root.

1️⃣ Create a virtual environment
bash
python -m venv venv
2️⃣ Activate the environment (PowerShell)
bash
venv\Scripts\Activate.ps1
You should now see:

Code
(venv) PS C:\Users\amalj\OneDrive\Documents\AI resume analyser>
3️⃣ Install all dependencies
bash
pip install fastapi uvicorn scikit-learn pydantic streamlit requests pandas
▶️ Running the Backend (FastAPI)
1️⃣ Navigate to the Backend folder
bash
cd Backend
2️⃣ Start the FastAPI server
bash
uvicorn app.main:app --reload
3️⃣ Open the API docs
Visit:

Code
http://127.0.0.1:8000/docs
You can test the /analyze endpoint here.

🎨 Running the Frontend (Streamlit)
Open a new terminal tab, activate the same venv, then:

1️⃣ Navigate to the Frontend folder
bash
cd Frontend
2️⃣ Run Streamlit
bash
streamlit run app.py
Your UI will open at:

Code
http://localhost:8501
🔌 How Backend & Frontend Communicate
In Frontend/app.py, the backend URL is defined as:

python
BACKEND_URL = "http://127.0.0.1:8000/analyze"
Streamlit sends a POST request:

python
response = requests.post(
    BACKEND_URL,
    json={
        "resume_text": resume_text,
        "job_description": job_description
    }
)
📊 Example API Response
json
{
  "score": 78.5,
  "matched_skills": ["Python", "SQL"],
  "missing_skills": ["FastAPI"],
  "resume_skills": ["Python", "SQL", "Machine Learning"],
  "job_skills": ["Python", "SQL", "FastAPI"]
}
🧪 Sample Code Snippets
FastAPI Endpoint (main.py)
python
@app.post("/analyze")
def analyze(request: AnalyzeRequest):
    result = analyze_resume(request.resume_text, request.job_description)
    return result
Skill Extraction (analyzer.py)
python
def extract_skills(text: str) -> List[str]:
    text_clean = clean_text(text)
    return [skill for skill in ALL_SKILLS if skill.lower() in text_clean]
📦 Deployment (Optional)
Backend → Render / Railway

Frontend → Streamlit Cloud

Update BACKEND_URL with your deployed API URL



  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.1.226:8501