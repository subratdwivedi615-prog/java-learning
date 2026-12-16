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


---

# WinGo Live Predictor (index.html)

A standalone, single-file browser dashboard for viewing recent WinGo results and calculating a simple pattern-based estimate. The entire interface, styling, and JavaScript are contained in `index.html`; it uses no third-party library or CDN.

## How to use

1. Open the repository's `index.html` file (or enable GitHub Pages to publish it as a website).
2. Select a game: WinGo 30S, 1M, 3M, or 5M.
3. Press **Connect** to fetch the latest 50 results.
4. Leave **Auto-refresh · 20 sec** checked to refresh the history automatically every 20 seconds. Uncheck it to stop automatic refresh.
5. Review the latest results, pattern reasoning, and heuristic estimate. At least 10 valid results are required before an estimate is shown.

The selected game is remembered in the browser using localStorage.

## Data source

The page requests the history endpoint for the selected game from:

`https://draw-ar-lottery01.com/WinGo/{GAME}/GetHistoryIssuePage.json`

The request includes a timestamp and asks for 50 records. The browser must be able to reach the endpoint and the remote server must permit cross-origin requests (CORS). If the request fails, the page displays an error instead of inventing results.

## How the estimate is calculated

- Big = 5–9; Small = 0–4.
- Green = 1, 3, 7, 9; Red = 2, 4, 6, 8; Violet = 0, 5.
- The page counts historical next outcomes after the latest digit, checks the current Big/Small run, measures the overall size ratio, and counts colour transitions after the latest colour.
- The most frequent following digit on the selected side is displayed. If there is no matching digit history, a fallback digit is shown.
- Confidence labels are based only on separation between the heuristic scores.

## Important limitations

This is an educational pattern-analysis display, **not a reliable predictor of random lottery outcomes**. Historical patterns do not make a future result more likely. The displayed confidence is not a calibrated probability or a guarantee. Do not use it as a basis for betting or risking money.
