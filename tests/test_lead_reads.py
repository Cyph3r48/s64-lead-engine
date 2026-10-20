"""Lead and evidence reads: the extracted service, called directly with no HTTP.

The database is supplied by S64_TEST_DATABASE_URL with no shared fallback, because these tests
write a synthetic graph and must never touch a database someone else is working in.
"""

from __future__ import annotations

import os
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, func, select, text
from sqlalchemy.orm import Session

from s64_lead_engine import lead_pack, lead_reads
from s64_lead_engine.domain import CampaignMode, ObservationState, PrimaryQualifier, RunState
from s64_lead_engine.models import (
    Artifact,
    Business,
    Campaign,
    Lead,
    Observation,
    Run,
    ScoreBreakdown,
    Signal,
    SignalEvidence,
)

DSN = os.environ.get("S64_TEST_DATABASE_URL")
if DSN is None:
    raise RuntimeError("set S64_TEST_DATABASE_URL to an owned test database; this module has no fallback")

SPEC = {"mode": "exact", "business": {"what": "plumbing repair", "where": "Denver, CO"},
        "primary_qualifier": "verified_business_website"}
T0 = datetime(2026, 10, 20, 12, 0, tzinfo=UTC)
MODELS = {"campaign": Campaign, "run": Run, "business": Business, "artifact": Artifact,
          "observation": Observation, "lead": Lead, "signal": Signal,
          "signal_evidence": SignalEvidence, "score_breakdown": ScoreBreakdown}


@pytest.fixture(scope="module")
def engine():
    engine = create_engine(DSN)
    yield engine
    engine.dispose()


@pytest.fixture()
def tenant(engine):
    with Session(engine) as session:
        tenant_id = uuid.uuid4()
        session.execute(text("INSERT INTO tenant (id, name) VALUES (:id, :name)"),
                        {"id": str(tenant_id), "name": "Lead reads tenant"})
        session.commit()
    return tenant_id


@pytest.fixture()
def session(engine):
    with Session(engine) as open_session:
        yield open_session


def seed_graph(session: Session, tenant_id: uuid.UUID, *, with_signals: bool = True) -> dict:
    """One synthetic graph: run, business, artifact, observations, lead and optionally signals."""
    campaign = Campaign(tenant_id=tenant_id, pack=lead_pack.PACK_ID,
                        pack_version=lead_pack.PACK_VERSION, mode=CampaignMode.exact,
                        primary_qualifier=PrimaryQualifier.verified_business_website,
                        spec=SPEC, state=RunState.ready)
    session.add(campaign)
    session.flush()
    run = Run(tenant_id=tenant_id, campaign_id=campaign.id, state=RunState.succeeded,
              counts={"candidates": 1, "qualified": 1, "leads_published": 1})
    business = Business(tenant_id=tenant_id, name="Test Business")
    session.add_all([run, business])
    session.flush()
    artifact = Artifact(tenant_id=tenant_id, run_id=run.id, source_url="https://synthetic.example/")
    session.add(artifact)
    session.flush()
    observations = [
        Observation(tenant_id=tenant_id, business_id=business.id, run_id=run.id,
                    artifact_id=artifact.id, kind=f"site.field_{index}",
                    state=ObservationState.PRESENT)
        for index in (1, 2)
    ]
    session.add_all(observations)
    session.flush()
    lead = Lead(tenant_id=tenant_id, run_id=run.id, business_id=business.id, score=20,
                scorecard_version=lead_pack.SCORECARD_VERSION, published_at=T0)
    session.add(lead)
    session.flush()
    graph = {"lead": lead, "run": run, "artifact": artifact, "observations": observations,
             "signals": [], "links": [], "breakdown": []}
    if with_signals:
        signals = [
            Signal(tenant_id=tenant_id, lead_id=lead.id, code=f"signal_{index}",
                   role="ranking_signal", state="PRESENT",
                   rule_version=lead_pack.SIGNAL_RULE_VERSION,
                   created_at=T0 + timedelta(minutes=index))
            for index in (1, 2)
        ]
        session.add_all(signals)
        session.flush()
        links = [SignalEvidence(signal_id=signal.id, observation_id=observation.id)
                 for signal, observation in zip(signals, observations)]
        breakdown = [
            ScoreBreakdown(tenant_id=tenant_id, lead_id=lead.id, signal_id=signal.id,
                           category="automation_gap", reason=f"reason_{index}", points=points,
                           created_at=T0 + timedelta(minutes=index))
            for index, (signal, points) in enumerate(zip(signals, (20, 10)), start=1)
        ]
        session.add_all([*links, *breakdown])
        graph.update(signals=signals, links=links, breakdown=breakdown)
    session.commit()
    return graph


