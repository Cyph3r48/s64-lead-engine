#!/usr/bin/env python3
"""MUTATION TESTING. Break the software on purpose and require the gate to notice.

    python harness/mutations/run.py

THE ONLY THING THAT MEASURES YOUR HARNESS RATHER THAN YOUR CODE.

Everything else in the gate answers "is this build good?". This answers "would this gate
know if it were not?" - and they are completely different questions. A gate that has
never failed is a gate nobody has tested, and until you run this you do not have evidence
that any of your checks can fail at all.

HOW IT WORKS. For each defect: copy the repo to a temp dir, apply one textual mutation to
real source, run the gate there, and require it to go RED. A mutation the gate misses is
a class of bug that can currently merge unreviewed.

A NONZERO RESULT IS NOT EVIDENCE OF DETECTION. Only a judgement rung can reject a build for the
right reason, and only when it can name what it rejected: a Ruff rule diagnostic with a
diagnostic summary, a pytest FAILED case or failed-count summary, the public E2E `FAIL` line, or
the public held-assertion marker beside an explicit `HOLDOUT_ERRORS=0` count. A configuration
refusal, a failed launch, a timeout, a suite
that broke before it could judge, an ambiguous report, or any result whose failure nobody can
attribute is INVALID: it does not increment `caught`, and it fails the run. Fail closed, because
crediting a broken environment is free credit for a mutation that nobody found.

WHAT MAKES A GOOD DEFECT. Not typos - the compiler finds those. Aim at the seams where
your checks are weakest:

  * an invariant quietly inverted (a comparison flipped, a guard removed)
  * a value that stops changing (a counter that no longer increments)
  * an output that becomes constant (always the same code, always success)
  * an error path that silently succeeds
  * a value that is right on average and wrong in the specific case

The first run of a real mutation set found that zeroing a bonus escaped every check,
because the assertion only tested that a total MOVED rather than by how much. That hole
existed for weeks and no amount of reading the tests would have found it.

Emits `MUTATIONS_TOTAL=N` and `MUTATIONS_CAUGHT=N`. The gate requires them to be equal.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DEFECTS = Path(__file__).resolve().parent / "defects.json"

# What to copy into each throwaway build. Keep it small; this runs once per defect.
# `src` and the three project files are REQUIRED for a src-layout Python project: without
# `src` the mutation anchors are not found at all, and without `alembic.ini` the app cannot
# migrate its validation database and the app rung fails for the wrong reason.
COPY = ["src", "tests", "harness", ".factory", "pyproject.toml", "alembic.ini", "uv.lock",
        "docker-compose.yml", ".gitignore"]
SKIP_DIRS = {"__pycache__", ".git", "runs", "locks-runtime", "builds", ".worktrees"}


def link_venv(dest: Path) -> None:
    """Point the build at the real venv instead of copying it once per defect.

    Copying `.venv` is hundreds of megabytes of hardlinked files per defect. Symlinking it
    keeps the dependencies; the mutated source still wins because `pyproject.toml` sets
    `pythonpath = ["src"]` and `alembic.ini` sets `prepend_sys_path = src`, both relative
    to the build directory.
    """
    venv = ROOT / ".venv"
    target = dest / ".venv"
    if venv.exists() and not target.exists():
        target.symlink_to(venv, target_is_directory=True)


def build_copy(dest: Path) -> None:
    for item in COPY:
        src = ROOT / item
        if not src.exists():
            continue
        if src.is_dir():
            shutil.copytree(src, dest / item,
                            ignore=shutil.ignore_patterns(*SKIP_DIRS))
        else:
            shutil.copy(src, dest / item)
    link_venv(dest)


def apply(dest: Path, d: dict) -> bool:
    """Textual mutation. Returns False if the anchor was not found."""
    target = dest / d["file"]
    if not target.exists():
        return False
    body = target.read_text(encoding="utf-8")
    if d["find"] not in body:
        return False
    target.write_text(body.replace(d["find"], d["replace"], 1), encoding="utf-8")
    return True


# A nonzero inner result is not evidence of detection. Each stage has to show its own positive
# evidence of a rejection, and a stage that could not judge proves nothing.
JUDGEMENT_STEPS = ("static", "unit", "e2e", "holdout")

# Ruff: a rule diagnostic with a location, closed by a summary that reports at least one error.
# Both of ruff's public output shapes are accepted, the default `CODE` above an arrow and the
# concise `path:line:col:`.
RUFF_RULE = re.compile(r"\b[A-Z]{1,4}\d{3}\b")
RUFF_LOCATION = re.compile(r"\S+:\d+:\d+: [A-Z]{1,4}\d{3}|--> \S+:\d+:\d+")
RUFF_SUMMARY = re.compile(r"^Found [1-9]\d* error", re.M)
# Pytest: a FAILED case, or a failed-count summary. `0 failed` is a clean run, not a rejection.
PYTEST_FAILED = re.compile(r"^ *FAILED \S", re.M)
PYTEST_SUMMARY = re.compile(r"\b[1-9]\d* failed\b", re.M)
# The public E2E rejection check line.
E2E_FAIL = re.compile(r"^ *FAIL  \S", re.M)
# The public held rejection shapes: the per-assertion marker with its detail, or the standalone
# count summary. A bare marker, a marker used as a prefix, or zero failures is not a rejection.
HOLDOUT_FAIL_DETAIL = re.compile(r"^  HOLDOUT_FAIL[ \t]+\S.*$", re.M)
HOLDOUT_FAIL_SUMMARY = re.compile(
    r"^ *HOLDOUT_FAILED scenarios=\d+ assertions=\d+ failures=[1-9]\d* *$", re.M)
# The held orchestrator counts unexpected scenario exceptions separately from assertion
# failures, and its printed stage output is truncated, so assertion evidence alone is not
# enough: every error count it published must be an explicit canonical zero. A missing,
# malformed or nonzero count, an earlier count that disagrees, or a truncated fragment leaves
# the result ambiguous, and that is INVALID even beside a real assertion failure.
HOLDOUT_ERRORS = re.compile(r"^.*HOLDOUT_ERRORS.*$", re.M)
HOLDOUT_ERRORS_CANONICAL = re.compile(r"^ *HOLDOUT_ERRORS=(\d+) *$")


def held_error_problem(output: str) -> str:
    """'' when the held run published an explicit canonical zero error count, else why not."""
    markers = HOLDOUT_ERRORS.findall(output)
    if not markers:
        return "the held run published no HOLDOUT_ERRORS count"
    for marker in markers:
        canonical = HOLDOUT_ERRORS_CANONICAL.fullmatch(marker)
        digits = canonical.group(1) if canonical else ""
        if not canonical or digits != str(int(digits)):
            return f"malformed held error count: {marker.strip()!r}"
        if int(digits) != 0:
            return f"the held run counted unexpected scenario errors: {marker.strip()!r}"
    return ""

# One group per stage: any one group must match, and every pattern inside it.
STAGE_EVIDENCE: dict[str, tuple[tuple[re.Pattern[str], ...], ...]] = {
    "static": ((RUFF_RULE, RUFF_LOCATION, RUFF_SUMMARY),),
    "unit": ((PYTEST_FAILED,), (PYTEST_SUMMARY,)),
    "e2e": ((E2E_FAIL,),),
    "holdout": ((HOLDOUT_FAIL_DETAIL,), (HOLDOUT_FAIL_SUMMARY,)),
}

# A rung that never ran, or a suite that broke before it could judge, proves nothing even when
# failure lines sit beside it: a setup error and a real assertion failure together are ambiguous.
LAUNCH_OR_TIMEOUT = re.compile(r"TIMEOUT|could not run")
PYTEST_BROKEN = re.compile(
    r"UNIT_ERROR|no tests ran|ERROR collecting|during collection|INTERNALERROR"
    r"|^ *ERROR\b|^ *ERRORS\b|\b[1-9]\d* errors?\b", re.M)
BROKEN: dict[str, tuple[re.Pattern[str], ...]] = {
    "static": (LAUNCH_OR_TIMEOUT,),
    "unit": (LAUNCH_OR_TIMEOUT, PYTEST_BROKEN),
    "e2e": (LAUNCH_OR_TIMEOUT,),
    "holdout": (LAUNCH_OR_TIMEOUT,),
}


def classify(returncode: int, output: str) -> tuple[str, str]:
    """Attribute one inner result: ('caught', stage) | ('escaped', '') | ('invalid', reason).

    Fails closed: a stage is caught only when it names its own rejection evidence, so a broken
    environment or an unattributable failure can only ever cost the run, never buy it a catch.
    """
    if returncode == 0:
        return "escaped", ""
    if returncode < 0:
        return "invalid", f"the gate was killed by signal {-returncode}"
    stages = {line.split(":", 1)[1].strip() for line in output.splitlines()
              if line.startswith("GATE_FAILED:")}
    if not stages:
        return "invalid", "no GATE_FAILED stage was named"
    if len(stages) > 1:
        return "invalid", f"ambiguous stages named: {', '.join(sorted(stages))}"
    stage = stages.pop()
    if stage not in JUDGEMENT_STEPS:
        return "invalid", f"{stage} is not a judgement stage"
    for pattern in BROKEN[stage]:
        broken = pattern.search(output)
        if broken:
            return "invalid", f"{stage} reported a broken environment: {broken.group(0).strip()}"
    if stage == "holdout":
        problem = held_error_problem(output)
        if problem:
            return "invalid", problem
    if not any(all(pattern.search(output) for pattern in group)
               for group in STAGE_EVIDENCE[stage]):
        return "invalid", f"{stage} failed without evidence of a rejection"
    return "caught", stage


def main() -> int:
    if not DEFECTS.exists():
        print("MUTATIONS_ABSENT no defects.json next to this script", flush=True)
        return 0

    defects = json.loads(DEFECTS.read_text(encoding="utf-8"))["defects"]
    total = caught = not_injected = invalid = 0

    print("MUTATION_START", flush=True)
    for d in defects:
        total += 1
        with tempfile.TemporaryDirectory() as td:
            dest = Path(td) / "build"
            dest.mkdir()
            build_copy(dest)

            if not apply(dest, d):
                # NOT a pass. The anchor moved, so this defect tested nothing - and a
                # mutation set that silently stops injecting is a mutation set that
                # reports a perfect score for doing nothing at all.
                not_injected += 1
                print(f"  NOT_INJECTED  {d['id']:<38} anchor not found in {d['file']}",
                      flush=True)
                continue

            # Tell the inner gate not to recurse into its own mutation suite.
            env = dict(os.environ, FACTORY_IN_MUTATION="1")
            try:
                r = subprocess.run([sys.executable, "harness/ci.py"], cwd=dest, env=env,
                                   capture_output=True, text=True, timeout=600)
                outcome, detail = classify(r.returncode, (r.stdout or "") + (r.stderr or ""))
            except subprocess.TimeoutExpired:
                outcome, detail = "invalid", "the gate did not finish within 600s"
            if outcome == "caught":
                caught += 1
                print(f"  CAUGHT        {d['id']:<38} by {detail}", flush=True)
            elif outcome == "escaped":
                print(f"  ESCAPED       {d['id']:<38} <-- {d['why']}", flush=True)
            else:
                invalid += 1
                print(f"  INVALID       {d['id']:<38} {detail}", flush=True)

    print(f"MUTATIONS_TOTAL={total}", flush=True)
    print(f"MUTATIONS_CAUGHT={caught}", flush=True)
    print(f"MUTATIONS_INVALID={invalid}", flush=True)
    print(f"MUTATIONS_NOT_INJECTED={not_injected}", flush=True)
    if caught == total and not_injected == 0:
        print("MUTATIONS_OK", flush=True)
        return 0
    print("MUTATIONS_FAILED - every escaped defect is a class of bug that can currently "
          "merge unreviewed", flush=True)
    return 1


if __name__ == "__main__":
    sys.exit(main())
