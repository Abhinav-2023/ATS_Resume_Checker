# ATS Resume Checker

<div align="center">

A browser-based web application that simulates how Applicant Tracking Systems evaluate resumes.  
Upload your resume, paste a job description, and instantly get an ATS score, keyword match analysis, and formatting feedback.

**Developed for Fundamentals of Software Engineering**  
Department of Electronics and Communication Engineering  
Faculty of Technology, University of Delhi

**Abhinav Singh &nbsp;·&nbsp; Ankit Kumar**

---

[![Python](https://img.shields.io/badge/Python-3.10-blue?style=flat&logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B?style=flat&logo=streamlit)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat)](LICENSE)

</div>

---

## What It Does

Most companies use Applicant Tracking Systems to automatically screen resumes before a human ever reads them. This tool shows you how your resume scores against a specific job description — and exactly why.

**Three-page web app:**

| Page | What it does |
|---|---|
| 🏠 Home | Overview of the tool and its features |
| 🔍 Resume Analyzer | Upload resume + paste JD → get ATS score, skill match, format feedback |
| ℹ️ About | Project and team information |

---

## How the Analyzer Works

1. Paste any job description as free text
2. Upload your resume (PDF or DOCX)
3. Click **Analyse My Resume**

The system returns:

- **ATS Score** — weighted composite out of 100
- **Keyword Match** — which skills from the JD are present and which are missing
- **Format Score** — checks section headers, bullet points, contact info, length
- **Section Score** — checks for presence of key resume sections

### Scoring Formula

| Component | Weight |
|---|---|
| Keyword / JD match | 55% |
| Work experience structure | 13% |
| Format quality | 12% |
| Education structure | 8% |
| Contact info completeness | 7% |
| Summary quality | 5% |

Resumes with keyword match below 25% are capped at 45 regardless of formatting, reflecting how real ATS systems deprioritise misaligned candidates.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend / UI | Streamlit, HTML, CSS |
| Backend | Python 3.10 |
| PDF parsing | PyPDF2 |
| DOCX parsing | python-docx |
| Keyword extraction | Custom NLP (regex + vocabulary matching) |
| Image handling | Pillow |

---

## Project Structure

```
fse_project/
│
├── app.py                        # Entry point — run this
├── ui_components.py              # Page layout helpers (hero, cards, headers)
│
├── utils/
│   ├── __init__.py               # Package init
│   └── resume_analyzer.py        # All core logic — parsing, scoring, extraction
│
├── style/
│   └── style.css                 # Dark theme stylesheet
│
├── models/                       # Data classes (SDD compliance)
│   ├── resume.py
│   ├── job_description.py
│   └── ats_report.py
│
├── evaluator/                    # Scoring classes (SDD compliance)
│   ├── score_calculator.py
│   └── skill_gap_analyzer.py
│
├── requirements.txt
└── README.md
```

---

## Setup and Installation

### Prerequisites

- Python 3.10 or higher
- pip

### Steps

**1. Clone the repository**

```bash
git clone https://github.com/Abhinav-2023/fse_project.git
cd fse_project
```

**2. Create a virtual environment (recommended)**

```bash
python -m venv venv
```

Activate it:

- Windows: `venv\Scripts\activate`
- macOS / Linux: `source venv/bin/activate`

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
streamlit run app.py
```

The app opens automatically in your browser at `http://localhost:8501`.

---

## Requirements

```
streamlit
pypdf2
python-docx
pillow
requests
```

---

## Privacy

Resumes are processed entirely in memory during the session. No data is written to disk, stored in a database, or sent to any external server. When you close the browser tab, nothing is retained.

---

## Software Engineering Context

This project was developed as part of the Fundamentals of Software Engineering course. It demonstrates:

- **Layered architecture** — UI layer, processing layer, evaluation layer, output layer
- **Separation of concerns** — logic in `resume_analyzer.py`, presentation in `app.py` and `ui_components.py`
- **Iterative development model** — requirements defined in SRS, architecture in SDD, refined through successive iterations
- **Privacy by design** — no persistent storage, satisfying the security NFR in the SRS

---
