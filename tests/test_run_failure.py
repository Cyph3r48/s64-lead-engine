"""Executor failure: the owned run is failed, its partial output is rolled back, and the caller
still receives the generic 500.

Row counts, not just status codes, are the point: a failed execution must leave nothing behind.
"""

from __future__ import annotations

import hashlib
import json
import os
import uuid
from datetime import datetime
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from s64_lead_engine import lead_pack, run_execution
from s64_lead_engine.app import create_app
from s64_lead_engine.domain import Evaluation, RunState, SignalResult
from s64_lead_engine.models import (
    Artifact,
    Business,
    Lead,
    Observation,
    Run,
    ScoreBreakdown,
    Signal,
    SignalEvidence,
)
from s64_lead_engine.recorded_input import load_recorded_fixture
from s64_lead_engine.run_execution import execute_run
from s64_lead_engine.settings import Settings

TOKEN = "s64-run-failure-token"
OTHER_TOKEN = "s64-run-failure-other-token"
TENANT = str(uuid.uuid4())
OTHER_TENANT = str(uuid.uuid4())
# Default is the Builder-owned fixture database; the gate points S64_TEST_DATABASE_URL at its own.
DSN = os.environ.get(
    "S64_TEST_DATABASE_URL",
    "postgresql+psycopg://s64:s64@localhost:5434/s64_test_e301_builder_1016_unit",
)
AUTH = {"Authorization": f"Bearer {TOKEN}"}
OTHER_AUTH = {"Authorization": f"Bearer {OTHER_TOKEN}"}
CAMPAIGN = {"mode": "exact", "business": {"what": "plumbing repair", "where": "Colorado Springs, CO"},
            "primary_qualifier": "verified_business_website"}
GENERIC_500 = {"error": {"code": "internal_error", "message": "internal server error", "details": {}}}


@pytest.fixture(scope="module")
def client():
    tokens = {hashlib.sha256(token.encode()).hexdigest(): tid
              for token, tid in ((TOKEN, TENANT), (OTHER_TOKEN, OTHER_TENANT))}
    os.environ.update({"S64_TENANT_TOKENS": json.dumps(tokens), "DATABASE_URL": DSN})
    app = create_app(Settings(_env_file=None))
    with Session(app.state.engine) as session:
        for tid, name in ((TENANT, "Run failure tenant"), (OTHER_TENANT, "Other tenant")):
            session.execute(text("INSERT INTO tenant (id, name) VALUES (:id, :name) ON CONFLICT (id) DO NOTHING"),
                            {"id": tid, "name": name})
        session.commit()
    yield TestClient(app, raise_server_exceptions=False)
    for key in ("S64_TENANT_TOKENS", "DATABASE_URL"):
        os.environ.pop(key, None)


def rows(client, run_id: str | None = None, tenant: str = TENANT) -> dict:
    """Execution output for one tenant, or for one run. Business rows carry no run id."""
    tid = uuid.UUID(tenant)
    rid = uuid.UUID(run_id) if run_id else None
    with Session(client.app.state.engine) as session:
        runs = select(Run.id).where(Run.tenant_id == tid)
        leads = select(Lead.id).where(Lead.tenant_id == tid)
        signals = select(Signal.id).where(Signal.tenant_id == tid)
        if rid is not None:
            runs = select(Run.id).where(Run.id == rid)
            leads = select(Lead.id).where(Lead.run_id == rid)
            signals = select(Signal.id).where(Signal.lead_id.in_(leads))
        return {
            "business": session.scalar(select(func.count()).select_from(Business).where(Business.tenant_id == tid)),
            "artifact": session.scalar(select(func.count()).select_from(Artifact).where(Artifact.run_id.in_(runs))),
            "observation": session.scalar(select(func.count()).select_from(Observation).where(Observation.run_id.in_(runs))),
            "lead": session.scalar(select(func.count()).select_from(Lead).where(Lead.id.in_(leads))),
            "signal": session.scalar(select(func.count()).select_from(Signal).where(Signal.id.in_(signals))),
            "link": session.scalar(select(func.count()).select_from(SignalEvidence).where(SignalEvidence.signal_id.in_(signals))),
            "breakdown": session.scalar(select(func.count()).select_from(ScoreBreakdown).where(ScoreBreakdown.lead_id.in_(leads))),
        }


def latest_run(client) -> tuple:
    with Session(client.app.state.engine) as session:
        return session.execute(select(Run.id, Run.state, Run.finished_at, Run.counts)
                               .where(Run.tenant_id == uuid.UUID(TENANT))
                               .order_by(Run.started_at.desc())).first()


