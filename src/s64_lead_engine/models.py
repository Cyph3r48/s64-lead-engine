"""SQLAlchemy models: the 0001+0002 schema. Tenant scoping lives in every query."""

import uuid
from datetime import datetime
from decimal import Decimal
from typing import Annotated

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, Numeric, func, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from s64_lead_engine.domain import CampaignMode, ObservationState, PrimaryQualifier, RunState


class Base(DeclarativeBase):
    pass


Uuid = Annotated[uuid.UUID, mapped_column(primary_key=True, default=uuid.uuid4)]
TenantId = Annotated[uuid.UUID, mapped_column(ForeignKey("tenant.id"), nullable=False, index=True)]
Created = Annotated[datetime, mapped_column(DateTime(timezone=True), server_default=func.now())]


class Tenant(Base):
    __tablename__ = "tenant"

    id: Mapped[Uuid]
    name: Mapped[str]
    created_at: Mapped[Created]


class Campaign(Base):
    __tablename__ = "campaign"

    id: Mapped[Uuid]
    tenant_id: Mapped[TenantId]
    pack: Mapped[str]
    pack_version: Mapped[str]
    primary_qualifier: Mapped[PrimaryQualifier] = mapped_column(Enum(PrimaryQualifier, native_enum=False))
    mode: Mapped[CampaignMode] = mapped_column(Enum(CampaignMode, native_enum=False))
    spec: Mapped[dict] = mapped_column(JSONB, nullable=False)
    # ponytail: campaign state shares RunState; split CampaignState out when guided mode lands.
    state: Mapped[RunState] = mapped_column(Enum(RunState, native_enum=False))
    created_at: Mapped[Created]


class Run(Base):
    __tablename__ = "run"

    id: Mapped[Uuid]
    tenant_id: Mapped[TenantId]
    campaign_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("campaign.id"), nullable=False, index=True)
    state: Mapped[RunState] = mapped_column(Enum(RunState, native_enum=False))
    counts: Mapped[dict | None] = mapped_column(JSONB)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    budget_usd: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False, server_default=text("0"))


class Business(Base):
    __tablename__ = "business"

    id: Mapped[Uuid]
    tenant_id: Mapped[TenantId]
    name: Mapped[str]
    canonical_domain: Mapped[str | None]
    phone: Mapped[str | None]
    address: Mapped[dict | None] = mapped_column(JSONB)
    created_at: Mapped[Created]


class Artifact(Base):
    __tablename__ = "artifact"

    id: Mapped[Uuid]
    tenant_id: Mapped[TenantId]
    run_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("run.id"), nullable=False, index=True)
    source_url: Mapped[str]
    final_url: Mapped[str | None]
    retrieved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    http_status: Mapped[int | None]
    content_type: Mapped[str | None]
    content_hash: Mapped[str | None]
    storage_key: Mapped[str | None]
    fetch_method: Mapped[str | None]


class Observation(Base):
    __tablename__ = "observation"
    # UNKNOWN is not ABSENT: absence requires stored coverage (MISSION invariant 3).
    __table_args__ = (CheckConstraint("state <> 'ABSENT' OR coverage IS NOT NULL", name="ck_observation_absent_requires_coverage"),)

    id: Mapped[Uuid]
    tenant_id: Mapped[TenantId]
    business_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("business.id"), nullable=False, index=True)
    run_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("run.id"), nullable=False, index=True)
    artifact_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("artifact.id"), nullable=False)
    kind: Mapped[str]
    state: Mapped[ObservationState] = mapped_column(Enum(ObservationState, native_enum=False))
    value: Mapped[dict | None] = mapped_column(JSONB)
    coverage: Mapped[dict | None] = mapped_column(JSONB)
    detector_version: Mapped[str | None]
    created_at: Mapped[Created]


class Lead(Base):
    __tablename__ = "lead"

    id: Mapped[Uuid]
    tenant_id: Mapped[TenantId]
    run_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("run.id"), nullable=False, index=True)
    business_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("business.id"), nullable=False, index=True)
    score: Mapped[int]
    scorecard_version: Mapped[str]
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class Signal(Base):
    __tablename__ = "signal"

    id: Mapped[Uuid]
    tenant_id: Mapped[TenantId]
    lead_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("lead.id"), nullable=False, index=True)
    code: Mapped[str]
    role: Mapped[str]
    state: Mapped[str]
    value: Mapped[dict | bool | None] = mapped_column(JSONB)
    confidence: Mapped[Decimal | None] = mapped_column(Numeric(5, 4))
    rule_version: Mapped[str]
    observed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[Created]


class SignalEvidence(Base):
    __tablename__ = "signal_evidence"

    signal_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("signal.id"), primary_key=True)
    observation_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("observation.id"), primary_key=True)


class ScoreBreakdown(Base):
    __tablename__ = "score_breakdown"

    id: Mapped[Uuid]
    tenant_id: Mapped[TenantId]
    lead_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("lead.id"), nullable=False, index=True)
    signal_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("signal.id"), nullable=False)
    category: Mapped[str]
    reason: Mapped[str]
    points: Mapped[int]
    created_at: Mapped[Created]