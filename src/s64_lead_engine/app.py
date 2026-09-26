"""FastAPI app: health endpoint, bearer-token tenant auth, exact-mode campaign REST."""

import hashlib
import uuid
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, field_validator
from sqlalchemy import create_engine, select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

from s64_lead_engine import __version__
from s64_lead_engine.domain import PACK, PACK_VERSION, CampaignMode, PrimaryQualifier, RunState
from s64_lead_engine.models import Campaign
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
        # ponytail: worker is a stub until a queue exists (issue 0002); check its heartbeat then.
        try:
            session.execute(text("SELECT 1"))
        except SQLAlchemyError:
            return envelope(503, "internal_error", "database unavailable", {"db": "error"})
        return {"status": "ok", "version": __version__, "db": "ok", "worker": "ok"}

    class CampaignSpec(BaseModel):
        what: str
        where: str

        @field_validator("what", "where")
        @classmethod
        def non_empty(cls, value: str) -> str:
            value = value.strip()
            if not value:
                raise ValueError("must be a non-empty string")
            return value

    class CampaignCreate(BaseModel):
        model_config = {"extra": "forbid"}
        mode: CampaignMode
        business: CampaignSpec
        primary_qualifier: PrimaryQualifier

    def body(campaign: Campaign) -> dict:
        return {
            "campaign_id": str(campaign.id), "pack": f"{campaign.pack}@{campaign.pack_version}",
            "primary_qualifier": campaign.primary_qualifier, "mode": campaign.mode,
            "state": campaign.state, "tenant_id": str(campaign.tenant_id),
        }

    # ponytail: routes own persistence until 0002 adds runs; extract an application service then.
    @app.post("/v1/campaigns", status_code=201)
    def create_campaign(
        spec_in: CampaignCreate, session: Annotated[Session, Depends(db)],
        tenant_id: Annotated[uuid.UUID, Depends(current_tenant)],
    ) -> dict:
        campaign = Campaign(
            tenant_id=tenant_id, pack=PACK, pack_version=PACK_VERSION, mode=spec_in.mode,
            primary_qualifier=spec_in.primary_qualifier, spec=spec_in.model_dump(mode="json"),
            state=RunState.ready,
        )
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

    return app


app = create_app()