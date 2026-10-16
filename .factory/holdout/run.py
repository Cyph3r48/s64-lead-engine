#!/usr/bin/env python3
"""HOLDOUT SCENARIOS. The builder cannot read this directory.

Everything in `harness/` sits inside the agent's optimisation loop: it can read those
checks, run them, and iterate until they are green. These assertions are different only
because the builder never sees them. That is the whole independence argument, and it is
the only honest reason to merge code nobody read.

Rules, and they are short:

  1. Written BEFORE the work. (These were derived from the owner's interview answers:
     the bug that escaped was "it saved but did not reload", and the quiet break that
     scares him most is UNKNOWN silently becoming ABSENT.)
  2. Duplicate, do not import. Assertion helpers are duplicated below. The process driver
     and the fixture credentials are imported, on the same carve-out `appproc.py` gets:
     starting a process and naming a fixture are not assertions.
  3. Compose. The dominant real failure is feature isolation - components individually
     correct that never work together.
  4. Values that appear nowhere else in the repo, so nothing can be special-cased.

Emits `HOLDOUT_PASSED scenarios=N assertions=M`. The count is the point.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

_HARNESS = Path(__file__).resolve().parent.parent.parent / "harness"
sys.path.insert(0, str(_HARNESS))
from appproc import make_driver  # noqa: E402
from serve_for_e2e import DSN  # noqa: E402

CONFIG = json.loads((_HARNESS / "harness.config.json").read_text(encoding="utf-8"))

# Set by the first scenario, read back by the restart pass in a brand new process.
SURVIVOR: dict = {"lead_id": None, "body": None}

# Duplicated on purpose. If these are wrong the scenarios fail loudly, which is correct:
# they are the values under test, not plumbing.
TOKEN = "s64-validation-token"
AUTH = {"Authorization": f"Bearer {TOKEN}"}

ASSERTIONS = 0
FAILURES: list[str] = []


def expect(name: str, ok: bool, detail: str = "") -> None:
    global ASSERTIONS
    ASSERTIONS += 1
    if not ok:
        FAILURES.append(f"{name}: {detail}")


def lead_id_for_run(run_id: str) -> str | None:
    from sqlalchemy import create_engine, select
    from sqlalchemy.orm import Session

    from s64_lead_engine.models import Lead

    with Session(create_engine(DSN)) as session:
        found = session.scalar(select(Lead.id).where(Lead.run_id == run_id))
    return str(found) if found else None


def make_campaign(app, what: str, where: str) -> str | None:
    status, body, _ = app.post("/v1/campaigns", json.dumps({
        "mode": "exact", "business": {"what": what, "where": where},
        "primary_qualifier": "verified_business_website"}), AUTH)
    return json.loads(body).get("campaign_id") if status == 201 else None


def start_run(app, campaign_id: str, recorded: dict | None = None) -> dict | None:
    payload = json.dumps({"input": recorded}) if recorded else "{}"
    status, body, _ = app.post(f"/v1/campaigns/{campaign_id}/runs", payload, AUTH)
    if status != 202:
        return None
    run_id = json.loads(body)["run_id"]
    for _ in range(80):
        _, raw, _ = app.get(f"/v1/runs/{run_id}", headers=AUTH)
        run = json.loads(raw)
        if run["state"] in {"succeeded", "failed", "cancelled"}:
            return run
        time.sleep(0.1)
    return None


def fixture(domain: str, name: str, *, page_status: int | None = 200,
            observation_state: str = "ABSENT", coverage: dict | None = None) -> dict:
    """A recorded crawl. Every value here is unique to this file where it matters."""
    url = f"https://{domain}/"
    return {
        "business": {"legal_or_display_name": name, "registrable_domain": domain,
                     "phone_e164": "+17195550199", "website": url},
        "pages": [{"url": url, "retrieved_at": "2026-09-25T00:00:00Z", "http_status": page_status,
                   "content_type": "text/html", "fetch_method": "holdout_crawl",
                   "content_hash": "sha256:" + "ab" * 32}],
        "observations": [{"field": "site.chat_widget", "state": observation_state, "value": False,
                          "source_url": url,
                          "coverage": coverage or {"pages_required": 3, "pages_fetched": 3},
                          "method": {"kind": "detector", "name": "chat_vendor_detector",
                                     "version": "1.0.0"}}],
    }


# --------------------------------------------------------------------------- scenarios
def scenario_lead_survives_a_restart(app) -> None:
    """Create, run, read the lead. Then a NEW process reads the same lead and its evidence.

    The owner's own answer to "a bug that got past your tests": it saved but did not
    reload, so the work is gone after a restart. Three features composed - persistence,
    evidence linking, and retrieval - across a process boundary.
    """
    campaign_id = make_campaign(app, "holdout restart plumbing", "Restartville, CO")
    expect("campaign created", bool(campaign_id), "no campaign id")
    if not campaign_id:
        return
    run = start_run(app, campaign_id, fixture("restart-qz7t.invalid", "Qz7t Restart Plumbing"))
    expect("run succeeded", bool(run) and run["state"] == "succeeded", f"run={run}")
    lead_id = lead_id_for_run(run["run_id"]) if run else None
    expect("a lead was published", bool(lead_id), "no lead row")
    if not lead_id:
        return
    status, body, _ = app.get(f"/v1/leads/{lead_id}", headers=AUTH)
    expect("lead readable before restart", status == 200, f"status={status}")
    status, _, _ = app.get(f"/v1/leads/{lead_id}/evidence", headers=AUTH)
    expect("its evidence graph is readable before restart", status == 200, f"status={status}")
    SURVIVOR["lead_id"], SURVIVOR["body"] = lead_id, body


def scenario_restart_reloads_the_same_lead(app) -> None:
    """Run in a brand new process against the same database, on the SAME lead.

    This is the half that catches "it saved but did not reload". If the first scenario
    never got as far as a lead, this fails rather than passing vacuously.
    """
    lead_id = SURVIVOR["lead_id"]
    expect("a lead from the previous process was carried over", bool(lead_id),
           "the first scenario published no lead, so nothing could survive the restart")
    if not lead_id:
        return
    status, body, _ = app.get(f"/v1/leads/{lead_id}", headers=AUTH)
    expect("the restarted app serves the same lead", status == 200, f"status={status}")
    expect("byte-identical to what the previous process served", body == SURVIVOR["body"],
           "the lead changed across a restart")
    status, graph, _ = app.get(f"/v1/leads/{lead_id}/evidence", headers=AUTH)
    expect("and its evidence graph survived", status == 200, f"status={status}")
    parsed = json.loads(graph) if status == 200 else {}
    expect("with the signal and observation that justify the score",
           len(parsed.get("signals", [])) == 1 and len(parsed.get("observations", [])) == 1,
           f"signals={len(parsed.get('signals', []))} observations={len(parsed.get('observations', []))}")
    expect("and the original source URL still behind the observation",
           [o.get("source_url") for o in parsed.get("observations", [])]
           == ["https://restart-qz7t.invalid/"],
           f"got {[o.get('source_url') for o in parsed.get('observations', [])]}")


def scenario_repeat_runs_do_not_drift(app) -> None:
    """The same campaign run twice, with a different campaign in between.

    A guarantee that only holds when nothing else happened is not a guarantee.
    """
    campaign_id = make_campaign(app, "holdout interleave", "Interleaveville, CO")
    if not campaign_id:
        expect("campaign created", False, "no campaign id")
        return
    scores = []
    published = []
    for i in range(2):
        if i == 1:
            other = make_campaign(app, "holdout interleave other", "Elsewhere, CO")
            start_run(app, other, fixture("other-b4n2.invalid", "B4n2 Other"))
        run = start_run(app, campaign_id, fixture("interleave-k9x1.invalid", "K9x1 Interleave"))
        published.append(run and run["counts"].get("leads_published"))
        lead_id = lead_id_for_run(run["run_id"]) if run else None
        if lead_id:
            _, body, _ = app.get(f"/v1/leads/{lead_id}", headers=AUTH)
            lead = json.loads(body)
            scores.append((lead["score"], [(b["reason"], b["points"]) for b in lead["breakdown"]]))
    expect("both runs publish the same number of leads", published[0] == published[1],
           f"got {published}")
    expect("interleaved work does not change the score", scores[0] == scores[1] if len(scores) == 2 else False,
           f"got {scores}")


def scenario_unverified_qualifier_publishes_nothing(app) -> None:
    """The page never resolved. No qualifier, so no lead, whatever the signals say."""
    campaign_id = make_campaign(app, "holdout unverified", "Unverifiedville, CO")
    run = start_run(app, campaign_id,
                    fixture("unverified-m3p8.invalid", "M3p8 Unverified", page_status=None,
                            observation_state="UNKNOWN",
                            coverage={"pages_required": 3, "pages_fetched": 0}))
    expect("the run still finishes cleanly rather than failing", bool(run), "run never settled")
    expect("nothing is qualified and no lead is published",
           bool(run) and run["counts"]["qualified"] == 0 and run["counts"]["leads_published"] == 0,
           f"counts={run.get('counts') if run else None}")
    expect("no lead row exists for the run",
           bool(run) and lead_id_for_run(run["run_id"]) is None, "a lead was created")


def scenario_absent_requires_completed_coverage(app) -> None:
    """A checked absence whose scope was never completed must not score.

    The owner's answer to "if I broke one thing quietly, what would hurt the most":
    UNKNOWN silently becomes ABSENT and leads get scored on it. This is that failure,
    probed from the coverage side rather than the state side: the page resolved, the
    observation says ABSENT, and the required pages were not fetched.
    """
    campaign_id = make_campaign(app, "holdout partial crawl", "Partialville, CO")
    run = start_run(app, campaign_id,
                    fixture("partial-v6t3.invalid", "V6t3 Partial",
                            observation_state="ABSENT",
                            coverage={"pages_required": 3, "pages_fetched": 1}))
    expect("the page resolved, so the candidate qualifies",
           bool(run) and run["counts"]["qualified"] == 1, f"counts={run.get('counts') if run else None}")
    expect("but an incomplete absence scores nothing",
           bool(run) and run["counts"]["leads_published"] == 0,
           f"a lead was published on a partial crawl: {run.get('counts') if run else None}")


def scenario_holdout_values_round_trip(app) -> None:
    """Values that appear nowhere in the repository must survive to the evidence graph.

    If any of these come back rewritten, something is answering from a fixture it
    memorised rather than from what it was given.
    """
    domain, name = "roundtrip-w8s5.invalid", "W8s5 Roundtrip Holdings"
    campaign_id = make_campaign(app, "holdout roundtrip", "Roundtripville, CO")
    run = start_run(app, campaign_id, fixture(domain, name))
    lead_id = lead_id_for_run(run["run_id"]) if run else None
    expect("the run publishes a lead", bool(lead_id), f"run={run}")
    if not lead_id:
        return
    _, body, _ = app.get(f"/v1/leads/{lead_id}/evidence", headers=AUTH)
    graph = json.loads(body)
    source_urls = [o.get("source_url") for o in graph.get("observations", [])]
    expect("the evidence carries the exact source URL it was given",
           source_urls == [f"https://{domain}/"], f"got {source_urls}")
    expect("the observation is the field the pack declares",
           [o.get("field") for o in graph.get("observations", [])] == ["site.chat_widget"],
           f"got {[o.get('field') for o in graph.get('observations', [])]}")


SCENARIOS = [
    scenario_lead_survives_a_restart,
    scenario_repeat_runs_do_not_drift,
    scenario_unverified_qualifier_publishes_nothing,
    scenario_absent_requires_completed_coverage,
    scenario_holdout_values_round_trip,
]

# The restart check needs a second process, so it is run as its own pass over the same
# database rather than as a step inside one driver context.
RESTART_FOLLOWUP = scenario_restart_reloads_the_same_lead


def main() -> int:
    errors = 0
    with make_driver(CONFIG) as app:
        for fn in SCENARIOS:
            try:
                fn(app)
            except Exception as e:
                errors += 1
                FAILURES.append(f"{fn.__name__} raised {type(e).__name__}: {e}")
    # A brand new process against the same database: the "it saved but did not reload" probe.
    with make_driver(CONFIG) as restarted:
        try:
            RESTART_FOLLOWUP(restarted)
        except Exception as e:
            errors += 1
            FAILURES.append(f"{RESTART_FOLLOWUP.__name__} raised {type(e).__name__}: {e}")

    total = len(SCENARIOS) + 1
    if FAILURES:
        for f in FAILURES:
            print(f"  HOLDOUT_FAIL  {f}", flush=True)
        print(f"HOLDOUT_ERRORS={errors}", flush=True)
        print(f"HOLDOUT_FAILED scenarios={total} assertions={ASSERTIONS} "
              f"failures={len(FAILURES)}", flush=True)
        return 1

    print(f"HOLDOUT_ERRORS={errors}", flush=True)
    print(f"HOLDOUT_PASSED scenarios={total} assertions={ASSERTIONS}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
