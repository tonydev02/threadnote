# PHASE-UAT.md

## Phase
00 — Project Setup and Architecture

## Acceptance checklist
- [x] Backend syntax check passes.
  Evidence: `python3 -m compileall backend/app backend/tests`
- [x] Backend tests pass through the fallback virtual environment.
  Evidence: `cd backend && .venv/bin/python -m pytest`
  Result: `3 passed`
- [x] Host `uv` workflow is verified.
  Evidence: `cd backend && uv sync --extra dev`
- [x] Host `uv` test command passes.
  Evidence: `cd backend && uv run pytest`
  Result: `3 passed`
- [x] Docker Postgres starts and becomes healthy.
  Evidence: `docker compose up -d postgres` and `docker compose ps postgres`
- [x] Alembic migration succeeds inside the Docker Compose network.
  Evidence: `docker compose run --rm --build backend alembic upgrade head`
- [x] Database tables exist after migration.
  Evidence: `docker compose exec -T postgres psql -U threadnote -d threadnote -c "\\dt"`
  Tables: `alembic_version`, `blocks`, `notes`
- [x] Backend service starts through Docker Compose.
  Evidence: `docker compose up -d backend`
- [x] Live health check returns the expected response.
  Evidence: `curl -sS http://localhost:8000/health`
  Result: `{"status":"ok"}`
- [x] Frontend dependencies install.
  Evidence: `cd frontend && pnpm install`
- [x] Frontend lint passes.
  Evidence: `cd frontend && pnpm lint`
- [x] Frontend production build passes.
  Evidence: `cd frontend && pnpm build`
  Routes built: `/`, `/notes/[id]`, `/notes/new`
- [x] Phase 00 docs are updated.
  Evidence: `README.md`, `.planning/STATE.md`, `PHASE-PLAN.md`, `PHASE-RESEARCH.md`, `PHASE-SUMMARY.md`, and this UAT file updated.

## Open decisions checklist
- [x] Backend dependency workflow chosen.
  Decision: use `uv`; fallback `.venv` instructions remain documented.
- [x] Local migration workflow chosen.
  Decision: use `docker compose run --rm backend alembic upgrade head`.
- [x] Host Alembic failure classified.
  Decision: `uv run alembic upgrade head` from the host currently reaches a `localhost:5432` Postgres where role `threadnote` does not exist. This is a local port/database mismatch, not a migration failure.
- [x] Frontend Next.js version adjusted.
  Decision: use Next.js `16.2.6` because pnpm reported a security warning for the initially planned older version.

## Notes
- Docker host access to `localhost:5432` also appeared to hit a local/sandbox networking boundary during assistant verification, so migration verification was performed inside the Docker Compose network where the backend service runs.
- Next/Turbopack build required elevated permissions because it binds an internal local port during build in this environment.
