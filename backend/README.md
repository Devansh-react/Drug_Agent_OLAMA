# Chemical Reaction Prediction Backend (Boilerplate)

This repository contains a production-ready boilerplate for a chemical reaction prediction backend using FastAPI, LangGraph-style agent orchestration, RDKit utilities, Ollama/Gemini/OpenAI placeholders, PostgreSQL, Redis, and ChromaDB.

Start the app locally (development):

1. Copy `.env.example` to `.env` and adjust values.
2. Install dependencies: `pip install -r requirements.txt`.
3. Initialize DB: `python scripts/init_db.py`.
4. Run: `uvicorn app.main:app --reload`
