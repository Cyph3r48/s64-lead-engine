# Decisions

One line per decision, newest last. A decision is asked once; later work references the ID.

## D-001 — owner authorisation for the walking-skeleton bootstrap

**Date:** 2026-09-25 · **Owner:** human (explicit) · **Status:** in force

`FACTORY_RULES.md` §5 protects `docker-compose.yml`, `alembic.ini`, and
`src/s64_lead_engine/persistence/migrations/**`, and §7.3 puts schema migrations on the
irreversible list. The walking skeleton cannot exist without the first migration, a local
Postgres service, and an Alembic configuration.

The owner authorises issue 0001 to create, once:

- `pyproject.toml`, `.env.example`, `docker-compose.yml`, `alembic.ini`
- `src/s64_lead_engine/persistence/migrations/versions/0001_initial.py`
- `src/s64_lead_engine/security/auth.py` (a single bearer-token dependency; no OAuth, no
  roles, no anonymous path)

This authorises the **creation** of those paths by that ticket only. It does not authorise
editing them afterwards: a later change to any of them is a normal §5 protected-file change
and needs its own authorisation. It does not authorise adding another migration, a
deployment, a remote, a live source, or a live model provider.

**Blocked on this:** issue 0001, and therefore the whole skeleton.

## D-002 — bootstrap housekeeping

**Date:** 2026-09-25 · **Owner:** human (approved in session) · **Status:** in force

`.gitignore` is on the §5 protected list and was extended once during bootstrap to ignore
`.worktrees/` (per-task checkouts are never tracked) and `.factory/STOP`. `.gitattributes`
was added from the factory runner template to pin LF line endings. Both are bootstrap
housekeeping and are covered by the same approval as D-001. Later changes to either are
ordinary protected-file changes.

## D-003 — Foreman rulings on ticket 0001's flagged items

**Date:** 2026-09-25 · **Foreman** · **Status:** in force

The ticket's frozen writable list used flat paths, so the authorisation in D-001 is
corrected to the paths actually created, which D-001 already covers:

- `src/s64_lead_engine/migrations/env.py` and
  `src/s64_lead_engine/migrations/versions/0001_initial.py` (not `persistence/migrations/**`)
- the bearer-token dependency lives inside `src/s64_lead_engine/app.py`; there is no
  `security/auth.py`

Later edits to any of those paths still need their own authorisation.

Rulings:

1. **`uv.lock` is committed in issue 0002.** An untracked lockfile is a reproducibility
   hole, and 0002 has room inside its file cap. It was correctly left out of 0001 rather
   than breaking the cap.
2. **`.env.example` being matched by `.env.*` is a real defect.** The correct fix is a
   negation line (`!.env.example`) in `.gitignore`. `.gitignore` is a protected file, so
   this needs owner authorisation and is not done yet.
3. Local Postgres for this ticket publishes host port 5434. Port 5433 belongs to another
   project's live container and must not be touched. Recorded for later tickets.
4. `worker: "ok"` in `/health` is a stub. Issue 0002 must make it a real worker heartbeat
   before the health check can be called honest.

## D-004 — wire contracts follow the spec; internal column names do not have to

**Date:** 2026-09-25 · **Foreman ruling, owner instruction "autonomously through the skeleton"** · **Status:** in force, owner confirmation requested

The Tester found that ticket 0001's column names (`name`, `canonical_domain`, `phone`) diverge
from `docs/SPEC.md`'s canonical schemas (`legal_or_display_name`, `registrable_domain`,
`phone_e164`). That divergence was the Foreman's, not the Builder's.

Rulings:

1. **Database column names are internal.** They may differ from the spec's JSON field names and
   are not churned for cosmetics. No rename happens.
2. **Every wire contract follows `docs/SPEC.md` verbatim.** The lead body is
   `Score and published lead`; scores break down by `signal_id`; the evidence graph is a
   separate endpoint. Issue 0002's contract has been corrected, and the correction cost was
   zero because no wire contract yet exposes those fields.
3. **An unhandled error is still an envelope error.** `internal_error` joins the code set.
   Ticket 0001 is returned to the Builder for this alone.
4. **Issue 0002 may add one migration, `0002_signals.py`**: `signal`, `signal_evidence`,
   `score_breakdown`, dropping the unused `lead_reason` and `lead_reason_evidence`. Explicit
   DDL with a working `downgrade`. This is the only new migration authorised, and the owner
   is asked to confirm it.
5. Accepted without change, from the Tester's observations: invalid UUID → `422` (a malformed
   UUID is a request-validation error and the envelope is preserved); the dev DSN default in
   `settings.py`; campaign state reusing `RunState`.
6. **Recorded gap, deliberately not fixed now:** state columns are varchar without a DB-level
   `CHECK`, so a raw-SQL write can store a bogus state. The ABSENT-requires-coverage
   constraint is DB-enforced because it backs a hard invariant; state validity does not, and
   the app-side `StrEnum` is the guard. Revisit when a raw-SQL or migration path writes state.

## D-005 — destructive verification gets its own database

