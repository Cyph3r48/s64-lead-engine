"""Focused tests for the harness database selection and the unit-test bootstrap.

No database, no live process, no network. The bootstrap's connection helper and its alembic
subprocess are replaced in every test that could reach them, so an accidental connection
fails the test instead of opening one. Names are supplied through explicit mappings or a
child process environment, never by mutating this process's environment for the refusal cases.

Two required names, both in the `s64_test_*` namespace, keep the gate off the shared dev
database and off every other worktree's database (AGENTS.md, D-005).
"""

from __future__ import annotations

import importlib
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
HARNESS = ROOT / "harness"
sys.path.insert(0, str(HARNESS))

VALIDATION_NAME = "s64_test_validation"
UNIT_NAME = "s64_test_unit"
VALID = {"S64_VALIDATION_DB": VALIDATION_NAME, "S64_UNIT_DB": UNIT_NAME}

# Every one of these must be refused before a connection is opened.
BAD_NAMES = [
    "",                                       # empty
    "s64_test_",                              # nothing after the namespace
    "s64_test_Chat",                          # mixed case
    "s64_test_has space",                     # whitespace inside
    " s64_test_padded ",                      # surrounding whitespace
    "s64_test_quote'",                        # quote
    's64_test_quote"',                        # double quote
    "postgresql://localhost:5434/s64_test_x",  # URI instead of a name
    "s64_test_x; DROP TABLE lead",            # statement
    "another_test_db",                        # outside the dedicated namespace
    "s64",                                    # legacy dev database
    "postgres",                               # maintenance database
    "s64_validation",                         # legacy harness database
    "s64_0002",                               # legacy per-worktree database
    "s64_test_" + "x" * 60,                   # 69 bytes, over PostgreSQL's 63
    "s64_test_" + "\u00e9",                   # non-ASCII
]


class _FakeCursor:
    def __init__(self, log):
        self.log = log

    def fetchone(self):
        return None  # the database does not exist yet


class _FakeConnection:
    def __init__(self, log, dbname):
        self.log, self.dbname = log, dbname

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def execute(self, sql, params=None):
        self.log.append(("sql", str(sql), params))
        return _FakeCursor(self.log)


class _FakeCompleted:
    returncode = 0


@pytest.fixture()
def bootstrap(monkeypatch):
    """The bootstrap module with a valid environment and both side effects made fatal."""
    for key, value in VALID.items():
        monkeypatch.setenv(key, value)
    module = importlib.reload(importlib.import_module("serve_for_e2e"))

    def fatal(*args, **kwargs):
        raise AssertionError(f"a database side effect was attempted: {args} {kwargs}")

    monkeypatch.setattr(module, "_connect", fatal)
    monkeypatch.setattr(module.subprocess, "run", fatal)
    return module


def test_import_opens_no_connection_and_creates_nothing():
    """Importing the bootstrap must not reach the server, even for a database that is absent."""
    child = subprocess.run(
        [sys.executable, "-c", "import sys; sys.path.insert(0, 'harness'); "
                               "import serve_for_e2e as s; print(s.DSN)"],
        cwd=ROOT, capture_output=True, text=True,
        env={"PATH": "/usr/bin:/bin", "S64_VALIDATION_DB": "s64_test_absent_on_purpose"},
    )
    # A connection attempt to this name would fail and a bootstrap would print a creation line.
    assert child.returncode == 0, child.stderr
    assert "created database" not in child.stdout
    assert child.stdout.strip().endswith("/s64_test_absent_on_purpose")


def test_runtime_target_follows_the_selected_validation_name():
    """The exported DSN is the selected database, not a hardcoded one."""
    child = subprocess.run(
        [sys.executable, "-c", "import sys; sys.path.insert(0, 'harness'); "
                               "import serve_for_e2e as s; print(s.DSN)"],
        cwd=ROOT, capture_output=True, text=True,
        env={"PATH": "/usr/bin:/bin", "S64_VALIDATION_DB": "s64_test_alpha"},
    )
    assert child.returncode == 0, child.stderr
    assert child.stdout.strip().endswith("/s64_test_alpha"), child.stdout


