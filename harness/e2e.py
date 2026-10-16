"""The end-to-end path: ONE journey, the most valuable one, as the real operator does it.

This is the answer to interview R1.1:

    create a campaign -> review it -> start the run -> open the lead ->
    every reason code resolves to captured evidence.

The last step is the product's whole promise. `MISSION.md` invariant 2 says no score
reason exists without evidence, so an assertion that stops at "the lead came back" would
be asserting the least important half of the ticket.

Three rules that decide whether any of this is worth anything:

  1. ASSERT WHAT A PERSON WOULD NOTICE, not a status code. `200 OK` is not evidence that
     the lead carried the right reasons or that the evidence behind them existed.
  2. COUNT THE STEPS. The gate compares this count to `.factory/locks/floor.json`. A
     skipped assertion and a passed assertion are indistinguishable without a number.
  3. RETURN None ON FAILURE, having printed why, so the log names the rung that broke.

`ponytail:` finding the lead id reads the validation database directly, because no
endpoint lists leads yet (the spec's leads query interface is not built). Everything
ASSERTED about that lead comes over HTTP. Drop the database peek when the leads query
endpoint lands; see `issues/0004`.
"""
from __future__ import annotations

import json
import time

from serve_for_e2e import DSN, TOKEN
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

STEPS = 0
AUTH = {"Authorization": f"Bearer {TOKEN}"}
CAMPAIGN = {
    "mode": "exact",
    "business": {"what": "commercial plumbing repair", "where": "Colorado Springs, CO"},
    "primary_qualifier": "verified_business_website",
}


def check(name: str, ok: bool, detail: str = "") -> bool:
    global STEPS
    STEPS += 1
    if ok:
        print(f"  ok    {name}", flush=True)
        return True
    print(f"  FAIL  {name}  {detail}", flush=True)
    return False


def lead_id_for_run(run_id: str) -> str | None:
    """`ponytail:` direct database read until a leads query endpoint exists (issue 0004)."""
    from s64_lead_engine.models import Lead

    engine = create_engine(DSN)
    with Session(engine) as session:
        found = session.scalar(select(Lead.id).where(Lead.run_id == run_id))
    return str(found) if found else None


def run_to_end(app, campaign_id: str, recorded: dict | None = None) -> dict | None:
    body = json.dumps({"input": recorded}) if recorded else None
    status, raw, _ = app.post(f"/v1/campaigns/{campaign_id}/runs", body or "{}", AUTH)
    if status != 202:
        check("the run is accepted", False, f"status={status} body={raw[:160]!r}")
        return None
    run_id = json.loads(raw)["run_id"]
    for _ in range(60):
        _, raw, _ = app.get(f"/v1/runs/{run_id}", headers=AUTH)
        run = json.loads(raw)
        if run["state"] in {"succeeded", "failed", "cancelled"}:
            return run
        time.sleep(0.1)
    return None


