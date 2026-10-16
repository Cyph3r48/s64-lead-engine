"""Start the app for the gate, on a database nobody else is using.

WHY THIS EXISTS. `appproc.py` starts whatever `http.start` names and waits for `/health`.
The S64 app will not answer `/health` unless Postgres is migrated and `DATABASE_URL` and
`S64_TENANT_TOKENS` are set. Without this wrapper the app rung dies with "never became
healthy", which reads as a broken app rather than an unconfigured gate.

So this file owns three things and no assertions:

  1. The validation database. Its name is REQUIRED in the environment as
     `S64_VALIDATION_DB` (`S64_UNIT_DB` selects the unit rung's own database), created if
     absent and migrated to head. A DEDICATED database, never the dev one: an E2E that
     writes to whatever a person is working in is a data-loss incident on a slow afternoon
     (AGENTS.md, D-005). A missing, shared, or malformed name is refused before anything
     connects; there is no fallback to the legacy shared database.
  2. The fixture tenant. One tenant, one token, both fixed, so the journey is repeatable.
  3. The app, served in-process. Started from the venv's own interpreter rather than
     through `uv run`, because appproc terminates the PID it started and an extra wrapper
     process makes that termination unreliable.

Not an assertion, so the holdout may import from here: starting a process is not judging
one. The name checks are refusals about this harness's own configuration, never verdicts
about the product. Everything this file does is on the builder's side of the wall, and the
credentials here are fixtures, not secrets.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NAMESPACE = "s64_test_"
MAX_NAME_BYTES = 63  # PostgreSQL silently truncates identifiers longer than this
NAME_PATTERN = re.compile(rf"^{NAMESPACE}[a-z0-9_]+$")

# The legacy shared names, kept here as the values that are now REFUSED rather than as
# defaults. Falling back to one of them is the collision D-005 exists to prevent.
VALIDATION_DB = "s64_validation"
UNIT_DB = "s64_unit"
MAINTENANCE_DBS = ("postgres", "s64")

PG = {"host": "127.0.0.1", "port": 5434, "user": "s64", "password": "s64"}

TENANT_ID = "5f1c9d2e-0a44-4c8b-9f31-7d2e6a4b8c10"
TOKEN = "s64-validation-token"


def database_url(dbname: str) -> str:
    return f"postgresql+psycopg://{PG['user']}:{PG['password']}@{PG['host']}:{PG['port']}/{dbname}"


def check_database_name(var: str, name: str | None) -> str:
    """One required test database name, or a refusal that names the variable.

    Pure by design: it reads no environment, opens no connection, and imports nothing heavy.
    Every rule runs before the bootstrap touches the server, so a typo cannot create or
    migrate a database nobody asked for.
    """
    if name is None or not name.strip():
        raise SystemExit(
            f"{var} is not set. Export two distinct test database names in the {NAMESPACE}* "
            f"namespace, for example {NAMESPACE}validation and {NAMESPACE}unit; this harness "
            f"creates and migrates them. See harness/README.md.")
    if name != name.strip():
        raise SystemExit(f"{var}={name!r} has surrounding whitespace.")
    size = len(name.encode("utf-8"))
    if size > MAX_NAME_BYTES:
        raise SystemExit(
            f"{var}={name!r} is {size} bytes; PostgreSQL identifiers are at most {MAX_NAME_BYTES}.")
    if not NAME_PATTERN.fullmatch(name):
        raise SystemExit(
            f"{var}={name!r} is not a lowercase ASCII name in the {NAMESPACE}* namespace "
            f"(letters, digits and underscores). A DSN, a quoted name, or any other "
            f"database is refused.")
    if name in (VALIDATION_DB, UNIT_DB, *MAINTENANCE_DBS):
        raise SystemExit(
            f"{var}={name!r} is a legacy shared database. The harness refuses it and has no "
            f"shared fallback; choose a name in the {NAMESPACE}* namespace.")
    return name


def select_database(var: str, env: dict | None = None) -> str:
    """The validated name of one required target, read from `env` (default: this process)."""
    source = os.environ if env is None else env
    return check_database_name(var, source.get(var))


def select_database_names(env: dict | None = None) -> tuple[str, str]:
    """Both required names, validated together and required to differ."""
    validation_db = select_database("S64_VALIDATION_DB", env)
    unit_db = select_database("S64_UNIT_DB", env)
    if unit_db == validation_db:
        raise SystemExit(
            f"S64_UNIT_DB and S64_VALIDATION_DB are the same database ({unit_db!r}). The unit "
            f"rung and the served app must not share one database.")
    return validation_db, unit_db


# Resolved once, so the server and the evidence readers cannot drift apart: `e2e.py` and the
# holdout import this same name. Importing the module reads this one variable and opens no
# connection.
DSN = database_url(select_database("S64_VALIDATION_DB"))


def token_map() -> dict[str, str]:
    """The app's token -> tenant map, hashed exactly as the auth dependency hashes it."""
    return {hashlib.sha256(TOKEN.encode()).hexdigest(): TENANT_ID}


