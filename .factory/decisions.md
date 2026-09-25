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
