"""Journey tests: campaign to run to published lead, over the real app and Postgres."""

import hashlib
import json
import os
import time
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from s64_lead_engine import lead_pack
from s64_lead_engine.app import create_app
from s64_lead_engine.domain import ObservationState
from s64_lead_engine.models import Artifact, Lead, Observation, ScoreBreakdown, Signal
from s64_lead_engine.settings import Settings

TOKEN_A = "s64-journey-token"
TENANT_A = str(uuid.uuid4())
# Default is the shared fixture database; S64_TEST_DATABASE_URL points a run at its own.
DSN = os.environ.get("S64_TEST_DATABASE_URL", "postgresql+psycopg://s64:s64@localhost:5434/s64_0002")
AUTH = {"Authorization": f"Bearer {TOKEN_A}"}
CAMPAIGN = {"mode": "exact", "business": {"what": "plumbing repair", "where": "Colorado Springs, CO"},
            "primary_qualifier": "verified_business_website"}


@pytest.fixture(scope="module", autouse=True)
def app_client():
    tokens = json.dumps({hashlib.sha256(TOKEN_A.encode()).hexdigest(): TENANT_A})
    os.environ.update({"S64_TENANT_TOKENS": tokens, "DATABASE_URL": DSN})
    app = create_app(Settings(_env_file=None))
    with Session(app.state.engine) as session:
        session.execute(text("INSERT INTO tenant (id, name) VALUES (:id, 'Journey Tenant') ON CONFLICT (id) DO NOTHING"),
                        {"id": TENANT_A})
        session.commit()
    yield TestClient(app)
    for key in ("S64_TENANT_TOKENS", "DATABASE_URL"):
        os.environ.pop(key, None)


def run_to_end(app_client: TestClient, campaign_id: str, recorded: dict | None = None) -> dict:
    started = app_client.post(f"/v1/campaigns/{campaign_id}/runs",
                              json={"input": recorded} if recorded else None, headers=AUTH)
    assert started.status_code == 202 and started.json()["state"] == "queued"
    for _ in range(50):
        run = app_client.get(f"/v1/runs/{started.json()['run_id']}", headers=AUTH).json()
        if run["state"] in {"succeeded", "failed", "cancelled"}:
            return run
        time.sleep(0.05)
    raise AssertionError("run never reached a terminal state")


def lead_id_for(app_client: TestClient, run_id: str) -> str:
    with Session(app_client.app.state.engine) as session:
        return str(session.scalar(select(Lead.id).where(Lead.run_id == uuid.UUID(run_id))))


def test_journey_publishes_lead_with_resolvable_evidence(app_client):
    campaign = app_client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    run = run_to_end(app_client, campaign["campaign_id"])
    assert run["counts"] == {"candidates": 1, "qualified": 1, "leads_published": 1}
    lead_id = lead_id_for(app_client, run["run_id"])
    lead = app_client.get(f"/v1/leads/{lead_id}", headers=AUTH)
    assert lead.status_code == 200
    lead = lead.json()
    assert lead["snapshot_version"] == 1
    assert lead["score"] == 20 and lead["scorecard_version"] == "structured64-1.0.0"
    assert lead["quality_status"] == "approved" and lead["evidence_status"] == "complete"
    assert lead["recommended_services"] == []
    assert [(b["category"], b["reason"], b["points"]) for b in lead["breakdown"]] == [("automation_gap", "no_chat_detected", 20)]
    graph = app_client.get(f"/v1/leads/{lead_id}/evidence", headers=AUTH)
    assert graph.status_code == 200
    signals = {s["signal_id"]: s for s in graph.json()["signals"]}
    observations = {o["observation_id"]: o for o in graph.json()["observations"]}
    assert len(signals) == 1 and len(observations) == 1
    for line in lead["breakdown"]:
        signal = signals[line["signal_id"]]  # a breakdown line with no signal fails here
        assert (signal["code"], signal["state"], signal["role"], signal["rule_version"]) == ("after_hours_capture_gap", "PRESENT", "ranking_signal", "structured64-signals-1.0.0")
        assert signal["evidence_ids"], "breakdown signal without evidence"
        for observation_id in signal["evidence_ids"]:
            observation = observations[observation_id]
            assert (observation["field"], observation["state"]) == ("site.chat_widget", "ABSENT")
            assert observation["coverage"] == {"pages_required": 1, "pages_fetched": 1}
            assert observation["artifact_id"] and observation["source_url"] == "https://peakplumbing.example/"