def _connect(dbname: str):
    import psycopg

    return psycopg.connect(host=PG["host"], port=PG["port"], user=PG["user"],
                           password=PG["password"], dbname=dbname, autocommit=True)


def ensure_database(dbname: str) -> None:
    import psycopg
    from psycopg import sql

    last: Exception | None = None
    for maintenance in MAINTENANCE_DBS:
        try:
            with _connect(maintenance) as conn:
                exists = conn.execute("SELECT 1 FROM pg_database WHERE datname = %s",
                                      (dbname,)).fetchone()
                if not exists:
                    conn.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(dbname)))
                    print(f"  created database {dbname}", flush=True)
            return
        except psycopg.Error as e:
            last = e
    raise SystemExit(
        f"could not reach Postgres on {PG['host']}:{PG['port']} to prepare "
        f"{dbname}: {last}. Start the shared container with "
        f"`docker compose up -d postgres` from the repository root.")


def migrate(dsn: str) -> None:
    env = {**os.environ, "DATABASE_URL": dsn}
    p = subprocess.run(["uv", "run", "alembic", "upgrade", "head"], cwd=ROOT, env=env,
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"alembic upgrade head failed for {dsn.rsplit('/', 1)[-1]}:\n"
                         f"{p.stdout}\n{p.stderr}")


def prepare_database(var: str, dbname: str) -> str:
    """Create and migrate ONE selected database, and return its DSN.

    The single bootstrap for both targets: the runtime target and the unit rung's target get
    the same create-and-migrate mechanics, and neither is ever dropped, truncated or
    downgraded.
    """
    check_database_name(var, dbname)
    dsn = database_url(dbname)
    ensure_database(dbname)
    migrate(dsn)
    return dsn


def seed_tenant(dbname: str) -> None:
    with _connect(dbname) as conn:
        conn.execute("INSERT INTO tenant (id, name) VALUES (%s, %s) ON CONFLICT (id) DO NOTHING",
                     (TENANT_ID, "Validation Tenant"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, required=True)
    args = ap.parse_args()

    # Both required names are validated before either database is prepared, so running this
    # module directly refuses a missing, invalid or equal pair before it touches the server.
    validation_db, _unit_db = select_database_names()
    prepare_database("S64_VALIDATION_DB", validation_db)
    seed_tenant(validation_db)

    os.environ["DATABASE_URL"] = DSN
    os.environ["S64_TENANT_TOKENS"] = json.dumps(token_map())
    os.environ.setdefault("S64_ARTIFACT_ROOT", str(ROOT / ".factory" / "runs" / "artifacts"))
    sys.path.insert(0, str(ROOT / "src"))

    import uvicorn

    from s64_lead_engine.app import app

    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")


if __name__ == "__main__":
    main()
