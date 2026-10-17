"""FastAPI app: health, tenant auth, campaigns, synchronous runs, and leads with resolvable evidence."""

import hashlib
import uuid
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from typing import Annotated

from fastapi import Depends, FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, field_validator
from sqlalchemy import create_engine, select, text, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

from s64_lead_engine import __version__, domain, lead_pack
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
from s64_lead_engine.recorded_input import (
    RecordedInputInvalid,
    load_recorded_fixture,
    validate_recorded_input,
)
from s64_lead_engine.settings import Settings


class ApiError(Exception):
    def __init__(self, status_code: int, code: str, message: str, details: dict | None = None):
        super().__init__(message)
        self.status_code, self.code, self.message = status_code, code, message
        self.details = details or {}


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    app = FastAPI(title="S64 Lead Engine", version=__version__)
    app.state.engine = create_engine(settings.database_url)
    app.state.Session = sessionmaker(bind=app.state.engine, expire_on_commit=False)

    def envelope(status: int, code: str, message: str, details: dict | None = None) -> JSONResponse:
        return JSONResponse(status_code=status, content={"error": {"code": code, "message": message, "details": details or {}}})

    @app.exception_handler(ApiError)
    def render_api_error(request: Request, exc: ApiError) -> JSONResponse:
        return envelope(exc.status_code, exc.code, exc.message, exc.details)

    @app.exception_handler(RequestValidationError)
    def render_validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
        slim = [{"loc": list(e.get("loc", ())), "msg": e.get("msg"), "type": e.get("type")} for e in exc.errors()]
        return envelope(422, "validation_error", "request failed validation", {"errors": slim})

    # Any unhandled failure (including SQLAlchemyError) still answers in the error envelope.
    @app.exception_handler(Exception)
    def render_internal_error(request: Request, exc: Exception) -> JSONResponse:
        return envelope(500, "internal_error", "internal server error")

    def db() -> Iterator[Session]:
        session = app.state.Session()
        try:
            yield session
        finally:
            session.close()

    def current_tenant(request: Request) -> uuid.UUID:
        """Bearer token -> tenant id. The tenant comes from the token and only the token."""
        scheme, _, token = request.headers.get("Authorization", "").partition(" ")
        token_hash = hashlib.sha256(token.encode()).hexdigest() if scheme.lower() == "bearer" and token else ""
        tenant_id = settings.tenant_tokens.get(token_hash)
        if tenant_id is None:
            raise ApiError(401, "unauthorized", "missing or invalid bearer token")
        return uuid.UUID(tenant_id)

    @app.get("/health")
    def health(session: Annotated[Session, Depends(db)]):
        # ponytail: execution is in process, so the heartbeat is "the executor's recorded
        # input is present"; a durable leased worker brings a real heartbeat later.
        try:
            session.execute(text("SELECT 1"))
        except SQLAlchemyError:
            return envelope(503, "internal_error", "database unavailable", {"db": "error"})
        if not lead_pack.RECORDED_INPUT.is_file():
            return envelope(503, "internal_error", "worker input missing", {"worker": "error"})
        return {"status": "ok", "version": __version__, "db": "ok", "worker": "ok"}

    class CampaignSpec(BaseModel):
        what: str
        where: str

        @field_validator("what", "where")
        @classmethod
        def non_empty(cls, value: str) -> str:
            if not (value := value.strip()):
                raise ValueError("must be a non-empty string")
            return value

    class CampaignCreate(BaseModel):
        model_config = {"extra": "forbid"}
        mode: CampaignMode
        business: CampaignSpec
        primary_qualifier: PrimaryQualifier

    def body(campaign: Campaign) -> dict:
        return {"campaign_id": str(campaign.id), "pack": f"{campaign.pack}@{campaign.pack_version}",
                "primary_qualifier": campaign.primary_qualifier, "mode": campaign.mode,
                "state": campaign.state, "tenant_id": str(campaign.tenant_id)}

    # ponytail: routes own persistence until the orchestration ticket extracts an application service.
    @app.post("/v1/campaigns", status_code=201)
    def create_campaign(
        spec_in: CampaignCreate, session: Annotated[Session, Depends(db)],
        tenant_id: Annotated[uuid.UUID, Depends(current_tenant)],
    ) -> dict:
        campaign = Campaign(tenant_id=tenant_id, pack=lead_pack.PACK_ID, pack_version=lead_pack.PACK_VERSION,
                            mode=spec_in.mode, primary_qualifier=spec_in.primary_qualifier,
                            spec=spec_in.model_dump(mode="json"), state=RunState.ready)
        session.add(campaign)
        session.commit()
        return body(campaign)

    @app.get("/v1/campaigns/{campaign_id}")
    def get_campaign(
        campaign_id: uuid.UUID, session: Annotated[Session, Depends(db)],
        tenant_id: Annotated[uuid.UUID, Depends(current_tenant)],
    ) -> dict:
        campaign = session.scalar(select(Campaign).where(Campaign.id == campaign_id, Campaign.tenant_id == tenant_id))
        if campaign is None:
            raise ApiError(404, "not_found", "campaign not found")
        return body(campaign)

    class RunStart(BaseModel):
        model_config = {"extra": "forbid"}
        input: dict | None = None

    def parse_dt(value: str | None) -> datetime | None:
        return datetime.fromisoformat(value) if value else None

    def iso_z(value: datetime) -> str:
        return value.isoformat().replace("+00:00", "Z")

    def execute_run(run: Run, recorded: dict, session: Session) -> None:
        # ponytail: execution is in process and synchronous; a durable leased worker
        # with failure handling replaces this in the orchestration ticket.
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
                final_url=page.get("final_url") or page["url"], retrieved_at=parse_dt(page.get("retrieved_at")),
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

    @app.post("/v1/campaigns/{campaign_id}/runs", status_code=202)
    def start_run(
        campaign_id: uuid.UUID, session: Annotated[Session, Depends(db)],
        tenant_id: Annotated[uuid.UUID, Depends(current_tenant)], run_in: RunStart | None = None,
    ) -> dict:
        campaign = session.scalar(select(Campaign).where(Campaign.id == campaign_id, Campaign.tenant_id == tenant_id))
        if campaign is None:
            raise ApiError(404, "not_found", "campaign not found")
        # Validated before any row exists: a malformed payload must not leave a run behind.
        # No body, an empty RunStart and `input: null` mean the built-in fixture; an explicitly
        # empty object is client input and is invalid, never a default fallback.
        if run_in is None or run_in.input is None:
            recorded = load_recorded_fixture(lead_pack.RECORDED_INPUT)
        else:
            try:
                recorded = validate_recorded_input(run_in.input)
            except RecordedInputInvalid as invalid:
                raise RequestValidationError(invalid.errors) from None
        run = Run(tenant_id=tenant_id, campaign_id=campaign.id, state=RunState.queued)
        session.add(run)
        session.commit()  # the 202 body carries the creation-time state; execution is synchronous below
        run_id, owner_id = run.id, run.tenant_id
        started = {"run_id": str(run_id), "state": RunState.queued, "campaign_id": str(campaign.id)}
        try:
            execute_run(run, recorded, session)
        except Exception:
            # Ordinary executor failure: drop its uncommitted output, then record the outcome on
            # this tenant's run. Both ids are read before the failure, because a failed commit or
            # a rollback expires the ORM instance and reading it then can raise instead. A failure
            # to record the failure must not replace the original error the caller sees.
            session.rollback()
            try:
                session.execute(update(Run).where(Run.id == run_id, Run.tenant_id == owner_id)
                                .values(state=RunState.failed, finished_at=datetime.now(UTC))
                                .execution_options(synchronize_session=False))
                session.commit()
            except Exception:
                session.rollback()
            raise
        return started

    @app.get("/v1/runs/{run_id}")
    def get_run(
        run_id: uuid.UUID, session: Annotated[Session, Depends(db)],
        tenant_id: Annotated[uuid.UUID, Depends(current_tenant)],
    ) -> dict:
        run = session.scalar(select(Run).where(Run.id == run_id, Run.tenant_id == tenant_id))
        if run is None:
            raise ApiError(404, "not_found", "run not found")
        return {"run_id": str(run.id), "state": run.state, "counts": run.counts}

    def load_lead(lead_id: uuid.UUID, session: Session, tenant_id: uuid.UUID) -> Lead:
        lead = session.scalar(select(Lead).where(Lead.id == lead_id, Lead.tenant_id == tenant_id))
        if lead is None:
            raise ApiError(404, "not_found", "lead not found")
        return lead

    @app.get("/v1/leads/{lead_id}")
    def get_lead(
        lead_id: uuid.UUID, session: Annotated[Session, Depends(db)],
        tenant_id: Annotated[uuid.UUID, Depends(current_tenant)],
    ) -> dict:
        lead = load_lead(lead_id, session, tenant_id)
        run = session.get(Run, lead.run_id)
        breakdown = session.scalars(select(ScoreBreakdown).where(ScoreBreakdown.lead_id == lead.id)
                                    .order_by(ScoreBreakdown.created_at, ScoreBreakdown.id)).all()
        # snapshot 1 until re-scoring exists; quality review and opportunity matcher are later tickets
        return {
            "lead_id": str(lead.id), "snapshot_version": 1, "campaign_id": str(run.campaign_id),
            "entity_id": str(lead.business_id), "score": lead.score,
            "scorecard_version": lead.scorecard_version,
            "breakdown": [{"category": line.category, "reason": line.reason, "points": line.points,
                           "signal_id": str(line.signal_id)} for line in breakdown],
            "recommended_services": [], "quality_status": "approved", "evidence_status": "complete",
            "published_at": iso_z(lead.published_at),
        }

    @app.get("/v1/leads/{lead_id}/evidence")
    def get_lead_evidence(
        lead_id: uuid.UUID, session: Annotated[Session, Depends(db)],
        tenant_id: Annotated[uuid.UUID, Depends(current_tenant)],
    ) -> dict:
        lead = load_lead(lead_id, session, tenant_id)
        signals = session.scalars(select(Signal).where(Signal.lead_id == lead.id)
                                  .order_by(Signal.created_at, Signal.id)).all()
        links = session.execute(select(SignalEvidence.signal_id, SignalEvidence.observation_id)
                                .where(SignalEvidence.signal_id.in_([s.id for s in signals]))).all() if signals else []
        evidence_ids: dict[uuid.UUID, list[str]] = {}
        for signal_id, observation_id in links:
            evidence_ids.setdefault(signal_id, []).append(str(observation_id))
        observations = session.scalars(select(Observation).where(
            Observation.id.in_([o for _, o in links]))).all() if links else []
        artifacts = {a.id: a for a in session.scalars(select(Artifact).where(
            Artifact.id.in_([o.artifact_id for o in observations]))).all()} if observations else {}
        return {
            "lead_id": str(lead.id),
            "signals": [{"signal_id": str(s.id), "code": s.code, "role": s.role, "state": s.state,
                         "rule_version": s.rule_version, "evidence_ids": evidence_ids.get(s.id, [])}
                        for s in signals],
            "observations": [{"observation_id": str(o.id), "field": o.kind, "state": o.state,
                              "artifact_id": str(o.artifact_id), "source_url": artifacts[o.artifact_id].source_url,
                              "observed_at": iso_z(o.created_at), "coverage": o.coverage}
                             for o in observations],
        }

    return app


app = create_app()