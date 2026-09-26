---
id: 0002
title: Complete the journey — a run produces a published lead whose reason resolves to evidence
state: accepted
priority: high
area: detection, signals, scoring
filed-by: foreman
opened: 2026-09-25
base-sha: aa50b8d19df089336d24cefc90c001ae4bc9fab2
worktree: .worktrees/skeleton-0002
branch: agent/skeleton-0002
cap: 500 lines, 12 files
---

# Walking skeleton, part 2 of 2

**READY.** `0001` is merged into `main` at `aa50b8d`. Branch from that.

Part 1 delivered: an app that starts, answers `/health`, authenticates, and creates a
tenant-scoped campaign. Part 2 makes the campaign actually produce a lead — with the
evidence chain intact, which is the whole point of the product.

## Writable files

```
src/s64_lead_engine/domain.py          # extend: the deterministic rules
src/s64_lead_engine/models.py          # extend
src/s64_lead_engine/app.py             # extend: run, lead, and evidence routes
src/s64_lead_engine/lead_pack.py       # new: the Structured64 pack definition
src/s64_lead_engine/migrations/versions/0002_signals.py   # new: explicit DDL
tests/fixtures/structured64_known_business.json
tests/test_journey.py
```

**Second migration.** `0002_signals.py` is covered by the owner authorisation recorded as
D-004. It adds `signal`, `signal_evidence`, and `score_breakdown`, and drops the unused
`lead_reason` and `lead_reason_evidence` tables created by 0001. It must be explicit DDL
(`op.create_table`), not `create_all`, and it must have a working `downgrade`.

## Contracts (frozen)

`POST /v1/campaigns/{campaign_id}/runs` → `202`, bearer token required.

```json
{"run_id": "uuid", "state": "queued", "campaign_id": "uuid"}
```

`GET /v1/runs/{run_id}` → `200`

```json
{"run_id": "uuid", "state": "succeeded",
 "counts": {"candidates": 1, "qualified": 1, "leads_published": 1}}
```

`GET /v1/leads/{lead_id}` → `200`. **The field names are `docs/SPEC.md` → `Score and
published lead`, verbatim.** Do not invent shorter names.

```json
{"lead_id": "uuid", "snapshot_version": 1, "campaign_id": "uuid", "entity_id": "uuid",
 "score": 20, "scorecard_version": "structured64-1.0.0",
 "breakdown": [
   {"category": "automation_gap", "reason": "no_chat_detected", "points": 20, "signal_id": "uuid"}
 ],
 "recommended_services": [], "quality_status": "approved", "evidence_status": "complete",
 "published_at": "2026-09-25T00:00:00Z"}
```

`GET /v1/leads/{lead_id}/evidence` → `200`. This is the evidence graph required by
`docs/SPEC.md` → `Evidence and provenance requirements` item 9: every score line must be
followable to a signal, an observation, an artifact, and a source URL.

```json
{"lead_id": "uuid",
 "signals": [{"signal_id": "uuid", "code": "after_hours_capture_gap", "role": "ranking_signal",
              "state": "PRESENT", "rule_version": "structured64-signals-1.0.0",
              "evidence_ids": ["obs_uuid"]}],
 "observations": [{"observation_id": "obs_uuid", "field": "site.chat_widget",
                   "state": "ABSENT", "artifact_id": "art_uuid",
                   "source_url": "https://example.com/", "observed_at": "2026-09-25T00:00:00Z",
                   "coverage": {"pages_required": 1, "pages_fetched": 1}}]}
```

Every `breakdown` line carries a `signal_id` that resolves to a signal, and every signal
evidence id resolves to an observation, an artifact, and a `source_url`. A breakdown line
whose signal has no evidence is a bug, and the test must fail if one appears.

Business fields, where they appear, are the spec's: `legal_or_display_name`,
`registrable_domain`, `phone_e164`.

## Behaviour

- **The run executes in process, synchronously.** It still persists the real state
  transitions `queued → running → succeeded`. Leave a `ponytail:` comment: in-process
  execution, replace with a durable leased worker in the orchestration ticket. Do not build
  a queue, a broker, or a background scheduler in this ticket.
- **The pack defines the rules, not the core.** Put the pack's metadata, the primary
  qualifier, the one signal, and the one reason code in `lead_pack.py`. The domain layer
  evaluates whatever the pack declares; it does not know what "chat" is.
- **Score lines come from signals.** A `signal` row carries the code, role, state, value,
  confidence, rule version, and expiry; `signal_evidence` joins it to its observations; a
  `score_breakdown` row is `(lead_id, category, reason, points, signal_id)`. That is the
  spec's evidence graph. Do not score straight from an observation.
- **Input comes from the fixture, not a network.** `tests/fixtures/structured64_known_business.json`
  holds a recorded page artifact and the observation that a chat widget was absent with a
  completed coverage scope. No test may touch a live website.
- **The primary qualifier gates first.** `verified_business_website` must pass before the
  signal is computed. If it does not pass, no lead is published and `counts.leads_published`
  is `0`.
- **`UNKNOWN` is not `ABSENT`.** Add a test with a second fixture whose crawl is blocked:
  the observation is `UNKNOWN`, it produces no reason and no points, and the campaign
  publishes no lead.
- **Scoring is deterministic.** Same signals and scorecard version → same score.

## Deliverables

1. The seven files above.
2. `tests/test_journey.py`:
   - the full journey: create campaign → start run → poll to terminal → `GET` the lead →
     `GET` its evidence graph → assert every `breakdown[].signal_id` resolves to a signal
     whose evidence ids resolve to an observation, an artifact, and a source URL
   - a blocked-crawl fixture produces `UNKNOWN`, zero reasons, and no published lead
   - the same fixture twice produces the identical score
3. `tests/fixtures/structured64_known_business.json` with the real shape, referenced by both
   files.

## Acceptance checks — run these and report exit codes

`docker compose up -d postgres` runs **once, from the repository root**, and produces the
shared container `s64leadengine-postgres-1` on host port 5434. Do not start a second
container on that port. Create your own database (`s64_0002`) and point `DATABASE_URL` at it.
Destructive verification uses a throwaway database you create and drop (D-005). It is the
repo root's compose file that owns the container, not the worktree's copy.

```bash
docker ps                                  # expect s64leadengine-postgres-1 healthy on 5434
uv sync
uv run alembic upgrade head
uv run ruff check .
uv run pytest -q
uv run uvicorn s64_lead_engine.app:app --port 8012 &
# create campaign, start run, read the lead and its evidence graph with curl; paste both
```

## Stop conditions

- The diff exceeds **500 changed lines or 12 files**: stop and report for a split.
- A new table or column beyond `0002_signals.py`'s list is needed: stop and ask.
  Migrations are on the irreversible list.
- The fixture cannot be built from `docs/SPEC.md` without inventing a schema: stop and ask.
- A live source or a model provider seems necessary: stop. Both are out of scope here.

## Handoff

Report: exact head SHA; changed paths; each command with its exit code; the `GET` lead JSON
with the evidence chain; the two negative-case results; `ponytail:` comments left behind; and
what the harness will need to drive next.
