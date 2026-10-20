"""Campaign operations: the extracted service plus the HTTP contract that wraps it.

The database is supplied by S64_TEST_DATABASE_URL with no shared fallback, because these tests
write campaigns and runs and must never touch a database someone else is working in.
"""

from __future__ import annotations

import hashlib
import json
import os
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from s64_lead_engine import campaigns, lead_pack
from s64_lead_engine.app import create_app
from s64_lead_engine.domain import CampaignMode, PrimaryQualifier, RunState
from s64_lead_engine.models import Artifact, Campaign, Lead, Observation, Run
from s64_lead_engine.settings import Settings

DSN = os.environ.get("S64_TEST_DATABASE_URL")
if DSN is None:
    raise RuntimeError("set S64_TEST_DATABASE_URL to an owned test database; this module has no fallback")

TOKEN = "s64-campaigns-token"
OTHER_TOKEN = "s64-campaigns-other-token"
TENANT = str(uuid.uuid4())
OTHER_TENANT = str(uuid.uuid4())
AUTH = {"Authorization": f"Bearer {TOKEN}"}
OTHER_AUTH = {"Authorization": f"Bearer {OTHER_TOKEN}"}
CAMPAIGN = {"mode": "exact", "business": {"what": "plumbing repair", "where": "Colorado Springs, CO"},
            "primary_qualifier": "verified_business_website"}
KEYS = {"campaign_id", "pack", "primary_qualifier", "mode", "state", "tenant_id"}
NOT_FOUND = {"code": "not_found", "message": "campaign not found", "details": {}}
INVALID = {
    "blank what": {"business": {"what": "   ", "where": "Denver, CO"}},
    "missing where": {"business": {"what": "plumbing repair"}},
    "non-string what": {"business": {"what": 7, "where": "Denver, CO"}},
    "top-level tenant": {"tenant_id": str(uuid.uuid4())},
    "top-level pack": {"pack": "other-pack@9.9.9"},
    "top-level state": {"state": "ready"},
    "unknown mode": {"mode": "guided"},
    "unknown qualifier": {"primary_qualifier": "guessed"},
}
SPEC = {"mode": "exact", "business": {"what": "plumbing repair", "where": "Denver, CO"},
        "primary_qualifier": "verified_business_website"}


@pytest.fixture(scope="module")
def client():
    tokens = {hashlib.sha256(token.encode()).hexdigest(): tid
              for token, tid in ((TOKEN, TENANT), (OTHER_TOKEN, OTHER_TENANT))}
    os.environ.update({"S64_TENANT_TOKENS": json.dumps(tokens), "DATABASE_URL": DSN})
    app = create_app(Settings(_env_file=None))
    with Session(app.state.engine) as session:
        for tid, name in ((TENANT, "Campaign tenant"), (OTHER_TENANT, "Other tenant")):
            session.execute(text("INSERT INTO tenant (id, name) VALUES (:id, :name) ON CONFLICT (id) DO NOTHING"),
                            {"id": tid, "name": name})
        session.commit()
    yield TestClient(app, raise_server_exceptions=False)
    for key in ("S64_TENANT_TOKENS", "DATABASE_URL"):
        os.environ.pop(key, None)


@pytest.fixture()
def session(client):
    with Session(client.app.state.engine) as open_session:
        yield open_session


def totals(session) -> dict:
    return {name: session.scalar(select(func.count()).select_from(model))
            for name, model in (("campaign", Campaign), ("run", Run), ("artifact", Artifact),
                                ("observation", Observation), ("lead", Lead))}