**Date:** 2026-09-25 · **Foreman ruling** · **Status:** in force, proposed for `AGENTS.md`

The Tester's migration round-trip (`alembic downgrade base` → `upgrade head`) dropped every
table in `.worktrees/skeleton-0001`'s database while the Builder was still using it. The
Builder's next request raised a foreign-key violation and returned a 500. That 500 is how the
error-envelope defect was proven fixed, but the collision is a process defect, not luck.

Ruling:

1. **A verification run that drops, truncates, or rewrites data uses its own database.** Never
   the shared dev database. Each worktree gets its own database name on the shared container
   (`s64_0001`, `s64_0002`, …); a destructive round-trip uses a throwaway database it creates
   and drops itself.
2. **No seat mutates another seat's data.** Seeding fixtures is fine. Dropping tables, wiping
   rows, or resetting a schema is not, outside its own database.
3. Worktrees do not isolate shared resources. A green check against a database another seat
   is mid-run in is not evidence.

## D-006 — `.pi/**` is a protected path

**Date:** 2026-09-25 · **Owner:** human (explicit) · **Status:** in force

`.pi/settings.json` holds the compaction policy that decides when a seat summarises its own
context. That makes it a judgement-adjacent file: a worker that can edit it can change the
conditions its work is judged under. Added to `FACTORY_RULES.md` §5 as a protected path,
covering `.pi/**`.

Ordinary seat work in `.pi/` is now an auto-reject. Changing the compaction policy requires an
owner-authorised change naming the file and the intent.

## D-007 — generated files do not count toward the PR cap

**Date:** 2026-09-25 · **Owner:** human (explicit) · **Status:** in force

Ticket 0002 landed at 1132 total changed lines: 583 of them are `uv.lock`, a machine-generated
lockfile nobody reviews line by line. The cap's own stated purpose is to stop an unreviewable
diff, so counting generated output against it was the rule misfiring.

Ruling, now written into `FACTORY_RULES.md` §2:

1. Lockfiles and machine-generated artifacts do not count toward the 500-line cap or the
   12-file cap. They are still committed.
2. Ticket 0002's 549 reviewable lines were approved as a one-time overage by the owner. The
   cap returns to 500 reviewable lines for every later ticket.
3. The owner also authorised fixing the `uvicorn` module path in `AGENTS.md`, which named
   `s64_lead_engine.api.app:app`. The real module is `s64_lead_engine.app:app`; the package
   split in the spec is the target, not what exists yet.

## D-008 — authorisation to rewrite the baseline migration as explicit DDL

**Date:** 2026-09-25 · **Owner:** human (explicit) · **Status:** in force

Finding F-1: `downgrade 0001` followed by a fresh-process `downgrade base` fails with
`DependentObjectsStillExist`, because `0001_initial.py` delegates to `Base.metadata.create_all`
and `drop_all` instead of declaring its own tables. Its `drop_all` therefore uses whatever the
current models say, so the baseline's behaviour changes as models change.

`src/s64_lead_engine/persistence/migrations/**` is a protected path and migrations are on the
irreversible list. The owner authorises issue 0003 to rewrite
`src/s64_lead_engine/migrations/versions/0001_initial.py` as explicit `op.create_table` and
`op.drop_table` DDL for its nine tables, their indexes, foreign keys, and the
`ck_observation_absent_requires_coverage` check constraint.

Bounds. The resulting schema must be byte-identical to what the baseline produces today, proven
by a before/after `pg_dump --schema-only` diff. No new migration, no change to
`0002_signals.py`, no column, constraint, or index added, removed, or renamed. Authorisation to
rewrite this one file does not extend to any later edit of it, and does not authorise any other
migration change.

**Blocked on this:** issue 0003.

## D-009 — governance documents named correctly, and the signal.state divergence accepted

**Date:** 2026-09-25 · **Foreman ruling; the protected-path naming is a correction of the Foreman's own error** · **Status:** in force

1. `FACTORY_RULES.md` §5 protected `docs/TASK-*-ACCEPTANCE.md`, which does not exist. The
   acceptance table was written as `docs/ACCEPTANCE.md`, and `docs/WORK-PACKS.md` and
   `factory/roles/**` were added with it. §5 now names the real files. The Foreman wrote the
   wrong name; no worker was affected.

2. **`signal.state` width accepted as recorded debt.** `0002_signals.py` declares
   `sa.String(length=16)` while the `Signal.state` model column is unbounded. That line was dead
   code on a fresh database until 0003 rewrote the baseline as explicit DDL, at which point it
   started applying. Every value the column can hold is at most 11 characters, so nothing is at
   risk today, and `alembic check` does not compare `VARCHAR` lengths so the drift gate does not
   see it either. Not worth an authorisation on a one-line migration edit; it gets fixed when
   `0002_signals.py` is next edited for a real reason.

3. Recorded for the record: the ruff rule set was unpinned and the repository inherited the
   installed version's defaults. Ruff 0.16 expanded them to roughly 400 rules and the lint rung
   went red on 30 issues unrelated to any ticket. `pyproject.toml` now pins `select` and
   `ignore`, with the excluded families and the reason written next to them.