def totals(session: Session) -> dict:
    return {name: session.scalar(select(func.count()).select_from(model))
            for name, model in MODELS.items()}


def test_lead_view_returns_the_owned_lead_run_and_ordered_breakdown(session, tenant):
    graph = seed_graph(session, tenant)

    view = lead_reads.lead_view(session, graph["lead"].id, tenant)

    assert view is not None
    lead, run, breakdown = view
    assert lead.id == graph["lead"].id and lead.tenant_id == tenant
    assert run.id == graph["run"].id and run.campaign_id == graph["run"].campaign_id
    assert [(line.points, line.reason) for line in breakdown] == [(20, "reason_1"), (10, "reason_2")]
    assert session.is_active, "the caller's Session stays open"


def test_both_reads_return_none_for_an_unowned_or_missing_lead(session, tenant):
    other_tenant = uuid.uuid4()
    with Session(session.get_bind()) as seeding:
        seeding.execute(text("INSERT INTO tenant (id, name) VALUES (:id, :name)"),
                        {"id": str(other_tenant), "name": "Other tenant"})
        seeding.commit()
        other_lead_id = seed_graph(seeding, other_tenant)["lead"].id
    missing = uuid.uuid4()

    assert lead_reads.lead_view(session, other_lead_id, tenant) is None
    assert lead_reads.lead_evidence(session, other_lead_id, tenant) is None
    assert lead_reads.lead_view(session, missing, tenant) is None
    assert lead_reads.lead_evidence(session, missing, tenant) is None
    # and the owner still sees its own lead
    assert lead_reads.lead_view(session, other_lead_id, other_tenant) is not None


def test_lead_evidence_groups_signals_links_observations_and_artifacts(session, tenant):
    graph = seed_graph(session, tenant)
    before = totals(session)

    evidence = lead_reads.lead_evidence(session, graph["lead"].id, tenant)

    assert evidence is not None
    lead, signals, links, observations, artifacts = evidence
    assert lead.id == graph["lead"].id
    assert [signal.code for signal in signals] == ["signal_1", "signal_2"]
    # The preserved query has no ORDER BY, so the link pairs are compared as a set.
    assert {(str(signal_id), str(observation_id)) for signal_id, observation_id in links} == {
        (str(graph["signals"][0].id), str(graph["observations"][0].id)),
        (str(graph["signals"][1].id), str(graph["observations"][1].id))}
    assert {observation.id for observation in observations} == {
        observation.id for observation in graph["observations"]}
    assert set(artifacts) == {graph["artifact"].id}
    assert artifacts[graph["artifact"].id].source_url == "https://synthetic.example/"
    assert totals(session) == before, "a read must not write"


def test_lead_evidence_on_a_lead_without_signals_is_an_empty_graph(session, tenant):
    graph = seed_graph(session, tenant, with_signals=False)
    before = totals(session)

    evidence = lead_reads.lead_evidence(session, graph["lead"].id, tenant)

    assert evidence is not None
    lead, signals, links, observations, artifacts = evidence
    assert lead.id == graph["lead"].id
    assert (signals, links, observations, artifacts) == ([], [], [], {})
    assert totals(session) == before


def test_reads_write_nothing_and_leave_the_session_usable(session, tenant):
    graph = seed_graph(session, tenant)
    before = totals(session)

    lead_reads.lead_view(session, graph["lead"].id, tenant)
    lead_reads.lead_evidence(session, graph["lead"].id, tenant)

    assert totals(session) == before
    assert session.is_active
    assert session.scalar(select(func.count()).select_from(Lead)) >= 1
    session.commit()


def test_reads_propagate_a_failed_session_error_unchanged(session, tenant):
    session.add(Lead(tenant_id=tenant, run_id=uuid.uuid4(), business_id=uuid.uuid4(), score=None,
                     scorecard_version=lead_pack.SCORECARD_VERSION))
    with pytest.raises(Exception) as commit_error:
        session.commit()
    assert type(commit_error.value).__name__ == "IntegrityError"

    with pytest.raises(Exception) as read_error:
        lead_reads.lead_view(session, uuid.uuid4(), tenant)
    assert type(read_error.value).__name__ == "PendingRollbackError"

    session.rollback()
    assert session.execute(text("SELECT 1")).scalar() == 1, "the caller can recover the Session"
