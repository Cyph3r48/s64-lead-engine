"""The recorded run executor: one application operation, callable without HTTP.

Owns a run's terminal state: the executed evidence, the publication gate outcome, and the
ordinary failure path that rolls back the uncommitted output before recording the failure on
the owned run. The caller owns the Session lifecycle, and this module imports no web framework,
settings or session factory. Database-outage and process-death recovery are not claimed here.
"""

from __future__ import annotations

import uuid
from datetime import UTC, datetime, timedelta

from sqlalchemy import update
from sqlalchemy.orm import Session

from s64_lead_engine import domain, lead_pack
from s64_lead_engine.domain import ObservationState, RunState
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


def _parse_dt(value: str | None) -> datetime | None:
    return datetime.fromisoformat(value) if value else None


def execute_run(run: Run, recorded: dict, session: Session) -> None:
    """Execute one queued run on the caller's session and record its terminal state.

    A failure rolls back the uncommitted output and marks this run failed before the original
    exception is re-raised. Both ids are read before execution, because a failed commit or a
    rollback expires the ORM instance and reading it then can raise. A failure to record the
    failure is suppressed, so it cannot replace the error the caller sees.
    """
    # Both ids are read before the first commit: a failed commit or a rollback expires the ORM
    # instance, and the failure row must still be addressable. The running commit is inside the
    # envelope below, so a failure there is recorded like any other.
    run_id, owner_id = run.id, run.tenant_id
    # ponytail: execution is in process and synchronous; a durable leased worker replaces this.
    try:
        run.state, run.started_at = RunState.running, datetime.now(UTC)
        session.commit()
        spec = recorded["business"]
        # explicit uuids: rows are inserted in one flush; client-side defaults would need per-step flushes
        business = Business(id=uuid.uuid4(), tenant_id=run.tenant_id, name=spec["legal_or_display_name"],
                            canonical_domain=spec.get("registrable_domain"), phone=spec.get("phone_e164"))
        session.add(business)
        artifacts: dict[str, Artifact] = {}
        for page in recorded.get("pages", []):
            artifacts[page["url"]] = artifact = Artifact(
                id=uuid.uuid4(), tenant_id=run.tenant_id, run_id=run.id, source_url=page["url"],
                final_url=page.get("final_url") or page["url"], retrieved_at=_parse_dt(page.get("retrieved_at")),
                http_status=page.get("http_status"), content_type=page.get("content_type"),
                content_hash=page.get("content_hash"), fetch_method=page.get("fetch_method"))
            session.add(artifact)
        observations: dict[str, Observation] = {}
        for recorded_obs in recorded.get("observations", []):
            method = recorded_obs.get("method") or {}
            observations[recorded_obs["field"]] = observation = Observation(
                id=uuid.uuid4(), tenant_id=run.tenant_id, business_id=business.id, run_id=run.id,
                artifact_id=artifacts[recorded_obs["source_url"]].id, kind=recorded_obs["field"],
                state=ObservationState(recorded_obs["state"]), value=recorded_obs.get("value"),
                coverage=recorded_obs.get("coverage"), detector_version=f"{method['name']}@{method['version']}" if method else None)
            session.add(observation)
        session.flush()  # created_at defaults must materialize: signals stamp observed_at from them
        result = domain.evaluate(recorded, lead_pack.PACK)
        lead = None
        # Qualification decides whether to look closer; a published lead needs a fired reason.
        if result.qualified and result.signals:
            lead = Lead(
                id=uuid.uuid4(), tenant_id=run.tenant_id, run_id=run.id, business_id=business.id, score=result.score,
                scorecard_version=lead_pack.SCORECARD_VERSION, published_at=datetime.now(UTC))
            session.add(lead)
            session.flush()
            for fired in result.signals:
                evidence = observations[fired.evidence_field]
                signal = Signal(
                    id=uuid.uuid4(), tenant_id=run.tenant_id, lead_id=lead.id, code=fired.code, role=fired.role,
                    state=ObservationState.PRESENT, value=fired.value, confidence=lead_pack.SIGNAL_CONFIDENCE,
                    rule_version=lead_pack.PACK.rule_version, observed_at=evidence.created_at,
                    expires_at=evidence.created_at + timedelta(days=lead_pack.PACK.expiry_days),
                )
                session.add(signal)
                session.flush()
                session.add(SignalEvidence(signal_id=signal.id, observation_id=evidence.id))
                session.add(ScoreBreakdown(tenant_id=run.tenant_id, lead_id=lead.id, signal_id=signal.id, category=fired.category, reason=fired.reason, points=fired.points))
        run.counts = {"candidates": result.candidates, "qualified": int(result.qualified), "leads_published": 1 if lead else 0}
        run.state, run.finished_at = RunState.succeeded, datetime.now(UTC)
        session.commit()
    except Exception:
        session.rollback()
        try:
            session.execute(update(Run).where(Run.id == run_id, Run.tenant_id == owner_id)
                            .values(state=RunState.failed, finished_at=datetime.now(UTC))
                            .execution_options(synchronize_session=False))
            session.commit()
        except Exception:
            session.rollback()
        raise
