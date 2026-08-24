# ResumeAI — Smart ATS Analyzer & Resume Builder

> AI-powered resume analyzer with ATS scoring, skill extraction, job matching, resume editor, and PDF/DOCX export.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?style=flat-square&logo=flask)
![ReportLab](https://img.shields.io/badge/ReportLab-4.x-red?style=flat-square)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.5-orange?style=flat-square&logo=scikit-learn)

---

## ✨ Features

| Feature | Details |
|---------|---------|
| 🎯 **ATS Scoring** | 6-factor analysis: structure, keywords, contact info, achievements, length, JD alignment |
| 🧠 **Skill Extraction** | Detects 60+ skills across 7 categories (Languages, Cloud, AI/ML, Web, DevOps & more) |
| 🔗 **Job Matching** | TF-IDF cosine similarity to measure resume–JD alignment |
| ✏️ **Resume Editor** | Built-in live-preview editor with 4 professional templates |
| 📄 **PDF Export** | 4 templates: Modern, Executive, Creative, Minimal |
| 📝 **DOCX Export** | Clean Word document output |
| 📂 **Multi-format Input** | Accepts PDF, DOCX, TXT, and Markdown resumes |

---

## 🚀 Quick Start

### Prerequisites
- [Python 3.11+](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/) (fast Python package manager)

```bash
# Install uv if you don't have it
pip install uv
```

### Run Locally

```powershell
# 1. Navigate to the project folder
cd "c:\Users\cheru\OneDrive - Sree Vidyanikethan Educational Trust\Desktop\ANTI GRAVITY\resume-analyzer"

# 2. Install dependencies
uv sync

# 3. Start the application (Frontend + Backend)
uv run app.py
```

Open **http://127.0.0.1:5000** in your browser.

> **Windows shortcut:** Run `.\start.ps1`

---

## 🧪 Running Tests

```bash
# Start the server first, then in another terminal:
uv run test_analyzer.py
```

Tests cover:
- `POST /analyze` — ATS scoring, skill extraction, job matching
- `POST /download` — PDF generation (all 4 templates) + DOCX export

---

## 📁 Project Structure

```
resume-analyzer/
├── app.py              # Flask backend — all routes + analysis logic
├── main.py             # Entrypoint wrapper
├── static/
│   ├── index.html      # Single-page frontend (4 tabs)
│   ├── style.css       # Premium dark UI styles
│   └── app.js          # Full frontend logic
├── test_analyzer.py    # E2E API tests
├── check_fonts.py      # ReportLab font diagnostic
├── start.ps1           # Windows quick-start script
├── requirements.txt    # Core dependencies
├── pyproject.toml      # uv project config
└── uv.lock             # Locked dependency versions
```

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask, Flask-CORS
- **NLP/ML:** scikit-learn (TF-IDF, cosine similarity)
- **PDF Parsing:** pdfminer.six, python-docx
- **PDF Generation:** ReportLab 4.x
- **DOCX Generation:** python-docx
- **Frontend:** Vanilla HTML + CSS + JavaScript (no frameworks)

---

## 📸 Screenshots

### Analyze Tab
Upload a resume (PDF/DOCX/TXT/MD), get instant ATS score, skill breakdown, and AI tips.

### Templates Tab
4 professional resume templates — Modern, Executive, Creative, Minimal.

### Editor Tab
Live-preview resume editor with real-time rendering and one-click PDF/DOCX download.

---

## 👤 Author

**Sanjay Cheruku**  
📧 [cherukusanjay07@gmail.com](mailto:cherukusanjay07@gmail.com)  
🔗 [linkedin.com/in/sanjay-cheruku-7032832a7](https://linkedin.com/in/sanjay-cheruku-7032832a7)  
🐙 [github.com/sanjaycheruku](https://github.com/sanjaycheruku)

---

## 📄 License

MIT License — feel free to use, modify, and distribute.