def run_e2e(app) -> int | None:
    """Drive the app as an operator does. Returns the assertion count, or None on failure."""
    global STEPS
    STEPS = 0

    # --- the app is genuinely up, not merely listening --------------------
    status, body, _ = app.get("/health")
    try:
        health = json.loads(body)
    except ValueError:
        health = {}
    if not check("health reports a working app, not just an open port",
                 status == 200 and health.get("status") == "ok"
                 and health.get("db") == "ok" and health.get("worker") == "ok",
                 f"status={status} body={body[:160]!r}"):
        return None

    # --- the operator creates a campaign ----------------------------------
    status, body, _ = app.post("/v1/campaigns", json.dumps(CAMPAIGN), AUTH)
    if not check("the campaign is created", status == 201, f"status={status} body={body[:160]!r}"):
        return None
    campaign = json.loads(body)
    if not check("it is bound to the first pack and its one qualifier",
                 campaign.get("pack") == "structured64-local-business@1.0.0"
                 and campaign.get("primary_qualifier") == "verified_business_website"
                 and campaign.get("mode") == "exact" and campaign.get("state") == "ready",
                 f"body={body[:200]!r}"):
        return None

    # --- and reads it back, unchanged -------------------------------------
    status, body, _ = app.get(f"/v1/campaigns/{campaign['campaign_id']}", headers=AUTH)
    if not check("the campaign reads back exactly as it was created",
                 status == 200 and json.loads(body) == campaign,
                 f"status={status} body={body[:200]!r}"):
        return None

    # --- the run executes --------------------------------------------------
    run = run_to_end(app, campaign["campaign_id"])
    if run is None:
        check("the run reaches a terminal state", False, "never settled in 6s")
        return None
    if not check("the run succeeds and publishes exactly one lead",
                 run["state"] == "succeeded"
                 and run["counts"] == {"candidates": 1, "qualified": 1, "leads_published": 1},
                 f"state={run['state']} counts={run.get('counts')!r}"):
        return None

    # --- the operator opens the lead --------------------------------------
    lead_id = lead_id_for_run(run["run_id"])
    if not check("a published lead exists for the run", bool(lead_id),
                 f"run_id={run['run_id']}"):
        return None
    status, body, _ = app.get(f"/v1/leads/{lead_id}", headers=AUTH)
    if not check("the lead is readable", status == 200, f"status={status}"):
        return None
    lead = json.loads(body)
    if not check("the lead carries a score and the scorecard that produced it",
                 lead.get("score") == 20 and lead.get("scorecard_version") == "structured64-1.0.0"
                 and lead.get("snapshot_version") == 1, f"lead={body[:220]!r}"):
        return None
    if not check("the score is explained by exactly one reason line",
                 lead.get("breakdown") == [{"category": "automation_gap", "reason": "no_chat_detected",
                                            "points": 20, "signal_id": lead["breakdown"][0]["signal_id"]}],
                 f"breakdown={lead.get('breakdown')!r}"):
        return None
    if not check("the lead states whether its evidence is complete",
                 lead.get("quality_status") == "approved" and lead.get("evidence_status") == "complete",
                 f"quality={lead.get('quality_status')!r} evidence={lead.get('evidence_status')!r}"):
        return None

    # --- THE ASSERTION THAT MATTERS ---------------------------------------
    # Every reason line has to be followable to a signal, an observation, an artifact
    # and a source URL. This is MISSION invariant 2, and it is the reason the product
    # exists rather than being a spreadsheet of guesses.
    status, body, _ = app.get(f"/v1/leads/{lead_id}/evidence", headers=AUTH)
    if not check("the evidence graph is readable", status == 200, f"status={status} body={body[:160]!r}"):
        return None
    graph = json.loads(body)
    signals = {s["signal_id"]: s for s in graph.get("signals", [])}
    observations = {o["observation_id"]: o for o in graph.get("observations", [])}

    signal = None
    for line in lead["breakdown"]:
        signal = signals.get(line["signal_id"])
        if signal is None:
            break
    if not check("every reason line resolves to the signal that produced it", signal is not None,
                 f"signals={list(signals)} breakdown_ids={[line['signal_id'] for line in lead['breakdown']]}"):
        return None
    if not check("that signal carries evidence rather than standing on its own",
                 bool(signal.get("evidence_ids")), f"signal={json.dumps(signal)[:200]}"):
        return None

    resolved = [observations.get(i) for i in signal["evidence_ids"]]
    if not check("every evidence id resolves to an observation",
                 all(o is not None for o in resolved), f"ids={signal['evidence_ids']}"):
        return None
    observation = resolved[0]
    if not check("the observation resolves to a captured artifact and its source URL",
                 bool(observation.get("artifact_id"))
                 and observation.get("source_url") == "https://peakplumbing.example/",
                 f"observation={json.dumps(observation)[:220]}"):
        return None
    if not check("the observation is a checked absence, not a guess",
                 observation.get("state") == "ABSENT"
                 and observation.get("coverage", {}).get("pages_fetched", 0)
                 >= observation.get("coverage", {}).get("pages_required", 1),
                 f"state={observation.get('state')!r} coverage={observation.get('coverage')!r}"):
        return None

    # --- the operator cannot reach across tenants --------------------------
    status, _, _ = app.post("/v1/campaigns", json.dumps(CAMPAIGN))
    if not check("a request with no token is refused", status == 401, f"status={status}"):
        return None
    status, body, _ = app.get("/v1/leads/00000000-0000-4000-8000-000000000000", headers=AUTH)
    if not check("an unknown lead is a clean 404, not a crash or a leak",
                 status == 404, f"status={status} body={body[:160]!r}"):
        return None

    return STEPS
