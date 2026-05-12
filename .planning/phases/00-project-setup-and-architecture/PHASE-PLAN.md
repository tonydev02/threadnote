# PHASE-PLAN.md

## Phase
00 — Project Setup and Architecture

## Goal
Establish the backend, frontend, database, migrations, local environment, and baseline app shell.

## In scope
- FastAPI backend scaffold using `uv` and `pyproject.toml`.
- SQLAlchemy 2.x database layer.
- Alembic configuration and initial migration.
- Initial `Note` and `Block` models.
- `GET /health`.
- pytest baseline tests.
- Next.js App Router frontend scaffold with TypeScript and Tailwind.
- shadcn/ui-ready config and `components/ui/` structure.
- Static placeholder pages for `/`, `/notes/new`, and `/notes/[id]`.
- Dockerfile for backend.
- Docker Compose with local Postgres and backend service.
- Root `.env.example` and `README.md`.

## Out of scope
- Note CRUD endpoints.
- Block CRUD endpoints.
- Bullet editor behavior.
- Auto-save.
- Redis or Upstash.
- Authentication.
- Production deployment.

## Deliverables
- Backend app runs locally and responds on `/health`.
- Frontend app renders the planned placeholder routes.
- Local Postgres is available through Docker Compose.
- Alembic can create the initial schema.
- Phase 00 documentation is updated.

## Acceptance criteria
- `GET /health` returns `200` with `{ "status": "ok" }`.
- `pytest` passes for backend baseline tests.
- `docker compose run --rm backend alembic upgrade head` succeeds against local Docker Postgres.
- `pnpm build` succeeds for the frontend.
- README contains setup, run, migration, and test commands.