def test_blocked_crawl_is_unknown_and_publishes_nothing(app_client):
    campaign = app_client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    recorded = json.loads(lead_pack.RECORDED_INPUT.read_text())
    recorded["pages"][0]["http_status"] = None
    recorded["observations"][0]["state"] = "UNKNOWN"
    recorded["observations"][0]["coverage"] = {"pages_required": 1, "pages_fetched": 0}
    run = run_to_end(app_client, campaign["campaign_id"], recorded)
    run_id = uuid.UUID(run["run_id"])
    with Session(app_client.app.state.engine) as session:
        assert session.scalar(select(func.count()).select_from(Lead).where(Lead.run_id == run_id)) == 0
        assert session.scalar(select(func.count()).select_from(ScoreBreakdown)
                              .where(ScoreBreakdown.lead_id.in_(select(Lead.id).where(Lead.run_id == run_id)))) == 0
        observation = session.scalar(select(Observation).where(Observation.run_id == run_id))
        assert (observation.state, observation.coverage) == (ObservationState.UNKNOWN, {"pages_required": 1, "pages_fetched": 0})
    assert run["counts"] == {"candidates": 1, "qualified": 0, "leads_published": 0}


def test_qualified_without_a_fired_signal_publishes_nothing(app_client):
    """Qualification says "look closer", not "there is something to say".

    ABSENT chat with pages_required=3 and pages_fetched=1 is an incomplete detector scope, so
    the pack correctly fires no signal. The run keeps the qualifier's own result and publishes
    no lead, no signal, and no breakdown line.
    """
    campaign = app_client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    recorded = json.loads(lead_pack.RECORDED_INPUT.read_text())
    recorded["observations"][0]["state"] = "ABSENT"
    recorded["observations"][0]["coverage"] = {"pages_required": 3, "pages_fetched": 1}
    run = run_to_end(app_client, campaign["campaign_id"], recorded)
    run_id = uuid.UUID(run["run_id"])
    with Session(app_client.app.state.engine) as session:
        run_leads = select(Lead.id).where(Lead.run_id == run_id)
        assert session.scalar(select(func.count()).select_from(Lead).where(Lead.run_id == run_id)) == 0
        assert session.scalar(select(func.count()).select_from(Signal)
                              .where(Signal.lead_id.in_(run_leads))) == 0
        assert session.scalar(select(func.count()).select_from(ScoreBreakdown)
                              .where(ScoreBreakdown.lead_id.in_(run_leads))) == 0
        # the incomplete-coverage observation and its artifact are still captured
        observation = session.scalar(select(Observation).where(Observation.run_id == run_id))
        assert (observation.state, observation.coverage) == (
            ObservationState.ABSENT, {"pages_required": 3, "pages_fetched": 1})
        artifacts = session.scalar(select(func.count()).select_from(Artifact).where(Artifact.run_id == run_id))
        assert artifacts == 1
    assert run["counts"] == {"candidates": 1, "qualified": 1, "leads_published": 0}


def test_same_fixture_twice_produces_identical_score(app_client):
    campaign = app_client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    results = []
    for _ in range(2):
        run_id = run_to_end(app_client, campaign["campaign_id"])["run_id"]
        lead = app_client.get(f"/v1/leads/{lead_id_for(app_client, run_id)}", headers=AUTH).json()
        results.append((lead["score"], [(b["category"], b["reason"], b["points"]) for b in lead["breakdown"]]))
    assert results[0] == results[1]