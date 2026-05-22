# Chemical Reaction Prediction Backend — Documentation

This `backend` folder contains a ready-to-run boilerplate for a chemical reaction prediction service. It is designed for local development with dummy integrations for LLMs and vector DBs, and structured to be extended to production integrations.

This README explains the repository layout, the purpose of each file/folder, high-level workflows (prediction flow and agent graph), environment configuration, and quick run instructions.

## Quickstart

1. Copy `.env.example` to `.env` and edit values as needed.
2. Create virtual environment and install dependencies (see root `req.txt`):

```cmd
cd c:\Users\DELL\Documents\GitHub\Drug_Agent_OLAMA
setup_venv.bat
```

3. Initialize the database (Postgres must be running):

```cmd
python backend\scripts\init_db.py
```

4. Start the FastAPI app (development):

```cmd
uvicorn app.main:app --reload --app-dir backend
```

5. Start the Streamlit UI (optional):

```cmd
run_streamlit.bat
```

## Project Structure (overview)

backend/

- app/ — main application package (FastAPI, agents, models, tools)
  - main.py — FastAPI application entry and router mounting
  - config.py — Environment-backed settings (Pydantic `Settings`)
  - models/ — Pydantic schemas and SQLAlchemy ORM models
    - schemas.py — Request/response Pydantic models
    - database.py — SQLAlchemy ORM models (User, ReactionHistory)
  - core/ — Core utilities
    - auth.py — JWT helpers (create/decode tokens)
    - constants.py — Enums and constants (e.g., prediction status)
  - database/ — DB connections and CRUD helpers
    - connection.py — SQLAlchemy engine/session + Redis helper
    - crud.py — Basic database CRUD operations
  - agents/ — Supervisor agent and node implementations
    - supervisor_agent.py — Orchestrator that runs nodes and builds responses
    - nodes/ — Individual nodes (input parser, validator, predictor...)
    - tools/ — Low-level wrappers (RDKit utils, Ollama, ChromaDB, LLM wrappers)
  - api/ — FastAPI routes and dependency helpers
    - routes.py — API endpoints (auth, predict, chat, history, feedback)
    - dependencies.py — FastAPI dependency for auth extraction
  - utils/ — Logging and small utilities
    - logger.py — Logging setup
    - validators.py — High-level validation wrappers
  - exceptions/ — Custom HTTP exceptions

- frontend/ — Streamlit UI to interact with the API (demo)
  - streamlit_app.py — Streamlit app to call `/predict`, `/history`, `/upload-model`

- scripts/ — Utility scripts
  - init_db.py — Create DB tables using SQLAlchemy metadata
  - seed_chromadb.py — Dummy seeding script for vector DB examples

- Dockerfile — Container image for the FastAPI app
- docker-compose.yml — Local compose with Postgres, Redis, ChromaDB, Ollama (dummy)
- requirements.txt — Backend-specific Python dependencies
- req.txt — Root consolidated requirements (used by setup_venv.bat)
- setup_venv.bat — Creates `.venv` and installs requirements on Windows
- run_streamlit.bat — Activates `.venv` and runs Streamlit

## File / Folder Functional Summary (detailed)

- `app/main.py` — Creates the FastAPI `app`, configures logging and mounts the API router. Also exposes a simple `/health` endpoint.

- `app/config.py` — Centralized configuration using Pydantic `BaseSettings`. Read values from `.env` and provides a `settings` singleton used across the codebase.

- `app/models/schemas.py` — All Pydantic request/response models for the API (`ReactionPredictionRequest`, `ReactionPredictionResponse`, `Token`, `LoginRequest`, etc.). These models document the API contract and are used by FastAPI for validation and docs generation.

- `app/models/database.py` — SQLAlchemy ORM models: `User` and `ReactionHistory`. `ReactionHistory` stores predictions, conditions, yields, confidence, mechanism text, and status.

- `app/core/auth.py` — JWT helpers to `create_access_token()` and `decode_access_token()` using `SECRET_KEY` and `ALGORITHM` from `config.py`.

- `app/core/constants.py` — Small enums (e.g., `PredictionStatus`) to standardize status strings.

- `app/database/connection.py` — Constructs the SQLAlchemy `engine` and `SessionLocal`, and provides a small `get_redis_client()` helper (best-effort connection). Use `get_db()` generator for dependency injection or direct session use.

- `app/database/crud.py` — Simple helpers to save reactions and fetch history. These are intentionally minimal and meant to be extended.

- `app/agents/supervisor_agent.py` — Implements the high-level prediction workflow (a LangGraph-like orchestrator). It calls nodes in sequence:
  1.  parse input SMILES
  2.  validate SMILES
  3.  check/normalize conditions
  4.  optional RAG retrieval
  5.  predictor (Ollama wrapper)
  6.  credibility checks + cross-referencing
  7.  safety checks
  8.  explainer (LLM)
  9.  storage (Postgres + Redis cache)
      The function `run_prediction(db, request)` returns a serializable dict representing the `ReactionPredictionResponse`.