def test_missing_name_is_refused_with_setup_instructions():
    child = subprocess.run(
        [sys.executable, "-c", "import sys; sys.path.insert(0, 'harness'); "
                               "import serve_for_e2e as s; print(s.DSN)"],
        cwd=ROOT, capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"},
    )
    assert child.returncode != 0
    assert "S64_VALIDATION_DB" in (child.stdout + child.stderr)
    assert "s64_test_" in (child.stdout + child.stderr)


def test_both_names_are_required_and_must_differ(bootstrap):
    assert bootstrap.select_database_names(dict(VALID)) == (VALIDATION_NAME, UNIT_NAME)

    with pytest.raises(SystemExit) as missing:
        bootstrap.select_database_names({"S64_UNIT_DB": UNIT_NAME})
    assert "S64_VALIDATION_DB" in str(missing.value)

    with pytest.raises(SystemExit) as half:
        bootstrap.select_database_names({"S64_VALIDATION_DB": VALIDATION_NAME})
    assert "S64_UNIT_DB" in str(half.value)

    with pytest.raises(SystemExit) as equal:
        bootstrap.select_database_names({"S64_VALIDATION_DB": UNIT_NAME, "S64_UNIT_DB": UNIT_NAME})
    assert "same" in str(equal.value)


@pytest.mark.parametrize("name", BAD_NAMES)
def test_an_unsafe_name_is_refused_before_any_connection(bootstrap, name):
    """`_connect` is fatal here, so a refusal has to happen before the bootstrap runs."""
    with pytest.raises(SystemExit) as refusal:
        bootstrap.prepare_database("S64_UNIT_DB", name)
    assert str(refusal.value).strip()


def test_unit_preparation_precedes_the_unit_command(monkeypatch):
    """The unit database is prepared, and its DSN exported, before pytest is executed."""
    ci = importlib.reload(importlib.import_module("ci"))
    order: list[str] = []
    seen: dict[str, str | None] = {}
    dsn = "postgresql+psycopg://s64:s64@127.0.0.1:5434/s64_test_unit"

    def fake_run(step, cmd, timeout=300):
        order.append(step)
        if step == "unit":
            seen["dsn"] = os.environ.get("S64_TEST_DATABASE_URL")
        return 0, "1 passed"

    def fake_prepare():
        order.append("prepare")
        return dsn

    monkeypatch.setattr(ci, "QUICK", True)
    monkeypatch.setattr(ci, "run", fake_run)
    monkeypatch.setattr(ci, "prepare_unit_database", fake_prepare)
    monkeypatch.setenv("S64_TEST_DATABASE_URL", "not-the-prepared-dsn")

    assert ci.main() == 0
    assert order == ["static", "prepare", "unit"]
    assert seen["dsn"] == dsn


def test_the_gate_prepares_the_unit_target_named_by_the_environment(bootstrap, monkeypatch):
    """The real ci.py path resolves and prepares the selected unit database, with no server."""
    ci = importlib.reload(importlib.import_module("ci"))
    log: list[tuple] = []
    runs: list[tuple] = []
    monkeypatch.setattr(bootstrap, "_connect", lambda dbname: _FakeConnection(log, dbname))
    monkeypatch.setattr(bootstrap.subprocess, "run",
                        lambda argv, **kwargs: (runs.append((list(argv), kwargs)), _FakeCompleted())[1])
    monkeypatch.setenv("S64_UNIT_DB", "s64_test_unit_alt")

    dsn = ci.prepare_unit_database()

    assert dsn == bootstrap.database_url("s64_test_unit_alt")
    assert any("CREATE DATABASE" in entry[1] for entry in log if entry[0] == "sql")
    assert len(runs) == 1 and runs[0][1]["env"]["DATABASE_URL"] == dsn


def test_the_gate_refuses_a_shared_name_as_configuration_without_connecting(
        bootstrap, monkeypatch, capsys):
    """A legacy shared name stops the gate before the unit command and before any connection."""
    ci = importlib.reload(importlib.import_module("ci"))
    ran: list[str] = []
    monkeypatch.setattr(ci, "QUICK", True)
    monkeypatch.setattr(ci, "run", lambda step, cmd, timeout=300: (ran.append(step), (0, "1 passed"))[1])
    monkeypatch.setenv("S64_UNIT_DB", "s64")  # the legacy shared database

    assert ci.main() == 1
    assert ran == ["static"], "the unit command must not run against a refused name"
    assert "GATE_FAILED: config" in capsys.readouterr().out


