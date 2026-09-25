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
