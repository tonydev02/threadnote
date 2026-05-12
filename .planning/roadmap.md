# Roadmap

## Current snapshot
- Current phase: `00-project-setup-and-architecture`
- Status: planned
- Next phase: `01-notes-api-mvp-core`

## Recommendation
The GPT roadmap is more suitable as the final project roadmap because it tells a fuller story: foundation, MVP, editor value, sync, access rules, performance, deployment, and production polish.

The local scaffold remains useful as the execution system. This roadmap combines both: GPT's phase progression plus the project's planning discipline and placeholder docs.

## Phase map
0. `00-project-setup-and-architecture`
Goal: establish the clean backend, frontend, database, migrations, local environment, and baseline app shell.
Status: planned.

1. `01-notes-api-mvp-core`
Goal: implement core note creation, retrieval, metadata updates, and public/private listing behavior.
Status: planned.

2. `02-block-model-and-nested-structure`
Goal: model nested bullet blocks in the backend with parent-child relationships, depth, ordering, CRUD, and reorder behavior.
Status: planned.

3. `03-editor-ux-core-product-value`
Goal: build the keyboard-first nested bullet editor with fast local state and predictable cursor behavior.
Status: planned.

4. `04-autosave-and-state-sync`
Goal: add debounced auto-save, save status, optimistic UI, retries, partial updates, and optional version conflict handling.
Status: planned.

5. `05-public-private-access-logic`
Goal: solidify product access rules in the UI and backend, especially private note warnings and direct-link behavior.
Status: planned.

6. `06-performance-and-caching`
Goal: add optional Redis/Upstash caching for public notes and demonstrate backend scalability decisions.
Status: planned.

7. `07-production-deployment`
Goal: deploy a working product with backend, database, cache, frontend, environment configuration, and migrations.
Status: planned.

8. `08-production-polish`
Goal: make the app hireable-level with logging, consistent errors, loading states, UI polish, and operational readiness.
Status: planned.

## Phase outcomes
```text
Phase 00 -> app skeleton runs locally; DB connects; migrations work; /health responds.
Phase 01 -> users can create and view notes; public/private separation works.
Phase 02 -> backend fully supports nested bullet data.
Phase 03 -> editor is usable and keyboard-friendly.
Phase 04 -> editing feels smooth with auto-save and visible sync state.
Phase 05 -> product access rules are clear and hard to misunderstand.
Phase 06 -> public list caching is available and invalidated correctly.
Phase 07 -> public deployment URL is available for interviews.
Phase 08 -> app feels like a real production SaaS project.
```

## Execution rule per phase
For every active phase, maintain:
- `PHASE-PLAN.md`
- `PHASE-RESEARCH.md`
- `PHASE-SUMMARY.md`
- `PHASE-UAT.md`

Expected sequence:
1. confirm scope in plan
2. create or update `PHASE-UAT.md` as a checklist before implementation
3. capture design decisions in research
4. implement in small steps
5. run checks and mark UAT checklist items complete with evidence
6. close open decisions in the UAT checklist
7. update docs
8. summarize outcomes
9. mark the phase done only when every UAT checklist item and open decision is checked
