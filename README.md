# Grocery Agent — Fullstack MVP

This repository contains a minimal fullstack MVP for a grocery optimization agent.

## Backend (FastAPI)
Path: /backend
Run:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## Frontend (React + Vite)
Path: /frontend
Run:
```bash
cd frontend
npm install
npm run dev
```

The frontend expects the backend at http://localhost:8000 by default. Adjust FRONTEND .env if needed.

## What it does
- Frontend: simple UI to submit comma-separated grocery items and ZIP code
- Backend: FastAPI endpoint /process_basket that matches items to a mock datasource and returns structured JSON

## Next steps
- Replace MockDataSource with real scraper or API adapter
- Improve fuzzy matching and add unit tests

