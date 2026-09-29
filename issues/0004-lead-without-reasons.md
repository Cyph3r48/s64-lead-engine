---
id: 0004
title: A campaign can publish a lead with no reasons and no evidence behind it
state: accepted
priority: high
area: detection, signals, scoring
filed-by: foreman
opened: 2026-09-25
base-sha: set at dispatch
worktree: .worktrees/issue-0004
branch: agent/issue-0004
cap: 500 lines, 12 files
---

# Found by the holdout, not by the tests

The validation harness's holdout scenarios were written before this was known. One of them
asks what happens when a candidate passes the primary qualifier but nothing scores, and the
answer is wrong.

**This is a product defect, not a test defect.** The holdout assertion is correct and must not
be weakened to make the gate green.

## What happens

A candidate qualifies (`verified_business_website` passes) but no signal fires. In the
observed case the observation was `ABSENT` with an incomplete detector scope
(`pages_required: 3`, `pages_fetched: 1`), which correctly fires no signal.

The run still publishes a lead:

```
id                                   | score | published | signals | reason_lines | counts
7c116ed6-4df0-496a-a5a8-10610db8672a |     0 | t         |       0 |            0 | {"qualified":1,"candidates":1,"leads_published":1}
```

A published lead with a score of 0, no signals, and an empty `breakdown`. `GET /v1/leads/{id}`
serves it, and `GET /v1/leads/{id}/evidence` returns an empty graph.

## What should happen

No lead is published. A qualified candidate with no fired signals produces
`counts.qualified: 1` and `counts.leads_published: 0`, and no lead row exists for the run.

## Why

Three of the project's own rules say so:

- `docs/SPEC.md`, `Acceptance criteria` → `Structured64 pack`: *"Every published lead includes
  a score breakdown and at least one evidence-backed Structured64 opportunity reason."*
- `MISSION.md`, Gate 2: *"A published lead carries a score breakdown and at least one
  evidence-backed reason."*
- `MISSION.md`, invariant 2: a published lead with nothing behind it is a conclusion with no
  evidence, which is the failure this product exists to avoid.

A lead that reaches a sales user with an empty breakdown is worse than no lead: it is a
prospect with no reason to call them, presented as if it had been qualified.

## Root cause

`execute_run` publishes whenever the qualifier passes:

```python
lead = None
if result.qualified:
    lead = Lead(...)
```

Qualification is a gate on *whether to spend more effort*, not a statement that there is
anything to say. Signalling is what produces reasons. The lead should require both.

## What to build

Publish only when the qualifier passed **and** at least one signal fired, and keep
`counts.qualified` reporting the qualifier's own result so the two numbers stay separable.

Add a regression test that fails on the current code: a qualified candidate with no fired
signals publishes no lead and reports `leads_published: 0` while `qualified` stays `1`. The
existing tests pass on the broken code, which is why this was found by a scenario the builder
could not read rather than by the suite.

## Out of scope

- The coverage rule that suppressed the signal. It behaved correctly and is asserted by the
  holdout and by `test_blocked_crawl_is_unknown_and_publishes_nothing`.
- `evidence_status`. The API already computes it; this issue only changes whether the lead
  exists at all.
- Anything about scoring weights or the scorecard version.

## Stop conditions

- If the fix requires changing the qualifier's meaning, or making `qualified` and
  `leads_published` the same number, stop and ask: that changes what the campaign reports.
- If a schema change is needed, stop. None should be.

## Acceptance checks

```bash
uv run ruff check .
uv run pytest -q
```

Plus, by hand or by harness:

- a campaign whose qualified candidate fires no signal: `leads_published: 0`, no lead row
- the ordinary journey still publishes exactly one lead with one reason line
- `.factory/holdout/run.py` scenario `absent_requires_completed_coverage` passes

## Handoff

Report: head SHA; the new regression test failing on the base commit and passing on the head;
`uv run pytest -q` output; the before/after `counts` for the no-signal campaign; and anything
found incidentally.
