"""Campaign persistence and tenant-scoped lookup: one application module, no HTTP.

The routes own the request models, validation, response serialization and error envelopes. This
module owns the fixed pack binding, the default campaign state and the tenant-scoped query. The
caller owns the Session lifecycle, and no web framework, settings or session factory is imported
here.
"""

from __future__ import annotations

import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from s64_lead_engine import lead_pack
from s64_lead_engine.domain import CampaignMode, PrimaryQualifier, RunState
from s64_lead_engine.models import Campaign


def create_campaign(session: Session, tenant_id: uuid.UUID, mode: CampaignMode,
                    primary_qualifier: PrimaryQualifier, spec: dict) -> Campaign:
    """Persist one validated campaign with the pinned pack and ready state, then return it."""
    campaign = Campaign(tenant_id=tenant_id, pack=lead_pack.PACK_ID, pack_version=lead_pack.PACK_VERSION,
                        mode=mode, primary_qualifier=primary_qualifier, spec=spec, state=RunState.ready)
    session.add(campaign)
    session.commit()
    return campaign


def find_campaign(session: Session, campaign_id: uuid.UUID, tenant_id: uuid.UUID) -> Campaign | None:
    """Tenant-scoped lookup. The same campaign id under another tenant is simply not found."""
    return session.scalar(select(Campaign).where(Campaign.id == campaign_id,
                                                Campaign.tenant_id == tenant_id))
