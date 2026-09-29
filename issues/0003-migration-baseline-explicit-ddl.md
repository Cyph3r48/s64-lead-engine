---
id: 0003
title: Rewrite the baseline migration as explicit DDL so every revision stands alone
state: needs-human
priority: medium
area: persistence
filed-by: foreman
opened: 2026-09-25
requires: owner authorisation — protected path and the irreversible list
cap: 500 lines, 12 files
---

# A split downgrade wedges

Found by the Tester during ticket 0002 and confirmed in review as finding F-1. Non-blocking,
but it is a real defect in the mechanism every future migration inherits.

## What happens

Run these in order, in two separate processes:

```bash
uv run alembic downgrade 0001     # exit 0
uv run alembic downgrade base     # exit 1
```

The second command fails with `DependentObjectsStillExist`. It is repeatable, and recoverable
with `uv run alembic upgrade head`.

## What should happen

Both commands exit 0, and the database ends with no application tables. The two
contract-required paths already work (`0002 → 0001` exits 0, one-shot `0002 → base` exits 0),
so the defect is confined to the split path.

## Why

`0001_initial.py` delegates to `Base.metadata.create_all` / `drop_all` rather than declaring
its own tables. That was a deliberate shortcut, marked in the code, and this is its predicted
consequence: the baseline's `drop_all` uses whatever the *current* models say, so it creates
and drops tables that did not exist at that revision. A transient `lead_reason_evidence` to
`observation` foreign key survives in the process that ran `0002`'s downgrade and is invisible
to a fresh process's drop-all.

A revision that depends on today's models is not a revision. Every future migration inherits
that fragility.

## What to build

Replace `0001_initial.py`'s `create_all`/`drop_all` with explicit `op.create_table` and
`op.drop_table` DDL for its nine tables, indexes, foreign keys, and the
`ck_observation_absent_requires_coverage` check constraint. Delete the `ponytail:` comment
that documents the old shortcut, since the ceiling it named has now been hit.

Then prove all three downgrade paths: `0002 → 0001 → base` in separate processes, a one-shot
`0002 → base`, and `upgrade head` from empty.

## Out of scope for this issue

- Changing the schema. The tables, columns, constraints, and indexes must be identical to what
  `0001` produces today; this is a rewrite of how the DDL is expressed, not of what it is.
- Touching `0002_signals.py`.
- Adding a new migration.

## Stop conditions

- **This issue cannot start without the owner's explicit authorisation.** The baseline
  migration is a protected path and migrations are on the irreversible list. The Foreman may
  not authorise it alone.
- If the rewrite would change any column, constraint, or index, stop: that is a schema change
  and a different decision.
- If `alembic check` reports drift after the rewrite, stop and report rather than adjusting
  models to match.

## Acceptance checks

```bash
uv run alembic upgrade head
uv run alembic check                      # zero drift
uv run alembic downgrade 0001 && uv run alembic downgrade base   # both exit 0, separate processes
uv run alembic upgrade head               # exit 0 from empty
uv run pytest -q                          # unchanged and green
```

Plus a schema dump before and after the rewrite proving they are identical.

## Handoff

Report: head SHA; the before/after `pg_dump --schema-only` diff proving the schema is
unchanged; each downgrade path with its exit code; `alembic check` output; test results.
