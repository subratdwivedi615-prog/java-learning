import re
from collections import Counter

import streamlit as st
from docx import Document
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

SKILLS = {
    "Programming": ["python", "java", "c", "c++", "javascript", "typescript", "sql", "r"],
    "AI & Machine Learning": ["machine learning", "deep learning", "artificial intelligence", "nlp",
                              "computer vision", "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy"],
    "Web Development": ["html", "css", "react", "node.js", "express", "streamlit", "flask", "django", "fastapi"],
    "Data & Cloud": ["data analysis", "data visualization", "power bi", "tableau", "excel",
                     "aws", "azure", "google cloud", "docker", "kubernetes"],
    "Tools & Core CS": ["git", "github", "linux", "oop", "data structures", "algorithms",
                        "database management", "dbms", "rest api", "api"]
}


def extract_text(uploaded_file):
    """Extract text from PDF, DOCX, or TXT files."""
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        document = Document(uploaded_file)
        return "\n".join(paragraph.text for paragraph in document.paragraphs)
    return uploaded_file.getvalue().decode("utf-8", errors="ignore")


def normalize(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def find_skills(text):
    clean = normalize(text)
    found = []
    for category, skills in SKILLS.items():
        for skill in skills:
            pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
            if re.search(pattern, clean):
                found.append((category, skill))
    return found


def analyze(resume_text, job_text):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=7000)
    matrix = vectorizer.fit_transform([resume_text, job_text])
    score = float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100)

    resume_skills = find_skills(resume_text)
    job_skills = find_skills(job_text)
    resume_set = {skill for _, skill in resume_skills}
    job_set = {skill for _, skill in job_skills}

    matched = sorted(resume_set & job_set)
    missing = sorted(job_set - resume_set)
    resume_terms = Counter(normalize(resume_text).split())
    job_terms = Counter(normalize(job_text).split())
    return score, matched, missing, resume_skills, job_skills, resume_terms, job_terms


def main():
    st.title("📄 AI Resume Analyzer")
    st.caption("Compare a resume with a job description and discover skill gaps.")
    st.info("This tool uses local text processing. Your resume is not sent to an external AI service.")

    with st.sidebar:
        st.header("How it works")
        st.markdown(
            "1. Upload your resume.\n"
            "2. Paste the job description.\n"
            "3. Run the analysis.\n"
            "4. Review matching skills and gaps."
        )
        st.divider()
        st.caption("Supported formats: PDF, DOCX, TXT")

    left, right = st.columns([1, 1])
    with left:
        resume_file = st.file_uploader(
            "Upload your resume",
            type=["pdf", "docx", "txt"],
            help="Use a text-based PDF. Scanned image PDFs may not contain extractable text.",
        )
    with right:
        job_text = st.text_area(
            "Paste the job description",
            height=220,
            placeholder="Paste the complete job description here...",
        )

    if st.button("Analyze Resume", type="primary", use_container_width=True):
        if resume_file is None:
            st.error("Please upload a resume first.")
            return
        if not job_text.strip():
            st.error("Please paste a job description first.")
            return

        try:
            resume_text = extract_text(resume_file)
            if len(normalize(resume_text)) < 30:
                st.error("Not enough readable text was found. Try a text-based PDF, DOCX, or TXT file.")
                return

            score, matched, missing, resume_skills, job_skills, _, _ = analyze(
                normalize(resume_text), normalize(job_text)
            )
            st.divider()
            st.subheader("Analysis results")
            c1, c2, c3 = st.columns(3)
            c1.metric("Text similarity", f"{score:.1f}%")
            c2.metric("Matching skills", len(matched))
            c3.metric("Skills to develop", len(missing))
            st.progress(int(round(score)))

            st.caption(
                "Similarity measures overlap in wording and context. It is not a hiring probability "
                "or a judgement of your overall ability."
            )

            a, b = st.columns(2)
            with a:
                st.markdown("#### ✅ Skills found in both")
                if matched:
                    st.write(", ".join(matched))
                else:
                    st.write("No exact skill matches found from the built-in skill list.")
            with b:
                st.markdown("#### 🎯 Skills mentioned in the job but not detected")
                if missing:
                    st.write(", ".join(missing))
                else:
                    st.write("No missing skills detected from the built-in skill list.")

            st.markdown("#### Skill breakdown")
            if job_skills:
                rows = []
                for category in SKILLS:
                    required = [skill for cat, skill in job_skills if cat == category]
                    if required:
                        present = [skill for skill in required if skill in set(matched)]
                        rows.append({
                            "Category": category,
                            "Job skills": ", ".join(required),
                            "Found in resume": ", ".join(present) if present else "None detected",
                        })
                st.dataframe(rows, use_container_width=True, hide_index=True)
            else:
                st.warning("No skills from the built-in dictionary were detected in the job description.")

            report = (
                "AI RESUME ANALYZER REPORT\n"
                f"Text similarity: {score:.1f}%\n"
                f"Matching skills: {', '.join(matched) if matched else 'None detected'}\n"
                f"Skills to develop: {', '.join(missing) if missing else 'None detected'}\n\n"
                "Note: This is a text-based estimate, not a hiring decision."
            )
            st.download_button(
                "Download analysis report",
                data=report,
                file_name="resume_analysis_report.txt",
                mime="text/plain",
                use_container_width=True,
            )
        except Exception as exc:
            st.error(f"Could not analyze this file: {exc}")


if __name__ == "__main__":
    main()
