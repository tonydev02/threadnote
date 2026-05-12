# PHASE-RESEARCH.md

## Phase
00 — Project Setup and Architecture

## Decisions
- Backend tooling: `uv`, with documented `venv`/`pip` fallback because `uv` may not already be installed locally.
- Frontend package manager: `pnpm`.
- Local database default: Docker Postgres.
- Hosted database path: Neon via `DATABASE_URL` override.
- Backend framework: FastAPI with route modules under `app/api/routes`.
- Database ORM: SQLAlchemy 2.x declarative models.
- Migration tool: Alembic.
- Frontend framework: Next.js App Router with TypeScript and Tailwind.
- UI setup: shadcn/ui-ready structure with `components.json`, Tailwind CSS variables, and `components/ui`.

## Model notes
- `notes.id` and `blocks.id` use UUID primary keys.
- `notes.visibility` uses `public` and `private`.
- `notes.version` is included now to leave room for optimistic concurrency in Phase 04.
- `blocks.parent_id` is a nullable self-reference.
- `blocks.order_index` and `blocks.depth` are non-negative.
- Block CRUD and ordering behavior are deferred to Phase 02.

## Constraints
- No authentication in MVP.
- Redis remains deferred until Phase 06.
- The backend remains the source of truth.
- Private notes are direct-link accessible, but private access UX is refined later.

## Local development command convention
- Use `uv sync --extra dev` and `uv run pytest` for backend dependency/test workflows.
- Use `docker compose run --rm backend alembic upgrade head` for local migrations.
- Avoid using host `uv run alembic upgrade head` as the default local migration command because host `localhost:5432` may point to a different Postgres instance than Docker Compose.
- The verified database path is the backend container connecting to the Compose `postgres` service.
