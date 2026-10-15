"""Walking-skeleton acceptance tests: real app over ASGI, real Postgres from compose."""

import hashlib
import json
import os
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlalchemy.orm import Session

from s64_lead_engine.app import create_app
from s64_lead_engine.settings import Settings

TOKEN_A = "s64-test-token-a"
TOKEN_B = "s64-test-token-b"
TENANT_A = str(uuid.uuid4())
TENANT_B = str(uuid.uuid4())

CAMPAIGN_BODY = {
    "mode": "exact",
    "business": {"what": "plumbing repair", "where": "Colorado Springs, CO"},
    "primary_qualifier": "verified_business_website",
}


def auth(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture(scope="module", autouse=True)
def app_client():
    tokens = {hashlib.sha256(t.encode()).hexdigest(): tid for t, tid in ((TOKEN_A, TENANT_A), (TOKEN_B, TENANT_B))}
    dsn = os.environ.get("S64_TEST_DATABASE_URL", "postgresql+psycopg://s64:s64@localhost:5434/s64")
    os.environ.update({"S64_TENANT_TOKENS": json.dumps(tokens), "DATABASE_URL": dsn})
    app = create_app(Settings(_env_file=None))
    with Session(app.state.engine) as session:
        for tid, name in ((TENANT_A, "Tenant A"), (TENANT_B, "Tenant B")):
            session.execute(text("INSERT INTO tenant (id, name) VALUES (:id, :name) ON CONFLICT (id) DO NOTHING"), {"id": tid, "name": name})
        session.commit()
    yield TestClient(app)
    os.environ.pop("S64_TENANT_TOKENS", None)
    os.environ.pop("DATABASE_URL", None)


def test_health_returns_known_body(app_client):
    response = app_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "0.0.1", "db": "ok", "worker": "ok"}


def test_valid_token_creates_and_reads_campaign(app_client):
    response = app_client.post("/v1/campaigns", json=CAMPAIGN_BODY, headers=auth(TOKEN_A))
    assert response.status_code == 201
    created = response.json()
    assert set(created) == {"campaign_id", "pack", "primary_qualifier", "mode", "state", "tenant_id"}
    assert created["pack"] == "structured64-local-business@1.0.0" and created["primary_qualifier"] == "verified_business_website"
    assert created["mode"] == "exact" and created["state"] == "ready" and created["tenant_id"] == TENANT_A
    uuid.UUID(created["campaign_id"])

    read = app_client.get(f"/v1/campaigns/{created['campaign_id']}", headers=auth(TOKEN_A))
    assert read.status_code == 200
    assert read.json() == created


def test_missing_or_invalid_token_returns_401(app_client):
    assert app_client.post("/v1/campaigns", json=CAMPAIGN_BODY).status_code == 401
    response = app_client.post("/v1/campaigns", json=CAMPAIGN_BODY, headers=auth("not-a-real-token"))
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "unauthorized"


def test_tenant_b_gets_404_for_tenant_a_campaign(app_client):
    created = app_client.post("/v1/campaigns", json=CAMPAIGN_BODY, headers=auth(TOKEN_A)).json()
    response = app_client.get(f"/v1/campaigns/{created['campaign_id']}", headers=auth(TOKEN_B))
    assert response.status_code == 404
    assert response.json() == {"error": {"code": "not_found", "message": "campaign not found", "details": {}}}


def test_unknown_mode_is_a_validation_error(app_client):
    response = app_client.post("/v1/campaigns", json=CAMPAIGN_BODY | {"mode": "guided"}, headers=auth(TOKEN_A))
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "validation_error"


def test_db_down_post_returns_error_envelope():
    dead = create_app(Settings(_env_file=None, database_url="postgresql+psycopg://s64:s64@localhost:1/s64"))
    client = TestClient(dead, raise_server_exceptions=False)
    response = client.post("/v1/campaigns", json=CAMPAIGN_BODY, headers=auth(TOKEN_A))
    assert response.status_code == 500
    assert response.json() == {"error": {"code": "internal_error", "message": "internal server error", "details": {}}}