- `app/agents/nodes/*` — Each file contains a single responsibility node (input parsing, RDKit validation, condition checking, RAG retrieval, predictor, credibility, safety, explainer, storage). These are implemented as small, testable functions and rely on the `tools` wrappers to isolate external dependencies.

- `app/agents/tools/rdkit_tools.py` — RDKit helpers (`normalize_smiles`, `validate_smiles`, `check_toxicity`) with safe fallbacks if RDKit is not installed. Replace or extend these with production RDKit logic as needed.

- `app/agents/tools/ollama_tools.py` — Placeholder wrapper for Ollama. Returns deterministic dummy prediction to keep the stack runnable locally. Replace with real HTTP client logic to call Ollama.

- `app/agents/tools/chromadb_tools.py` — Dummy ChromaDB wrappers (`query_chromadb`, `find_by_smiles`) returning fake similar reactions for RAG.

- `app/agents/tools/llm_tools.py` — Dummy LLM wrappers (`call_gemini`, `call_openai`) returning example explanation text.

- `app/api/routes.py` — API endpoints:
  - `POST /api/v1/auth/login` — returns JWT for demo users (dummy login)
  - `POST /api/v1/predict` — main prediction endpoint (requires bearer token in demo)
  - `POST /api/v1/chat` — simple echo chat endpoint
  - `GET /api/v1/history` — returns the calling user's reaction history
  - `POST /api/v1/feedback` — accept reaction feedback (dummy)
  - `POST /api/v1/upload-model` — admin model upload (dummy)

- `app/api/dependencies.py` — Provides `get_current_user()` FastAPI dependency by decoding the JWT bearer token.

- `app/utils/logger.py` — Simple logging configuration using `LOG_LEVEL` from settings.

- `app/utils/validators.py` — Thin wrappers around `rdkit_tools` for higher-level validation/normalization.

- `app/exceptions/custom_exceptions.py` — Custom HTTP exceptions for domain-specific errors (e.g., SMILES parsing errors).

- `frontend/streamlit_app.py` — A small Streamlit UI that shows a login form, a prediction form, history retrieval, and an upload-model utility. It uses `httpx` to communicate with the FastAPI server and demonstrates the end-to-end flow with the dummy backends.

- `scripts/init_db.py` — Uses SQLAlchemy `Base.metadata.create_all(bind=engine)` to create tables defined in `models/database.py`.

- `scripts/seed_chromadb.py` — Example seeding script (no real ChromaDB client; placeholder for later).

## Prediction Flow (high level)

1. Client posts `ReactionPredictionRequest` to `/api/v1/predict`.
2. The FastAPI route authenticates the request and forwards it to `supervisor_agent.run_prediction`.
3. The supervisor agent runs nodes in sequence (parsing, validation, RAG, predictor, checks, explainer, store).
4. The final serialized `ReactionPredictionResponse` is returned to the client and persisted to Postgres and cached in Redis.

Edge cases handled in the boilerplate:

- Invalid SMILES → fast-fail with a clear error
- Missing conditions → returns a partial status (human-in-the-loop is a planned extension)
- ChromaDB / Ollama unavailability → dummy wrappers return safe defaults; real clients should implement retries and circuit-breakers

## Environment variables

All configuration lives in `app/config.py` (Pydantic `Settings`) and can be set via a `.env` file. See `.env.example` for all keys (Postgres, Redis, ChromaDB, Ollama, LLM API keys, AWS S3, JWT settings).

## Tests

Basic unit tests are in the `tests/` folder. They are minimal and use the dummy wrappers so they can run without external services.

Run tests:

```cmd
pytest -q
```

## Extending to production

- Replace dummy wrappers in `app/agents/tools/*` with production-grade clients (Ollama HTTP client, Gemini/OpenAI APIs, ChromaDB SDK).
- Add robust error handling, retries, and observability (metrics/tracing).
- Secure endpoints properly (role-based access for model uploads), integrate with an identity provider if needed.
- Harden safety checks (chemical hazard models), RDKit post-processing, and privacy/PII handling for uploaded data.

## Where to start reading the code

- For API behavior and examples: [backend/app/api/routes.py](backend/app/api/routes.py#L1)
- For the orchestrator flow: [backend/app/agents/supervisor_agent.py](backend/app/agents/supervisor_agent.py#L1)
- For node implementations and tools: [backend/app/agents/nodes](backend/app/agents/nodes) and [backend/app/agents/tools](backend/app/agents/tools)
- For configuration: [backend/app/config.py](backend/app/config.py#L1)

## Contact / Notes

This README is intended as a developer-focused guide to help you understand the codebase quickly. If you want, I can also:

- Generate Markdown docs per module (one file per package).
- Add diagrams showing the agent graph and dataflow.
- Add a CONTRIBUTING.md with coding/testing guidelines.

---

Last updated: automatically generated
