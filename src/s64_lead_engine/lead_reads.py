"""Lead and evidence reads: one application module, no HTTP.

The routes own the 404 envelope, the UTC formatting and the response shape. This module owns
the tenant-scoped lead lookup and the linked-row reads behind it. Every entry point performs the
owned-lead lookup itself, so no caller can read another tenant's lead. Linked rows keep their
existing predicates, ordering and empty-graph short circuits; their inherited limits are not
changed here.
"""

from __future__ import annotations

import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from s64_lead_engine.models import (
    Artifact,
    Lead,
    Observation,
    Run,
    ScoreBreakdown,
    Signal,
    SignalEvidence,
)


def _owned_lead(session: Session, lead_id: uuid.UUID, tenant_id: uuid.UUID) -> Lead | None:
    """The lead only when it belongs to this tenant; the query carries the ownership check."""
    return session.scalar(select(Lead).where(Lead.id == lead_id, Lead.tenant_id == tenant_id))


def lead_view(session: Session, lead_id: uuid.UUID, tenant_id: uuid.UUID,
              ) -> tuple[Lead, Run, list[ScoreBreakdown]] | None:
    """The lead, the run that produced it and its ordered score lines, or None if unowned."""
    lead = _owned_lead(session, lead_id, tenant_id)
    if lead is None:
        return None
    run = session.get(Run, lead.run_id)
    breakdown = session.scalars(select(ScoreBreakdown).where(ScoreBreakdown.lead_id == lead.id)
                                .order_by(ScoreBreakdown.created_at, ScoreBreakdown.id)).all()
    return lead, run, list(breakdown)


def lead_evidence(session: Session, lead_id: uuid.UUID, tenant_id: uuid.UUID,
                  ) -> tuple[Lead, list[Signal], list[tuple[uuid.UUID, uuid.UUID]],
                             list[Observation], dict[uuid.UUID, Artifact]] | None:
    """The lead, its signals, evidence links, linked observations and artifacts, or None."""
    lead = _owned_lead(session, lead_id, tenant_id)
    if lead is None:
        return None
    signals = list(session.scalars(select(Signal).where(Signal.lead_id == lead.id)
                                   .order_by(Signal.created_at, Signal.id)).all())
    links = [(signal_id, observation_id) for signal_id, observation_id in session.execute(
        select(SignalEvidence.signal_id, SignalEvidence.observation_id)
        .where(SignalEvidence.signal_id.in_([signal.id for signal in signals]))).all()
    ] if signals else []
    observations = list(session.scalars(select(Observation).where(
        Observation.id.in_([observation_id for _, observation_id in links]))).all()) if links else []
    artifacts = {artifact.id: artifact for artifact in session.scalars(select(Artifact).where(
        Artifact.id.in_([observation.artifact_id for observation in observations]))).all()
    } if observations else {}
    return lead, signals, links, observations, artifacts