def start(client, payload=..., headers=AUTH):
    campaign = client.post("/v1/campaigns", json=CAMPAIGN, headers=headers).json()
    url = f"/v1/campaigns/{campaign['campaign_id']}/runs"
    return client.post(url, headers=headers) if payload is ... else client.post(url, json=payload, headers=headers)


def assert_failed_without_output(client, response, before: dict) -> str:
    assert response.status_code == 500
    assert response.json() == GENERIC_500, response.text[:300]
    assert "Traceback" not in response.text
    run_id, state, finished, counts = latest_run(client)
    assert state is RunState.failed, f"the run was left {state}"
    assert finished is not None, "a failed run must carry finished_at"
    assert counts is None, "a failed run must not carry publication counts"
    assert rows(client) == before, "execution output survived the rollback"
    return str(run_id)


def raising_evaluator(recorded, pack):
    raise RuntimeError("SENTINEL-evaluation-fault")


def partial_lead_evaluator(recorded, pack):
    return Evaluation(candidates=1, qualified=True, score=20, signals=(SignalResult(
        code="after_hours_capture_gap", role="ranking_signal", category="automation_gap",
        reason="no_chat_detected", points=20, value=True, evidence_field="no.such.field"),))


def test_an_evaluation_fault_fails_the_run_and_rolls_back_output(client, monkeypatch):
    monkeypatch.setattr(run_execution.domain, "evaluate", raising_evaluator)
    before = rows(client)

    response = start(client)

    assert_failed_without_output(client, response, before)
    assert "SENTINEL" not in response.text


def test_a_failure_after_partial_lead_work_is_rolled_back(client, monkeypatch):
    monkeypatch.setattr(run_execution.domain, "evaluate", partial_lead_evaluator)
    before = rows(client)

    assert_failed_without_output(client, start(client), before)


def test_a_database_statement_failure_is_rolled_back_before_the_failure_is_recorded(client, monkeypatch):
    """The link row points at an observation that does not exist, so the statement fails and
    PostgreSQL aborts the transaction: recording the failure only works because of the rollback."""
    real_evidence = run_execution.SignalEvidence
    monkeypatch.setattr(run_execution, "SignalEvidence", lambda **fields: real_evidence(
        signal_id=fields["signal_id"], observation_id=uuid.uuid4()))
    before = rows(client)

    assert_failed_without_output(client, start(client), before)


def test_a_failure_to_record_the_failure_does_not_replace_the_original_error(client, monkeypatch):
    """Persistence is not promised while the database is unusable, but the caller must still see
    the executor's own error, not the persistence one."""
    strict = TestClient(create_app(Settings(_env_file=None)), raise_server_exceptions=True)
    monkeypatch.setattr(run_execution.domain, "evaluate", raising_evaluator)

    def unavailable(*args, **kwargs):
        raise RuntimeError("SENTINEL-persistence-fault")

    monkeypatch.setattr(run_execution, "update", unavailable)

    with pytest.raises(RuntimeError, match="SENTINEL-evaluation-fault"):
        start(strict)


def test_a_previous_successful_run_survives_a_later_failure(client, monkeypatch):
    published = start(client).json()["run_id"]
    kept = rows(client, published)
    assert kept["lead"] == 1 and kept["breakdown"] == 1

    monkeypatch.setattr(run_execution.domain, "evaluate", raising_evaluator)
    before = rows(client)
    assert_failed_without_output(client, start(client), before)

    assert rows(client, published) == kept, "an earlier successful run lost its evidence"


def test_the_failed_run_is_visible_to_its_tenant_and_404_to_another(client, monkeypatch):
    monkeypatch.setattr(run_execution.domain, "evaluate", raising_evaluator)
    run_id = assert_failed_without_output(client, start(client), rows(client))

    seen = client.get(f"/v1/runs/{run_id}", headers=AUTH)
    assert seen.status_code == 200
    assert seen.json() == {"run_id": run_id, "state": RunState.failed, "counts": None}
    denied = client.get(f"/v1/runs/{run_id}", headers=OTHER_AUTH)
    assert denied.status_code == 404 and denied.json()["error"]["code"] == "not_found"

    campaign = client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    before_other = (rows(client, tenant=OTHER_TENANT), len(client.get("/v1/runs/" f"{run_id}", headers=OTHER_AUTH).text))
    crossed = client.post(f"/v1/campaigns/{campaign['campaign_id']}/runs", headers=OTHER_AUTH)
    assert crossed.status_code == 404
    assert rows(client, tenant=OTHER_TENANT) == before_other[0], "another tenant reached execution"


