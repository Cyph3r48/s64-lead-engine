"""Mocked lifecycle tests for the HTTP driver's child process.

No real socket, port, server, process or database is touched: port selection, `Popen`, and
the health probe are all replaced, and the fake process records every `terminate`, `kill`
and `wait` call it receives.

WHY THIS EXISTS. A child that never becomes healthy used to keep running, because Python
does not call `__exit__` when `__enter__` raises. The gate then reported a failed lap and
left a server holding the port, which poisons every later lap on the same machine. The
teardown path also killed without waiting, so a child that ignored SIGTERM stayed
unreaped.
"""

from __future__ import annotations

import importlib
import io
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
HARNESS = ROOT / "harness"
sys.path.insert(0, str(HARNESS))

appproc = importlib.import_module("appproc")

START = ".venv/bin/python harness/serve_for_e2e.py --port {port}"


class FakeProcess:
    """A `Popen` stand-in that records the lifecycle calls it receives."""

    def __init__(self, *, already_exited: int | None = None, ignore_terminate: bool = False):
        self.argv: list[str] | None = None
        self.returncode = already_exited
        self.stdout = io.StringIO("mocked child output")
        self.terminated = False
        self.killed = False
        self.waits: list[float | None] = []
        self.ignore_terminate = ignore_terminate

    def spawn(self, argv, **kwargs):
        self.argv = list(argv)
        return self

    def poll(self):
        return self.returncode

    def terminate(self):
        self.terminated = True

    def kill(self):
        self.killed = True
        self.returncode = -9

    def wait(self, timeout=None):
        self.waits.append(timeout)
        if self.ignore_terminate and not self.killed:
            raise subprocess.TimeoutExpired(cmd="server", timeout=timeout)
        self.returncode = 0
        return 0


def offline_get(*args, **kwargs):
    """The health probe, replaced so no socket is ever opened."""
    raise OSError("mocked: nothing is listening")


def build_app(monkeypatch, *, boot_timeout_s: int = 0, returncode: int | None = None):
    """An HttpApp with a fixed port and a fake child, over a mocked health probe."""
    process = FakeProcess()
    process.returncode = returncode
    monkeypatch.setattr(appproc, "_free_port", lambda: 43210)
    monkeypatch.setattr(appproc.subprocess, "Popen", process.spawn)
    monkeypatch.setattr(appproc.HttpApp, "get", offline_get)
    app = appproc.HttpApp({"http": {"start": START, "boot_timeout_s": boot_timeout_s}})
    return app, process


@pytest.fixture()
def http_app(monkeypatch):
    return build_app(monkeypatch)


def test_a_missing_start_command_fails_before_spawning(monkeypatch):
    process = FakeProcess()
    monkeypatch.setattr(appproc, "_free_port", lambda: 43210)
    monkeypatch.setattr(appproc.subprocess, "Popen", process.spawn)

    with pytest.raises(appproc.AppDidNotStart):
        appproc.HttpApp({"http": {"boot_timeout_s": 0}}).__enter__()

    assert process.argv is None, "there is no child, so there is nothing to clean up"


def test_a_child_that_dies_during_boot_is_cleaned_up_and_the_error_propagates(monkeypatch):
    # boot_timeout_s=1 so the health loop runs at least once and sees the dead child.
    app, process = build_app(monkeypatch, boot_timeout_s=1, returncode=3)
    teardowns: list[tuple] = []
    teardown = app.__exit__
    monkeypatch.setattr(app, "__exit__", lambda *exc: (teardowns.append(exc), teardown(*exc))[1])

    with pytest.raises(appproc.AppDidNotStart) as failure:
        app.__enter__()

    assert "exited with 3" in str(failure.value), "the original startup error must survive cleanup"
    assert teardowns, "the teardown must run before the failure is propagated"
    # The child had already exited, so the teardown's poll reaped it: nothing to terminate there.
    assert process.returncode == 3 and not process.terminated


def test_a_child_that_never_answers_is_cleaned_up_and_the_error_propagates(http_app):
    app, process = http_app  # boot_timeout_s=0: the deadline is already past, no probe happens

    with pytest.raises(appproc.AppDidNotStart) as failure:
        app.__enter__()

    assert "never became healthy" in str(failure.value)
    assert process.terminated and process.waits


def test_a_healthy_child_is_terminated_and_waited_for_on_exit(http_app, monkeypatch, capsys):
    app, process = http_app
    monkeypatch.setattr(app, "_await_health", lambda: None)

    with app:
        assert not process.terminated, "a healthy context keeps its child alive"

    assert "APP_STARTED" in capsys.readouterr().out
    assert process.terminated and not process.killed
    assert process.waits == [10], "the normal path waits with the existing timeout and does not kill"


def test_an_already_exited_child_is_not_terminated_again(http_app, monkeypatch):
    app, process = http_app
    monkeypatch.setattr(app, "_await_health", lambda: None)

    with app:
        process.returncode = 0  # the child exits while the context body runs

    assert not process.terminated and not process.killed and process.waits == []


def test_a_child_that_ignores_terminate_is_killed_and_reaped(http_app, monkeypatch):
    app, process = http_app
    process.ignore_terminate = True
    monkeypatch.setattr(app, "_await_health", lambda: None)

    with app:
        pass

    assert process.terminated and process.killed
    assert process.waits == [10, None], "kill must be followed by a wait, or the child is never reaped"
