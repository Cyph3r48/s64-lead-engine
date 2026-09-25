---
id: 0002
title: Complete the journey — a run produces a published lead whose reason resolves to evidence
state: blocked
priority: high
area: detection, signals, scoring
filed-by: foreman
opened: 2026-09-25
blocked-by: 0001
base-sha: set at dispatch
worktree: .worktrees/skeleton-0002
branch: agent/skeleton-0002
cap: 500 lines, 12 files
---

# Walking skeleton, part 2 of 2

**BLOCKED on `0001`.** Part 2 of 2. Do not start it until the run state is `succeeded`.

Part 1 delivered: an app that starts, answers `/health`, authenticates, and creates a
tenant-scoped campaign. Part 2 makes the campaign actually produce a lead — with the
evidence chain intact, which is the whole point of the product.

## Writable files

```
src/s64_lead_engine/domain.py          # extend: the deterministic rules
src/s64_lead_engine/models.py          # extend only if a column is genuinely missing
src/s64_lead_engine/app.py             # extend: run and lead routes
src/s64_lead_engine/lead_pack.py       # new: the Structured64 pack definition
tests/fixtures/structured64_known_business.json
tests/test_journey.py
```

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

`GET /v1/leads/{lead_id}` → `200`

```json
{"lead_id": "uuid", "run_id": "uuid", "business": {"name": "...", "canonical_domain": "..."},
 "score": 20, "scorecard_version": "structured64-1.0.0",
 "reasons": [
   {"code": "no_chat_widget", "points": 20,
    "evidence": [
      {"observation_id": "uuid", "state": "ABSENT", "artifact_id": "uuid",
       "source_url": "https://example.com/", "observed_at": "2026-09-25T00:00:00Z",
       "coverage": {"pages_required": 1, "pages_fetched": 1}}
    ]}
 ]}
```

Every reason carries at least one piece of evidence, and every piece of evidence resolves to
an observation, an artifact, and a `source_url`. A reason with an empty `evidence` array is a
bug, and the test must fail if one appears.

## Behaviour

- **The run executes in process, synchronously.** It still persists the real state
  transitions `queued → running → succeeded`. Leave a `ponytail:` comment: in-process
  execution, replace with a durable leased worker in the orchestration ticket. Do not build
  a queue, a broker, or a background scheduler in this ticket.
- **The pack defines the rules, not the core.** Put the pack's metadata, the primary
  qualifier, the one signal, and the one reason code in `lead_pack.py`. The domain layer
  evaluates whatever the pack declares; it does not know what "chat" is.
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

1. The six files above.
2. `tests/test_journey.py`:
   - the full journey: create campaign → start run → poll to terminal → `GET` the lead →
     assert the reason's evidence resolves to an observation, an artifact, and a source URL
   - a blocked-crawl fixture produces `UNKNOWN`, zero reasons, and no published lead
   - the same fixture twice produces the identical score
3. `tests/fixtures/structured64_known_business.json` with the real shape, referenced by both
   files.

## Acceptance checks — run these and report exit codes

```bash
docker compose up -d postgres
uv sync
uv run alembic upgrade head
uv run ruff check .
uv run pytest -q
uv run uvicorn s64_lead_engine.app:app --port 8011 &
# create campaign, start run, read the lead with curl; paste the lead JSON
```

## Stop conditions

- The diff exceeds **500 changed lines or 12 files**: stop and report for a split.
- A new table or column is needed: stop and ask. Migrations are on the irreversible list.
- The fixture cannot be built from `docs/SPEC.md` without inventing a schema: stop and ask.
- A live source or a model provider seems necessary: stop. Both are out of scope here.

## Handoff

Report: exact head SHA; changed paths; each command with its exit code; the `GET` lead JSON
with the evidence chain; the two negative-case results; `ponytail:` comments left behind; and
what the harness will need to drive next.
