---
id: 0001
title: Start the app, answer /health, and create a tenant-scoped campaign over REST
state: accepted
priority: high
area: campaign definition
filed-by: foreman
opened: 2026-09-25
base-sha: bfa5895ae7f02669221ea11a038e2d925c68a76c
worktree: .worktrees/skeleton-0001
branch: agent/skeleton-0001
cap: 500 lines, 12 files
---

# Walking skeleton, part 1 of 2

This is the bootstrap. The repository has no source at all. Build the smallest thing that
runs: an app that starts, proves it is healthy, and creates a campaign through REST with a
tenant and a token. Part 2 (`0002`) completes the journey.

**Read first:** `MISSION.md`, `FACTORY_RULES.md`, `AGENTS.md`, and the
`Recommended repository structure` and `Canonical data schemas` sections of `docs/SPEC.md`.

## Stack (settled — do not choose a different one)

Python 3.13, `uv`, FastAPI, SQLAlchemy 2.x, Alembic, Pydantic v2 settings, Postgres 16 via
Docker. Test with `pytest` + `httpx`. Lint with `ruff`.

Not in this ticket: Playwright, ScrapeGraphAI, any model provider SDK, Jev, MCP, exports,
dispositions, discovery, any UI. Do not add a dependency that is not on the list above.

## Writable files (exactly these)

```
pyproject.toml
.env.example
docker-compose.yml
alembic.ini
src/s64_lead_engine/__init__.py
src/s64_lead_engine/settings.py
src/s64_lead_engine/domain.py
src/s64_lead_engine/models.py
src/s64_lead_engine/app.py
src/s64_lead_engine/migrations/env.py
src/s64_lead_engine/migrations/versions/0001_initial.py
tests/test_skeleton.py
```

Keep it flat for now. The package split in the spec is the target, not this ticket: split a
module out only when it is genuinely needed, and leave a `ponytail:` comment naming the
ceiling.

**Explicit owner authorisation for the protected paths above** (docker-compose.yml,
alembic.ini, the migration, and the auth dependency) is recorded in `.factory/decisions.md`
as **D-001**. It authorises creating them in this ticket only.

## Contracts (frozen — do not redesign)

`GET /health` → `200`

```json
{"status": "ok", "version": "0.0.1", "db": "ok", "worker": "ok"}
```

`POST /v1/campaigns` → `201`. Requires `Authorization: Bearer <token>`.

```json
{"campaign_id": "uuid", "pack": "structured64-local-business@1.0.0",
 "primary_qualifier": "verified_business_website", "mode": "exact", "state": "ready",
 "tenant_id": "uuid"}
```

`GET /v1/campaigns/{campaign_id}` → `200` with the same body, or `404`.

Errors are always:

```json
{"error": {"code": "unauthorized|not_found|validation_error|internal_error", "message": "...", "details": {}}}
```

Application errors always use this envelope, including unhandled failures. A framework-level
`404` or `405` for an unknown route or method returns FastAPI's default `{"detail": ...}`;
that is out of scope for this ticket.

**Auth.** One dependency: bearer token → tenant. Token hashes and their tenant come from
settings (`S64_TENANT_TOKENS`, a JSON map of token-hash → tenant id). Missing or invalid
token → `401`. **Never accept a tenant id from the request body, query, or path.** The
tenant is derived from the token and only from the token. No OAuth, no roles, no anonymous
path in this ticket.

**Exact mode only.** `POST /v1/campaigns` accepts
`{"mode":"exact","business":{"what":"...","where":"..."},"primary_qualifier":"verified_business_website"}`
and persists a campaign. Guided mode, and campaign editing, are later issues.

## Schema (one migration, `0001_initial`)

Create all tables the skeleton needs, so part 2 adds no second migration. Every
tenant-scoped table carries `tenant_id` as a non-null column and an index. Use the field
names from `docs/SPEC.md` → `Canonical data schemas` where the spec defines them.

- `tenant` — id, name, created_at
- `campaign` — id, tenant_id, pack, pack_version, primary_qualifier, mode, spec (JSONB), state, created_at
- `run` — id, tenant_id, campaign_id, state, counts (JSONB), started_at, finished_at, budget_usd
- `business` — id, tenant_id, name, canonical_domain, phone, address, created_at
- `artifact` — id, tenant_id, run_id, source_url, final_url, retrieved_at, http_status, content_type, content_hash, storage_key, fetch_method
- `observation` — id, tenant_id, business_id, run_id, artifact_id, kind, state, value (JSONB), coverage (JSONB), detector_version, created_at
- `lead` — id, tenant_id, run_id, business_id, score, scorecard_version, published_at
- `lead_reason` — id, tenant_id, lead_id, code, points, created_at
- `lead_reason_evidence` — reason_id, observation_id

`state` values come from `domain.py` as an enum, never a bare string at a call site. Include
`PRESENT`, `ABSENT`, `UNKNOWN`, `NOT_FOUND`, `CONFLICTING` for observation state and
`draft`, `ready`, `queued`, `running`, `succeeded`, `failed`, `cancelled` for run state.

**No absence may be recorded without coverage.** The `coverage` column is not nullable for
an `ABSENT` observation; enforce it in the model or the service, and say where in the
handoff.

## Deliverables

1. The 12 files above, working end to end.
2. `tests/test_skeleton.py` with at least four tests, all against the real app and a real
   Postgres (no mocks of the app or the database):
   - `/health` returns the exact known body
   - a valid token creates a campaign and reads it back
   - a missing or invalid token returns `401`
   - tenant B's token returns `404` for tenant A's campaign id (not `403`, and no data)
3. `.env.example` documenting every setting with no real values.

## Acceptance checks — run these and report exit codes

```bash
docker compose up -d postgres
uv sync
uv run alembic upgrade head
uv run ruff check .
uv run pytest -q          # must be nonempty
uv run uvicorn s64_lead_engine.app:app --port 8011 &
curl -s localhost:8011/health
```

## Stop conditions

- The diff exceeds **500 changed lines or 12 files**: stop and report to the Foreman so the
  ticket can be split. Do not ship it over the cap.
- A schema change beyond the tables listed above is needed: stop and ask. Migrations are on
  the irreversible list.
- A dependency outside the list above is needed: stop and ask.
- Anything in `MISSION.md`'s out-of-scope list is needed: stop, cite the line.

## Handoff

Report: exact head SHA; changed paths; each command with its exit code; the `curl /health`
output; the created campaign body with the token redacted; anything you simplified with its
`ponytail:` comment; what part 2 must not break; and the next dependency.
