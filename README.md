# AI Resume Analyzer

A privacy-conscious resume and job-description comparison app built with Python and Streamlit.

## Features
- Upload PDF, DOCX, or TXT resumes.
- Compare resume text with a job description using TF-IDF and cosine similarity.
- Detect skills using an editable built-in skill dictionary.
- Show matching skills and possible skill gaps by category.
- Download a plain-text analysis report.
- Process files locally; no external AI API is used.

## Tech stack
Python · Streamlit · scikit-learn · pypdf · python-docx

## Run locally

1. Install Python 3.10 or newer.
2. Clone this repository:
   ```bash
   git clone https://github.com/subratdwivedi615-prog/java-learning.git
   cd java-learning
   ```
3. Create and activate a virtual environment:
   **Windows**
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```
   **macOS / Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run:
   ```bash
   streamlit run app.py
   ```
6. Open the local URL printed in the terminal (usually http://localhost:8501).

## How it works
1. Extract text from the uploaded resume.
2. Normalize the resume and job-description text.
3. Use TF-IDF to create numerical text vectors.
4. Calculate cosine similarity as a rough text-overlap indicator.
5. Match skills from the editable dictionary and identify skills mentioned in the job description but not detected in the resume.

## Important limitations
- Similarity is not a hiring probability or a measure of a candidate's worth.
- Skill detection depends on the dictionary in `app.py`; it may miss synonyms and skills not listed.
- Scanned/image-only PDFs may not contain extractable text.
- Only list skills on your resume that you genuinely have.

## Project structure
```text
java-learning/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Future improvements
- Expand the skill dictionary and add synonym support.
- Add automated tests and anonymized sample documents.
- Add configurable job-role templates and accessibility improvements.

## Author
Subrat Dwivedi
