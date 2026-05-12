# STATE.md

## Project
ThreadNote

## Current phase
00 — Project Setup and Architecture

## Current status
Phase 00 complete and verified.

## Objective
Build a production-style infinite outline note-taking application with a FastAPI/PostgreSQL backend, a Next.js editor-focused frontend, and a credible production deployment story.

## Roadmap choice
The final roadmap combines both planning approaches:
- Use the GPT phase arc because it is stronger for interview storytelling and includes deployment, caching, and production polish.
- Keep the stricter local planning convention with `STATE.md`, `PROJECT-STRUCTURE.md`, `roadmap.md`, and per-phase placeholders.
- Keep backend public/private visibility in Phase 01 so the core product rule is testable early.
- Keep Phase 05 for the user-facing access behavior and private-note messaging.

## Product focus
- Public and private notes backed by UUIDs.
- Public notes listed on the home page.
- Private notes hidden from public listing but accessible by direct note ID.
- Nested bullet blocks with keyboard-driven editing.
- Auto-save with visible save status.
- Production-readiness through deployment, logging, and optional caching.

## Current repository shape
- `backend/` contains the Phase 00 FastAPI scaffold, SQLAlchemy models, Alembic setup, Dockerfile, and baseline tests.
- `frontend/` contains the Phase 00 Next.js scaffold with placeholder routes.
- `docker-compose.yml` contains local Postgres and backend services.
- `.env.example` documents local defaults.
- `.planning/` tracks roadmap and phase evidence.

## Phase workflow
- Plan each phase before implementation.
- During planning, create a `PHASE-UAT.md` checklist with acceptance checks, manual checks, automated checks, and open decisions.
- During implementation, run checks and mark the matching UAT checklist items complete with evidence.
- A phase is done only when every UAT checklist item is checked and every open decision is checked, resolved, or explicitly deferred with rationale.

## Done
- ThreadNote requirements captured in `AGENTS.md`.
- Final combined phase map created from the GPT plan and local planning scaffold.
- Current-project folder structure documented.
- Phase placeholder folders created for Phase 00 through Phase 08.
- `.planning-template` removed.
- Phase 00 backend scaffold created.
- Phase 00 frontend scaffold created.
- Phase 00 local environment and Docker files created.
- Phase 00 README created.
- Phase 00 verification completed:
  - host `uv sync --extra dev` works
  - backend tests pass
  - Docker-network Alembic migration succeeds
  - live `/health` returns `{ "status": "ok" }`
  - frontend lint passes
  - frontend production build passes

## Next milestone
Start Phase 01 for note creation, retrieval, metadata updates, and public/private listing behavior.

## Risks / open questions
- Host `uv` is installed and verified for backend dependency sync and tests.
- Local migrations should be run with `docker compose run --rm backend alembic upgrade head`; host `uv run alembic upgrade head` currently reaches a `localhost:5432` Postgres where role `threadnote` does not exist.
- Neon is planned for hosted Postgres, but local development runs against Docker Postgres.
- Exact frontend state/data library choice remains open for later phases: TanStack Query or Zustand.
- Versioning/optimistic concurrency is planned for Phase 04; the initial `notes.version` column is present.
- Redis/Upstash caching is planned for Phase 06 and should remain optional until the core product works.
- Maximum editor nesting depth should be explicitly chosen for UX behavior even if the data model supports arbitrary depth.
