# Project Structure

This document defines the intended ThreadNote repository structure based on `AGENTS.md` and the final Phase 00 through Phase 08 roadmap.

## Current status
The current repo is pre-implementation. The structure below is the target structure to create as phases are implemented.

## Target tree
```text
.
├── AGENTS.md
├── README.md
├── docker-compose.yml
├── .env.example
├── .planning/
│   ├── STATE.md
│   ├── PROJECT-STRUCTURE.md
│   ├── roadmap.md
│   └── phases/
│       ├── 00-project-setup-and-architecture/
│       ├── 01-notes-api-mvp-core/
│       ├── 02-block-model-and-nested-structure/
│       ├── 03-editor-ux-core-product-value/
│       ├── 04-autosave-and-state-sync/
│       ├── 05-public-private-access-logic/
│       ├── 06-performance-and-caching/
│       ├── 07-production-deployment/
│       └── 08-production-polish/
├── backend/
│   ├── Dockerfile
│   ├── alembic/
│   │   ├── versions/
│   │   └── env.py
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── deps.py
│   │   │   └── routes/
│   │   │       ├── __init__.py
│   │   │       ├── health.py
│   │   │       ├── notes.py
│   │   │       └── blocks.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── config.py
│   │   │   └── logging.py
│   │   ├── db/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   ├── session.py
│   │   │   └── models.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── notes.py
│   │   │   └── blocks.py
│   │   └── services/
│   │       ├── __init__.py
│   │       ├── notes.py
│   │       └── blocks.py
│   ├── tests/
│   │   ├── conftest.py
│   │   ├── test_health.py
│   │   ├── test_notes.py
│   │   └── test_blocks.py
│   ├── alembic.ini
│   └── pyproject.toml
└── frontend/
    ├── app/
    │   ├── layout.tsx
    │   ├── page.tsx
    │   └── notes/
    │       ├── new/
    │       │   └── page.tsx
    │       └── [id]/
    │           └── page.tsx
    ├── components/
    │   ├── BulletBlock.tsx
    │   ├── BulletEditor.tsx
    │   ├── CreateNoteForm.tsx
    │   ├── NoteCard.tsx
    │   ├── SaveStatus.tsx
    │   ├── VisibilityBadge.tsx
    │   └── ui/
    ├── lib/
    │   ├── api.ts
    │   ├── types.ts
    │   └── utils.ts
    ├── public/
    ├── package.json
    ├── tailwind.config.ts
    └── tsconfig.json
```

## Backend boundaries
- `app/api/routes/` owns HTTP endpoints and request/response wiring.
- `app/schemas/` owns Pydantic create, update, and response schemas.
- `app/db/` owns SQLAlchemy models, sessions, and database setup.
- `app/services/` owns business rules such as visibility, block nesting, ordering, and validation.
- `app/core/config.py` owns environment-driven settings for local, Neon, Upstash, and deployment targets.
- `tests/` should cover API behavior and persistence-facing business logic.

## Frontend boundaries
- `app/` owns route-level screens: public notes, create note, and note editor.
- `components/` owns reusable UI and editor pieces.
- `components/ui/` is reserved for shadcn/ui primitives.
- `lib/api.ts` owns backend API calls.
- `lib/types.ts` mirrors explicit API response types.

## MVP API surface
```text
GET    /health
GET    /notes/public
POST   /notes
GET    /notes/{note_id}
PATCH  /notes/{note_id}
POST   /notes/{note_id}/blocks
PATCH  /blocks/{block_id}
DELETE /blocks/{block_id}
PUT    /notes/{note_id}/blocks/reorder
```

## Planned data model
- `notes`
  - `id` UUID primary key
  - `title`
  - `author`
  - `visibility` public/private
  - `version` for optimistic concurrency when introduced
  - timestamps
- `blocks`
  - `id` UUID primary key
  - `note_id` foreign key
  - `parent_id` nullable self-reference
  - `content`
  - `order_index`
  - `depth`
  - timestamps

## Deployment targets
- Backend: Render with Docker.
- Database: Neon Postgres.
- Cache: Upstash Redis, introduced after MVP.
- Frontend: Cloudflare Pages.

## Local development commands
- Backend dependencies and tests use `uv`:
  - `cd backend && uv sync --extra dev`
  - `cd backend && uv run pytest`
- Local migrations use the Docker Compose network:
  - `docker compose run --rm backend alembic upgrade head`
- Do not assume host `localhost:5432` is the ThreadNote database. On this machine it may point at another Postgres instance where role `threadnote` does not exist.
- Frontend checks use `pnpm`:
  - `cd frontend && pnpm lint`
  - `cd frontend && pnpm build`

## Notes
- The backend remains the source of truth.
- No authentication is planned for MVP.
- Private note access depends on possession of the note UUID link.
- Redis caching must remain optional until Phase 06.
- The editor should be simple, keyboard-friendly, and auto-saving.
