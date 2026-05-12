# PHASE-SUMMARY.md

## Phase
00 — Project Setup and Architecture

## Status
Implemented.

## Completed
- Added root project docs and environment examples.
- Added Docker Compose with Postgres and backend services.
- Added FastAPI backend scaffold.
- Added settings, DB session, SQLAlchemy base, and initial models.
- Added Alembic setup and initial migration.
- Added `/health` endpoint.
- Added backend tests for settings and health.
- Added backend Dockerfile.
- Added Next.js frontend scaffold.
- Added Tailwind and shadcn/ui-ready configuration.
- Upgraded the frontend scaffold to Next.js `16.2.6` after npm reported a security warning for the older Next.js version.
- Added static placeholder pages for home, create note, and note editor route.
- Verified backend tests through both `.venv` fallback and host `uv`.
- Verified Docker-network migration, live health check, frontend lint, and frontend build.

## Deferred
- Note APIs are Phase 01.
- Block APIs are Phase 02.
- Editor keyboard behavior is Phase 03.
- Auto-save and version conflict behavior are Phase 04.
- Redis/Upstash caching is Phase 06.

## Environment notes
- Host `uv` is installed and `uv sync --extra dev` plus `uv run pytest` pass.
- Local migrations should use `docker compose run --rm backend alembic upgrade head`.
- Host `uv run alembic upgrade head` currently reaches a `localhost:5432` Postgres where role `threadnote` does not exist, so it is not the default local migration command.
