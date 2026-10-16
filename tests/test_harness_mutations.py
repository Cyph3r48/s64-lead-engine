"""Control tests for the mutation runner's result attribution.

No defect definition, floor, held scenario, real gate, process, provider or database is
touched here. The inner gate is replaced by synthetic result objects and the defect set is a
synthetic file in a temporary directory, so these tests judge only the attribution rule.

WHY THIS EXISTS. The runner used to count any nonzero inner result as a caught defect. A
configuration refusal, a failed launch, a timeout, or a pytest setup error is not a
detection: counting it hands the gate free credit for a mutation nobody found.
"""

from __future__ import annotations

import importlib
import json
import subprocess
import sys
import types
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness" / "mutations"))

run = importlib.import_module("run")

CAUGHT = [
    # Ruff's default output: a rule code above an arrow location, closed by a summary.
    ("static", (1, "GATE_FAILED: static\n"
                   "F401 [*] `os` imported but unused\n"
                   " --> src/s64_lead_engine/app.py:3:12\n"
                   "  |\n"
                   "3 | import os\n"
                   "  |            ^^\n"
                   "Found 1 error.\n"
                   "[*] 1 fixable with the `--fix` option.")),
    # Ruff's concise output shape.
    ("static", (1, "GATE_FAILED: static\nsrc/x.py:3:12: F401 `os` imported but unused\nFound 2 errors.")),
    # Pytest's short summary line for a real assertion failure.
    ("unit", (1, "GATE_FAILED: unit\n"
                 "FAILED tests/test_journey.py::test_journey_publishes_lead_with_resolvable_evidence"
                 " - AssertionError: assert 0 == 1\n"
                 "1 failed, 9 passed in 2.31s")),
    # A failed-count summary with no FAILED line is still a rejection.
    ("unit", (1, "GATE_FAILED: unit\ncaptured stdout of the failing case\n1 failed in 0.53s")),
    # The public E2E check line, after the app started and earlier checks passed.
    ("e2e", (1, "APP_STARTED port=41999\n"
                "  ok    health reports a working app, not just an open port\n"
                "  FAIL  the campaign is created  status=500\n"
                "GATE_FAILED: e2e")),
    # Held rejection needs the explicit zero error count beside the assertion evidence.
    ("holdout", (1, "  HOLDOUT_FAIL  synthetic_case expected 0 published, got 1\n"
                    "HOLDOUT_ERRORS=0\n"
                    "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=1\nGATE_FAILED: holdout")),
    ("holdout", (1, "HOLDOUT_ERRORS=0\n  HOLDOUT_FAILED scenarios=6 assertions=21 failures=1\n"
                    "GATE_FAILED: holdout")),
    # Every published report carries the same zero count, and multi-digit positives still count.
    ("holdout", (1, "HOLDOUT_ERRORS=0\n  HOLDOUT_FAILED scenarios=6 assertions=210 failures=12\n"
                    "GATE_FAILED: holdout")),
    ("holdout", (1, "  HOLDOUT_FAIL  first case\nHOLDOUT_ERRORS=0\n"
                    "  HOLDOUT_FAILED scenarios=3 assertions=10 failures=1\n"
                    "  HOLDOUT_FAIL  second case\nHOLDOUT_ERRORS=0\n"
                    "  HOLDOUT_FAILED scenarios=3 assertions=11 failures=1\nGATE_FAILED: holdout")),
    # Multi-digit positive counts for the other stages are unchanged.
    ("static", (1, "GATE_FAILED: static\nsrc/x.py:3:12: F401 `os` imported but unused\nFound 12 errors.")),
    ("unit", (1, "GATE_FAILED: unit\n12 failed in 3.40s")),
]

