# Lost | مفقود — Missing-/Found-Person Matching Platform

**Lost | مفقود** is a backend API for a humanitarian web platform that helps match missing and found persons via face-similarity AI plus community reports.  
It supports reporting missing or found individuals (with photos + metadata), stores data safely, and returns possible matches — enabling families/volunteers/NGOs to reconnect loved ones.

---

## Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/lost-mafqood-backend.git
cd lost-mafqood-backend

# Create virtualenv (Linux / macOS example)
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy env example and configure
cp .env.example .env
# Then edit .env: add DATABASE_URL, SUPABASE_STORAGE_* (or storage config), etc.

# Run development server
uvicorn src.main:app --reload
```

After setup, visit `http://localhost:8000/docs` to see interactive API docs (Swagger / Redoc).

---

## What It Does / Features

- Receive **missing person** or **found person** reports (with form data + photo uploads)  
- Store persons metadata (gender, age range, city, contact info, description)  
- Store uploaded photos and compute **face embeddings** (vector-512)  
- Persist embeddings using `pgvector` and allow efficient similarity search via Postgres  
- On new report → compute similarity against existing opposite-type reports → return top candidate matches  
- Provide API endpoints for listing persons, retrieving details (incl. photos and matches), uploading photos  
- Lightweight, CPU-only; no GPU required  
- Minimal setup — uses Postgres (via Supabase or any host) + standard object storage  

---

## Tech Stack & Dependencies

- Backend: [FastAPI](https://fastapi.tiangolo.com) + Uvicorn (ASGI)  
- Database: PostgreSQL with [pgvector](https://supabase.com/docs/guides/ai/vector-columns) extension  
- ORM / Data Layer: SQLAlchemy (async, version 2.x) + asyncpg driver  
- Image handling and embedding: Pillow (image processing) + external face-embedding library (e.g. InsightFace)  
- Configuration via environment variables (`.env`) using `python-dotenv`  
- Multipart / file upload support: `python-multipart`  

Full dependencies in `requirements.txt`.

---

## Project Structure (simplified)

```
.
├── src/
│   ├── main.py              # FastAPI app entry
│   ├── core/                # Config, DB setup
│   ├── models/              # ORM models (Person, Image, Embedding, etc.)
│   ├── schemas/             # Pydantic request / response models
│   ├── crud/                # CRUD & DB logic
│   ├── api/                 # Route definitions
│   ├── ml/                  # Face-embedding logic
│   └── utils/               # Utility/helper modules
├── .env.example             # Example env config
├── requirements.txt
└── README.md
```

---

## Environment Variables

You should provide a `.env` file with at least:

```
DATABASE_URL=postgresql://user:password@host:port/dbname
STORAGE_URL=<optional, if using external storage>
STORAGE_KEY=...
REDIS_URL=redis://localhost:6379/0
RQ_QUEUE_NAME=matches
RQ_JOB_TIMEOUT=300
REPORT_RATE_LIMIT_PER_MINUTE=2
REPORT_RATE_LIMIT_PER_HOUR=10
REPORT_CONCURRENCY_LIMIT=2
```

You may add more depending on storage setup or secret management.

---

## Queue Worker (Matches)

Matching runs in a background queue to keep report submissions fast.

```bash
# Start Redis (if not already running)
redis-server

# Start the worker
python -m src.worker
```

---

## Database Schema (Summary)

- `persons` — stores missing/found person metadata  
- `images` — stores references to uploaded photos  
- `embeddings` — stores face embeddings (vector) per photo  
- `candidate_matches` — stores similarity-based candidate match pairs (missing ↔ found)  

See `/sql/schema.sql` for full schema creation script (with pgvector).  

---

## What This Repo **Does Not** Handle (Yet)

- No user authentication / roles / permissions — all endpoints are open (for MVP).  
- No “match confirmation” workflow — matches are suggestions only; human verification expected offline.  
- Basic in-memory rate limiting only; consider a distributed limiter for scale.  
- No UI layer — this is backend only.

---

## Contributing & Feedback

If you find bugs or want to propose features: open an issue or submit a pull request.  
Please follow any coding style used in project, and include tests for new functionality when possible.  

---

## Authors / Maintainers

- Mustafa Abdo
