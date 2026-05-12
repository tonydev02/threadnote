# ThreadNote

ThreadNote is a production-style infinite outline note-taking app. Phase 00 establishes the backend, frontend, database, migrations, Docker wiring, and baseline health check.

## Stack
- Backend: FastAPI, SQLAlchemy 2.x, Alembic, Pydantic, pytest
- Frontend: Next.js App Router, TypeScript, Tailwind CSS, shadcn/ui-ready structure
- Database: PostgreSQL, local Docker first with Neon supported through `DATABASE_URL`

## Local Setup
Copy the example environment file:

```bash
cp .env.example .env
```

Start local Postgres and backend:

```bash
docker compose up --build
```

The backend health check is available at:

```text
http://localhost:8000/health
```

## Backend
The preferred backend workflow uses `uv`:

```bash
cd backend
uv sync --extra dev
uv run pytest
uv run uvicorn app.main:app --reload
```

Run migrations inside the Docker Compose network. This is the project default for local development:

```bash
docker compose run --rm backend alembic upgrade head
```

If you run `uv run alembic upgrade head` from the host and see `role "threadnote" does not exist`, your local `localhost:5432` is pointing at a different Postgres instance or data directory than the Docker Compose database. The Docker Compose command above is the verified Phase 00 migration path.

If `uv` is not installed yet, a standard virtual environment works too:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
uvicorn app.main:app --reload
```

Even when using the fallback virtual environment, keep running migrations through Docker Compose:

```bash
docker compose run --rm backend alembic upgrade head
```

## Frontend
Install dependencies and run the app:

```bash
cd frontend
pnpm install
pnpm dev
```

The frontend runs at:

```text
http://localhost:3000
```

Useful checks:

```bash
pnpm lint
pnpm build
```

## Phase 00 Scope
Implemented now:
- Backend app structure
- `GET /health`
- SQLAlchemy `Note` and `Block` models
- Alembic initial migration
- Dockerfile and Docker Compose wiring
- Frontend static routes for `/`, `/notes/new`, and `/notes/[id]`

Deferred:
- Note CRUD APIs
- Block CRUD APIs
- Editor behavior
- Auto-save
- Redis caching
- Authentication
