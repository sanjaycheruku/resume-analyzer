# ResumeAI — Smart ATS Analyzer & Resume Builder

> AI-powered resume analyzer with ATS scoring, skill extraction, job matching, resume editor, and PDF/DOCX export.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-resume--analyzer--liard--ten.vercel.app-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://resume-analyzer-liard-ten.vercel.app/)

🌐 **Live URL:** [https://resume-analyzer-liard-ten.vercel.app/](https://resume-analyzer-liard-ten.vercel.app/)

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?style=flat-square&logo=flask)
![Vercel](https://img.shields.io/badge/Vercel-Deployable-black?style=flat-square&logo=vercel)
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
| ⚡ **Vercel Ready** | Cleanly separated `frontend/` and `backend/` for instant cloud deployment |

---

## 📁 Project Structure

```
resume-analyzer/
├── frontend/                   # Static Frontend (HTML5, CSS3, Vanilla JS)
│   ├── index.html              # Single-page UI (Analyze, Templates, Editor, About)
│   ├── style.css               # Premium dark glassmorphism design system
│   ├── app.js                  # Frontend logic & dynamic API connection
│   └── vercel.json             # Vercel configuration for standalone frontend
├── backend/                    # Python Flask Backend
│   ├── app.py                  # API endpoints (/analyze, /download, /health)
│   ├── requirements.txt        # Backend dependencies
│   ├── pyproject.toml          # uv configuration
│   ├── uv.lock                 # Locked dependencies
│   ├── test_analyzer.py        # Automated test suite
│   ├── check_fonts.py          # Font check utility
│   ├── mock_resume.txt         # Sample resume for testing
│   ├── get_output.py           # CLI test script
│   └── start.ps1               # Backend start script
├── api/                        # Vercel Python Serverless Entrypoint
│   └── index.py                # WSGI bridge exposing app to Vercel
├── vercel.json                 # Monorepo Vercel configuration
├── start.ps1                   # Quick-start script for Windows
├── requirements.txt            # Root dependencies for cloud builders
├── pyproject.toml              # Root uv configuration
└── uv.lock                     # Root lockfile
```

---

## 🚀 Quick Start (Local Development)

### Prerequisites
- [Python 3.11+](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/) (fast Python package manager)

```bash
# Install uv if needed
pip install uv
```

### 1. Run Everything Locally

```powershell
# 1. Navigate to the backend directory
cd "backend"

# 2. Install dependencies
uv sync

# 3. Start the application (Backend + Frontend)
uv run app.py
```

Open **http://127.0.0.1:5000** in your browser.

> **Windows shortcut:** From the root folder, run `.\start.ps1`

---

## 🧪 Running Tests

With the server running at `http://127.0.0.1:5000`, run in another terminal:

```powershell
cd backend
uv run test_analyzer.py
```

Tests cover:
- `POST /analyze` — ATS scoring, skill extraction, job matching
- `POST /download` — PDF generation (all 4 templates) + DOCX export

---

## ☁️ Deployment Guide (Vercel & Cloud)

### Option A: 1-Click Monorepo Deployment on Vercel
This repository is pre-configured with [`vercel.json`](./vercel.json) and [`api/index.py`](./api/index.py).

1. Push your repository to GitHub.
2. Go to [Vercel Dashboard](https://vercel.com/new) and **Import** your repository.
3. Keep default settings and click **Deploy**.
4. Vercel will automatically build the static frontend and Python serverless function!

---

### Option B: Separate Frontend (Vercel) + Backend (Render / Railway / Fly.io)

#### Step 1: Deploy Backend
Deploy the `backend/` folder on [Render](https://render.com), [Railway](https://railway.app), or [Fly.io]:
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app` (or `python app.py`)
- Note your live backend URL (e.g. `https://resume-backend.onrender.com`).

#### Step 2: Deploy Frontend on Vercel
1. In Vercel, import your repository.
2. Set **Root Directory** to `frontend`.
3. In `frontend/app.js` (or via Vercel rewrites in `frontend/vercel.json`), specify your backend URL:
   ```javascript
   window.API_BASE = "https://resume-backend.onrender.com";
   ```
4. Click **Deploy**.

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask, Flask-CORS, Gunicorn / WSGI
- **NLP / ML:** scikit-learn (TF-IDF, Cosine Similarity)
- **PDF Extraction:** pdfminer.six, python-docx
- **PDF Generation:** ReportLab 4.x
- **DOCX Generation:** python-docx
- **Frontend:** Vanilla HTML5 + CSS3 + JavaScript (zero frameworks, lightning-fast)
- **Hosting:** Vercel / Render / Railway

---

## 👤 Author

**Sanjay Cheruku**  
📧 [cherukusanjay07@gmail.com](mailto:cherukusanjay07@gmail.com)  
🔗 [linkedin.com/in/sanjay-cheruku-7032832a7](https://linkedin.com/in/sanjay-cheruku-7032832a7)  
🐙 [github.com/sanjaycheruku](https://github.com/sanjaycheruku)

---

## 📄 License

MIT License — feel free to use, modify, and distribute.
