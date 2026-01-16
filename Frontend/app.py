import streamlit as st
import requests
from components.skill_badges import render_skill_badges
from components.score_card import render_score_card
from components.charts import render_skill_chart

BACKEND_URL = "http://127.0.0.1:8000/analyze"

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 AI Resume Analyzer")
st.write("Paste your resume and a job description to see how well they match.")

with st.form("analyze_form"):
    col1, col2 = st.columns(2)

    with col1:
        resume_text = st.text_area(
            "Resume Text",
            height=300,
            placeholder="Paste your resume here..."
        )

    with col2:
        job_description = st.text_area(
            "Job Description",
            height=300,
            placeholder="Paste the job description here..."
        )

    submitted = st.form_submit_button("Analyze Resume")

if submitted:
    if not resume_text.strip() or not job_description.strip():
        st.warning("Please provide both resume text and job description.")
    else:
        with st.spinner("Analyzing..."):
            try:
                response = requests.post(
                    BACKEND_URL,
                    json={
                        "resume_text": resume_text,
                        "job_description": job_description
                    },
                    timeout=30
                )
                if response.status_code != 200:
                    st.error(f"Backend error: {response.status_code} - {response.text}")
                else:
                    data = response.json()

                    st.subheader("Results")

                    # Score card
                    render_score_card(data.get("score", 0.0))

                    # Skills section
                    col1, col2 = st.columns(2)

                    with col1:
                        st.markdown("### ✅ Matched Skills")
                        render_skill_badges(data.get("matched_skills", []), color="green")

                        st.markdown("### 🧾 Resume Skills Detected")
                        render_skill_badges(data.get("resume_skills", []), color="blue")

                    with col2:
                        st.markdown("### ⚠️ Missing Skills")
                        render_skill_badges(data.get("missing_skills", []), color="red")

                        st.markdown("### 📌 Job Skills Detected")
                        render_skill_badges(data.get("job_skills", []), color="orange")

                    # Chart
                    st.markdown("### 📊 Skill Match Overview")
                    render_skill_chart(
                        matched=len(data.get("matched_skills", [])),
                        missing=len(data.get("missing_skills", []))
                    )

                    # Suggestions
                    st.markdown("### 💡 Suggestions")
                    if data.get("missing_skills"):
                        st.write(
                            "Consider updating your resume to include these missing skills "
                            "if you actually have experience with them."
                        )
                    else:
                        st.write("Great match! Your resume already covers the key skills in this job description.")
            except requests.exceptions.RequestException as e:
                st.error(f"Could not reach backend: {e}")