def _arm_entrypoint(bootstrap, monkeypatch, connections, runs):
    """Record every database side effect, then refuse it.

    Recording alone would let a regression that prepares, migrates or seeds before validating
    the pair continue into the real `uvicorn.run` call. Raising after recording fails the test
    at the first forbidden operation, before any server import or start.
    """
    def forbid_connection(dbname):
        connections.append(dbname)
        raise AssertionError("the entrypoint connected before validating the pair")

    def forbid_seed(dbname):
        connections.append(f"seed:{dbname}")
        raise AssertionError("the entrypoint seeded before validating the pair")

    def forbid_migration(argv, **kwargs):
        runs.append((list(argv), kwargs))
        raise AssertionError("the entrypoint migrated before validating the pair")

    monkeypatch.setattr(bootstrap, "_connect", forbid_connection)
    monkeypatch.setattr(bootstrap, "seed_tenant", forbid_seed)
    monkeypatch.setattr(bootstrap.subprocess, "run", forbid_migration)
    monkeypatch.setattr(sys, "argv", ["serve_for_e2e.py", "--port", "0"])


@pytest.mark.parametrize("case,expected", [
    ("missing", "S64_UNIT_DB"),        # nobody selected the unit target
    ("invalid", "S64_UNIT_DB"),        # the unit target is the legacy shared database
    ("equal", "same"),                # both targets are one database
])
def test_runtime_entrypoint_refuses_a_bad_pair_before_any_database_work(
        bootstrap, monkeypatch, case, expected):
    """The bootstrap CLI validates BOTH names before it prepares or seeds anything."""
    connections: list[str] = []
    runs: list[tuple] = []
    _arm_entrypoint(bootstrap, monkeypatch, connections, runs)
    if case == "missing":
        monkeypatch.delenv("S64_UNIT_DB", raising=False)
    elif case == "invalid":
        monkeypatch.setenv("S64_UNIT_DB", "s64")
    else:
        monkeypatch.setenv("S64_UNIT_DB", VALIDATION_NAME)

    with pytest.raises(SystemExit) as refusal:
        bootstrap.main()

    assert expected in str(refusal.value)
    # The validation name is valid in every case above, and it still must not be prepared.
    assert connections == [] and runs == []


def test_a_name_of_exactly_the_maximum_length_is_allowed(bootstrap):
    name = "s64_test_" + "x" * (63 - len("s64_test_"))
    assert len(name.encode()) == 63
    assert bootstrap.select_database_names({"S64_VALIDATION_DB": name, "S64_UNIT_DB": UNIT_NAME})[0] == name


def test_consistent_dsns_and_no_destructive_sql(bootstrap, monkeypatch):
    log: list[tuple] = []
    runs: list[tuple] = []

    def connect(dbname):
        return _FakeConnection(log, dbname)

    def record(argv, **kwargs):
        runs.append((list(argv), kwargs))
        return _FakeCompleted()

    monkeypatch.setattr(bootstrap, "_connect", connect)
    monkeypatch.setattr(bootstrap.subprocess, "run", record)

    first = bootstrap.prepare_database("S64_UNIT_DB", UNIT_NAME)
    second = bootstrap.prepare_database("S64_UNIT_DB", UNIT_NAME)

    assert first == second == bootstrap.database_url(UNIT_NAME)
    assert first.endswith(f"/{UNIT_NAME}")
    assert bootstrap.database_url(VALIDATION_NAME) != first

    sql = [entry for entry in log if entry[0] == "sql"]
    assert any("CREATE DATABASE" in statement for _, statement, _ in sql)
    assert len(runs) == 2 and all(argv[1:4] == ["run", "alembic", "upgrade"] for argv, _ in runs)
    assert all(kwargs["env"]["DATABASE_URL"] == first for _, kwargs in runs)

    destructive = ("DROP", "TRUNCATE", "DOWNGRADE")
    assert not any(word in statement.upper() for _, statement, _ in sql for word in destructive)
    assert not any(word in " ".join(argv).upper() for argv, _ in runs for word in destructive)
    # The unit database is created and migrated only. Seeding the fixture tenant belongs to
    # the runtime bootstrap, which seeds its own selected database and nobody else's.
    assert not any("tenant" in statement.lower() for _, statement, _ in sql)