INVALID = [
    ("config refusal", (1, "HARNESS_START\nGATE_FAILED: config\nS64_UNIT_DB is not set")),
    ("no attribution", (1, "Traceback (most recent call last):\nAppDidNotStart: never became healthy")),
    ("unit rung timeout", (1, "GATE_FAILED: unit\nTIMEOUT after 300s")),
    ("e2e timeout", (124, "E2E_TIMEOUT after 300s - the journey never returned.\nGATE_FAILED: e2e")),
    ("launch failure", (1, "GATE_FAILED: static\ncould not run 'uv': No such file or directory")),
    # Unknown diagnostics for each stage a mutation is meant to be caught by.
    ("static without rejection evidence", (1, "GATE_FAILED: static\nsomething nobody recognizes")),
    ("unit without rejection evidence", (1, "GATE_FAILED: unit\nsomething nobody recognizes")),
    ("e2e without rejection evidence", (1, "GATE_FAILED: e2e\nsomething nobody recognizes")),
    ("holdout without rejection evidence", (1, "GATE_FAILED: holdout\nsomething nobody recognizes")),
    ("ruff summary without a diagnostic", (1, "GATE_FAILED: static\nFound 1 error.")),
    # Zero counts are a clean run, never a rejection.
    ("zero failed count", (1, "GATE_FAILED: unit\n0 failed in 0.01s")),
    ("zero ruff errors beside a diagnostic", (1, "GATE_FAILED: static\n"
                                                    "src/x.py:3:12: F401 `os` imported but unused\n"
                                                    "Found 0 errors.")),
    ("zero held failures", (1, "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=0\n"
                                "GATE_FAILED: holdout")),
    # Malformed or prefix-only held markers carry no rejection.
    ("held marker without detail", (1, "  HOLDOUT_FAIL\nGATE_FAILED: holdout")),
    ("held marker used as a prefix", (1, "  HOLDOUT_FAILgarbage\nGATE_FAILED: holdout")),
    ("held summary without counts", (1, "  HOLDOUT_FAILED\nGATE_FAILED: holdout")),
    ("held summary with an unparsable count", (1, "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=-1\n"
                                                  "GATE_FAILED: holdout")),
    ("pytest collected nothing", (1, "GATE_FAILED: unit\nUNIT_ERROR: the runner reported 0 tests")),
    ("pytest collection error", (1, "GATE_FAILED: unit\nERROR collecting tests/test_x.py")),
    ("pytest setup error", (1, "GATE_FAILED: unit\n"
                               "ERROR at setup of test_journey_publishes_lead\n"
                               "1 error in 0.42s")),
    ("setup error reported without a count", (1, "GATE_FAILED: unit\nERROR at setup of test_x")),
    ("mixed failure and setup error", (1, "GATE_FAILED: unit\n"
                                          "FAILED tests/test_skeleton.py::test_health_returns_known_body\n"
                                          "ERROR at setup of test_journey_publishes_lead\n"
                                          "1 failed, 1 error in 0.51s")),
    ("pytest internal error", (1, "GATE_FAILED: unit\nINTERNALERROR> AssertionError")),
    # Held evidence alone is not enough: the error count must be present, canonical and zero.
    ("held count absent", (1, "  HOLDOUT_FAIL  synthetic_case expected 0 published, got 1\n"
                              "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=1\n"
                              "GATE_FAILED: holdout")),
    ("held setup error counted", (1, "  HOLDOUT_FAIL  synthetic_case raised UnknownSetupError: unavailable\n"
                                     "HOLDOUT_ERRORS=1\n"
                                     "  HOLDOUT_FAILED scenarios=1 assertions=0 failures=1\n"
                                     "GATE_FAILED: holdout")),
    ("held assertion failure beside an error", (1, "  HOLDOUT_FAIL  synthetic_case expected 1 published\n"
                                                  "HOLDOUT_ERRORS=2\n"
                                                  "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=1\n"
                                                  "GATE_FAILED: holdout")),
    ("held uncaught unknown exception", (1, "Traceback (most recent call last):\n"
                                            "  File held.py, line 1, in module\n"
                                            "UnknownSetupError: unavailable\nGATE_FAILED: holdout")),
    ("held count malformed", (1, "HOLDOUT_ERRORS=zero\n"
                                 "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=1\n"
                                 "GATE_FAILED: holdout")),
    ("held count empty", (1, "HOLDOUT_ERRORS=\n"
                             "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=1\n"
                             "GATE_FAILED: holdout")),
    ("held count not an integer", (1, "HOLDOUT_ERRORS=0.0\n"
                                      "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=1\n"
                                      "GATE_FAILED: holdout")),
    ("held count with leading zeros", (1, "HOLDOUT_ERRORS=00\n"
                                          "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=1\n"
                                          "GATE_FAILED: holdout")),
    ("held counts disagree", (1, "HOLDOUT_ERRORS=0\n"
                                 "  HOLDOUT_FAILED scenarios=3 assertions=10 failures=1\n"
                                 "HOLDOUT_ERRORS=1\n"
                                 "  HOLDOUT_FAILED scenarios=3 assertions=11 failures=1\n"
                                 "GATE_FAILED: holdout")),
    ("held truncation keeps a nonzero final count", (1, "rors=0\n"
                                                        "  HOLDOUT_FAIL  later case raised UnknownSetupError\n"
                                                        "HOLDOUT_ERRORS=3\n"
                                                        "  HOLDOUT_FAILED scenarios=6 assertions=21 failures=2\n"
                                                        "GATE_FAILED: holdout")),
    ("unknown stage", (1, "GATE_FAILED: gate")),
    ("ambiguous stages", (1, "GATE_FAILED: unit\nGATE_FAILED: config")),
    ("killed by a signal", (-9, "")),
]


def synthetic_defects(tmp_path: Path, count: int) -> Path:
    """A synthetic defect set. Never the real one: shapes and ids only."""
    path = tmp_path / "synthetic-defects.json"
    path.write_text(json.dumps({"defects": [
        {"id": f"synthetic-{index:02d}", "file": "src/synthetic.py", "find": "a", "replace": "b",
         "why": "synthetic fixture, not a real defect"}
        for index in range(count)
    ]}), encoding="utf-8")
    return path