def test_creation_persists_the_fixed_fields_and_a_separate_session_sees_it(client, session):
    campaign = campaigns.create_campaign(session, uuid.UUID(TENANT), CampaignMode.exact,
                                         PrimaryQualifier.verified_business_website, SPEC)

    assert campaign.pack == lead_pack.PACK_ID and campaign.pack_version == lead_pack.PACK_VERSION
    assert campaign.mode is CampaignMode.exact and campaign.primary_qualifier is PrimaryQualifier.verified_business_website
    assert campaign.state is RunState.ready and campaign.spec == SPEC
    assert campaign.tenant_id == uuid.UUID(TENANT)
    with Session(client.app.state.engine) as another_session:
        stored = another_session.get(Campaign, campaign.id)
        assert stored is not None, "creation was not committed for other sessions"
        assert (stored.pack, stored.pack_version, stored.state, stored.spec) == (
            lead_pack.PACK_ID, lead_pack.PACK_VERSION, RunState.ready, SPEC)


def test_the_finder_is_tenant_scoped_and_writes_nothing(client, session):
    campaign = campaigns.create_campaign(session, uuid.UUID(TENANT), CampaignMode.exact,
                                         PrimaryQualifier.verified_business_website, SPEC)
    before = totals(session)

    assert campaigns.find_campaign(session, campaign.id, uuid.UUID(TENANT)).id == campaign.id
    assert campaigns.find_campaign(session, campaign.id, uuid.UUID(OTHER_TENANT)) is None
    assert campaigns.find_campaign(session, uuid.uuid4(), uuid.UUID(TENANT)) is None
    assert totals(session) == before, "a lookup must not write"


def test_creation_and_read_back_over_http(client):
    created = client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH)

    assert created.status_code == 201
    body = created.json()
    assert set(body) == KEYS
    assert body["pack"] == f"{lead_pack.PACK_ID}@{lead_pack.PACK_VERSION}"
    assert (body["mode"], body["primary_qualifier"], body["state"], body["tenant_id"]) == (
        "exact", "verified_business_website", "ready", TENANT)
    uuid.UUID(body["campaign_id"])
    assert client.get(f"/v1/campaigns/{body['campaign_id']}", headers=AUTH).json() == body


def test_values_are_trimmed_and_nested_extras_are_ignored(client, session):
    response = client.post("/v1/campaigns", headers=AUTH, json={
        "mode": "exact", "business": {"what": "  plumbing repair  ", "where": "  Denver, CO  ", "extra": "ignored"},
        "primary_qualifier": "verified_business_website"})

    assert response.status_code == 201
    stored = session.get(Campaign, uuid.UUID(response.json()["campaign_id"]))
    assert stored.spec == SPEC, "the stored spec is not the trimmed, validated payload"


@pytest.mark.parametrize("name", list(INVALID))
def test_invalid_requests_are_refused_and_create_nothing(client, session, name):
    before = totals(session)

    response = client.post("/v1/campaigns", json=CAMPAIGN | INVALID[name], headers=AUTH)

    assert response.status_code == 422, f"{name}: {response.text[:200]}"
    assert response.json()["error"]["code"] == "validation_error"
    assert response.json()["error"]["details"]["errors"], name
    assert totals(session) == before, f"{name} created a campaign"


def test_access_denial_missing_campaign_unauthenticated_and_uuid_validation(client):
    created = client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    url = f"/v1/campaigns/{created['campaign_id']}"

    assert client.get(url, headers=AUTH).json() == created
    assert client.get(url, headers=OTHER_AUTH).status_code == 404
    assert client.get(f"/v1/campaigns/{uuid.uuid4()}", headers=AUTH).status_code == 404
    assert client.get(url).status_code == 401
    invalid_uuid = client.get("/v1/campaigns/not-a-uuid", headers=AUTH)
    assert invalid_uuid.status_code == 422 and invalid_uuid.json()["error"]["code"] == "validation_error"


def test_a_denied_run_start_creates_no_run_or_output(client, session):
    created = client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    before = totals(session)

    denied = client.post(f"/v1/campaigns/{created['campaign_id']}/runs", headers=OTHER_AUTH)

    assert denied.status_code == 404 and denied.json()["error"] == NOT_FOUND
    assert totals(session) == before, "a denied run start created output"
    assert client.post(f"/v1/campaigns/{created['campaign_id']}/runs", headers=AUTH).status_code == 202