def test_unauthenticated_and_invalid_input_never_create_a_run(client):
    before = rows(client)
    campaign = client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    url = f"/v1/campaigns/{campaign['campaign_id']}/runs"

    assert client.post(url).status_code == 401
    assert client.post(url, headers={"Authorization": "Bearer not-a-token"}).status_code == 401
    assert client.post(url, json={"input": {}}, headers=AUTH).status_code == 422
    assert rows(client) == before, "a refused request created execution output"


def test_a_successful_run_still_publishes_its_evidence(client):
    started = start(client)
    assert started.status_code == 202
    assert started.json()["state"] == RunState.queued
    run_id = started.json()["run_id"]

    run = client.get(f"/v1/runs/{run_id}", headers=AUTH).json()
    assert run["state"] == RunState.succeeded
    assert run["counts"] == {"candidates": 1, "qualified": 1, "leads_published": 1}
    published = rows(client, run_id)
    assert published["artifact"] == 1 and published["observation"] == 1 and published["lead"] == 1
    assert published["signal"] == 1 and published["link"] == 1 and published["breakdown"] == 1

    with Session(client.app.state.engine) as session:
        lead_id = session.scalar(select(Lead.id).where(Lead.run_id == uuid.UUID(run_id)))
    lead = client.get(f"/v1/leads/{lead_id}", headers=AUTH)
    assert lead.status_code == 200 and lead.json()["score"] == 20
    assert client.get(f"/v1/leads/{lead_id}/evidence", headers=AUTH).status_code == 200


class FailingFirstCommitSession:
    """A Session whose first commit fails, as a rejected running update would."""

    def __init__(self):
        self.commits = 0
        self.rollbacks = 0
        self.statements: list = []

    def commit(self):
        self.commits += 1
        if self.commits == 1:
            raise RuntimeError("SENTINEL-first-commit-fault")

    def rollback(self):
        self.rollbacks += 1

    def execute(self, statement):
        self.statements.append(statement)


def test_a_failing_running_commit_is_still_rolled_back_and_recorded_as_failed():
    """The running commit sits inside the failure envelope: when it is the thing that fails, the
    run must still reach failed instead of staying queued, and the caller still sees that error."""
    session = FailingFirstCommitSession()
    run = SimpleNamespace(id=uuid.uuid4(), tenant_id=uuid.uuid4(), state=RunState.queued,
                          started_at=None, finished_at=None, counts=None)

    with pytest.raises(RuntimeError, match="SENTINEL-first-commit-fault"):
        execute_run(run, {"business": {"legal_or_display_name": "Peak Plumbing"}}, session)

    assert run.state is RunState.running, "the running assignment happens before the commit"
    assert session.commits == 2, "the failure row was never committed"
    assert session.rollbacks == 1, "the failed transaction must be discarded before recording"
    assert len(session.statements) == 1, "the failure update was never issued"
    statement = session.statements[0]
    assert str(statement).startswith("UPDATE run SET")
    bound = set(statement.compile().params.values())
    assert {run.id, run.tenant_id, RunState.failed} <= bound, "the update did not target this run"
    assert any(isinstance(value, datetime) for value in bound), "finished_at was not set"


def test_the_service_executes_a_committed_queued_run_directly(client):
    """The extracted boundary: no HTTP execution request, a committed queued run handed to the
    service, and its persisted terminal state plus complete evidence readable afterwards."""
    campaign = client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    with Session(client.app.state.engine) as session:
        run = Run(tenant_id=uuid.UUID(TENANT), campaign_id=uuid.UUID(campaign["campaign_id"]),
                  state=RunState.queued)
        session.add(run)
        session.commit()
        execute_run(run, load_recorded_fixture(lead_pack.RECORDED_INPUT), session)
        run_id = str(run.id)

    with Session(client.app.state.engine) as session:
        stored = session.get(Run, uuid.UUID(run_id))
        assert stored.state is RunState.succeeded and stored.finished_at is not None
        assert stored.counts == {"candidates": 1, "qualified": 1, "leads_published": 1}

    published = rows(client, run_id)
    assert [published[name] for name in ("artifact", "observation", "lead", "signal", "link",
                                        "breakdown")] == [1] * 6
    with Session(client.app.state.engine) as session:
        lead_id = session.scalar(select(Lead.id).where(Lead.run_id == uuid.UUID(run_id)))
    assert client.get(f"/v1/leads/{lead_id}", headers=AUTH).json()["score"] == 20
    assert client.get(f"/v1/leads/{lead_id}/evidence", headers=AUTH).json()["signals"]