def arm_runner(monkeypatch, tmp_path, verdicts):
    """Point the runner at synthetic defects and synthetic inner-gate results."""
    replies = iter(verdicts)
    monkeypatch.setattr(run, "DEFECTS", synthetic_defects(tmp_path, len(verdicts)))
    monkeypatch.setattr(run, "build_copy", lambda dest: None)
    monkeypatch.setattr(run, "apply", lambda dest, defect: True)
    monkeypatch.setattr(run.subprocess, "run", lambda *args, **kwargs: (
        lambda rc, out: types.SimpleNamespace(returncode=rc, stdout=out, stderr=""))(*next(replies)))


@pytest.mark.parametrize("step,result", CAUGHT)
def test_a_judgement_rejection_is_counted_as_a_catch(step, result):
    assert run.classify(*result) == ("caught", step)


@pytest.mark.parametrize("reason,result", INVALID)
def test_a_broken_environment_is_never_counted(reason, result):
    outcome, detail = run.classify(*result)
    assert outcome == "invalid", f"{reason} must not be credited as a detection ({detail})"


def test_a_held_count_of_zero_is_required_for_held_credit():
    """The held stage is the only one whose evidence needs a second, independent diagnostic."""
    assert run.classify(1, "HOLDOUT_ERRORS=0\n  HOLDOUT_FAILED scenarios=1 assertions=0 failures=1\n"
                           "GATE_FAILED: holdout") == ("caught", "holdout")
    assert run.classify(1, "  HOLDOUT_FAILED scenarios=1 assertions=0 failures=1\n"
                           "GATE_FAILED: holdout")[0] == "invalid"
    assert run.classify(1, "HOLDOUT_ERRORS=1\n  HOLDOUT_FAILED scenarios=1 assertions=0 failures=1\n"
                           "GATE_FAILED: holdout")[0] == "invalid"


def test_a_green_inner_gate_is_an_escape():
    assert run.classify(0, "GATE_OK mode=full") == ("escaped", "")


def test_only_judgement_rejections_reach_the_caught_count(tmp_path, monkeypatch, capsys):
    verdicts = [result for _, result in CAUGHT] + [result for _, result in INVALID] + [(0, "GATE_OK")]
    arm_runner(monkeypatch, tmp_path, verdicts)

    assert run.main() == 1, "an invalid or escaped result must fail the whole run"

    out = capsys.readouterr().out
    assert f"MUTATIONS_TOTAL={len(verdicts)}" in out
    assert f"MUTATIONS_CAUGHT={len(CAUGHT)}" in out
    assert f"MUTATIONS_INVALID={len(INVALID)}" in out
    assert "MUTATIONS_NOT_INJECTED=0" in out
    assert "MUTATIONS_OK" not in out
    for step in ("static", "unit", "e2e", "holdout"):
        assert f"by {step}" in out
    assert len([line for line in out.splitlines() if line.strip().startswith("INVALID")]) == len(INVALID)
    assert len([line for line in out.splitlines() if line.strip().startswith("ESCAPED")]) == 1


def test_an_all_invalid_run_reports_no_catch(tmp_path, monkeypatch, capsys):
    verdicts = [result for _, result in INVALID]
    arm_runner(monkeypatch, tmp_path, verdicts)

    assert run.main() == 1
    out = capsys.readouterr().out
    assert "MUTATIONS_CAUGHT=0" in out
    assert f"MUTATIONS_INVALID={len(verdicts)}" in out
    assert "MUTATIONS_FAILED" in out


def test_a_gate_that_never_returns_is_invalid(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(run, "DEFECTS", synthetic_defects(tmp_path, 1))
    monkeypatch.setattr(run, "build_copy", lambda dest: None)
    monkeypatch.setattr(run, "apply", lambda dest, defect: True)

    def never_returns(*args, **kwargs):
        raise subprocess.TimeoutExpired(cmd="gate", timeout=600)

    monkeypatch.setattr(run.subprocess, "run", never_returns)

    assert run.main() == 1, "a hung gate must not crash the runner or count as a catch"
    out = capsys.readouterr().out
    assert "MUTATIONS_CAUGHT=0" in out and "MUTATIONS_INVALID=1" in out


def test_an_anchor_that_is_missing_still_fails_without_running_the_gate(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(run, "DEFECTS", synthetic_defects(tmp_path, 2))
    monkeypatch.setattr(run, "build_copy", lambda dest: None)
    monkeypatch.setattr(run, "apply", lambda dest, defect: False)

    def gate_must_not_run(*args, **kwargs):
        raise AssertionError("a defect whose anchor is missing must not run the gate")

    monkeypatch.setattr(run.subprocess, "run", gate_must_not_run)

    assert run.main() == 1
    out = capsys.readouterr().out
    assert "MUTATIONS_NOT_INJECTED=2" in out and "MUTATIONS_CAUGHT=0" in out
