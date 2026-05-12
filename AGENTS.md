# AGENTS.md — ThreadNote

## Project Overview

ThreadNote is a production-style infinite outline note-taking application.

The product allows users to create public or private notes made of nested bullet blocks. Public notes are listed on the home page. Private notes are accessible only through their unique note ID, so users must save the generated link.

The main engineering goal is to demonstrate backend API design, data modeling, editor behavior, persistence, and smooth frontend UX.

## Tech Stack

### Backend
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy 2.x
- Alembic
- Pydantic
- pytest
- Docker / Docker Compose

### Frontend
- Next.js
- TypeScript
- Tailwind CSS
- shadcn/ui
- TanStack Query or Zustand

### Optional Later Additions
- Redis for caching public notes
- OpenAI integration for note summarization
- WebSocket collaboration or live save status

## Product Requirements

### Notes
- A user can create a note with title and author.
- A user can choose whether the note is public or private.
- Every note receives a unique UUID.
- Public notes appear on the home page.
- Private notes do not appear on the home page.
- Private notes can still be opened directly by note ID.
- When a private note is created, the UI must warn the user to save the note link.

### Bullet Editor
- A note contains bullet blocks.
- Blocks can be nested with theoretically unlimited depth.
- Pressing Enter creates a new bullet block.
- Pressing Tab increases the nesting level.
- Pressing Shift+Tab decreases the nesting level.
- Pressing Backspace at the start of a block decreases nesting level.
- If the block is already at the allowed max depth, Tab should behave like normal text spacing.
- Editor changes should be auto-saved.

## Engineering Principles

- Keep the backend as the source of truth.
- Keep API responses consistent and explicit.
- Prefer simple, readable code over clever abstractions.
- Use database constraints where possible.
- Design for maintainability before adding advanced features.
- Every phase should be independently testable.
- Do not add authentication in the MVP unless explicitly planned later.

## Phase Workflow

- Plan first, then implement.
- During planning, create or update the phase `PHASE-UAT.md` as a checklist of acceptance items, manual checks, automated checks, and open decisions.
- Use markdown task-list checkboxes in UAT files:
  - unchecked: `- [ ]`
  - checked: `- [x]`
- As implementation progresses, run the relevant checks and mark UAT items complete with evidence.
- Track open decisions in the UAT file as checklist items.
- A phase MUST NOT be marked as done until every UAT checklist item is checked.
- A phase MUST NOT be marked as done until every open decision checklist item is checked or explicitly closed as deferred with rationale.

## Backend Guidelines

### Local Development and Test Commands
Use `uv` for backend dependency management and test execution.

Preferred backend checks:

```bash
cd backend
uv sync --extra dev
uv run pytest
```

Run Alembic migrations inside the Docker Compose network, not directly against host `localhost:5432`:

```bash
docker compose run --rm backend alembic upgrade head
```

Reason: on this machine, host `localhost:5432` may point at a different Postgres instance where role `threadnote` does not exist. The Docker Compose network is the verified development path because the backend container connects to the intended `postgres` service with the expected `threadnote` user and database.

For local service startup:

```bash
docker compose up --build
```

For frontend checks:

```bash
cd frontend
pnpm install
pnpm lint
pnpm build
```

### API Design
Use REST-style endpoints.

Expected initial endpoints:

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

### Schema Guidelines
Use separate Pydantic schemas for:
- create requests
- update requests
- response models

Do not expose database models directly.

### Error Handling
Use consistent error responses:
- `404` when a note or block does not exist
- `400` for invalid business logic
- `422` for validation errors
- `409` for version conflict, if optimistic concurrency is implemented

### Testing Guidelines
Add tests for:
- note creation
- public note listing
- private note exclusion from public list
- fetching note by ID
- block creation
- block nesting updates
- invalid note IDs

## Frontend Guidelines

### UX Goals
The app should feel clean, fast, and keyboard-friendly.

The editor is the most important part of the project. Prioritize:
- smooth typing
- predictable keyboard behavior
- visible save status
- simple layout
- minimal distractions

### Suggested Pages
```text
/                 Home page with public notes
/notes/new        Create note page
/notes/[id]       Note editor page
```

### Component Ideas
```text
components/
  NoteCard.tsx
  CreateNoteForm.tsx
  BulletEditor.tsx
  BulletBlock.tsx
  SaveStatus.tsx
  VisibilityBadge.tsx
```

## Definition of Done

A phase is considered done when:
- [ ] Backend code runs locally, when backend code is in scope.
- [ ] Frontend can call the backend successfully, when frontend/backend integration is in scope.
- [ ] Core flows are manually tested.
- [ ] Relevant automated tests pass.
- [ ] README or planning docs are updated.
- [ ] `PHASE-UAT.md` contains checklist evidence for completed checks.
- [ ] Every UAT checklist item is checked.
- [ ] Every open decision is checked, resolved, or explicitly deferred with rationale.

## Out of Scope for MVP

- User login
- Real-time multi-user collaboration
- Rich text formatting
- File uploads
- Mobile app
- Payment features
- Full permission system

## Interview Talking Points

This project should be presented as more than a note-taking app.

Good points to explain:
- Nested block data modeling
- REST API contract with OpenAPI docs
- Public/private visibility logic
- Auto-save and optimistic UI
- Keyboard-driven editor UX
- PostgreSQL as source of truth
- Incremental phase-based development
- Testing and deployment readiness
