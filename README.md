# {YourName}-assignment-solution: TOTEM Context Engine (FastAPI)

**What this repo contains (submission-ready):**
- FastAPI backend implementing a Context Engine that ingests three context sources, ranks and compacts contexts, logs failures, and persists actions to PostgreSQL.
- Optional AI-assisted ranking & compaction using OpenAI (if OPENAI_API_KEY provided). Falls back to heuristics otherwise.
- Simple static UI (HTML/JS) to query the engine.
- Prometheus instrumentation and simple monitoring metrics.
- Tests (pytest), seed script, and Dockerfile/docker-compose template.
- README (this), 2–3 page technical report (`report.md`) and a demo script.

## Quickstart (local with SQLite for demo)
1. Create virtual environment and install:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\\Scripts\\activate
   pip install -r backend/requirements.txt
   ```
2. Copy env file and edit if needed:
   ```bash
   cp .env.example .env
   # edit .env to set DATABASE_URL and OPENAI_API_KEY (optional)
   ```
3. Create DB tables:
   ```bash
   python -c "from backend.database import Base, engine; Base.metadata.create_all(bind=engine)"
   ```
4. Seed demo data:
   ```bash
   python -m backend.seed_demo
   ```
5. Run server:
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```
6. Open UI:
   - Open `ui/index.html` in your browser (or run a static server at port 5500)
   - Enter a query and press **Get Context**

7. API docs: http://127.0.0.1:8000/docs
   Metrics: http://127.0.0.1:8000/metrics

## Notes
- For an AI-enhanced experience, provide OPENAI_API_KEY in `.env`. The app will then use OpenAI Embeddings for document similarity and ChatCompletion for compaction.
- For production, use PostgreSQL and set `DATABASE_URL` accordingly.
