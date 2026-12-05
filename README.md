# IDEAINTEL — Research. Validate. Improve. Innovate.

IDEAINTEL is an AI-powered Idea Research, Validation, Feasibility, and Innovation Intelligence Platform. Users can enter any idea in natural language and receive a structured, 14-section report covering existing implementations, success/failure cases, competitors, improvement opportunities, future scope, programmatic capital estimation, technology stack, market feasibility, risks, roadmap, final recommendation, and sources.

## Project Structure

```
idea intel/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI app, CORS, rate limiting, /health
│   │   ├── config.py               # Environment variable configuration
│   │   ├── database.py             # SQLite + SQLAlchemy with graceful fallback
│   │   ├── models.py               # AnalysisRecord, SourceRecord, IdeaVersionRecord
│   │   ├── schemas.py              # Pydantic v2 schemas for all 14 modules
│   │   ├── prompts/templates.py    # Modular prompt templates + injection guardrails
│   │   ├── routers/analysis.py     # /analyze, /analyze/start, /estimate-cost, /evolve, /history
│   │   └── services/
│   │       ├── analyzer.py         # 7-stage analysis & Idea Evolution orchestrator
│   │       ├── capital_engine.py   # Programmatic Python capital estimation engine
│   │       ├── gemini_service.py   # Google Gemini API structured JSON client
│   │       ├── tavily_service.py   # Tavily Search API client + sanitization
│   │       └── demo_data.py        # Clearly-labelled Demo Mode sample reports
│   ├── tests/test_api.py           # Automated tests for 3 core cases & endpoints
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── api/client.js
│   │   ├── components/             # Navbar, Footer, LoadingStages, IdeaEvolutionModal, sections/
│   │   └── pages/                  # LandingPage, SubmitIdeaPage, DashboardPage, ExplorePage, AboutPage
│   └── package.json
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Environment Variables

Copy `.env.example` to `.env` in the project root and add your keys:

```bash
cp .env.example .env
```

- `GEMINI_API_KEY`: Google Gemini API key from Google AI Studio.
- `TAVILY_API_KEY`: Tavily Search API key for live web research.

> **Demo Mode:** If `GEMINI_API_KEY` or `TAVILY_API_KEY` is not set, IDEAINTEL automatically runs in a clearly-labelled **Demo Mode** using sample data so you can explore the full workflow without exposing or requiring keys.

### 2. Backend (FastAPI)

```bash
cd backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Verify backend health at `http://localhost:8000/health`.

### 3. Frontend (React + Vite + Tailwind CSS)

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

## Running Tests

From the project root:

```bash
# Windows PowerShell:
$env:PYTHONPATH="backend"; backend\.venv\Scripts\python.exe -m pytest backend\tests\test_api.py -v
```

## Deployment

- **Backend (Render / Railway / Fly.io):**
  - Root directory: `backend`
  - Build command: `pip install -r requirements.txt`
  - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
  - Set `GEMINI_API_KEY`, `TAVILY_API_KEY`, and `CORS_ORIGINS` (your Vercel frontend URL) in environment variables.
- **Frontend (Vercel):**
  - Root directory: `frontend`
  - Build command: `npm run build`
  - Output directory: `dist`
  - Set `VITE_API_BASE_URL` to your deployed backend URL.
